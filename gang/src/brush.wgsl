// one pull of a flat brush: which tuft of it passes here, how much paint is left in the tuft, what furrow it leaves
fn h1(i: f32, s: f32) -> f32 { return hi2(vec2i(i32(i), i32(s)), 17u).x; }
fn vn(x: f32, s: f32) -> f32 { let i = floor(x); let f = x - i; let w = f * f * (3. - 2. * f); return mix(h1(i, s), h1(i + 1., s), w); }
fn vn2(p: vec2f, s: f32) -> f32 { let i = floor(p); let f = p - i; let w = f * f * (3. - 2. * f); let k = vec2i(i); let q = u32(i32(s) + 4096); return mix(mix(hi2(k, q).x, hi2(k + vec2i(1, 0), q).x, w.x), mix(hi2(k + vec2i(0, 1), q).x, hi2(k + vec2i(1, 1), q).x, w.x), w.y); }
struct Br { a: f32, h: f32, g: f32, v: vec2f, col: i32, pick: f32 };
fn sweep(p: vec2f, i: i32) -> Br {
  var o: Br; o.a = 0.; let A = u.S[i * 5]; let TT = u.S[i * 5 + 1]; let W = u.S[i * 5 + 2]; let K = u.S[i * 5 + 3]; let F = u.S[i * 5 + 4];
  let m = p - .5 * (A.xy + A.zw); let e = .5 * length(A.zw - A.xy) + 1.7 * max(W.x, W.y); if (dot(m, m) > e * e) { return o; }
  let d = p - A.xy; let E = A.zw - A.xy; let D = TT.zw - TT.xy; let a2 = -dot(E, D); let b2 = dot(d, D) - dot(E, TT.xy); let c2 = dot(d, TT.xy); var t = 0.;
  if (abs(a2) < 1e-4 * abs(b2)) { t = -c2 / b2; } else { let q = sqrt(max(b2 * b2 - 4. * a2 * c2, 0.)); let t1 = (-b2 + q) / (2. * a2); let t2 = (-b2 - q) / (2. * a2); t = select(t2, t1, abs(t1 - .5) < abs(t2 - .5)); }
  if (t < 0. || t > 1.) { return o; } let T = normalize(mix(TT.xy, TT.zw, t)); let N = vec2f(-T.y, T.x); let hw = mix(W.x, W.y, t); let U = dot(d - E * t, N) / hw; if (abs(U) > 1.25) { return o; }
  let s = mix(W.z, W.w, t); let sd = K.x; let raw = F.w; let x = s / raw;                     // the way in half widths
  let wob = (vn2(vec2f(U * 2.6 + 9., x * .8), sd + 11.) - .5) * .035 * raw; let b = (U * hw + wob) / (3.7 * u.tx) * .154 + 90.; let r1 = vn(b * .33, sd); let r2 = vn(b * 1.0, sd + 3.); let r3 = vn(b * 2.7, sd + 7.); let r4 = vn(b * 6.5, sd + 9.);   // the finest furrow is a few cells wide
  let s0 = (r1 * .50 + r2 * .22 - .10) * raw; let s1 = K.w - (vn(b * .33, sd + 31.) * .62 + vn(b * 1.3, sd + 33.) * .34 - .02) * raw; let so = .07 * raw;
  var a = smoothstep(0., so, s - s0) * smoothstep(0., so, s1 - s);
  let rim = 1. - .10 * vn(x * 1.7, sd + select(5., 6., U > 0.)) - .05 * vn(x * 6.1, sd + select(15., 16., U > 0.)); a *= smoothstep(0., .035, rim - abs(U));
  let q = s / K.z; let dry = q * q * 1.25 + .50 * r2 + .34 * r3 + .36 * vn2(vec2f(b * .9, x * 1.6), sd + 13.) + .10 * abs(U) - 1.10; a *= 1. - smoothstep(-.03, .07, dry);
  if (a <= 0.) { return o; }
  let fu = (r2 - .5) * .75 + (r3 - .5) * .62 + (r4 - .5) * .34; let side = exp(-sq((abs(U) - rim + .055) / .055)); let front = exp(-sq((s - s0) / (.13 * raw))); let back = exp(-sq((s1 - s) / (.16 * raw)));
  o.a = a; o.h = F.x * ((.50 + .16 * (r1 - .5)) * (1. - .5 * sat(q)) + .62 * side + .40 * front + .55 * back); o.g = F.x * .50 * fu * (.55 + .6 * sat(q)); o.v = T * F.z * sat(1.15 - U * U); o.col = i32(K.y); o.pick = smoothstep(.60, .80, vn(b * .55, sd + 23.) * .75 + vn(b * 2.1, sd + 29.) * .25) * F.y; return o;
}
fn paintof(k: i32) -> vec3f { if (k == 1) { return vec3f(1., 0., 0.); } if (k == 2) { return vec3f(0., 1., 0.); } if (k == 3) { return vec3f(0., 0., 1.); } return vec3f(0.); }
