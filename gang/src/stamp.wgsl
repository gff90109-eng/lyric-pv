// new paint onto the old. c: how much white, yellow, red (what is missing is black), and how wet. z: how thick, the furrows in it
//#include common.wgsl
struct P { win: vec4f, n: f32, m: f32, t: f32, tx: f32, S: array<vec4f, 320>, D: array<vec4f, 256> };   // S: pieces of pulls; D: drops that landed: x z r seed, colour height dx dz
@bind var<uniform> u: P;
@bind var aC: texture_2d<f32>;
@bind var aZ: texture_2d<f32>;
@bind var oC: texture_storage_2d<rgba16float, write>;
@bind var oZ: texture_storage_2d<rgba32float, write>;
//#include brush.wgsl
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(aC)); let k = vec2i(gi.xy); let p = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; var c = textureLoad(aC, k, 0); var z = textureLoad(aZ, k, 0);
  for (var i = 0; i < i32(u.n); i++) { let b = sweep(p, i); if (b.a <= 0.) { continue; } let me_ = b.col == 9; let q = select(mix(paintof(b.col), c.xyz, b.pick * step(.02, z.x)), c.xyz, me_); if (u.S[i * 5 + 4].x < 0.) { let a = b.a * .90; c = vec4f(mix(c.xyz, q, a), mix(c.w, 0., a)); z = vec4f(mix(z.x, max(z.x * .80, -b.h * .7), b.a), mix(z.y, -b.g * .5 + z.y * .5, b.a), 0., 0.); continue; }      // thin paint: what is below still shows its shape
    c = vec4f(mix(c.xyz, q, b.a), mix(c.w, select(0., 1., me_), b.a)); z = vec4f(mix(z.x, b.h + select(.22, 1., u.S[i * 5 + 3].x > 1500.) * z.x, b.a), mix(z.y, b.g + .12 * z.y, b.a), 0., 0.); }
  for (var i = 0; i < i32(u.m); i++) {
    let A = u.D[i * 2]; let B = u.D[i * 2 + 1]; var d = p - A.xy; let e = dot(B.zw, B.zw); if (dot(d, d) > A.z * A.z * (6. + 30. * e)) { continue; } let l = sqrt(e); if (l > .01) { let T = B.zw / l; let x = dot(d, T); let y = dot(d, vec2f(-T.y, T.x)); d = vec2f(x / (1. + l * select(.35, 2.2, x > 0.)), y * (1. + .55 * l * sat(x / A.z))); }
    let an = atan2(d.y, d.x) * 1.27324; let r = A.z * (1. + .34 * (vn(an * 1. + 16., A.w) - .5) + .30 * (vn(an * 3. + 48., A.w + 3.) - .5)); let q = length(d) / r; if (q > 1.) { continue; } let a = smoothstep(1., .90, q); let h = B.y * (sqrt(max(1. - q * q, 0.)) * .8 + .35 * exp(-sq((q - .80) / .13)));
    c = vec4f(mix(c.xyz, paintof(i32(B.x)), a), mix(c.w, 0., a)); z = vec4f(mix(z.x, h + .4 * z.x, a), mix(z.y, 0., a), 0., 0.);
  }
  textureStore(oC, k, c); textureStore(oZ, k, z);
}
