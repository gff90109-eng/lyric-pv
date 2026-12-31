// the window goes along the wall, or the whole painting grows about a place. what was not seen before is bare ground
//#include common.wgsl
struct P { win: vec4f, old: vec4f, gw: vec4f, at: vec2f, k: f32, same: f32, turn: f32, hk: f32 };   // gw: where the ground lies and how big one sheet of it is; k: how much bigger; turn: how far round
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var a: texture_2d<f32>;
@bind var g: texture_2d<f32>;
@bind var o: texture_storage_2d<{{FMT}}, write>;
fn fold(x: vec2f) -> vec2f { return 1. - abs(4. * fract((x + 1.) / 4.) - 2.); }
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(a)); let w = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; let q = rot2(-u.turn) * (w - u.at) / u.k + u.at; let x = (q - u.old.xy) / u.old.zw; var c: vec4f;
  if (max(abs(x.x), abs(x.y)) < 1.) { if (u.same > .5) { c = textureLoad(a, vec2i(floor((x * .5 + .5) * n)), 0); } else { let p = (x * .5 + .5) * n - .5; let i = floor(p); let f = p - i; let w0 = f * (-.5 + f * (1. - .5 * f)); let w1 = 1. + f * f * (-2.5 + 1.5 * f); let w2 = f * (.5 + f * (2. - 1.5 * f)); let w3 = f * f * (-.5 + .5 * f); let ww = w1 + w2; let p0 = (i - .5) / n; let p3 = (i + 2.5) / n; let pp = (i + .5 + w2 / ww) / n;
      let A = ww.x * w0.y; let B = w0.x * ww.y; let C = ww.x * ww.y; let D = w3.x * ww.y; let E = ww.x * w3.y; let m = textureSampleLevel(a, sL, pp, 0.); c = (textureSampleLevel(a, sL, vec2f(pp.x, p0.y), 0.) * A + textureSampleLevel(a, sL, vec2f(p0.x, pp.y), 0.) * B + m * C + textureSampleLevel(a, sL, vec2f(p3.x, pp.y), 0.) * D + textureSampleLevel(a, sL, vec2f(pp.x, p3.y), 0.) * E) / (A + B + C + D + E); c = clamp(c, m - abs(m) * .5 - .02, m + abs(m) * .5 + .02); } }
  else { c = textureSampleLevel(g, sL, fold((w - u.gw.xy) / u.gw.zw) * .5 + .5, 0.); }
  if (u.hk != 1.) { c = vec4f(c.xy * u.hk, c.zw); } textureStore(o, gi.xy, c);
}
