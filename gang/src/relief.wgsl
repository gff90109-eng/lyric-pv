// how high the paint stands and how steep it is
//#include common.wgsl
struct P { win: vec4f, k: f32, wav: f32, soft: f32, r: f32 };
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var aZ: texture_2d<f32>;
@bind var aW: texture_2d<f32>;
@bind var b: texture_2d<f32>;
@bind var o: texture_storage_2d<rgba32float, write>;
fn bs(q: vec2f) -> f32 {   // smooth to the second degree
  let n = vec2f(textureDimensions(aW)); let x = q * n - .5; let i = floor(x); let f = x - i; let g = 1. - f; let w0 = g * g * g / 6.; let w1 = (4. - 6. * f * f + 3. * f * f * f) / 6.; let w2 = (4. - 6. * g * g + 3. * g * g * g) / 6.; let w3 = f * f * f / 6.; let s0 = w0 + w1; let s1 = w2 + w3; let p0 = (i - .5 + w1 / s0) / n; let p1 = (i + 1.5 + w3 / s1) / n;
  return (textureSampleLevel(aW, sL, p0, 0.).x * s0.x + textureSampleLevel(aW, sL, vec2f(p1.x, p0.y), 0.).x * s1.x) * s0.y + (textureSampleLevel(aW, sL, vec2f(p0.x, p1.y), 0.).x * s0.x + textureSampleLevel(aW, sL, p1, 0.).x * s1.x) * s1.y;
}
@compute @workgroup_size(8, 8) fn up(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2i(textureDimensions(aZ)); let p = vec2i(gi.xy); var s = 0.; var g = 0.; for (var y = -1; y <= 1; y++) { for (var x = -1; x <= 1; x++) { let z = textureLoad(aZ, clamp(p + vec2i(x, y), vec2i(0), n - 1), 0); let k = f32((2 - abs(x)) * (2 - abs(y))) / 16.; s += k * z.x; g += k * z.y; } }
  let z = textureLoad(aZ, p, 0); let h = max(mix(z.x, s, u.soft) + mix(z.y, g, u.soft * .6), 0.) * u.k; textureStore(o, gi.xy, vec4f(h + bs((vec2f(gi.xy) + .5) / vec2f(n)) * u.wav, 0., 0., 0.));
}
fn at(p: vec2i, n: vec2i) -> f32 { return textureLoad(b, clamp(p, vec2i(0), n - 1), 0).x; }
@compute @workgroup_size(8, 8) fn steep(@builtin(global_invocation_id) g: vec3u) {
  let n = vec2i(textureDimensions(b)); let p = vec2i(g.xy); let h = 2. * u.win.z / f32(n.x); let l = at(p - vec2i(1, 0), n); let r = at(p + vec2i(1, 0), n); let d = at(p - vec2i(0, 1), n); let t = at(p + vec2i(0, 1), n); let l1 = at(p + vec2i(-1, -1), n); let r1 = at(p + vec2i(1, 1), n); let d1 = at(p + vec2i(1, -1), n); let t1 = at(p + vec2i(-1, 1), n);
  textureStore(o, g.xy, vec4f(at(p, n), (2. * (r - l) + (d1 - l1) + (r1 - t1)) / (8. * h), (2. * (t - d) + (t1 - l1) + (r1 - d1)) / (8. * h), 0.));
}
