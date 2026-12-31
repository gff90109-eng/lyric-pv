// people. each of them two strokes; what colour he wears depends on where he stands
//#include common.wgsl
struct P { win: vec4f, at: vec2f, cs: f32, hop: f32, fig: vec4f, fc: vec2f, flip: f32, mode: f32, pal: vec4f, wt: f32, ws: f32, rate: f32, tick: f32, inz: f32, outz: f32, spin: f32, seed: f32, gl: vec4f, hole: f32, cutr: f32, t: f32, lean: f32, over: f32, swim: f32, spd: f32, few: f32, tall: f32, arm: f32, warp: f32 };
// at: the middle of them; cs: how much room each has; hop: how high they jump, wt: since when, ws: how fast the jump runs outwards; mode 0 all alike, 1 he is made of them, 2 they stand as a character; pal: colour in, colour out, -, -; inz, outz: how big in and out; gl: where the character lies
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var tA: texture_2d<f32>;
@bind var tF: texture_2d<f32>;
@bind var tE: texture_2d<f32>;
@bind var tM: texture_2d<f32>;
@bind var aC: texture_2d<f32>;
@bind var aZ: texture_2d<f32>;
@bind var oC: texture_storage_2d<rgba16float, write>;
@bind var oZ: texture_storage_2d<rgba32float, write>;
const WN = 1.36209989; const FH = .42;
fn vn2(p: vec2f, s: f32) -> f32 { let i = floor(p); let f = p - i; let w = f * f * (3. - 2. * f); let k = vec2i(i); let q = u32(i32(s) + 4096); return mix(mix(hi2(k, q).x, hi2(k + vec2i(1, 0), q).x, w.x), mix(hi2(k + vec2i(0, 1), q).x, hi2(k + vec2i(1, 1), q).x, w.x), w.y); }
fn paintof(k: f32) -> vec3f { if (k == 1.) { return vec3f(1., 0., 0.); } if (k == 2.) { return vec3f(0., 1., 0.); } if (k == 3.) { return vec3f(0., 0., 1.); } return vec3f(0.); }
struct Who { col: f32, z: f32 };
fn who(c: vec2f) -> Who {      // what is painted at his place, and how big that makes him
  var o: Who; o.col = u.pal.x; o.z = u.inz; if (u.mode < .5) { return o; }
  if (u.mode > 2.5) { let d = rot2(-u.fig.w) * (c - u.fig.xy) / u.fig.z; let p = vec2f(d.x * u.flip, -d.y); o.col = u.pal.x; o.z = 0.; if (max(abs(p.x), abs(p.y)) > 1.355) { return o; } let A = textureSampleLevel(tA, sL, vec2f(p.x + WN, WN - p.y) / (2. * WN), 0.); if (A.x < .02 || A.z > 0.) { return o; } o.z = u.inz * clamp(-A.y / .03 - .1, 0., 1.); if (o.z <= 0.) { return o; } let fq = vec2f(p.x - u.fc.x + FH, u.fc.y + FH - p.y) / (2. * FH); if (all(abs(fq - .5) < vec2f(.495))) { let F = textureSampleLevel(tF, sL, fq, 0.); o.z *= clamp(-F.x / .02 + .6, 0., 1.); if (F.z > .010) { o.z = u.outz * clamp(F.z / .02, 0., 1.); o.col = u.pal.y; } } return o; }
  if (u.mode > 1.5) { let q = (c - u.gl.xy) / u.gl.zw + .5; var d = -1.; if (all(abs(q - .5) < vec2f(.5))) { d = textureSampleLevel(tM, sL, q, 0.).x; } if (d > 0.) { return o; } o.col = u.pal.y; o.z = u.outz; return o; }
  let d = rot2(-u.fig.w) * (c - u.fig.xy) / u.fig.z; let p = vec2f(d.x * u.flip, -d.y); o.col = u.pal.y; o.z = u.outz; if (max(abs(p.x), abs(p.y)) > 1.355) { return o; }
  let A = textureSampleLevel(tA, sL, vec2f(p.x + WN, WN - p.y) / (2. * WN), 0.); let e = u.cs / u.fig.z * .55; if (A.x < -e) { return o; } if (A.x < e * .9) { o.z = 0.; return o; }
  o.col = 2.; o.z = u.inz; if (A.y > 0.) { o.col = 1.; } if (A.z > 0.) { o.z = 0.; return o; }
  let fq = vec2f(p.x - u.fc.x + FH, u.fc.y + FH - p.y) / (2. * FH); if (all(abs(fq - .5) < vec2f(.495))) { let F = textureSampleLevel(tF, sL, fq, 0.); if (F.w > -e * .25) { o.z = 0.; } if (F.x > 0.) { o.z = 0.; if (F.y > -e * .10) { o.col = 1.; o.z = u.inz; } else if (F.z > 0.) { o.col = 3.; o.z = u.inz; } } } return o;
}
fn stroke(q: vec2f, a: vec2f, b: vec2f, c: vec2f, d: vec2f, w0: f32, w1: f32) -> vec3f {      // distance inside, along, across
  var r = vec3f(-9., 0., 0.); var P = array<vec2f, 4>(a, b, c, d); for (var i = 0; i < 3; i++) { let e = P[i + 1] - P[i]; let t = clamp(dot(q - P[i], e) / dot(e, e), 0., 1.); let v = q - P[i] - e * t; let l = length(v); let s = (f32(i) + t) / 3.; let k = mix(w0, w1, s) - l; if (k > r.x) { r = vec3f(k, s, sign(e.x * v.y - e.y * v.x) * l / mix(w0, w1, s)); } } return r;
}
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(aC)); let k = vec2i(gi.xy); let w = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; var c = textureLoad(aC, k, 0); var z = textureLoad(aZ, k, 0);
  let dab = vn2(w * 9. + u.tick * vec2f(13.7, 7.9), 81.) * .60 + vn2(w * 31. + u.tick * vec2f(5.1, 17.3), 83.) * .40; let cut = u.rate * 1.34 - .17; let life = smoothstep(cut + .035, cut - .035, dab) * .97; if (life < .002) { textureStore(oC, k, c); textureStore(oZ, k, z); return; }
  if (u.swim > 1.5 && length(w - u.at) < u.hole - .55 * u.cs) { textureStore(oC, k, c); textureStore(oZ, k, z); return; }
  let g = rot2(-u.spin) * (w - u.at) / u.cs; let ro = floor(g.y + .5); let lane = floor(g.x + .5); var col = vec3f(0.); var h = .008 + .004 * (vn2(w * vec2f(6., 90.), 5.) - .5); var fu = .004 * (vn2(w * vec2f(4., 210.), 7.) - .5); var top = -1.; let px = 2. * u.win.z / n.x;
  for (var y = 1; y >= -1; y--) { for (var x = -1; x <= 1; x++) {
    let v_ = w - u.at; if (u.swim > 1.5) { let ring = floor(length(v_) / u.cs + .5) + f32(x); if (ring < 1.) { continue; } let nn = floor(6.2831853 * ring / .90); let da = 6.2831853 / nn; let ph = u.t / ring + ring * u.arm + u.warp * hi2(vec2i(i32(ring), 11), 3u).x; let jj = floor((atan2(v_.y, v_.x) - ph) / da + .5) + f32(y); let an = ph + jj * da; let c2 = u.at + ring * u.cs * vec2f(cos(an), sin(an)); let jm = jj - nn * floor(jj / nn); let a = hu3(vec3u(u32(ring) + 4000u, u32(jm) + 4000u, u32(u.seed))); let b = hu3(vec3u(u32(ring) + 4000u, u32(jm) + 4000u, u32(u.seed) + 9u)); if (length(c2 - u.at) > u.cutr || length(c2 - u.at) < u.hole || a.z * .37 + b.x * .63 > u.few) { continue; } let sz = u.inz * (.92 + .20 * a.z); let ti = an + 3.14159 + (b.z - .5) * .30 + u.lean; let q = rot2(-ti) * (w - c2) / u.cs / sz; if (abs(q.x) > .75 || abs(q.y) > .75) { continue; } let gt = .62 * cos(3.14159 * u.t) * (1. - .3 * a.x);
      let A = stroke(q, vec2f(.05, -.50), vec2f(.02, -.14), vec2f(-.15 - .2 * gt, .20), vec2f(-.36 - .3 * gt, .50 - .4 * abs(gt)), .088, .070); let B = stroke(q, vec2f(.02, -.16), vec2f(.12, .08), vec2f(.25, .30 - .3 * gt), vec2f(.42 + .2 * gt, .50 - .6 * max(gt, 0.)), .070, .100); var s = A; var sd = a.x * 90.; if (B.x > A.x) { s = B; sd += 40.; } let e = px / u.cs / sz; let rag = (vn2(vec2f(s.y * 9., s.z * 2.5) + sd, 11.) - .5) * .030; let al = smoothstep(-e, e, s.x + rag); if (al <= 0.) { continue; } let T = u.cs * sz; let ff = (vn2(vec2f(s.z * 3.4 + sd, s.y * 1.3), 13.) - .5) + (vn2(vec2f(s.z * 8. + sd, s.y * 2.), 15.) - .5) * .6; let hh = .012 + T * (.10 + .07 * (1. - s.z * s.z) + .05 * exp(-sq((abs(s.z) - .82) / .16))); col = mix(col, paintof(u.pal.x), al); h = mix(h, hh, al); top = max(top, al); fu = mix(fu, T * .055 * ff, al); continue; }
    let r_ = ro - f32(y); let sh = .5 * fract(r_ * .5) * 2.; var ci = vec2f(floor(g.x - sh * .5 + .5) + f32(x), r_); var cg0 = ci + vec2f(sh * .5, 0.); if (u.swim > .5) { let ln = lane + f32(x); let of_ = -(u.t * u.spd * (.55 + .9 * hi2(vec2i(i32(ln) + 300, 5), 3u).x) + 7. * hi2(vec2i(i32(ln) + 300, 6), 3u).x); let j = floor(g.y - of_ + .5) + f32(y); ci = vec2f(ln, j); cg0 = vec2f(ln, j + of_); } let id = vec2i(ci) + 4000; let a = hu3(vec3u(vec2u(id), u32(u.seed))); let b = hu3(vec3u(vec2u(id), u32(u.seed) + 9u)); let far = length(ci); let still = select(0., 1., far > .1);
    if (a.z * .37 + b.x * .63 > u.few) { continue; } let cg = cg0 + (a.xy - .5) * vec2f(.30, select(.30, .9, u.swim > .5)) * still; let cw = u.at + rot2(u.spin) * (cg * u.cs); if (length(cw - u.at) > u.cutr || length(cw - u.at) < u.hole) { continue; } let m = who(cw); if (m.z <= .01) { continue; }
    let q0 = (u.wt - length(cw - u.at) * u.ws) / (.30 + .10 * b.x); let j = select(0., 4. * q0 * (1. - q0), q0 > 0. && q0 < 1.) * u.hop * (.6 + .8 * b.y); let sz = m.z * (.90 + .25 * a.z); let ti = (b.z - .5) * .5 * still + u.lean * (b.x - .3) + j * (b.x - .5) * 1.1;
    let q = rot2(-ti) * (g - cg + vec2f(0., j * .55)) / sz; if (abs(q.x) > .75 || abs(q.y) > .75) { continue; } let gt = select((b.y - .5) * .24 + j * .18, sin(u.t * (9. + 5. * b.y) + b.z * 6.28) * .55, u.swim > .5);
    let A = stroke(q, vec2f(.05, -.50), vec2f(.02, -.14), vec2f(-.15 - .2 * gt, .20), vec2f(-.36 - .3 * gt, .50 - .4 * abs(gt)), .088, .070); let B = stroke(q, vec2f(.02, -.16), vec2f(.12, .08), vec2f(.25, .30 - .3 * gt), vec2f(.42 + .2 * gt, .50 - .6 * max(gt, 0.)), .070, .100); var s = A; var sd = a.x * 90.; if (B.x > A.x) { s = B; sd += 40.; }
    let e = px / u.cs / sz; let rag = (vn2(vec2f(s.y * 9., s.z * 2.5) + sd, 11.) - .5) * .030; let al = smoothstep(-e, e, s.x + rag); if (al <= 0.) { continue; }
    let T = u.cs * sz; let ff = (vn2(vec2f(s.z * 3.4 + sd, s.y * 1.3), 13.) - .5) + (vn2(vec2f(s.z * 8. + sd, s.y * 2.), 15.) - .5) * .6; let hh = .012 + T * (.10 + .07 * (1. - s.z * s.z) + .05 * exp(-sq((abs(s.z) - .82) / .16)) + .22 * j); col = mix(col, paintof(m.col), al); h = mix(h, hh, al); top = max(top, al); fu = mix(fu, T * .055 * ff, al);
  } }
  if (u.over > .5) { if (top <= 0.) { textureStore(oC, k, c); textureStore(oZ, k, z); return; } textureStore(oC, k, vec4f(mix(c.xyz, col, top), c.w)); textureStore(oZ, k, vec4f(z.x + (h - .012) * top * u.tall, mix(z.y, fu, top), z.zw)); return; }
  textureStore(oC, k, vec4f(mix(c.xyz, col, life), c.w)); textureStore(oZ, k, vec4f(mix(z.x, h + .10 * z.x, life), mix(z.y, fu + .15 * z.y, life), z.zw));
}
