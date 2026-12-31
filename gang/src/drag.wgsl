// what the brush does to the paint it goes through, and every other blow
//#include common.wgsl
struct P { win: vec4f, n: f32, m: f32, dt: f32, tau: f32, S: array<vec4f, 320>, D: array<vec4f, 64>, pull: vec2f, tx: f32, zz: f32 };   // D: x z r strength, kind (0 outward, 1 round, 2 along) dx dz -
@bind var<uniform> u: P;
@bind var aU: texture_2d<f32>;
@bind var oU: texture_storage_2d<rgba16float, write>;
//#include brush.wgsl
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(aU)); let k = vec2i(gi.xy); let p = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; var v = textureLoad(aU, k, 0).xy;
  for (var i = 0; i < i32(u.n); i++) { let b = sweep(p, i); if (b.a > 0.) { v = mix(v, b.v, .9 * b.a); } }
  for (var i = 0; i < i32(u.m); i++) { let A = u.D[i * 2]; let B = u.D[i * 2 + 1]; let d = p - A.xy; let q = dot(d, d) / (A.z * A.z); if (q > 12.) { continue; } let e = exp(-q) * A.w; if (B.x < .5) { v += d / A.z * e; } else if (B.x < 1.5) { v += vec2f(-d.y, d.x) / A.z * e; } else { v += B.yz * e; } }
  v = (v + u.pull * u.dt) * exp(-u.dt / u.tau); textureStore(oU, k, vec4f(v, 0., 0.));
}
