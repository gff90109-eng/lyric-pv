// 蜡笔：每一段笔画是一个胶囊，蜡先挂在纸的高处，压得越狠凹处越满；蜡有厚度，最后打一盏斜光。
struct U { m: vec4f, t: vec4f, s: vec4f, bg: vec4f, l: vec4f, k: vec4f };   // m: 页→屏 2x2；t: 平移 xy, 像素/单位, 接缝；s: W,H,种子,粗糙；bg: 纸色；
@group(0) @binding(0) var<uniform> u: U;
@group(0) @binding(1) var gr: texture_2d<f32>;
@group(0) @binding(2) var rp: sampler;
struct I { @location(0) a: vec4f, @location(1) b: vec4f, @location(2) c: vec4f, @location(3) d: vec4f };  // a: p0 p1；b: 宽0 宽1 沿程0 沿程1；c: 颜色+压力；d: 种子,蜡厚,不透明,跟纸走?
struct O { @builtin(position) c: vec4f, @location(0) p: vec2f, @location(1) q: vec2f, @location(2) @interpolate(flat) a: vec4f, @location(3) @interpolate(flat) b: vec4f, @location(4) @interpolate(flat) col: vec4f, @location(5) @interpolate(flat) d: vec4f };
@vertex fn vs(@builtin(vertex_index) i: u32, n: I) -> O {
  var o: O; let e = n.a.zw - n.a.xy; let L = length(e); let x = select(vec2f(1., 0.), e / max(L, 1e-6), L > 1e-6); let y = vec2f(-x.y, x.x); let w = max(n.b.x, n.b.y) * .62;
  let s = vec2f(f32(i & 1u), f32((i >> 1u) & 1u)); let p = n.a.xy + x * mix(-w, L + w, s.x) + y * mix(-w, w, s.y);
  let q = vec2f(dot(u.m.xy, p), dot(u.m.zw, p)) + u.t.xy; o.c = vec4f(q, 0., 1.); o.p = p; o.a = n.a; o.b = n.b; o.col = n.c; o.d = n.d; o.q = s; return o; }
struct F { @location(0) c: vec4f, @location(1) h: vec4f };
@fragment fn fs(i: O) -> F {
  let e = i.a.zw - i.a.xy; let L2 = max(dot(e, e), 1e-9); let h = clamp(dot(i.p - i.a.xy, e) / L2, 0., 1.); let r = i.p - i.a.xy - e * h; let w = mix(i.b.x, i.b.y, h) * .5; let dl = length(r); let sg = sign(e.x * r.y - e.y * r.x); let v = dl / max(w, 1e-5) * sg;
  let al = mix(i.b.z, i.b.w, h); let sd = i.d.x;
  let g = textureSampleLevel(gr, rp, i.p * (1. / 12.), 0.);
  let st = textureSampleLevel(gr, rp, vec2f(al * .035 + sd * .37, sd * .713 + v * i.b.x * .085), 0.);          // 沿着笔走的条痕
  let st2 = textureSampleLevel(gr, rp, vec2f(al * .012 + sd * .91, sd * .173 + v * i.b.x * .03), 0.);
  let pr = i.col.w; let ed = 1. - pow(abs(v), 3.2); let px = 1. / u.t.z;
  var P = pr * (.42 + .75 * ed) + (st.y - .5) * .85 + (st2.z - .5) * .45; let tooth = 1. - g.x;              // tooth 大 = 凹
  var a = smoothstep(-.10, .10, P - tooth * 1.05) * smoothstep(1. + px / w, 1. - px / w - .04, abs(v) + (g.y - .5) * .28 + (st.y - .5) * .12);
  a *= i.d.z; if (a < .004) { discard; }
  let c = i.col.rgb * (1. + (st.z - .5) * .30 + (g.z - .5) * .12); var o: F; o.c = vec4f(c * a, a); o.h = vec4f(i.d.y * (.55 + .9 * st.y) * (.6 + .4 * ed) * a, 0., 0., a * .55); return o; }
struct Q { @builtin(position) c: vec4f, @location(0) uv: vec2f };
@vertex fn vq(@builtin(vertex_index) i: u32) -> Q { var o: Q; let p = vec2f(f32((i << 1u) & 2u), f32(i & 2u)); o.c = vec4f(p * 2. - 1., 0., 1.); o.uv = vec2f(p.x, 1. - p.y); return o; }
@group(0) @binding(3) var ct: texture_2d<f32>;
@group(0) @binding(4) var ht: texture_2d<f32>;
@group(0) @binding(5) var li: sampler;
fn page(uv: vec2f) -> vec2f { let q = vec2f(uv.x * 2. - 1., 1. - uv.y * 2.) - u.t.xy; let d = u.m.x * u.m.w - u.m.y * u.m.z; return vec2f(u.m.w * q.x - u.m.y * q.y, u.m.x * q.y - u.m.z * q.x) / d; }
fn H(uv: vec2f) -> f32 { let g = textureSampleLevel(gr, rp, page(uv) / 12., 0.); let w = textureSampleLevel(ht, li, uv, 0.); return g.x * u.k.x * (1. - w.a * .6) + w.x * u.k.y; }
fn oe(c: vec3f) -> vec3f { return select(1.055 * pow(max(c, vec3f(1e-6)), vec3f(1. / 2.4)) - .055, c * 12.92, c <= vec3f(.0031308)); }
fn hash(p: vec2f) -> f32 { return fract(sin(dot(p, vec2f(12.9898, 78.233))) * 43758.5453); }
@fragment fn post(i: Q) -> @location(0) vec4f {
  let c = textureSampleLevel(ct, li, i.uv, 0.); let g = textureSampleLevel(gr, rp, page(i.uv) / 12., 0.); let fb = textureSampleLevel(gr, rp, page(i.uv) / 3.1 + .37, 0.);
  var o = u.bg.rgb * (1. + (g.z - .5) * .10 + (fb.y - .5) * .05) * (1. - c.a) + c.rgb; let e = vec2f(1. / u.s.x, 1. / u.s.y);
  let d = vec2f(H(i.uv + vec2f(e.x, 0.)) - H(i.uv - vec2f(e.x, 0.)), H(i.uv - vec2f(0., e.y)) - H(i.uv + vec2f(0., e.y))) * u.k.z; let n = normalize(vec3f(-d, 1.)); let L = normalize(u.l.xyz);
  let k = max(dot(n, L), 0.) / L.z; o *= mix(1., k, u.l.w) * (1. + .13 * clamp(textureSampleLevel(ht, li, i.uv, 0.).a * 1.8, 0., 1.)); let hh = normalize(L + vec3f(0., 0., 1.)); let w = textureSampleLevel(ht, li, i.uv, 0.).a; o += pow(max(dot(n, hh), 0.), 42.) * u.k.w * w;
  o = oe(min(o, vec3f(1.))); o += (hash(i.c.xy + u.s.z) - .5) * .014; return vec4f(o, c.a); }
