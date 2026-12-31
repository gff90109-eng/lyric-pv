// one moment of the performance between two frames of it: what stands in either is carried along the motion to where it is now
//#include common.wgsl
struct P { f: f32, down: f32, nod: f32, gape: f32, c0: vec2f, c1: vec2f, c: vec2f, mid: vec2f, mouth: vec2f, jaw: f32, shut: f32, full: f32, pad: f32 };
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var A0: texture_2d<f32>;
@bind var A1: texture_2d<f32>;
@bind var B0: texture_2d<f32>;
@bind var B1: texture_2d<f32>;
@bind var V0: texture_2d<f32>;
@bind var F0: texture_2d<f32>;
@bind var F1: texture_2d<f32>;
@bind var E0: texture_2d<f32>;
@bind var E1: texture_2d<f32>;
@bind var oA: texture_storage_2d<rgba16float, write>;
@bind var oB: texture_storage_2d<rgba16float, write>;
@bind var oF: texture_storage_2d<rgba16float, write>;
@bind var oE: texture_storage_2d<rgba16float, write>;
const WN = 1.36209989; const FH = .42;
fn bs(s: texture_2d<f32>, q: vec2f) -> vec4f {
  let n = vec2f(textureDimensions(s)); let x = q * n - .5; let i = floor(x); let f = x - i; let f2 = f * f; let f3 = f2 * f;
  let w0 = (1. - f) * (1. - f) * (1. - f) / 6.; let w1 = (4. - 6. * f2 + 3. * f3) / 6.; let w2 = (1. + 3. * f + 3. * f2 - 3. * f3) / 6.; let w3 = f3 / 6.;
  let g0 = w0 + w1; let g1 = w2 + w3; let h0 = (i - .5 + w1 / g0) / n; let h1 = (i + 1.5 + w3 / g1) / n;
  return g0.y * (g0.x * textureSampleLevel(s, sL, vec2f(h0.x, h0.y), 0.) + g1.x * textureSampleLevel(s, sL, vec2f(h1.x, h0.y), 0.)) + g1.y * (g0.x * textureSampleLevel(s, sL, vec2f(h0.x, h1.y), 0.) + g1.x * textureSampleLevel(s, sL, vec2f(h1.x, h1.y), 0.));
}
// the blow of a ha: how far down, how far the head nods, how far the mouth tears open
fn shk(p: vec2f) -> vec2f {
  let up = smoothstep(-1., .25, p.y); let b = (p - u.mid) / vec2f(.44, .36); let be = exp(-dot(b, b));
  var d = u.down * vec2f((.030 * up + .018 * be) * (p.x - u.mid.x) / .6, -.036 * up - .022 * be);
  let h = p - u.c; let w = exp(-dot(h, h) / .12); let r = h - vec2f(.14, -.30); d += u.nod * w * vec2f(-r.y, r.x);
  let m = p - u.mouth; d += u.gape * m * exp(-dot(m, m) / .022);
  let g = p - u.mid - vec2f(.02, -.05); d += u.full * g * exp(-dot(g, g) / .34);
  if (u.jaw > 0. && m.y < .06) { let j = m.y - .06; d.y += u.jaw * j * exp(-j * j / .20) * exp(-pow((m.x - .03 * j) / .165, 2.)); }
  return d;
}
fn uns(p: vec2f) -> vec2f { let q = p - shk(p); return p - shk(q); }
fn flow(q: vec2f) -> vec2f {
  let a = textureSampleLevel(V0, sL, q, 0.); var v = mix(a.xy, -a.zw, u.f);
  for (var i = 0; i < 2; i++) { let e = vec2f(v.x, -v.y) / (2. * WN); v = mix(textureSampleLevel(V0, sL, q - e * u.f, 0.).xy, -textureSampleLevel(V0, sL, q + e * (1. - u.f), 0.).zw, u.f); }
  return v;
}
@compute @workgroup_size(8, 8) fn body(@builtin(global_invocation_id) g: vec3u) {
  let n = vec2f(textureDimensions(oA)); let k = (vec2f(g.xy) + .5) / n; let p = uns(vec2f(k.x * 2. - 1., 1. - k.y * 2.) * WN); let q = vec2f(p.x + WN, WN - p.y) / (2. * WN);
  let v = flow(q); let e = vec2f(v.x, -v.y) / (2. * WN); let a = q - e * u.f; let b = q + e * (1. - u.f);
  textureStore(oA, g.xy, mix(bs(A0, a), bs(A1, b), u.f)); textureStore(oB, g.xy, mix(bs(B0, a), bs(B1, b), u.f));
}
fn w(p: vec2f, c: vec2f) -> vec2f { return vec2f(p.x - c.x + FH, c.y + FH - p.y) / (2. * FH); }
@compute @workgroup_size(8, 8) fn face(@builtin(global_invocation_id) g: vec3u) {
  let n = vec2f(textureDimensions(oF)); let k = (vec2f(g.xy) + .5) / n; let p = uns(u.c + vec2f(k.x * 2. - 1., 1. - k.y * 2.) * FH); let q = vec2f(p.x + WN, WN - p.y) / (2. * WN);
  let v = flow(q); let a = w(p - v * u.f, u.c0); let b = w(p + v * (1. - u.f), u.c1);
  textureStore(oF, g.xy, mix(bs(F0, a), bs(F1, b), u.f)); textureStore(oE, g.xy, mix(bs(E0, a), bs(E1, b), u.f));
}
