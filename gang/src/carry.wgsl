// paint goes where it is pushed, and stays as sharp as it was
//#include common.wgsl
struct P { win: vec4f, dt: f32, lev: f32, crisp: f32, dryk: f32, drip: vec2f };
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var aU: texture_2d<f32>;
@bind var aC: texture_2d<f32>;
@bind var aZ: texture_2d<f32>;
@bind var oC: texture_storage_2d<rgba16float, write>;
@bind var oZ: texture_storage_2d<rgba32float, write>;
fn vnn(x: f32) -> f32 { let i = floor(x); let f = x - i; let w = f * f * (3. - 2. * f); return mix(hi2(vec2i(i32(i), 7), 91u).x, hi2(vec2i(i32(i) + 1, 7), 91u).x, w); }
struct Two { c: vec4f, z: vec4f };
fn cub(q: vec2f, n: vec2f) -> Two {
  let x = q * n - .5; let i = floor(x); let f = x - i; let w0 = f * (-.5 + f * (1. - .5 * f)); let w1 = 1. + f * f * (-2.5 + 1.5 * f); let w2 = f * (.5 + f * (2. - 1.5 * f)); let w3 = f * f * (-.5 + .5 * f); let w12 = w1 + w2; let p0 = (i - .5) / n; let p3 = (i + 2.5) / n; let p12 = (i + .5 + w2 / w12) / n; var r: Two;
  let a = w12.x * w0.y; let b = w0.x * w12.y; let c = w12.x * w12.y; let d = w3.x * w12.y; let e = w12.x * w3.y; let s = a + b + c + d + e;
  r.c = (textureSampleLevel(aC, sL, vec2f(p12.x, p0.y), 0.) * a + textureSampleLevel(aC, sL, vec2f(p0.x, p12.y), 0.) * b + textureSampleLevel(aC, sL, p12, 0.) * c + textureSampleLevel(aC, sL, vec2f(p3.x, p12.y), 0.) * d + textureSampleLevel(aC, sL, vec2f(p12.x, p3.y), 0.) * e) / s;
  r.z = (textureSampleLevel(aZ, sL, vec2f(p12.x, p0.y), 0.) * a + textureSampleLevel(aZ, sL, vec2f(p0.x, p12.y), 0.) * b + textureSampleLevel(aZ, sL, p12, 0.) * c + textureSampleLevel(aZ, sL, vec2f(p3.x, p12.y), 0.) * d + textureSampleLevel(aZ, sL, vec2f(p12.x, p3.y), 0.) * e) / s;
  let k = vec2i(i); let m = vec2i(n) - 1; var lo = vec4f(9.); var hi = vec4f(-9.); var zl = vec4f(9.); var zh = vec4f(-9.);
  for (var y = 0; y < 2; y++) { for (var g = 0; g < 2; g++) { let v = clamp(k + vec2i(g, y), vec2i(0), m); let cc = textureLoad(aC, v, 0); let zz = textureLoad(aZ, v, 0); lo = min(lo, cc); hi = max(hi, cc); zl = min(zl, zz); zh = max(zh, zz); } }
  r.c = clamp(r.c, lo, hi); r.z = clamp(r.z, zl, zh); return r;
}
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(aC)); let k = vec2i(gi.xy); let q = (vec2f(gi.xy) + .5) / n; let h = .5 * u.dt / u.win.zw; let v = textureSampleLevel(aU, sL, q, 0.).xy; let v2 = textureSampleLevel(aU, sL, q - v * h * .5, 0.).xy; let d = v2 * h; let l = length(d * n);
  var c: vec4f; var z: vec4f; if (l < .015) { c = textureLoad(aC, k, 0); z = textureLoad(aZ, k, 0); } else { let r = cub(q - d, n); c = r.c; z = r.z; let s = min(l, 1.) * u.crisp; let w = c.xyz; c = vec4f(clamp(w + s * w * (1. - w) * (2. * w - 1.), vec3f(0.), vec3f(1.)), c.w); }
  z.y *= exp(-u.dt * u.lev); let m = vec2i(n) - 1; let s = textureLoad(aZ, clamp(k + vec2i(1, 0), vec2i(0), m), 0).x + textureLoad(aZ, clamp(k - vec2i(1, 0), vec2i(0), m), 0).x + textureLoad(aZ, clamp(k + vec2i(0, 1), vec2i(0), m), 0).x + textureLoad(aZ, clamp(k - vec2i(0, 1), vec2i(0), m), 0).x; z.x += (s * .25 - z.x) * min(u.lev * u.dt * 2.5, .5); c.w = max(c.w - u.dt * u.dryk, 0.);
  if (dot(u.drip, u.drip) > 0.) { let w = u.win.xy + (q * 2. - 1.) * u.win.zw; let dn = normalize(u.drip); let x = dot(w, vec2f(dn.y, -dn.x)); let r = vnn(x * 9. + 300.) * .45 + vnn(x * 31. + 700.) * .55; let mo = smoothstep(.52, .86, r);      // thick paint runs down in threads
    if (mo > 0.) { let e = u.drip * u.dt * mo * .5 / u.win.zw; let cA = textureSampleLevel(aC, sL, q - e, 0.); let zA = textureSampleLevel(aZ, sL, q - e, 0.); let t = smoothstep(.003, .009, zA.x - z.x); c = mix(c, cA, t); z = vec4f(mix(z.x, zA.x * (1. - u.dt * .55), t), mix(z.y, zA.y * .5, t), z.zw); } }
  textureStore(oC, k, c); textureStore(oZ, k, z);
}
