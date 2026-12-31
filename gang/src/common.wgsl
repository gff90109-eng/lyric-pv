const PI = 3.14159265359;
fn sat(x: f32) -> f32 { return clamp(x, 0., 1.); }
fn sat3(x: vec3f) -> vec3f { return clamp(x, vec3f(0.), vec3f(1.)); }
fn sq(x: f32) -> f32 { return x * x; }
fn pcg3(v0: vec3u) -> vec3u { var v = v0 * 1664525u + 1013904223u; v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y; v ^= (v >> vec3u(16u)); v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y; return v; }
fn hu3(v: vec3u) -> vec3f { return vec3f(pcg3(v)) * (1. / 4294967296.); }
fn hi2(p: vec2i, s: u32) -> vec3f { return hu3(vec3u(vec2u(p + 32768), s)); }
fn hi3(p: vec3i) -> vec3f { return hu3(vec3u(p + 32768)); }
fn rot2(a: f32) -> mat2x2f { let c = cos(a); let s = sin(a); return mat2x2f(c, s, -s, c); }
fn smin(a: f32, b: f32, k: f32) -> f32 { let h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
fn smax(a: f32, b: f32, k: f32) -> f32 { return -smin(-a, -b, k); }
// gradient noise, roughly -1..1
fn gn2(p: vec2f, s: u32) -> f32 {
  let i = floor(p); let f = p - i; let u = f * f * f * (f * (f * 6. - 15.) + 10.); let k = vec2i(i);
  let a = hi2(k, s).xy * 2. - 1.; let b = hi2(k + vec2i(1, 0), s).xy * 2. - 1.; let c = hi2(k + vec2i(0, 1), s).xy * 2. - 1.; let d = hi2(k + vec2i(1, 1), s).xy * 2. - 1.;
  return 1.5 * mix(mix(dot(a, f), dot(b, f - vec2f(1., 0.)), u.x), mix(dot(c, f - vec2f(0., 1.)), dot(d, f - 1.), u.x), u.y);
}
fn gn3(p: vec3f) -> f32 {
  let i = floor(p); let f = p - i; let u = f * f * f * (f * (f * 6. - 15.) + 10.); let k = vec3i(i);
  let a0 = dot(hi3(k) * 2. - 1., f); let a1 = dot(hi3(k + vec3i(1, 0, 0)) * 2. - 1., f - vec3f(1., 0., 0.));
  let b0 = dot(hi3(k + vec3i(0, 1, 0)) * 2. - 1., f - vec3f(0., 1., 0.)); let b1 = dot(hi3(k + vec3i(1, 1, 0)) * 2. - 1., f - vec3f(1., 1., 0.));
  let c0 = dot(hi3(k + vec3i(0, 0, 1)) * 2. - 1., f - vec3f(0., 0., 1.)); let c1 = dot(hi3(k + vec3i(1, 0, 1)) * 2. - 1., f - vec3f(1., 0., 1.));
  let d0 = dot(hi3(k + vec3i(0, 1, 1)) * 2. - 1., f - vec3f(0., 1., 1.)); let d1 = dot(hi3(k + vec3i(1, 1, 1)) * 2. - 1., f - 1.);
  return 1.2 * mix(mix(mix(a0, a1, u.x), mix(b0, b1, u.x), u.y), mix(mix(c0, c1, u.x), mix(d0, d1, u.x), u.y), u.z);
}
fn fb2(p0: vec2f, n: i32, s: u32) -> f32 { var p = p0; var a = .5; var r = 0.; for (var i = 0; i < n; i++) { r += a * gn2(p, s + u32(i)); p = mat2x2f(1.6, 1.2, -1.2, 1.6) * p + 7.3; a *= .5; } return r; }
fn fb3(p0: vec3f, n: i32) -> f32 { var p = p0; var a = .5; var r = 0.; for (var i = 0; i < n; i++) { r += a * gn3(p); p = vec3f(1.6 * p.x + 1.2 * p.y, -1.2 * p.x + 1.6 * p.y, 2.03 * p.z) + 5.1; a *= .5; } return r; }
// distance to the nearest edge between cells, and which cell
fn vor(p: vec2f, s: u32) -> vec3f {
  let i = floor(p); let f = p - i; var md = 9.; var mr = vec2f(0.); var mg = vec2f(0.);
  for (var y = -1; y <= 1; y++) { for (var x = -1; x <= 1; x++) { let g = vec2f(f32(x), f32(y)); let r = g + hi2(vec2i(i + g), s).xy - f; let d = dot(r, r); if (d < md) { md = d; mr = r; mg = g; } } }
  md = 9.;
  for (var y = -2; y <= 2; y++) { for (var x = -2; x <= 2; x++) { let g = mg + vec2f(f32(x), f32(y)); let r = g + hi2(vec2i(i + g), s).xy - f; let e = r - mr; if (dot(e, e) > 1e-5) { md = min(md, dot(.5 * (mr + r), normalize(e))); } } }
  return vec3f(md, i + mg);
}
fn basis(n: vec3f) -> mat3x3f { let s = select(-1., 1., n.z >= 0.); let a = -1. / (s + n.z); let b = n.x * n.y * a; return mat3x3f(vec3f(1. + s * n.x * n.x * a, s * b, -s * n.x), vec3f(b, s + n.y * n.y * a, -n.y), n); }
fn lum(c: vec3f) -> f32 { return dot(c, vec3f(.2126, .7152, .0722)); }
