// the paint gives way but does not get less
//#include common.wgsl
struct P { win: vec4f, dt: f32, a: f32, b: f32, c: f32 };
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var a: texture_2d<f32>;
@bind var b: texture_2d<f32>;
@bind var o: texture_storage_2d<rgba32float, write>;
fn at(t: texture_2d<f32>, p: vec2i, n: vec2i) -> vec4f { return textureLoad(t, clamp(p, vec2i(0), n - 1), 0); }
@compute @workgroup_size(8, 8) fn div(@builtin(global_invocation_id) gi: vec3u) { let n = vec2i(textureDimensions(a)); let p = vec2i(gi.xy); let d = .5 * (at(a, p + vec2i(1, 0), n).x - at(a, p - vec2i(1, 0), n).x + at(a, p + vec2i(0, 1), n).y - at(a, p - vec2i(0, 1), n).y); textureStore(o, gi.xy, vec4f(textureLoad(b, p, 0).x * .92, d, 0., 0.)); }
// x: push, y: what it has to make up for. from fine to coarse and back
@compute @workgroup_size(8, 8) fn even(@builtin(global_invocation_id) gi: vec3u) { let n = vec2i(textureDimensions(a)); let p = vec2i(gi.xy); let c = at(a, p, n); let s = at(a, p + vec2i(1, 0), n).x + at(a, p - vec2i(1, 0), n).x + at(a, p + vec2i(0, 1), n).x + at(a, p - vec2i(0, 1), n).x; textureStore(o, gi.xy, vec4f(mix(c.x, (s - c.y) * .25, u.a), c.y, 0., 0.)); }
fn rest(p: vec2i, n: vec2i) -> f32 { let c = at(a, p, n); return c.y - (at(a, p + vec2i(1, 0), n).x + at(a, p - vec2i(1, 0), n).x + at(a, p + vec2i(0, 1), n).x + at(a, p - vec2i(0, 1), n).x - 4. * c.x); }
@compute @workgroup_size(8, 8) fn down(@builtin(global_invocation_id) gi: vec3u) { let n = vec2i(textureDimensions(a)); let p = vec2i(gi.xy) * 2; textureStore(o, gi.xy, vec4f(0., rest(p, n) + rest(p + vec2i(1, 0), n) + rest(p + vec2i(0, 1), n) + rest(p + vec2i(1, 1), n), 0., 0.)); }
@compute @workgroup_size(8, 8) fn up(@builtin(global_invocation_id) gi: vec3u) { let n = vec2f(textureDimensions(o)); let c = textureLoad(a, vec2i(gi.xy), 0); textureStore(o, gi.xy, vec4f(c.x + textureSampleLevel(b, sL, (vec2f(gi.xy) + .5) / n, 0.).x, c.y, 0., 0.)); }
