// bvh.c: boxes under boxes, split where it is cheapest (binned surface area). long strokes are cut into shorter boxes first. what moves while the shutter is open has a box for when it opens and one for when it closes, and every ray sees the box of its own moment.
// clang -O3 -shared -fPIC -o bvh.dylib bvh.c      |  zig cc -target x86_64-windows-gnu -mcpu=x86_64_v3 -O3 -shared -o bvh.dll bvh.c      (no fast math: it may tear a difference apart and fall out of the last bin)
#include <stdlib.h>
#include <string.h>
#include <math.h>
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API
#endif
typedef struct { float lo[3], hi[3]; int who; float u0, u1; } Ref;
static inline float fmin_(float a, float b) { return a < b ? a : b; }
static inline float fmax_(float a, float b) { return a > b ? a : b; }
static inline float area(const float *lo, const float *hi) { float x = hi[0] - lo[0], y = hi[1] - lo[1], z = hi[2] - lo[2]; return x < 0 ? 0.f : x * y + y * z + z * x; }
// c: 24 floats for each piece: three points of the curve and how far it reaches, shutter open; the same, shutter closed
static inline void box1(const float *p, float u0, float u1, float *lo, float *hi) {
  for (int k = 0; k < 3; k++) { float a = p[k], q = p[3 + k], b = p[6 + k], e = p[9 + k]; float A = (1 - u0) * ((1 - u0) * a + u0 * q) + u0 * ((1 - u0) * q + u0 * b), B = (1 - u1) * ((1 - u1) * a + u1 * q) + u1 * ((1 - u1) * q + u1 * b), M = (1 - u0) * ((1 - u1) * a + u1 * q) + u0 * ((1 - u1) * q + u1 * b); lo[k] = fmin_(A, fmin_(B, M)) - e; hi[k] = fmax_(A, fmax_(B, M)) + e; }
}
static inline void boxof(const float *c, float u0, float u1, int move, float *lo, float *hi) {      // move: as it is half way through; else: all of where it is
  float l1[3], h1[3]; box1(c, u0, u1, lo, hi); box1(c + 12, u0, u1, l1, h1); for (int k = 0; k < 3; k++) { if (move) { lo[k] = .5f * (lo[k] + l1[k]); hi[k] = .5f * (hi[k] + h1[k]); } else { lo[k] = fmin_(lo[k], l1[k]); hi[k] = fmax_(hi[k], h1[k]); } }
}
static int cut(const float *c, int who, float u0, float u1, int deep, float tau, int move, Ref *R, int n, int cap) {
  float lo[3], hi[3]; boxof(c, u0, u1, move, lo, hi);
  if (deep > 0 && n + 2 < cap) { float um = .5f * (u0 + u1), l0[3], h0[3], l1[3], h1[3]; float g = .02f * (u1 - u0); boxof(c, u0, um + g, move, l0, h0); boxof(c, um - g, u1, move, l1, h1); if (area(lo, hi) - area(l0, h0) - area(l1, h1) > tau) { n = cut(c, who, u0, um + g, deep - 1, tau, move, R, n, cap); return cut(c, who, um - g, u1, deep - 1, tau, move, R, n, cap); } }
  if (n < cap) { memcpy(R[n].lo, lo, 12); memcpy(R[n].hi, hi, 12); R[n].who = who; R[n].u0 = u0; R[n].u1 = u1; n++; } return n;
}
#define NB 16
static inline int bin(float x, float c, float f) { float q = (x - c) * f; int b = q > 0 ? (q < NB ? (int)q : NB - 1) : 0; return b > NB - 1 ? NB - 1 : b; }
typedef struct { int a, b, node, depth; } Job;
// how much more room everything takes up because it moves
API float moves(int n, const float *c) { double a = 0, b = 0; for (int i = 0; i < n; i++) { float lo[3], hi[3]; boxof(c + 24 * i, 0, 1, 0, lo, hi); a += area(lo, hi); boxof(c + 24 * i, 0, 1, 1, lo, hi); b += area(lo, hi); } return (float)(a / (b + 1e-30)); }
// out: for each box (lo, w) (hi, 0), and with move the same two again for when the shutter closes. box 0 is the whole. w >= 0: its two halves are boxes w and w + 1; w < 0: piece -w - 1
API int bvh(int n, const float *c, float k, int deep, int cap, float *out, int maxd, int move) {
  Ref *R = (Ref *)malloc(sizeof(Ref) * (size_t)cap); int m = 0; double s = 0; for (int i = 0; i < n; i++) { float lo[3], hi[3]; boxof(c + 24 * i, 0, 1, move, lo, hi); s += area(lo, hi); } float tau = (float)(s / (n > 0 ? n : 1)) * k; for (int i = 0; i < n; i++) m = cut(c + 24 * i, i, 0, 1, m + 2 * (n - i) < cap ? deep : 0, tau, move, R, m, cap);
  int W = move ? 16 : 8, nn = 1; Job *J = (Job *)malloc(sizeof(Job) * 1024); int *F = (int *)malloc(sizeof(int) * (size_t)cap * 2); int jn = 0; J[jn++] = (Job){0, m, 0, 0};
  while (jn) {
    Job j = J[--jn]; float cl[3] = {1e30f, 1e30f, 1e30f}, ch[3] = {-1e30f, -1e30f, -1e30f}; int cnt = j.b - j.a; float *o = out + W * (size_t)j.node; F[j.node] = -1; if (cnt == 1) { o[3] = (float)(-R[j.a].who - 1); F[j.node] = j.a; continue; }
    for (int i = j.a; i < j.b; i++) for (int q = 0; q < 3; q++) { float x = R[i].lo[q] + R[i].hi[q]; if (x < cl[q]) cl[q] = x; if (x > ch[q]) ch[q] = x; }
    int bx = -1, bs = 0; float best = 1e30f; int lg = 0; while ((1 << lg) < cnt) lg++;
    if (j.depth + lg + 1 < maxd) for (int q = 0; q < 3; q++) {
      float w = ch[q] - cl[q]; if (w < 1e-12f) continue; float f = NB * .9999f / w; int C[NB] = {0}; float L[NB][3], H[NB][3]; for (int b = 0; b < NB; b++) for (int e = 0; e < 3; e++) { L[b][e] = 1e30f; H[b][e] = -1e30f; }
      for (int i = j.a; i < j.b; i++) { int b = bin(R[i].lo[q] + R[i].hi[q], cl[q], f); C[b]++; for (int e = 0; e < 3; e++) { if (R[i].lo[e] < L[b][e]) L[b][e] = R[i].lo[e]; if (R[i].hi[e] > H[b][e]) H[b][e] = R[i].hi[e]; } }
      float ra[NB]; int rc[NB]; float l[3] = {1e30f, 1e30f, 1e30f}, h[3] = {-1e30f, -1e30f, -1e30f}; int cc = 0; for (int b = NB - 1; b > 0; b--) { for (int e = 0; e < 3; e++) { l[e] = fmin_(l[e], L[b][e]); h[e] = fmax_(h[e], H[b][e]); } cc += C[b]; ra[b] = cc ? area(l, h) : 0; rc[b] = cc; }
      for (int e = 0; e < 3; e++) { l[e] = 1e30f; h[e] = -1e30f; } cc = 0; for (int b = 0; b < NB - 1; b++) { for (int e = 0; e < 3; e++) { l[e] = fmin_(l[e], L[b][e]); h[e] = fmax_(h[e], H[b][e]); } cc += C[b]; if (!cc || !rc[b + 1]) continue; float v = area(l, h) * cc + ra[b + 1] * rc[b + 1]; if (v < best) { best = v; bx = q; bs = b; } }
    }
    int mid;
    if (bx >= 0) { float f = NB * .9999f / (ch[bx] - cl[bx]); int a = j.a, b = j.b - 1; while (a <= b) { if (bin(R[a].lo[bx] + R[a].hi[bx], cl[bx], f) <= bs) a++; else { Ref t = R[a]; R[a] = R[b]; R[b] = t; b--; } } mid = a; }
    else { // as many on either side, along the longest way
      int q = 0; for (int e = 1; e < 3; e++) if (ch[e] - cl[e] > ch[q] - cl[q]) q = e; mid = (j.a + j.b) / 2; int a = j.a, b = j.b - 1; while (a < b) { float p = R[(a + b) / 2].lo[q] + R[(a + b) / 2].hi[q]; int x = a, y = b; while (x <= y) { while (R[x].lo[q] + R[x].hi[q] < p) x++; while (R[y].lo[q] + R[y].hi[q] > p) y--; if (x <= y) { Ref t = R[x]; R[x] = R[y]; R[y] = t; x++; y--; } } if (mid <= y) b = y; else if (mid >= x) a = x; else break; } }
    if (mid <= j.a || mid >= j.b) mid = (j.a + j.b) / 2;
    o[3] = (float)nn; int l = nn; nn += 2; Job A = {j.a, mid, l, j.depth + 1}, B = {mid, j.b, l + 1, j.depth + 1}; if (mid - j.a > j.b - mid) { J[jn++] = A; J[jn++] = B; } else { J[jn++] = B; J[jn++] = A; }
  }
  for (int i = nn - 1; i >= 0; i--) { // now how big they really are, from the bottom up
    float *o = out + W * (size_t)i; if (F[i] >= 0) { const Ref *r = R + F[i]; const float *p = c + 24 * (size_t)r->who; float lo[3], hi[3]; if (move) { box1(p, r->u0, r->u1, o, lo); memcpy(o + 4, lo, 12); box1(p + 12, r->u0, r->u1, lo, hi); memcpy(o + 8, lo, 12); memcpy(o + 12, hi, 12); } else { boxof(p, r->u0, r->u1, 0, lo, hi); memcpy(o, lo, 12); memcpy(o + 4, hi, 12); } o[3] = (float)(-r->who - 1); continue; }
    const float *a = out + W * (size_t)o[3], *b = a + W; for (int e = 0; e < 3; e++) { o[e] = fmin_(a[e], b[e]); o[4 + e] = fmax_(a[4 + e], b[4 + e]); if (move) { o[8 + e] = fmin_(a[8 + e], b[8 + e]); o[12 + e] = fmax_(a[12 + e], b[12 + e]); } }
  }
  free(J); free(F); free(R); return nn;
}
