// he, in paint. he lives only where a brush has made room for him (c.w), and what is pushed out of shape he laughs back into place
//#include common.wgsl
struct H { win: vec4f, fig: vec4f, bg: vec4f, fc: vec2f, rate: f32, seed: f32, line: f32, flip: f32, dome: f32, rough: f32, tx: f32, room: f32, tick: f32, clip: vec4f, cs: f32, cr: f32, mono: vec4f, tile: vec4f, big: vec4f, bfc: vec2f, bfl: f32, tr: f32, many: vec2f, tseed: f32, small: f32, pop: vec4f, md: vec2f, gl: vec4f, gm: vec4f, gp: vec4f, gq: vec4f, bone: f32, lvl: f32, bE: vec2f, bM: vec2f, bH: vec2f, bO: vec2f, S: array<vec4f, 1> };   // fig: where, how big, how turned; bg: what is behind him; room: 1 he needs no brush; mono: one paint for all of him
@bind var<uniform> u: H;
@bind var sL: sampler;
@bind var tA: texture_2d<f32>;
@bind var tB: texture_2d<f32>;
@bind var tF: texture_2d<f32>;
@bind var tE: texture_2d<f32>;
@bind var aC: texture_2d<f32>;
@bind var aZ: texture_2d<f32>;
@bind var oC: texture_storage_2d<rgba16float, write>;
@bind var oZ: texture_storage_2d<rgba32float, write>;
@bind var tP: texture_2d<f32>;
@bind var tQ: texture_2d<f32>;
@bind var tM: texture_2d<f32>;
@bind var tN: texture_2d<f32>;
//#include brush.wgsl
const WN = 1.36209989; const FH = .42;
fn st(a: f32, b: f32, x: f32) -> f32 { let t = sat((x - a) / (b - a)); return t * t * (3. - 2. * t); }
// a wall of round heads, all of them his. tile: how far apart, where the middle one stands, how turned; big: how far apart the big ones are that they add up to, and how big the drawing in them; many: how many moments of him there are, which of them is painted now
// md: what the wall shows (0 all of them, 1 big heads, 2 a character), within tr of the middle and beyond it; small: how big they are where the wall shows nothing; pop: a ring of height that runs out: since when, how fast, how high, how wide
// what is under his skin. bE eye, bM middle, bH hands, bO mouth: where they are just now; bone: how much of the skin is gone; lvl: down to where the yellow has run out of him
fn seg(p: vec2f, a: vec2f, b: vec2f) -> f32 { let e = b - a; return length(p - a - e * sat(dot(p - a, e) / dot(e, e))); }
fn el(p: vec2f, r: vec2f) -> f32 { return (1. - length(p / r)) * min(r.x, r.y); }
fn long_(p: vec2f, a: vec2f, b: vec2f, w: f32) -> f32 { let e = normalize(b - a); let n = vec2f(-e.y, e.x) * w * .8; return max(w * .72 - seg(p, a, b), max(w - min(length(p - a - n), length(p - a + n)), w - min(length(p - b - n), length(p - b + n)))); }
fn bones(p: vec2f, in_: f32, mo: f32) -> f32 {
  let ch = u.bE + vec2f(-.055, -.055); let q = p - ch; var sk = min(in_ - .022, el(q, vec2f(.265, .265))); sk = max(sk, min(in_ - .022, el(p - u.bO - vec2f(.03, -.02), vec2f(.215, .20))));
  sk = min(sk, -el(rot2(.25) * (p - u.bE - vec2f(.012, -.03)), vec2f(.074, .084))); let no = p - u.bE - vec2f(-.135, -.125); sk = min(sk, -max(el(no - vec2f(.017, 0.), vec2f(.019, .042)), el(no + vec2f(.021, .0), vec2f(.016, .038))));
  let a = atan2(p.y - u.bO.y, p.x - u.bO.x); let tk = abs(fract(a * 3.2) - .5) * 2. * .31 * length(p - u.bO); if (mo > -.052) { sk = min(sk, tk - .011); } if (mo > -.060 && mo < -.050) { sk = min(sk, abs(mo + .055) - .004); }      // teeth all round
  let nk = u.bO + vec2f(.10, -.17); let pv = vec2f(.075, -.40); let ct = u.bM + vec2f(.10, .22); var sp = 9.; var pr = nk; for (var i = 1; i <= 10; i++) { let t = f32(i) / 10.; let c = mix(mix(nk, ct, t), mix(ct, pv, t), t); sp = min(sp, seg(p, pr, c)); pr = c; }
  let ve = abs(fract(p.y / .062) - .5) * .124; var d = min(.036 - sp, ve - .010); d = max(d, .017 - sp);
  let sy = u.bM.y + .33; let ax = mix(pv.x, ct.x, sat((p.y - pv.y) / (ct.y - pv.y))); let dx = p.x - ax; let pf = .30 * sqrt(max(1. - sq((p.y - u.bM.y - .12) / .36), 0.)); let ry = (sy - p.y - 1.05 * dx * dx) / .098; let k = floor(ry); if (k >= 0. && k < 6.) { let rb = min(.024 - abs(fract(ry) - .5) * .098, pf + .02 - abs(dx)); d = max(d, min(rb, in_ - .035)); }
  let pa = p - pv; d = max(d, min(max(el(rot2(.5) * (pa - vec2f(-.12, .02)), vec2f(.135, .095)), el(rot2(-.5) * (pa - vec2f(.12, .02)), vec2f(.135, .095))), -max(el(pa - vec2f(-.105, -.005), vec2f(.040, .034)), el(pa - vec2f(.105, -.005), vec2f(.040, .034)))));
  d = max(d, long_(p, vec2f(-.17, -.50), vec2f(-.23, -.84), .040)); d = max(d, long_(p, vec2f(.33, -.50), vec2f(.40, -.84), .040)); d = max(d, el(p - vec2f(-.235, -.915), vec2f(.105, .032))); d = max(d, el(p - vec2f(.415, -.915), vec2f(.105, .032)));
  let s1 = u.bM + vec2f(-.36, .27); let s2 = u.bM + vec2f(.40, .27); let e1 = vec2f(min(s1.x, u.bH.x - .30) - .03, .5 * (s1.y + u.bH.y) - .03); let e2 = vec2f(max(s2.x, u.bH.x + .46) + .06, .5 * (s2.y + u.bH.y) - .06); let h1_ = u.bH + vec2f(-.13, .0); let h2_ = u.bH + vec2f(.13, .0);
  d = max(d, long_(p, s1, e1, .034)); d = max(d, long_(p, e1, h1_, .030)); d = max(d, long_(p, s2, e2, .034)); d = max(d, long_(p, e2, h2_, .030)); for (var i = 0; i < 4; i++) { let f = f32(i); d = max(d, .013 - seg(p, h1_ + vec2f(.02, -.0), h1_ + vec2f(.10 - .015 * f, .045 - .042 * f))); d = max(d, .013 - seg(p, h2_ + vec2f(-.02, .0), h2_ + vec2f(-.10 + .015 * f, .045 - .042 * f))); }
  let cl_ = .020 - min(seg(p, nk + vec2f(0., -.02), s1), seg(p, nk + vec2f(0., -.02), s2)); d = max(d, cl_); d = min(d, in_ - .012); if (el(q, vec2f(.30, .30)) > 0. || el(p - u.bO - vec2f(.03, -.02), vec2f(.235, .22)) > 0.) { return sk; } return d;
}
struct Dot { c: vec2f, id: vec2f };
fn near_(g: vec2f) -> Dot { var o: Dot; var m = 9.; let ry = floor(g.y / .8660254 + .5); for (var y = -1; y <= 1; y++) { let r = ry + f32(y); let ox = .5 * abs(r - 2. * floor(r * .5)); let ci = floor(g.x - ox + .5); let c = vec2f(ci + ox, r * .8660254); let d = dot(g - c, g - c); if (d < m) { m = d; o.c = c; o.id = vec2f(ci, r); } } return o; }
fn shows(m: f32, w: vec2f) -> vec2f {      // which paint, and how much of it
  if (m < .5) { return vec2f(2., 1.); }
  if (m > 1.5) { let a = select(u.gl, u.gm, m > 2.5); let g = select(u.gp, u.gq, m > 2.5); let q = (w - a.xy) / (a.zw * 1.25) + .5; if (any(abs(q - .5) > vec2f(.5))) { return g.zw; } let d = select(textureSampleLevel(tM, sL, q, 0.).x, textureSampleLevel(tN, sL, q, 0.).x, m > 2.5) * sqrt(abs(a.z * a.w)) / u.tile.x; let c = sat(d + .5); if (c < .5) { return vec2f(g.z, g.w * sqrt(min(1., 2. - 2. * c))); } return vec2f(g.x, g.y * sqrt(sat(c * 2. - .6))); }
  let b = near_((w - u.tile.yz) / u.big.x); let l = ((w - u.tile.yz) / u.big.x - b.c) / .485; let e0 = u.tile.x / (u.big.x * .485); let ro = sat((1. - length(l)) / e0 + .3); if (ro <= 0.) { return vec2f(0.); } let k = u.big.y; let fl = u.bfl * select(1., -1., (i32(b.id.x) + i32(b.id.y)) % 2 != 0); let d = l / k; let p = vec2f(d.x * fl + u.bfc.x, -d.y + u.bfc.y); let e = e0 / k * .9; if (max(abs(p.x), abs(p.y)) > 1.355) { return vec2f(2., sqrt(ro)); }
  let A = textureSampleLevel(tP, sL, vec2f(p.x + WN, WN - p.y) / (2. * WN), 0.); var c = ro * sat((abs(A.x) - .030) / e + .25); var o = 2.; if (A.x > 0.) { if (A.y > 0.) { o = 1.; } c *= sat(-A.z / e + .5);
    let q = vec2f(p.x - u.bfc.x + FH, u.bfc.y + FH - p.y) / (2. * FH); if (all(abs(q - .5) < vec2f(.495))) { let F = textureSampleLevel(tQ, sL, q, 0.); c *= sat((-F.w - .004) / e + .45); if (F.x > -.3 * e) { let te = sat(F.y / e + .75) * step(-.2 * e, F.y); let to = sat(F.z / e + .5) * step(0., F.z); c = max(te, to); o = select(3., 1., te >= to); } } }
  return vec2f(o, sqrt(c));
}
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(aC)); let k = vec2i(gi.xy); let w = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; var c = textureLoad(aC, k, 0); var z = textureLoad(aZ, k, 0); let cut = u.rate * 1.34 - .17; let dab = vn2(w * 9. + u.tick * vec2f(13.7, 7.9), 81.) * .60 + vn2(w * 31. + u.tick * vec2f(5.1, 17.3), 83.) * .40; var cl = 1.; var wl = w; var sc = u.fig.z; var bg = u.bg; var mono = u.mono; var fl_ = u.flip; var lift = 1.; if (u.clip.z != 0.) { let q = rot2(-u.cr) * (w - u.clip.xy); let nz = (vn2(w * 26. + 9., 91.) - .5) * .030 + (vn2(w * 90. + 9., 93.) - .5) * .012; if (u.cs < .5) { let tu = (vn(q.y * 34. + 500., 95.) - .5) * .16 + (vn(q.y * 120. + 500., 96.) - .5) * .08; cl = smoothstep(0., .006, min(u.clip.z - abs(q.x) + tu, u.clip.w - abs(q.y) + nz * .5)); } else { cl = smoothstep(0., .010, (1. - length(q / u.clip.zw)) * min(u.clip.z, u.clip.w) + nz * .6); } }      // he may be let into a band or a round only
  if (u.tile.x > 0.) { let D = near_(rot2(-u.tile.w) * (w - u.tile.yz) / u.tile.x); let ha = hi2(vec2i(D.id) + 700, u32(u.tseed)); let cw = u.tile.yz + rot2(u.tile.w) * D.c * u.tile.x; let far = length(cw - u.tile.yz); var Q = shows(select(u.md.y, u.md.x, far < u.tr), cw); let mid_ = D.id.x == 0. && D.id.y == 0.; let which = select(floor(ha.y * u.many.x), 0., mid_);
    let r_ = u.pop.x * u.pop.y - far; let up_ = u.pop.z * exp(-sq(r_ / u.pop.w)); lift = 1. + up_; let R = .485 * min(Q.y * (1. + .25 * up_ * step(Q.y, .8)), 1.); let lo = (w - cw) / u.tile.x; let ri = length(lo) + (vn2(lo * 7. + ha.xy * 90., 21.) - .5) * .035;     let px = 1.2 * u.tx / u.tile.x; cl = 1.; if (R < .02 || ri > R + px) { if (u.many.y > 0.) { textureStore(oC, k, c); textureStore(oZ, k, z); return; } let a = smoothstep(cut + .035, cut - .035, dab) * .95; let ds = .012 + .003 * (vn2(w * vec2f(5., 80.), 5.) - .5); textureStore(oC, k, vec4f(c.xyz * (1. - a), c.w)); textureStore(oZ, k, vec4f(mix(z.x, ds + .15 * z.x, a), mix(z.y, .15 * z.y, a), z.zw)); return; }
    if (which != u.many.y) { textureStore(oC, k, c); textureStore(oZ, k, z); return; }
    cl = smoothstep(R + px, R - px, ri); wl = lo / R; sc = u.fig.z * u.tile.x * R; if (Q.x == 1.) { bg = vec4f(1., 0., 0., 1.); mono = vec4f(1., 0., 0., .97); } else if (Q.x == 3.) { bg = vec4f(0., 0., 1., 1.); mono = vec4f(0., 0., 1., .97); } if (ha.z > .5 && !mid_) { fl_ = -fl_; wl.x = -wl.x; } lift *= .75 + .5 * sat((R - ri) / (.4 * R)); }
  let life = cl * max(c.w, u.room) * smoothstep(cut + .035, cut - .035, dab) * .95;      // painted over dab by dab, never faded
  if (life < .002) { textureStore(oC, k, c); textureStore(oZ, k, z); return; }
  let d = rot2(-u.fig.w) * (wl - u.fig.xy) / u.fig.z; let p = vec2f(d.x * u.flip, -d.y); var col = bg.xyz; var h = .012; var g = 0.; var hit = bg.w;
  if (max(abs(p.x), abs(p.y)) < 1.355) {
    let q = vec2f(p.x + WN, WN - p.y) / (2. * WN); let A = textureSampleLevel(tA, sL, q, 0.); let B = textureSampleLevel(tB, sL, q, 0.); let r = u.rough; let s = u.seed;
    let e1 = ((vn2(p * 7. + 30., s) - .5) * .040 + (vn2(p * 24. + 90., s + 3.) - .5) * .020 + (vn2(p * 80. + 200., s + 5.) - .5) * .008) * r; let e2 = ((vn2(p * 11. + 50., s + 7.) - .5) * .030 + (vn2(p * 47. + 90., s + 9.) - .5) * .012) * r; let aa = 1.2 * u.tx / sc;
    let bo = A.x + e1; let in_ = st(-aa, aa, bo);
    if (in_ > 0.) {
      hit = 1.; let dm = sat(B.z / .56); let near1 = select(1., smoothstep(.06, .5, sc), u.tile.x > 0.); let warp = (vn2(p * 3.3 + 12., 41.) - .5) * .09 + (vn2(p * 13. + 12., 43.) - .5) * .018; let fl = A.x + warp + .10 * p.y * p.x; let f1 = vn(fl * 62. + 300., 51.) - .5; let f2 = vn(fl * 170. + 700., 53.) - .5; let f3 = vn(fl * 420. + 900., 57.) - .5;
      var o = vec3f(0., 1., 0.); h = .016 + u.dome * sqrt(max(dm, 0.)) ; g = (.0085 * f1 + .0070 * f2 + .0030 * f3) * min(sc, 1.4);
      o = mix(o, vec3f(1., 0., 0.), smoothstep(.62, .80, vn(fl * 40. + 130., 61.) * .7 + vn(fl * 115. + 10., 63.) * .3) * .55 * dm * near1);                                    // some white got into the yellow
      let be = st(-aa, aa, A.y + e2 * .8 - .004); o = mix(o, mix(vec3f(1., 0., 0.), vec3f(0., 1., 0.), smoothstep(.60, .78, vn(fl * 70. + 220., 67.)) * near1), be); h += .010 * be;
      let gl = st(-aa, aa, A.z + e2 * .6 + .002); o = mix(o, vec3f(0.), gl); h += .012 * gl * u.dome / .05;
      let far_ = select(1., smoothstep(.03, .30, sc), u.tile.x > 0.); let lw = u.line * (.55 + 1.1 * vn2(p * 2.6 + 70., 71.)) * far_ - (1. - far_) * .02; let ed = st(lw + aa, lw - aa, bo + (vn(fl * 300., 73.) - .5) * .010); let cr = st(-.012 - aa, -.012 + aa, A.w + e2 * .35 + u.line * .16) ; let da = st(.80, .92, 1. - B.w + e2 * 2.) * (1. - gl); let bl = max(ed, max(cr, da * .0)); o = mix(o, vec3f(0.), bl); h += .010 * bl;
      var mo_v = -9.; var te_v = 0.; let fq = vec2f(p.x - u.fc.x + FH, u.fc.y + FH - p.y) / (2. * FH);
      if (all(abs(fq - .5) < vec2f(.495))) {
        let F = textureSampleLevel(tF, sL, fq, 0.); let E = textureSampleLevel(tE, sL, fq, 0.).x; let e3 = ((vn2(p * 40. + 90., s + 11.) - .5) * .007) * r; let ew = st(-aa, aa, E + e3 + .001);
        o = mix(o, vec3f(0.), st(-aa, aa, F.w + e3 + .003)); o = mix(o, vec3f(1., 0., 0.), ew); h += .012 * ew;
        mo_v = F.x; let mo = st(-aa, aa, F.x + e3 + .004); o = mix(o, vec3f(0.), mo); h = mix(h, .010, mo); let to = st(-aa, aa, F.z + e3) * mo; o = mix(o, vec3f(0., 0., 1.), to); h += .018 * to * sqrt(sat(F.z / .05)); let te = st(-aa, aa, F.y + e3 * .6 + .0015) * mo; te_v = te; o = mix(o, vec3f(1., 0., 0.), te); h = mix(h, .020 + .040 * sqrt(sat(F.y / .016)), te); g = mix(g, g * .25, max(te, mo));
      }
      if (u.lvl < 9.) { let th = (vn(p.x * 13. + 40., 87.) - .5) * .34 + (vn(p.x * 47. + 90., 89.) - .5) * .22; let w_ = smoothstep(-.012, .012, p.y - u.lvl + th) * step(.5, o.y); o = mix(o, vec3f(1., 0., 0.), w_); }
      if (u.bone > 0.) { let f0 = vn2(p * 4.2 + 70., 97.) * .7 + vn2(p * 15. + 30., 99.) * .3; let fr = smoothstep(-.03, .03, u.bone * 1.3 - .15 - f0); let bn = bones(p, bo, mo_v) + e2 * .5; let bw = st(-aa, aa, bn); var ob = vec3f(bw, 0., 0.); if (mo_v > 0.) { ob = vec3f(0.); if (te_v > .5 && abs(fract(p.x * 21.) - .5) > .10) { ob = vec3f(1., 0., 0.); } } o = mix(o, ob, fr); h = mix(h, .014 + (.020 + .035 * sqrt(sat(bn / .035))) * max(bw, ob.x), fr); }
      if (u.tile.x > 0. && mono.w > 0.) { let mo_ = o.x < .5 && o.y < .5 && o.z < .5; o = select(mix(o, mono.xyz, mono.w), o, mo_); } else { o = mix(o, mono.xyz, mono.w); } col = mix(col, o, in_); h = mix(.012, h, in_); g *= in_;
    }
  }
  let was = smoothstep(.03, .25, length(c.xyz - bg.xyz)); let l = life * hit; let lz = life * select(bg.w * was, 1., g != 0. || h > .0125);
  textureStore(oC, k, vec4f(mix(c.xyz, col, l), c.w)); textureStore(oZ, k, vec4f(mix(z.x, (h * min(sc, 1.5) + select(0., .16 * u.tile.x * .485 * (lift - .45), u.tile.x > 0. && u.tile.x < 2.)) * select(1., lift, u.tile.x > 0.) + .25 * z.x, lz), mix(z.y, g + .35 * z.y, lz), z.z, z.w));
}
