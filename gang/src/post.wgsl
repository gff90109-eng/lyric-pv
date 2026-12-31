// from light to picture
//#include common.wgsl
struct Q { res: vec2f, ex: f32, grain: f32, seed: u32, vig: f32, sat: f32, fade: f32 };
@bind var<uniform> u: Q;
@bind var<storage, read> acc: array<vec4f>;
@bind var o: texture_storage_2d<rgba8unorm, write>;
//#ifdef HALO
@bind var<storage, read> hal: array<vec4f>;      // a quarter as big: what was too bright for the film and came back through it red
fn glow(g: vec2u) -> vec3f { let R = vec2i(u.res) / 4; let p = (vec2f(g) + .5) / 4. - .5; let q = floor(p); let f = p - q; let a = clamp(vec2i(q), vec2i(0), R - 1); let b = clamp(vec2i(q) + 1, vec2i(0), R - 1); return mix(mix(hal[a.y * R.x + a.x].xyz, hal[a.y * R.x + b.x].xyz, f.x), mix(hal[b.y * R.x + a.x].xyz, hal[b.y * R.x + b.x].xyz, f.x), f.y); }
//#endif
fn curve(x: vec3f) -> vec3f { let a = x * (x * 2.35 + .035); return sat3(a / (x * (x * 2.22 + .60) + .115)); }
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) g: vec3u) {
  let R = vec2u(u.res); if (g.x >= R.x || g.y >= R.y) { return; } let a = acc[g.y * R.x + g.x]; var c = a.xyz / max(a.w, 1.) * u.ex;
//#ifdef HALO
  c += glow(g.xy);
//#endif
  let q = (vec2f(g.xy) + .5 - u.res * .5) / u.res.y; c *= 1. - u.vig * smoothstep(.35, 1.05, length(q));
  let m = max(c.x, max(c.y, c.z)) + 1e-6; let t = curve(vec3f(m)).x; let hue = c / m; var d = mix(hue * t, curve(c), .55); let hi = smoothstep(.75, 3.2, m); d = mix(d, vec3f(t), hi * .65);
  d = mix(vec3f(lum(d)), d, u.sat); var s = select(1.055 * pow(max(d, vec3f(0.)), vec3f(1. / 2.4)) - .055, d * 12.92, d <= vec3f(.0031308));
  let h = hu3(vec3u(g.xy, u.seed)); let l = lum(s); s += (h.x + h.y - 1.) * u.grain * (.35 + 1.3 * sqrt(max(l * (1. - l), 0.))) + (h.z - .5) / 255.; textureStore(o, g.xy, vec4f(sat3(s * u.fade), 1.));
}
