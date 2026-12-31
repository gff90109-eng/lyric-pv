// the whole skin of paint jumps when it is hit from below
//#include common.wgsl
struct P { win: vec4f, dt: f32, c: f32, damp: f32, m: f32, visc: f32, r0: f32, r1: f32, r2: f32, D: array<vec4f, 32> };   // x z r push
@bind var<uniform> u: P;
@bind var a: texture_2d<f32>;
@bind var o: texture_storage_2d<rgba32float, write>;
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2i(textureDimensions(a)); let p = vec2i(gi.xy); let m = n - 1; let c = textureLoad(a, p, 0); let l = textureLoad(a, clamp(p + vec2i(1, 0), vec2i(0), m), 0) + textureLoad(a, clamp(p - vec2i(1, 0), vec2i(0), m), 0) + textureLoad(a, clamp(p + vec2i(0, 1), vec2i(0), m), 0) + textureLoad(a, clamp(p - vec2i(0, 1), vec2i(0), m), 0) - 4. * c;
  let dx = 2. * u.win.z / f32(n.x); let w = u.win.xy + ((vec2f(gi.xy) + .5) / vec2f(n) * 2. - 1.) * u.win.zw; var f = 0.; for (var i = 0; i < i32(u.m); i++) { let s = u.D[i]; let d = w - s.xy; let q = dot(d, d) / (s.z * s.z); if (q < 9.) { f += s.w * (1. - .5 * q) * exp(-.5 * q); } }
  var v = c.y + u.dt * (u.c * u.c * l.x / (dx * dx) + f) + u.visc * u.dt * l.y / (dx * dx); v *= exp(-u.dt * u.damp); textureStore(o, gi.xy, vec4f((c.x + u.dt * v) * exp(-u.dt * u.damp * .25), v, 0., 0.));
}
