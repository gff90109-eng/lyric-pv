// 纸：强光下实拍的拼贴。一帧累积 N 个子帧，每个子帧的时间、主灯、天光方向、镜头、像素都抖一点。
struct U { vp: mat4x4f, lk: mat4x4f, ls: mat4x4f, eye: vec4f, ld: vec4f, lc: vec4f, sd: vec4f, sc: vec4f, gc: vec4f, px: vec4f, fx: vec4f };
struct M { f: vec4f, b: vec4f, uf: vec4f, ub: vec4f, cf: vec4f, cb: vec4f, ed: vec4f, ms: vec4f, fx: vec4f, ex: vec4f };
@group(0) @binding(0) var<uniform> u: U;
@group(0) @binding(1) var<storage, read> mt: array<M>;
@group(0) @binding(2) var sm: sampler;
@group(0) @binding(3) var t0: texture_2d_array<f32>;
@group(0) @binding(4) var t1: texture_2d_array<f32>;
@group(0) @binding(5) var t2: texture_2d_array<f32>;
@group(0) @binding(6) var t3: texture_2d_array<f32>;
@group(0) @binding(7) var t4: texture_2d_array<f32>;
@group(0) @binding(8) var fib: texture_2d<f32>;
@group(0) @binding(9) var rp: sampler;
@group(1) @binding(0) var dk: texture_depth_2d;
@group(1) @binding(1) var ds: texture_depth_2d;
@group(1) @binding(2) var cmp: sampler_comparison;
struct VO { @builtin(position) c: vec4f, @location(0) w: vec3f, @location(1) n: vec3f, @location(2) uv: vec2f, @location(3) @interpolate(flat) m: u32 };
fn tx(cls: f32, lay: f32, uv: vec2f, dx: vec2f, dy: vec2f) -> vec4f {
  let l = i32(lay);
  switch i32(cls) { case 0: { return textureSampleGrad(t0, sm, uv, l, dx, dy); } case 1: { return textureSampleGrad(t1, sm, uv, l, dx, dy); } case 2: { return textureSampleGrad(t2, sm, uv, l, dx, dy); } case 3: { return textureSampleGrad(t3, sm, uv, l, dx, dy); } default: { return textureSampleGrad(t4, sm, uv, l, dx, dy); } }
}
@vertex fn vs(@location(0) p0: vec3f, @location(1) p1: vec3f, @location(2) n0: vec3f, @location(3) n1: vec3f, @location(4) uv: vec2f, @location(5) m: f32) -> VO {
  var o: VO; let a = u.eye.w; o.w = mix(p0, p1, a); o.n = mix(n0, n1, a); o.c = u.vp * vec4f(o.w, 1.); o.uv = uv; o.m = u32(m + .5); return o; }
struct SO { @builtin(position) c: vec4f, @location(0) uv: vec2f, @location(1) @interpolate(flat) m: u32 };
@vertex fn vk(@location(0) p0: vec3f, @location(1) p1: vec3f, @location(4) uv: vec2f, @location(5) m: f32) -> SO { var o: SO; o.c = u.lk * vec4f(mix(p0, p1, u.eye.w), 1.); o.uv = uv; o.m = u32(m + .5); return o; }
@vertex fn va(@location(0) p0: vec3f, @location(1) p1: vec3f, @location(4) uv: vec2f, @location(5) m: f32) -> SO { var o: SO; o.c = u.ls * vec4f(mix(p0, p1, u.eye.w), 1.); o.uv = uv; o.m = u32(m + .5); return o; }
fn holed(m: M, uv: vec2f, a: f32) -> bool { return false; }
@fragment fn fz(i: SO) { let m = mt[i.m]; let q = i.uv * m.uf.xy + m.uf.zw; let dx = dpdx(q); let dy = dpdy(q); if (m.ms.w > .5) { let a = tx(m.f.y, m.f.x, q, dx, dy).a; if (a < .5) { discard; } } if (m.ms.w > 1.5) { discard; } if (m.ex.w > .5) { discard; } }
fn hash(p: vec2f) -> f32 { return fract(sin(dot(p, vec2f(12.9898, 78.233))) * 43758.5453); }
fn vis(t: texture_depth_2d, q: vec4f, r: f32, an: f32) -> f32 {
  let c = q.xyz / q.w; let uv = vec2f(c.x * .5 + .5, .5 - c.y * .5); if (any(uv < vec2f(0.)) || any(uv > vec2f(1.))) { return 1.; }
  var s = 0.; for (var k = 0; k < 4; k++) { let b = an + f32(k) * 1.5708; let e = r * (.35 + .22 * f32(k)); s += textureSampleCompareLevel(t, cmp, uv + vec2f(cos(b), sin(b)) * e, c.z); } return s * .25; }
fn lum(c: vec3f) -> f32 { return dot(c, vec3f(.2126, .7152, .0722)); }
@fragment fn fs(i: VO, @builtin(front_facing) ff0: bool) -> @location(0) vec4f {
  let m = mt[i.m]; var n = normalize(i.n); let v = normalize(u.eye.xyz - i.w); let ff = dot(n, v) > 0.; if (!ff) { n = -n; }
  let qf = i.uv * m.uf.xy + m.uf.zw; let fx = dpdx(qf); let fy = dpdy(qf); let qb = i.uv * m.ub.xy + m.ub.zw; let bx = dpdx(qb); let by = dpdy(qb);
  let wx = dpdx(i.w); let wy = dpdy(i.w);
  var al = 1.; var tf = vec4f(1.); if (m.f.z > .5 || m.ms.w > .5) { tf = tx(m.f.y, m.f.x, qf, fx, fy); }
  var rim = 0.; if (m.ms.w > .5) { if (tf.a < .5) { discard; } let g = vec2f(dpdx(tf.a), dpdy(tf.a)); let w = max(length(g), 1e-5); let e = (tf.a - .5) / w; rim = 1. - smoothstep(.0, m.ed.w, e);
     // 剪开的边：一条很窄的坡
     let gw = normalize(wx * g.x + wy * g.y + vec3f(1e-6)); n = normalize(n - gw * rim * .9); }
  var c = m.cf.rgb; var gl = m.f.w; if (m.f.z > .5) { c = mix(vec3f(lum(tf.rgb)), tf.rgb, m.cf.w) * m.cf.rgb; }
  if (!ff) { gl = m.b.w; c = m.cb.rgb; if (m.b.z > .5) { c = tx(m.b.y, m.b.x, qb, bx, by).rgb * m.cb.rgb; } }
  c = mix(c, m.ed.rgb, rim * step(.5, m.ms.w));
  // 纸纤维
  let fb = textureSample(fib, rp, i.uv * m.ms.xy); let tb = normalize(wx * (1.) + vec3f(1e-6)); let bt = normalize(cross(n, tb)); let fs_ = (fb.xy * 2. - 1.) * m.fx.z; let nn = normalize(n + tb * fs_.x + bt * fs_.y); c *= 1. + (fb.z - .5) * m.fx.w;
  let an = hash(i.c.xy + u.px.z * 7.31) * 6.2832; let off = n * .012;
  let L = u.ld.xyz; let nl = dot(nn, L); let gn = dot(n, L); let S = vis(dk, u.lk * vec4f(i.w + off * sign(gn), 1.), u.lc.w, an);
  let A = vis(ds, u.ls * vec4f(i.w + off * sign(dot(n, u.sd.xyz)), 1.), u.sc.w, an + .7); let ns = dot(nn, u.sd.xyz);
  let key = u.lc.rgb * u.ld.w; var E = key * max(nl, 0.) * S; E += key * max(-gn, 0.) * S * m.ms.z * (.4 + .6 * c);      // 透光
  E += u.sc.rgb * u.sd.w * (max(ns, 0.) + max(-ns, 0.) * m.ms.z * .7) * A; E += u.gc.rgb * (.55 - .45 * n.z);
  var o = c * E; let h = normalize(L + v); let r = .42; let a2 = r * r * r * r; let nh = max(dot(nn, h), 0.); let dn = nh * nh * (a2 - 1.) + 1.; let sp = a2 / (3.1416 * dn * dn) * .04 * gl; o += key * sp * S * max(nl, 0.) * 3.;
  let fr = pow(1. - max(dot(n, v), 0.), 5.); o += u.sc.rgb * fr * .10 * gl * A;
  if (m.ex.w > .5) { o = c * m.ex.w; }                                                      // 自己发光（不受灯）
  if (u.gc.w > 0.) { let fd = clamp((length(u.eye.xyz - i.w) - u.fx.w) / (u.gc.w - u.fx.w), 0., 1.); o = mix(o, u.fx.rgb, fd * (2. - fd) * step(m.ex.w, .5)); }
  o = mix(o, vec3f(m.fx.x), m.fx.y); return vec4f(o, 1.);
}
struct FO { @builtin(position) c: vec4f, @location(0) uv: vec2f };
@vertex fn vq(@builtin(vertex_index) i: u32) -> FO { var o: FO; let p = vec2f(f32((i << 1u) & 2u), f32(i & 2u)); o.c = vec4f(p * 2. - 1., 0., 1.); o.uv = vec2f(p.x, 1. - p.y); return o; }
@group(0) @binding(0) var a0: texture_2d<f32>;
@fragment fn add(i: FO) -> @location(0) vec4f { return textureLoad(a0, vec2i(i.c.xy), 0); }
struct P { a: vec4f, b: vec4f, c: vec4f, d: vec4f };
@group(0) @binding(1) var<uniform> pp: P;
@group(0) @binding(2) var ls_: sampler;
fn sh(x: vec3f) -> vec3f { let k = .72; let y = max(x - k, vec3f(0.)); return min(x, vec3f(k)) + (1. - k) * (1. - exp(-y / (1. - k))); }
fn oe(c: vec3f) -> vec3f { return select(1.055 * pow(max(c, vec3f(1e-6)), vec3f(1. / 2.4)) - .055, c * 12.92, c <= vec3f(.0031308)); }
@fragment fn post(i: FO) -> @location(0) vec4f {
  let n = pp.a.x; let q = textureSampleLevel(a0, ls_, i.uv, 0.) / n; let a = clamp(q.a, 0., 1.); if (a < .002) { return vec4f(0.); }
  var c = q.rgb / a * pp.a.y; c = oe(min(c, vec3f(1.))); return vec4f(c, a);
}
