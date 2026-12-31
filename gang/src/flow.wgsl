// the paint gives way but does not get less
//#include common.wgsl
struct P { win: vec4f, dt: f32, a: f32, b: f32, c: f32 };
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var a: texture_2d<f32>;
@bind var b: texture_2d<f32>;
@bind var o: texture_storage_2d<rgba16float, write>;
fn at(t: texture_2d<f32>, p: vec2i, n: vec2i) -> vec4f { return textureLoad(t, clamp(p, vec2i(0), n - 1), 0); }
@compute @workgroup_size(8, 8) fn carry(@builtin(global_invocation_id) gi: vec3u) { let n = vec2f(textureDimensions(a)); let q = (vec2f(gi.xy) + .5) / n; let v = textureSampleLevel(a, sL, q, 0.).xy; let h = .5 * u.dt / u.win.zw * .5; let v2 = textureSampleLevel(a, sL, q - v * h, 0.).xy; textureStore(o, gi.xy, vec4f(textureSampleLevel(a, sL, q - v2 * 2. * h, 0.).xy, 0., 0.)); }
@compute @workgroup_size(8, 8) fn less(@builtin(global_invocation_id) gi: vec3u) { let n = vec2i(textureDimensions(a)); let p = vec2i(gi.xy); let v = textureLoad(a, p, 0).xy - .5 * vec2f(at(b, p + vec2i(1, 0), n).x - at(b, p - vec2i(1, 0), n).x, at(b, p + vec2i(0, 1), n).x - at(b, p - vec2i(0, 1), n).x) * u.b; textureStore(o, gi.xy, vec4f(v, 0., 0.)); }
