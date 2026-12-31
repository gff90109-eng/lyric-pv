// wet paint under a hard light
//#include common.wgsl
struct U {
  ro: vec3f, fov: f32, cx: vec3f, ap: f32, cy: vec3f, fd: f32, cz: vec3f, t: f32,
  ro1: vec3f, fov1: f32, cx1: vec3f, fd1: f32, cy1: vec3f, shut: f32, cz1: vec3f, top: f32,
  gb: vec4f, gn: vec4f, win: vec4f, res: vec2f, s0: u32, ns: u32, amb: f32, nl: u32, rough: f32, bounce: f32,
  yel: vec4f, sky: vec4f, gw: vec4f, vo: vec4f, vd: vec4f, vt: vec4f, edge: f32, vpx: f32, vb: f32, stp: f32, bgc: vec4f, hz: vec4f, fb: vec4f, fn_: vec4f, sb: vec4f, pool: vec4f, fl: vec4f, fp: vec4f, sp: array<vec4f, 24>, bq: vec4f, vt2: vec4f, zf: vec4f, kn: vec4f, p0: vec4f, p1: vec4f, p3: vec4f, bl: array<vec4f, 8>, li: array<vec4f, 32>   // eight lamps: middle and whether a mirror shows it; half side and whether it gives light; other half side and whether it is a hard one; radiance
};
@bind var<uniform> u: U;
@bind var sL: sampler;
@bind var tY: texture_2d<f32>;
@bind var tC: texture_2d<f32>;
@bind var gY: texture_2d<f32>;
@bind var gC: texture_2d<f32>;
struct Thing { a: vec4f, b: vec4f, c: vec4f };   // middle and radius; half its length as a vector and how far it reaches; colour, kind
@bind var<storage, read> th: array<Thing>;
@bind var<storage, read> gc: array<vec2u>;
@bind var<storage, read> gi: array<u32>;
@bind var<storage, read_write> acc: array<vec4f>;
//#ifdef AUX
@bind var<storage, read_write> aux: array<vec4f>;      // for whoever cleans the picture: two for each cell, summed like the light: way the surface faces and how far; its own colour and how often something was hit
//#endif
var<private> gN: vec4f; var<private> gA: vec4f;
//#ifdef HEAD
@bind var hA: texture_2d<f32>;
@bind var hF: texture_2d<f32>;
@bind var hE: texture_2d<f32>;
fn edge_(x: f32) -> f32 { return smoothstep(-.006, .006, x); }
fn head(l: vec2f) -> vec3f {      // his face, as it lies on a ball that comes flying. l: where on it, across and up
  let p = u.bq.xy + l * u.bq.z; let W = 1.36209989; let A = textureSampleLevel(hA, sL, vec2f(p.x + W, W - p.y) / (2. * W), 0.); var o = vec3f(0., 1., 0.); o = mix(o, vec3f(0.), edge_(A.w + .010)); let q = vec2f(p.x - u.bq.x + .42, u.bq.y + .42 - p.y) / .84; let r = vec2f(p.x - u.vt2.x + .42, u.vt2.y + .42 - p.y) / .84;
  if (all(abs(r - .5) < vec2f(.495))) { let F = textureSampleLevel(hF, sL, r, 0.); let E = textureSampleLevel(hE, sL, r, 0.).x; o = mix(o, vec3f(0.), edge_(F.w + .008)); o = mix(o, vec3f(1., 0., 0.), edge_(E)); let mo = edge_(F.x + .012); o = mix(o, vec3f(0.), mo); o = mix(o, vec3f(0., 0., 1.), edge_(F.z) * mo); o = mix(o, vec3f(1., 0., 0.), edge_(F.y + .002) * mo); } return o;
}
fn vn_(x: f32) -> f32 { let i = floor(x); let f = x - i; let h = fract(sin(vec2f(i, i + 1.) * 12.9898) * 43758.547); return mix(h.x, h.y, f * f * (3. - 2. * f)); }
fn rid(l: vec2f) -> f32 { let p = u.bq.xy + l * u.bq.z; let W = 1.36209989; let A = textureSampleLevel(hA, sL, vec2f(p.x + W, W - p.y) / (2. * W), 0.); let f = A.x + .10 * p.x * p.y + .012 * sin(p.x * 17.) + .010 * sin(p.y * 23.); return .6 * vn_(f * 62. + 300.) + .4 * vn_(f * 150. + 700.); }      // the bristles leave their furrows on him everywhere
//#endif
//#ifdef VOL
@bind var tV: texture_3d<f32>;
fn vf(p: vec3f) -> f32 { return textureSampleLevel(tV, sL, (p - u.vo.xyz) / u.vd.xyz, 0.).x * u.vo.w; }      // liquid that stands up from the painting: below nought inside it
fn vn3(p: vec3f) -> vec3f { let e = u.vpx * .75; let k = vec2f(1., -1.); return normalize(k.xyy * vf(p + k.xyy * e) + k.yyx * vf(p + k.yyx * e) + k.yxy * vf(p + k.yxy * e) + k.xxx * vf(p + k.xxx * e)); }
fn vol(ro: vec3f, rd: vec3f, tm: f32) -> f32 {
  let iv = 1. / select(rd, vec3f(1e-7), abs(rd) < vec3f(1e-7)); let lo = u.vo.xyz + u.vpx; let hi = u.vo.xyz + u.vd.xyz - u.vpx; let a = (lo - ro) * iv; let b = (hi - ro) * iv; let t0 = max(max(min(a.x, b.x), min(a.y, b.y)), max(min(a.z, b.z), 0.)); let t1 = min(min(min(max(a.x, b.x), max(a.y, b.y)), max(a.z, b.z)), tm); if (t1 <= t0) { return tm; }
  var t = t0; var lt = t0; for (var i = 0; i < 220; i++) { if (t > t1) { return tm; } let d = vf(ro + rd * t); if (d < 0.) { if (i == 0) { return select(t, tm, t0 > 0.); } var x = lt; var y = t; for (var j = 0; j < 6; j++) { let m = .5 * (x + y); if (vf(ro + rd * m) < 0.) { y = m; } else { x = m; } } return y; } lt = t; t += max(d * .75, u.vpx * .45); }
  return tm;
}
//#endif
var<private> px: vec2u; var<private> si: u32; var<private> dm: u32; var<private> hid: u32; var<private> tw: f32; var<private> tp: f32; var<private> rgh: f32;
fn r2() -> vec2f { dm += 1u; let h = hu3(vec3u(px, dm * 7919u)); let i = f32(si); return fract(h.xy + i * vec2f(.7548776662, .5698402910)); }
fn r1() -> f32 { dm += 1u; let h = hu3(vec3u(px, dm * 7919u)); return fract(h.x + f32(si) * .6180339887); }
fn fold(x: vec2f) -> vec2f { let y = (x + 1.) / 4.; return 1. - abs(4. * fract(y) - 2.); }                  // past its edge the painting goes on, turned over
fn side(x: vec2f) -> vec2f { return select(vec2f(-1.), vec2f(1.), fract((x + 1.) / 4.) < vec2f(.5)); }
fn away(x: vec2f) -> bool { return u.edge > .5 && max(abs(x.x), abs(x.y)) > 1.; }                                    // out there: nothing but the bare ground
fn hf(p: vec2f) -> vec4f { let x = (p - u.win.xy) / u.win.zw; var h: vec4f; var s: vec2f; if (away(x)) { let y = (p - u.gw.xy) / u.gw.zw; h = textureSampleLevel(gY, sL, fold(y) * .5 + .5, 0.); s = side(y); } else { h = textureSampleLevel(tY, sL, fold(x) * .5 + .5, 0.); s = side(x); } return vec4f(h.x, h.yz * s, h.w); }
fn col(p: vec2f) -> vec4f { let x = (p - u.win.xy) / u.win.zw; if (away(x)) { return textureSampleLevel(gC, sL, fold((p - u.gw.xy) / u.gw.zw) * .5 + .5, 0.); } return textureSampleLevel(tC, sL, fold(x) * .5 + .5, 0.); }
fn alb(c: vec3f) -> vec3f { let k = max(1. - c.x - c.y - c.z, 0.); return u.p0.xyz * k + u.p1.xyz * c.x + u.yel.xyz * c.y + u.p3.xyz * c.z; }
fn ground(ro: vec3f, rd: vec3f, tm: f32) -> f32 {
  if (u.top < 0.) { return tm; }
  var t = 0.; if (ro.y > u.top) { if (rd.y >= 0.) { return tm; } t = (u.top - ro.y) / rd.y; } var tz = tm;
  if (u.pool.w > 0.) { let o = ro.xz - u.pool.xy; let a = dot(rd.xz, rd.xz); let b = dot(o, rd.xz); let c = dot(o, o) - u.pool.z * u.pool.z; if (a < 1e-9) { if (c > 0.) { return tm; } } else { let d = b * b - a * c; if (d < 0.) { return tm; } let q = sqrt(d); t = max(t, (-b - q) / a); tz = min(tz, (-b + q) / a); if (t >= tz) { return tm; } } let e = ro + rd * t; if (e.y < hf(e.xz).x - .06) { return tm; } } var lt = t; let k = u.stp * .9 / (abs(rd.y) + .55);      // the pool is a skin, not a column: whoever comes in from the side below it goes on
  for (var i = 0; i < i32(110. / u.stp); i++) { if (t > tz) { return tm; } let p = ro + rd * t; if (p.y > u.top + 1e-4 && rd.y > 0.) { return tm; } let d = p.y - hf(p.xz).x; if (d < .00012 * (1. + t * .3)) { if (d < 0.) { var a = lt; var b = t; for (var j = 0; j < 6; j++) { let m = .5 * (a + b); let q = ro + rd * m; if (q.y < hf(q.xz).x) { b = m; } else { a = m; } } t = a; } return t; } lt = t; t += max(d * k, .0003); }
  return t;
}
fn low(ro: vec3f, rd: vec3f, tm: f32) -> f32 { if (u.fl.w <= 0. || abs(rd.y) < 1e-6) { return tm; } let t = (u.fl.x - ro.y) / rd.y; if (t < 1e-4 || t >= tm) { return tm; } if (u.fl.w > 1.5) { let q = ro.xz + rd.xz * t - u.pool.xy; if (dot(q, q) < u.pool.z * u.pool.z) { return tm; } } return t; }      // a plain floor, painted like the bare ground. w 2: it has a hole where the pool is
fn cap(ro: vec3f, rd: vec3f, a: vec4f, h: vec3f) -> f32 {   // a drop drawn out by its own speed
  let oc = ro - a.xyz; let r = a.w; let hh = dot(h, h); if (hh < 1e-8) { let b = dot(oc, rd); let c = dot(oc, oc) - r * r; let d = b * b - c; if (d < 0.) { return -1.; } return -b - sqrt(d); }
  let ba = 2. * h; let oa = oc + h; let bb = dot(ba, ba); let bd = dot(ba, rd); let bo = dot(ba, oa); let ro_ = dot(rd, oa); let oo = dot(oa, oa); let A = bb - bd * bd; var B = bb * ro_ - bo * bd; var C = bb * oo - bo * bo - r * r * bb; var H = B * B - A * C;
  if (H >= 0.) { let t = (-B - sqrt(H)) / A; let y = bo + t * bd; if (y > 0. && y < bb) { return t; } let oq = select(oc - h, oa, y <= 0.); B = dot(rd, oq); C = dot(oq, oq) - r * r; H = B * B - C; if (H > 0.) { return -B - sqrt(H); } } return -1.;
}
fn loose(ro: vec3f, rd: vec3f, tm: f32, any_: bool) -> f32 {
  if (u.gn.w < 1.) { return tm; } let n = u.gn.xyz; let c = u.gb.w; let iv = 1. / select(rd, vec3f(1e-7), abs(rd) < vec3f(1e-7)); let a = (u.gb.xyz - ro) * iv; let b = (u.gb.xyz + n * c - ro) * iv; let t0 = max(max(min(a.x, b.x), min(a.y, b.y)), max(min(a.z, b.z), 0.)); let t1 = min(min(max(a.x, b.x), max(a.y, b.y)), max(a.z, b.z)); if (t1 <= t0 || t0 > tm) { return tm; }
  var best = tm; let p = (ro + rd * (t0 + 1e-5) - u.gb.xyz) / c; var i = vec3i(clamp(floor(p), vec3f(0.), n - 1.)); let st = vec3i(sign(rd)); let dt = abs(iv) * c; var tn = t0 + (select(p - floor(p), 1. - (p - floor(p)), rd > vec3f(0.))) * dt; var t = t0; let ni = vec3i(n);
  for (var s = 0; s < 160; s++) { if (t > best) { break; } let ce = gc[u32(i.x + ni.x * (i.y + ni.y * i.z))]; for (var j = 0u; j < ce.y; j++) { let m = gi[ce.x + j]; let x = cap(ro, rd, th[m].a, th[m].b.xyz); if (x > 1e-4 && x < best) { best = x; hid = m; if (any_) { return best; } } }
    if (tn.x < tn.y && tn.x < tn.z) { t = tn.x; tn.x += dt.x; i.x += st.x; if (i.x < 0 || i.x >= ni.x) { break; } } else if (tn.y < tn.z) { t = tn.y; tn.y += dt.y; i.y += st.y; if (i.y < 0 || i.y >= ni.y) { break; } } else { t = tn.z; tn.z += dt.z; i.z += st.z; if (i.z < 0 || i.z >= ni.z) { break; } } }
  return best;
}
//#ifdef FOLK
// people: 22 joints each, drawn as thick strokes of paint in space. fJ where they are when the shutter opens, fK when it closes; fT which joints a limb goes between and how thick it is; fW six for each: bound; size, fat, size of the head, furrows; paint and up to where; the other paint, how torn the border; where he looks and whether he wears the face; -
@bind var<storage, read> fJ: array<vec4f>;
@bind var<storage, read> fK: array<vec4f>;
@bind var<storage, read> fT: array<vec4f>;
@bind var<storage, read> fW: array<vec4f>;
@bind var<storage, read> fN: array<vec4f>;      // boxes in a tree: two for each knot, children of i are 2i and 2i+1, a leaf carries who it is
var<private> fid: u32; var<private> fbo: u32;
@bind var fS: texture_3d<f32>;      // what the knife leaves in thick paint: lumps, cuts along the limb, patches, grain
@bind var sR: sampler;
var<private> bA: array<vec3f, 18>; var<private> bB: array<vec3f, 18>; var<private> bR: array<vec2f, 18>; var<private> bU: vec3f; var<private> bV: vec3f; var<private> bS: f32; var<private> bL: f32; var<private> bI: f32; var<private> bQ: u32; var<private> bH: f32; var<private> bK: vec4f; var<private> bF: f32; var<private> fnr: bool; var<private> fine: bool; var<private> shd: bool;
fn jo(n: u32, j: u32) -> vec3f { let k = n * 22u + j; return mix(fJ[k].xyz, fK[k].xyz, tw); }
fn cone(ro: vec3f, rd: vec3f, pa: vec3f, pb: vec3f, ra: f32, rb: f32) -> f32 {
  let ba = pb - pa; let oa = ro - pa; let ob = ro - pb; let rr = ra - rb; let m0 = dot(ba, ba); let m3 = dot(rd, oa); let m5 = dot(oa, oa); if (m0 < rr * rr + 1e-9) { let r = max(ra, rb); let h = m3 * m3 - m5 + r * r; if (h < 0.) { return -1.; } return -m3 - sqrt(h); }
  let m1 = dot(ba, oa); let m2 = dot(ba, rd); let m6 = dot(ob, rd); let m7 = dot(ob, ob); let d2 = m0 - rr * rr; let k2 = d2 - m2 * m2; let k1 = d2 * m3 - m1 * m2 + m2 * rr * ra; let k0 = d2 * m5 - m1 * m1 + m1 * rr * ra * 2. - m0 * ra * ra; let h = k1 * k1 - k0 * k2;
  if (h >= 0. && k2 > 1e-9) { let t = (-sqrt(h) - k1) / k2; let y = m1 - ra * rr + t * m2; if (y > 0. && y < d2) { return t; } }
  let h1_ = m3 * m3 - m5 + ra * ra; let h2_ = m6 * m6 - m7 + rb * rb; var r = 1e9; if (h1_ > 0.) { r = -m3 - sqrt(h1_); } if (h2_ > 0.) { r = min(r, -m6 - sqrt(h2_)); } return select(r, -1., r > 1e8);
}
fn flesh(m: u32) {      // takes one of them apart into his limbs
  let W1 = fW[m * 7u + 1u]; let be = fW[m * 7u + 5u].x; bS = W1.x; bI = f32(m); bF = fW[m * 7u + 4u].w; for (var q = 0u; q < 18u; q++) { let T = fT[q]; let fa = q == 0u && bF < .5; bA[q] = jo(m, u32(T.x)); bB[q] = jo(m, select(u32(T.y), 5u, fa)); bR[q] = select(T.zw, vec2f(.046, .034), fa) * (W1.x * select(W1.y * select(1., be, q < 4u), W1.z, q == 0u)); }
  let sp_ = jo(m, 3u) - bA[2]; bU = normalize(jo(m, 14u) - jo(m, 18u)); bV = normalize(cross(bU, sp_) + vec3f(1e-6, 0., 0.));
}
fn marks(q: u32, h: f32, p: vec3f) -> vec4f {
  let a = bA[q]; let ba = bB[q] - a; let l = length(ba); let ax = select(vec3f(0., 1., 0.), ba / max(l, 1e-9), l > 1e-6); var e1 = bU - ax * dot(bU, ax); if (dot(e1, e1) < .08) { e1 = bV - ax * dot(bV, ax); } e1 = normalize(e1); let e2 = cross(ax, e1); let c = p - a - ba * h; var cs = vec2f(dot(c, e1), dot(c, e2)); cs /= max(length(cs), 1e-9);
  var z = h * l / bS; if (l < 1e-6) { z = dot(c, ax) / max(length(c), 1e-9) * .06; } let r = max(mix(bR[q].x, bR[q].y, h) / bS, .012); return textureSampleLevel(fS, sR, vec3f(cs * r * 3.1, z * 2.7) + fract(vec3f(f32(q) * .377 + bI * .6180339, f32(q) * .531 + bI * .7548777, f32(q) * .713 + bI * .5698403)), 0.);
}
fn mass(p: vec3f, mk: u32) -> f32 {      // how far to him: limbs run into one another, and the knife has been over all of it
  var d1 = 1e9; var d2 = 1e9; var q1 = 0u; var q2 = 0u; var h1 = 0.; var h2 = 0.; var d = 1e9; let k = .055 * bS * bL + 1e-6;
  for (var q = 0u; q < 18u; q++) { if (((mk >> q) & 1u) == 0u) { continue; } let pa = p - bA[q]; let ba = bB[q] - bA[q]; let h = sat(dot(pa, ba) / max(dot(ba, ba), 1e-9)); let x = length(pa - ba * h) - mix(bR[q].x, bR[q].y, h); d = smin(d, x, k); if (x < d1) { d2 = d1; q2 = q1; h2 = h1; d1 = x; q1 = q; h1 = h; } else if (x < d2) { d2 = x; q2 = q; h2 = h; } }
  bQ = q1; bH = h1; if (d < bS * .05) { let w = .5 * smoothstep(k, 0., d2 - d1); var m = marks(q1, h1, p); if (w > .01) { m = mix(m, marks(q2, h2, p), w); } bK = m; let r = mix(bR[q1].x, bR[q1].y, h1); let am = min(.30 * r, .013 * bS) * bL * fW[u32(bI) * 7u + 1u].w * select(1., .12, q1 == 0u && bF > .5); d -= am * (m.x + m.y * .75); } return d;
}
fn bx(i: u32, ro: vec3f, iv: vec3f, tm: f32) -> f32 { let a = (fN[2u * i].xyz - ro) * iv; let b = (fN[2u * i + 1u].xyz - ro) * iv; let l = min(a, b); let h = max(a, b); let t0 = max(max(l.x, l.y), max(l.z, 0.)); let t1 = min(min(h.x, h.y), min(h.z, tm)); return select(1e9, t0, t0 <= t1); }
fn folk(ro: vec3f, rd: vec3f, tm: f32, any_: bool) -> f32 {
  if (u.fn_.w < 1.) { return tm; } let iv = 1. / select(rd, vec3f(1e-7), abs(rd) < vec3f(1e-7)); let L = u32(u.fn_.x); var best = tm; if (bx(1u, ro, iv, best) > 1e8) { return tm; }
  var st: array<u32, 24>; var sd: array<f32, 24>; var sp = 0; var i = 1u; var go = true;
  while (go) {
    if (i < L) { let a = 2u * i; let ta = bx(a, ro, iv, best); let tb = bx(a + 1u, ro, iv, best); if (ta < 1e8 || tb < 1e8) { if (ta <= tb) { if (tb < 1e8) { st[sp] = a + 1u; sd[sp] = tb; sp += 1; } i = a; } else { if (ta < 1e8) { st[sp] = a; sd[sp] = ta; sp += 1; } i = a + 1u; } continue; } }
    else { let who = fN[2u * i].w; if (who >= 0.) { let x = one(u32(who), ro, rd, best); if (x < best) { best = x; if (any_) { return best; } } } }
    go = false; while (sp > 0) { sp -= 1; if (sd[sp] < best) { i = st[sp]; go = true; break; } }
  }
  return best;
}
fn one(m: u32, ro: vec3f, rd: vec3f, tm: f32) -> f32 {
  if (!shd && fW[m * 7u + 5u].z > .5) { return tm; } var best = tm; let W0 = fW[m * 7u]; let oc = ro - W0.xyz; let B = dot(oc, rd); let hx_ = fW[m * 7u + 6u]; { let b_ = dot(rd, hx_.xyz); let u_ = clamp((dot(hx_.xyz, oc) - b_ * B) / max(dot(hx_.xyz, hx_.xyz) - b_ * b_, 1e-9), -1., 1.); let v_ = oc + rd * (b_ * u_ - B) - hx_.xyz * u_; if (dot(v_, v_) > W0.w * W0.w) { return tm; } }
  let W1 = fW[m * 7u + 1u]; let nf = fW[m * 7u + 4u].w < .5; let as_ = W1.x / (max(-B, .02) * u.fov);
  if (fine) { let L_ = smoothstep(.15, .28, as_); if (L_ > 0.) { let D = B * B - dot(oc, oc) + hx_.w * hx_.w; if (D < 0.) { return tm; } bL = L_; flesh(m); var mk = 0u; for (var q = 0u; q < 18u; q++) { let md = .5 * (bA[q] + bB[q]) - ro; let rr = .5 * distance(bA[q], bB[q]) + max(bR[q].x, bR[q].y) + .034 * bS; let pr = dot(md, rd); if (dot(md, md) - pr * pr < rr * rr) { mk |= 1u << q; } } if (mk == 0u) { return tm; }
      let sD = sqrt(D); var x = max(-B - sD, 0.); let xe = min(-B + sD, best); for (var k = 0; k < 64; k++) { if (x > xe) { break; } let d = mass(ro + rd * x, mk); if (d < max(.0012 * bS, x * u.fov / u.res.y * .4)) { fid = m; fbo = bQ; fnr = true; return x; } x += max(d * .78, .0008 * bS); } return tm; } }
  let be = fW[m * 7u + 5u].x; let few = !fine || as_ < .06; let q0 = select(0u, 18u, few); let q1 = select(18u, 30u, few);      // from far off, and for light that has already been somewhere, fewer limbs will do
  for (var q = q0; q < q1; q++) { var T = fT[q]; let hd = q == 0u || q == 18u; if (nf && hd) { T = vec4f(4., 5., .046, .034); } let A_ = jo(m, u32(T.x)); let B_ = jo(m, u32(T.y)); let f = W1.x * select(W1.y * select(1., be, q < 4u || q == 19u), W1.z, hd); let ra = T.z * f; let rb = T.w * f; let md = .5 * (A_ + B_) - ro; let rr = .5 * distance(A_, B_) + max(ra, rb); let pr = dot(md, rd); if (dot(md, md) - pr * pr > rr * rr) { continue; } let x = cone(ro, rd, A_, B_, ra, rb); if (x > 1e-4 && x < best) { best = x; fid = m; fbo = q; fnr = false; } }
  return best;
}
fn vq(p: vec2f) -> f32 { let i = floor(p); let f = p - i; let w = f * f * (3. - 2. * f); let k = vec2i(i); return mix(mix(hi2(k, 5u).x, hi2(k + vec2i(1, 0), 5u).x, w.x), mix(hi2(k + vec2i(0, 1), 5u).x, hi2(k + vec2i(1, 1), 5u).x, w.x), w.y); }
struct Sk { n: vec3f, c: vec3f };
fn skin(m: u32, q: u32, p: vec3f, t: f32) -> Sk {      // which way the paint faces here, and which paint
  if (fnr) { var o: Sk; let W1 = fW[m * 7u + 1u]; bL = smoothstep(.15, .28, W1.x / (max(t, .02) * u.fov)); flesh(m); let e = max(.0030 * bS, t * u.fov / u.res.y); let k = vec2f(1., -1.); let F = 262143u; o.n = normalize(k.xyy * mass(p + k.xyy * e, F) + k.yyx * mass(p + k.yyx * e, F) + k.yxy * mass(p + k.yxy * e, F) + k.xxx * mass(p + k.xxx * e, F)); mass(p, F); let mk = bK;
    let W2 = fW[m * 7u + 2u]; let W3 = fW[m * 7u + 3u]; let W4 = fW[m * 7u + 4u]; let hp = bA[2]; let up = normalize(jo(m, 4u) - hp); let hh = dot(p - hp, up) / W1.x + .53; o.c = select(W3.xyz, W2.xyz, hh + (mk.z * .05 + mk.x * .02) * W3.w > W2.w); let fc_ = q == 0u && bF > .5; let ho = o.n;
    if (!fc_) { o.c *= 1. - bL * fW[m * 7u + 5u].y * smoothstep(.35, .95, -mk.y + .35 * mk.z); }
    if (fc_) { let hu = normalize(jo(m, 5u) - bA[0] + up * .02); let L = normalize(W4.xyz - hu * dot(W4.xyz, hu)); let ri = cross(hu, L); let d = normalize(p - bA[0]); if (dot(d, L) > -.05) { let l = vec2f(-dot(d, ri), dot(d, hu)) * vec2f(select(1., -1., W4.w > 1.5 && W4.w < 2.5), 1.) * 1.02; let kc = head(l); if (o.c.y > .5 || W4.w > 2.5) { o.c = kc; } if (kc.y > .5) { let e_ = .012; let r0 = rid(l); let gx = (rid(l + vec2f(e_, 0.)) - r0) / e_; let gy = (rid(l + vec2f(0., e_)) - r0) / e_; o.n = normalize(o.n - (-ri * gx + hu * gy) * .028 * bL); } } } return o; }
  var o: Sk; var T = fT[q]; let W1 = fW[m * 7u + 1u]; if ((q == 0u || q == 18u) && fW[m * 7u + 4u].w < .5) { T = vec4f(4., 5., .046, .034); } let A = jo(m, u32(T.x)); let B = jo(m, u32(T.y)); let hd = q == 0u || q == 18u; let f = W1.x * select(W1.y * select(1., fW[m * 7u + 5u].x, q < 4u || q == 19u), W1.z, hd); let ra = T.z * f; let rb = T.w * f; let ba = B - A; let rr = ra - rb; let m0 = dot(ba, ba); let d2 = m0 - rr * rr; var h = 0.; if (d2 > 1e-9) { h = sat((dot(ba, p - A) - ra * rr) / d2); } let ce = mix(A, B, h); o.n = normalize(p - ce);
  let W2 = fW[m * 7u + 2u]; let W3 = fW[m * 7u + 3u]; let W4 = fW[m * 7u + 4u]; let hp = jo(m, 0u); let up = normalize(jo(m, 4u) - hp); let hh = dot(p - hp, up) / W1.x + .53; let ax = select(vec3f(0., 1., 0.), normalize(ba), m0 > 1e-9); let e1 = normalize(cross(ax, select(vec3f(0., 1., 0.), vec3f(1., 0., 0.), abs(ax.y) > .8))); let e2 = cross(ax, e1); let an = atan2(dot(o.n, e2), dot(o.n, e1)); let se = f32(m) * 7.3 + f32(q) * 3.1; let near_ = sat(1.6 - t * .5 / max(W1.x, 1e-3) * .12);
  let rag = (vq(vec2f(an * 2.2 + se, h * 2.)) - .5) * .16 + (vq(vec2f(an * 6. + se, h * 5.)) - .5) * .07; o.c = select(W3.xyz, W2.xyz, hh + rag * W3.w > W2.w);
  if (near_ > 0. && W1.w > 0. && !hd) { let a0 = vec2f(an * 7. + se, h * 1.7 + se); let g = (vq(a0 + vec2f(.15, 0.)) - vq(a0 - vec2f(.15, 0.))) / .3 + .6 * (vq(a0 * vec2f(2.7, 1.) + vec2f(.15, 9.)) - vq(a0 * vec2f(2.7, 1.) + vec2f(-.15, 9.))) / .3; let ta = cross(ax, o.n); o.n = normalize(o.n - ta * g * .30 * W1.w * near_); }
  if (hd && W4.w > .5) { let hu = normalize(jo(m, 5u) - jo(m, 4u) + up * .02); let L = normalize(W4.xyz - hu * dot(W4.xyz, hu)); let ri = cross(hu, L); let d = o.n; if (dot(d, L) > -.05) { let l = vec2f(-dot(d, ri), dot(d, hu)) * vec2f(select(1., -1., W4.w > 1.5), 1.) * 1.02; let kc = head(l); if (o.c.y > .5 || W4.w > 2.5) { o.c = kc; } if (kc.y > .5 && near_ > .3) { let e = .012; let r0 = rid(l); let gx = (rid(l + vec2f(e, 0.)) - r0) / e; let gy = (rid(l + vec2f(0., e)) - r0) / e; o.n = normalize(o.n - (-ri * gx + hu * gy) * .028); } } }
  return o;
}
//#endif
//#ifdef WORDS
// characters as things that stand about: strokes of a big brush, as thick as you like. wB: six for each: middle and size when the shutter opens, how it is turned; the same when it closes; half as thick, puffed up, which character, which paint; how wide, how much is eaten away, furrows, only its shadow
@bind var<storage, read> wB: array<vec4f>;
@bind var gG: texture_2d_array<f32>;
var<private> wi: u32;
fn qr(q: vec4f, v: vec3f) -> vec3f { return v + 2. * cross(q.xyz, cross(q.xyz, v) + q.w * v); }
fn wq(i: u32) -> vec4f { let q = mix(wB[6u * i + 1u], wB[6u * i + 3u], tw); return normalize(q); }
fn wd(i: u32, l: vec3f) -> f32 { let P = wB[6u * i + 4u]; let Q = wB[6u * i + 5u]; let g = textureSampleLevel(gG, sL, vec2f(l.x, -l.y) / 1.25 + .5, i32(P.z), 0.); let hz = mix(P.x, P.x * sqrt(sat(g.x * 9.)), P.y); return smax(Q.y - g.x - P.y * .012, abs(l.z) - hz - (g.y * .014 + g.z * .020) * Q.z, .018); }
fn words(ro: vec3f, rd: vec3f, tm: f32, sh: bool) -> f32 {
  var best = tm; for (var i = 0u; i < u32(u.fb.x); i++) { let P = wB[6u * i + 4u]; let Q = wB[6u * i + 5u]; if (Q.w > .5 && !sh) { continue; } let C = mix(wB[6u * i], wB[6u * i + 2u], tw); let oc = ro - C.xyz; let R_ = C.w * (.9 * max(Q.x, 1.) + P.x); let b0 = dot(oc, rd); let c0 = dot(oc, oc) - R_ * R_; if (b0 * b0 < c0 || (b0 > 0. && c0 > 0.)) { continue; }
    let q = wq(i) * vec4f(-1., -1., -1., 1.); let sc = 1. / (C.w * vec3f(Q.x, 1., 1.)); let o = qr(q, oc) * sc; let d = qr(q, rd) * sc; let iv = 1. / select(d, vec3f(1e-7), abs(d) < vec3f(1e-7)); let bx_ = vec3f(.62, .62, P.x + .036); let a = (-bx_ - o) * iv; let b = (bx_ - o) * iv; let t0 = max(max(min(a.x, b.x), min(a.y, b.y)), max(min(a.z, b.z), 0.)); let t1 = min(min(max(a.x, b.x), max(a.y, b.y)), min(max(a.z, b.z), best)); if (t1 <= t0) { continue; }
    let k = C.w * min(Q.x, 1.); var t = t0; for (var j = 0; j < 72; j++) { if (t > t1) { break; } let x = wd(i, o + d * t); if (x < .0012) { if (j > 0 || t0 > 0. || x > -.02) { best = max(t, 1e-4); wi = i; } break; } t += max(x * .75, .0014) * k; } }
  return best;
}
fn wskin(p: vec3f, i: u32) -> array<vec3f, 2> { let C = mix(wB[6u * i], wB[6u * i + 2u], tw); let P = wB[6u * i + 4u]; let Q = wB[6u * i + 5u]; let q = wq(i); let l = qr(q * vec4f(-1., -1., -1., 1.), p - C.xyz) / (C.w * vec3f(Q.x, 1., 1.)); let e = .0032; let k = vec2f(1., -1.); let n = normalize((k.xyy * wd(i, l + k.xyy * e) + k.yyx * wd(i, l + k.yyx * e) + k.yxy * wd(i, l + k.yxy * e) + k.xxx * wd(i, l + k.xxx * e)) / vec3f(Q.x, 1., 1.)); let g = textureSampleLevel(gG, sL, vec2f(l.x, -l.y) / 1.25 + .5, i32(P.z), 0.); var c = select(vec3f(0.), vec3f(1., 0., 0.), P.w == 1.) + select(vec3f(0.), vec3f(0., 1., 0.), P.w == 2.) + select(vec3f(0.), vec3f(0., 0., 1.), P.w == 3.); c *= 1. - .9 * smoothstep(.25, .80, -g.y) * smoothstep(.35, .8, abs(n.z)) * Q.z; return array<vec3f, 2>(qr(q, n), c); }
//#endif
//#ifdef INK
// strokes of thick paint standing in space (ink.py). kS: ten for each piece: middle and how it bulges, half its length and how it bends aside, half its width and how it twists, how high one unit of paint stands; the same when the shutter closes; where on the stroke it lies (from, to), which stroke it looks like, whose it is; how wide at both ends. kP: two for each stroke: its paint and how rough, the streaks in it and how much it glows. kN: boxes in a tree
@bind var<storage, read> kS: array<vec4f>;
@bind var<storage, read> kP: array<vec4f>;
@bind var<storage, read> kN: array<vec4f>;
@bind var kT: texture_2d_array<f32>;
var<private> kid: u32; var<private> kat: vec4f; var<private> kfi: bool;
struct Kf { C: vec3f, kz: f32, X: vec3f, ky: f32, Y: vec3f, tq: f32, Z: vec3f, w0: f32, M: vec4f, w1: f32 };
fn kf(i: u32) -> Kf { let b = 10u * i; let A = mix(kS[b], kS[b + 4u], tw); let B = mix(kS[b + 1u], kS[b + 5u], tw); let E = mix(kS[b + 2u], kS[b + 6u], tw); let F = mix(kS[b + 3u], kS[b + 7u], tw); let Q = kS[b + 9u]; return Kf(A.xyz, A.w, B.xyz, B.w, E.xyz, E.w, F.xyz, Q.x, kS[b + 8u], Q.y); }
fn kh(uv: vec2f, l: i32, lod: f32) -> f32 { if (uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) { return -1.; } return textureSampleLevel(kT, sL, uv, l, lod).x; }
fn kuv(q: Kf, x: f32, y1: f32) -> vec2f { return vec2f(mix(q.M.x, q.M.y, x * .5 + .5), .5 + .5 * y1 / mix(q.w0, q.w1, x * .5 + .5)); }
fn kg(q: Kf, o: vec3f, d: vec3f, t: f32, lod: f32) -> f32 { let x = o.x + d.x * t; let y = o.y + d.y * t; let e = 1. - x * x; let H = kh(kuv(q, x, y - q.ky * e), i32(q.M.z), lod); return select(-1., H - (o.z + d.z * t - q.kz * e - q.tq * x * y), H > 0.); }
fn kseg(i: u32, ro: vec3f, rd: vec3f, tm: f32) -> f32 {
  let q = kf(i); let yz = cross(q.Y, q.Z); let id = 1. / dot(q.X, yz); let iX = yz * id; let iY = cross(q.Z, q.X) * id; let iZ = cross(q.X, q.Y) * id; let oc = ro - q.C; let o = vec3f(dot(iX, oc), dot(iY, oc), dot(iZ, oc)); let d = vec3f(dot(iX, rd), dot(iY, rd), dot(iZ, rd));
  let ix = 1. / select(d.x, 1e-9, abs(d.x) < 1e-9); let iy = 1. / select(d.y, 1e-9, abs(d.y) < 1e-9); let ya = max(max(q.w0, q.w1), 1.) + abs(q.ky); let x0 = (-1.02 - o.x) * ix; let x1 = (1.02 - o.x) * ix; let y0 = (-ya - o.y) * iy; let y1 = (ya - o.y) * iy; let ta = max(max(min(x0, x1), min(y0, y1)), 0.); let tb = min(min(max(x0, x1), max(y0, y1)), tm); if (ta >= tb) { return tm; }
  var lo = -.20; var hi = 1.02; var c2 = q.kz * d.x * d.x - q.tq * d.x * d.y; var c1 = d.z + 2. * q.kz * o.x * d.x - q.tq * (o.x * d.y + o.y * d.x); var c0 = o.z - q.kz * (1. - o.x * o.x) - q.tq * o.x * o.y; if (c2 < 0.) { c2 = -c2; c1 = -c1; c0 = -c0; let s = lo; lo = -hi; hi = -s; }
  c2 = max(c2, 1e-10); let D = c1 * c1 - 4. * c2 * (c0 - hi); if (D < 0.) { return tm; } let sg = select(-1., 1., c1 >= 0.); var p = -.5 * (c1 + sg * sqrt(D)); if (abs(p) < 1e-12) { p = 1e-12; } let h0 = min(p / c2, (c0 - hi) / p); let h1 = max(p / c2, (c0 - hi) / p);
  var a0 = h0; var b0 = h1; var a1 = 1.; var b1 = 0.; let D2 = c1 * c1 - 4. * c2 * (c0 - lo); if (D2 > 0.) { var r = -.5 * (c1 + sg * sqrt(D2)); if (abs(r) < 1e-12) { r = 1e-12; } let l0 = min(r / c2, (c0 - lo) / r); let l1 = max(r / c2, (c0 - lo) / r); b0 = l0; a1 = l1; b1 = h1; }
  let w2 = 2. * length(q.Y); let te = max(ta, 1e-3); var lod = log2(max(te * u.zf.w * 512. / w2, 1.)); if (!kfi) { lod = lod + 1.5; } let sc = exp2(-lod); let ru = abs(d.x) * .5 * abs(q.M.y - q.M.x) * 2048. * sc; let rv = abs(d.y) * 256. * sc;
  for (var k = 0; k < 2; k++) {
    var a = max(select(a1, a0, k == 0), ta); let b = min(select(b1, b0, k == 0), tb); if (a >= b) { continue; } let l = b - a; let n = i32(clamp(l * max(ru / 14., rv / 5.) + select(2., 3., kfi), select(2., 3., kfi), select(9., 26., kfi))); var g0 = kg(q, o, d, a, lod); var inn = g0 > 0. && a <= 0.; if (g0 > 0. && !inn) { kid = i; kat = vec4f(o + d * a, 1.); return max(a, 1e-4); } var t0 = a;
    for (var j = 1; j <= n; j++) { let t = a + l * f32(j) / f32(n); let g = kg(q, o, d, t, lod); if (g > 0.) { if (inn) { t0 = t; continue; } var x = t0; var y = t; for (var m = 0; m < select(3, 6, kfi); m++) { let z = .5 * (x + y); if (kg(q, o, d, z, lod) > 0.) { y = z; } else { x = z; } } kid = i; let P = o + d * y; let e = 1. - P.x * P.x; kat = vec4f(P, select(0., 1., P.z - q.kz * e - q.tq * P.x * P.y < -.02)); return max(y, 1e-4); } inn = false; t0 = t; }
  }
  return tm;
}
//#ifdef MOVE
fn kw(i: u32) -> f32 { return kN[4u * i].w; }
fn kb(i: u32, ro: vec3f, iv: vec3f, tm: f32) -> f32 { let j = 4u * i; let a = (mix(kN[j].xyz, kN[j + 2u].xyz, tw) - ro) * iv; let b = (mix(kN[j + 1u].xyz, kN[j + 3u].xyz, tw) - ro) * iv; let l = min(a, b); let h = max(a, b); let t0 = max(max(l.x, l.y), max(l.z, 0.)); let t1 = min(min(h.x, h.y), min(h.z, tm)); return select(1e9, t0, t0 <= t1); }
//#else
fn kw(i: u32) -> f32 { return kN[2u * i].w; }
fn kb(i: u32, ro: vec3f, iv: vec3f, tm: f32) -> f32 { let a = (kN[2u * i].xyz - ro) * iv; let b = (kN[2u * i + 1u].xyz - ro) * iv; let l = min(a, b); let h = max(a, b); let t0 = max(max(l.x, l.y), max(l.z, 0.)); let t1 = min(min(h.x, h.y), min(h.z, tm)); return select(1e9, t0, t0 <= t1); }
//#endif
fn ink3(ro: vec3f, rd: vec3f, tm: f32, any_: bool) -> f32 {
  if (u.kn.x < 1.) { return tm; } let iv = 1. / select(rd, vec3f(1e-7), abs(rd) < vec3f(1e-7)); var best = tm; if (kb(0u, ro, iv, best) > 1e8) { return tm; }
  var st: array<u32, 32>; var sp = 0; var w = kw(0u);
  loop {
    if (w >= 0.) { let a = u32(w); let x = kb(a, ro, iv, best); let y = kb(a + 1u, ro, iv, best); let hx = x < 1e8; let hy = y < 1e8; if (hx || hy) { let g = !hx || (hy && y < x); if (hx && hy) { st[sp] = a + select(1u, 0u, g); sp += 1; } w = kw(a + select(0u, 1u, g)); continue; } }
    else { let sk = kid; let sa = kat; let x = kseg(u32(-w) - 1u, ro, rd, best); if (x < best) { best = x; if (any_) { return best; } } else { kid = sk; kat = sa; } }
    loop { if (sp == 0) { return best; } sp -= 1; let i = st[sp]; if (kb(i, ro, iv, best) < 1e8) { w = kw(i); break; } }
  }
  return best;
}
struct Kc { n: vec3f, c: vec3f, r: f32, e: f32, o: f32 };
fn kskin(t: f32) -> Kc {
  let q = kf(kid); let x = kat.x; let y = kat.y; let e = 1. - x * x; let uv = kuv(q, x, y - q.ky * e); let l = i32(q.M.z); var lod = log2(max(t * u.zf.w * 512. / (2. * length(q.Y)), 1.)); if (!kfi) { lod += 1.; } let s = exp2(lod); let eu = 1.2 * s / 2048.; let ev = 1.1 * s / 512.; let m = -.12;
  let hu = (max(kh(uv + vec2f(eu, 0.), l, lod), m) - max(kh(uv - vec2f(eu, 0.), l, lod), m)) / (2. * eu); let hv = (max(kh(uv + vec2f(0., ev), l, lod), m) - max(kh(uv - vec2f(0., ev), l, lod), m)) / (2. * ev); let w = select(1., -.35, kat.w > .5); let wf = mix(q.w0, q.w1, x * .5 + .5);
  let Tx = q.X - q.Y * (2. * q.ky * x) + q.Z * (-2. * q.kz * x + q.tq * y + w * hu * .5 * (q.M.y - q.M.x)); let Ty = q.Y + q.Z * (q.tq * x + w * hv * .5 / wf); var o: Kc; o.n = normalize(cross(Tx, Ty)); if (kat.w > .5) { o.n = -o.n; }
  let k = 2u * u32(q.M.w + .5); let A = kP[k]; let B = kP[k + 1u]; let g = textureSampleLevel(kT, sL, uv, l, lod).y; o.c = mix(A.xyz, B.xyz, smoothstep(.44, .66, g)); o.r = A.w; o.e = B.w; o.o = length(q.Z) * .06; return o;
}
//#endif
//#ifdef SET
struct Stuff { n: vec3f, c: vec3f };
fn ink(x: vec2f) -> vec4f { return textureSampleLevel(tC, sL, ((x - u.win.xy) / u.win.zw) * .5 + .5, 0.); }      // the painting, to be laid on anything: which paint is there
fn inkh(x: vec2f) -> vec3f { return textureSampleLevel(tY, sL, ((x - u.win.xy) / u.win.zw) * .5 + .5, 0.).xyz; }      // how high it stands and how steep
//#include {{SET}}
fn mapn(p: vec3f) -> vec3f { let e = .0006 * (1. + length(p - u.ro) * .6); let k = vec2f(1., -1.); return normalize(k.xyy * map(p + k.xyy * e) + k.yyx * map(p + k.yyx * e) + k.yxy * map(p + k.yxy * e) + k.xxx * map(p + k.xxx * e)); }
fn built(ro: vec3f, rd: vec3f, tm: f32, n_: i32) -> f32 {
  var t = 0.; var e = tm; if (u.sb.w > 0.) { let oc = ro - u.sb.xyz; let b = dot(oc, rd); let c = dot(oc, oc) - u.sb.w * u.sb.w; let d = b * b - c; if (d < 0.) { return tm; } let q = sqrt(d); t = max(-b - q, 0.); e = min(e, -b + q); }
  for (var i = 0; i < n_; i++) { if (t > e) { return tm; } let d = map(ro + rd * t); if (d < .0004 * (1. + t * .5)) { return max(t, 1e-4); } t += d * .92; } return select(tm, t, t < e && map(ro + rd * t) < .02);
}
//#endif
struct Hit { t: f32, k: i32, n: vec3f, c: vec3f, al: vec3f, r: f32, e: f32, o: f32 };
fn trace(ro: vec3f, rd: vec3f, tm: f32) -> Hit {
  var h: Hit; h.k = 0; h.t = tm; let a = loose(ro, rd, tm, false); let id = hid; let b = ground(ro, rd, a); if (b < a) { h.t = b; h.k = 1; let q = ro + rd * b; let g = hf(q.xz); h.n = normalize(vec3f(-g.y, 1., -g.z)); h.c = col(q.xz).xyz; } else if (a < tm) { h.t = a; h.k = 2; let q = ro + rd * a; let o = th[id]; let hh = dot(o.b.xyz, o.b.xyz); var m = o.a.xyz; if (hh > 1e-8) { m += o.b.xyz * clamp(dot(q - o.a.xyz, o.b.xyz) / hh, -1., 1.); } h.n = normalize(q - m); h.c = o.c.xyz; }
  if (u.fl.w > 0.) { let v = low(ro, rd, h.t); if (v < h.t) { h.t = v; h.k = 1; let q = (ro + rd * v).xz * u.fl.y; let x = fold((q - u.gw.xy) / u.gw.zw) * .5 + .5; let g = textureSampleLevel(gY, sL, x, 0.); let sd = side((q - u.gw.xy) / u.gw.zw); let w = u.fl.z / (1. + v * v * .01); h.n = normalize(vec3f(-g.y * sd.x * w, 1., -g.z * sd.y * w)); if (rd.y > 0.) { h.n = -h.n; } h.c = select(textureSampleLevel(gC, sL, x, 0.).xyz, u.fp.xyz, u.fp.w > .5); } }
//#ifdef VOL
  if (u.vd.w > 0.) { let v = vol(ro, rd, h.t); if (v < h.t) { h.t = v; h.k = 3; let q = ro + rd * v; h.n = vn3(q); h.c = col(q.xz).xyz; h.c = mix(h.c, u.vt.xyz, u.vt.w * smoothstep(.02, .10, q.y - u.vb)); for (var j = 0; j < 4; j++) { let b = u.bl[2 * j]; if (b.w > 0.) { let d = q - b.xyz; let f = u.bl[2 * j + 1]; if (dot(d, d) < 1.7 * b.w * b.w && dot(d, u.cz) < .45 * b.w) { let l = vec2f(dot(d, u.cx), dot(d, u.cy)) / b.w; let m = vec2f(l.x * f.x - l.y * f.y, l.x * f.y + l.y * f.x) * vec2f(f.z, 1.); h.c = head(m); if (h.c.y > .5) { let e = .012; let r0 = rid(m); let gx = (rid(m + vec2f(e, 0.)) - r0) / e; let gy = (rid(m + vec2f(0., e)) - r0) / e; h.n = normalize(h.n - (u.cx * gx + u.cy * gy) * .028); h.c = mix(h.c, vec3f(1., 0., 0.), .55 * smoothstep(.66, .84, r0)); } } } } } }
//#endif
//#ifdef FOLK
  { let v = folk(ro, rd, h.t, false); if (v < h.t) { h.t = v; h.k = 4; let q = ro + rd * v; let o = skin(fid, fbo, q, v); h.n = o.n; h.c = o.c; } }
//#endif
//#ifdef WORDS
  { let v = words(ro, rd, h.t, false); if (v < h.t) { h.t = v; h.k = 6; let o = wskin(ro + rd * v, wi); h.n = o[0]; h.c = o[1]; } }
//#endif
//#ifdef SET
  { let v = built(ro, rd, h.t, 190); if (v < h.t) { h.t = v; h.k = 5; let q = ro + rd * v; h.n = mapn(q); let o = stuff(q, h.n); h.c = o.c; h.n = o.n; } }
//#endif
  h.al = alb(h.c); h.r = u.rough; h.e = 0.; h.o = max(.0008, h.t * u.zf.z);
//#ifdef INK
  { let v = ink3(ro, rd, h.t, false); if (v < h.t) { h.t = v; h.k = 7; let o = kskin(v); h.n = o.n; h.al = o.c; h.r = o.r; h.e = o.e; h.o = max(o.o, h.o); } }
//#endif
  return h;
}
fn free(p: vec3f, w: vec3f, l: f32) -> bool { if (loose(p, w, l, true) < l) { return false; }
//#ifdef VOL
  if (u.vd.w > 0. && vol(p, w, l) < l) { return false; }
//#endif
//#ifdef FOLK
  shd = true; let fo_ = folk(p, w, l, true); shd = false; if (fo_ < l) { return false; }
//#endif
//#ifdef WORDS
  if (words(p, w, l, true) < l) { return false; }
//#endif
//#ifdef SET
  if (built(p, w, l, 90) < l) { return false; }
//#endif
//#ifdef INK
  if (ink3(p, w, l, true) < l) { return false; }
//#endif
  if (u.fl.w > 0. && low(p, w, l) < l) { return false; }
  return ground(p, w, l) >= l; }
fn env(ro: vec3f, rd: vec3f) -> vec3f {
  var c = u.sky.xyz * (.25 + .75 * sat(rd.y)) + u.bgc.xyz * u.bgc.w; for (var i = 0u; i < u.nl; i++) { let L = u.li[i * 4u]; if (L.w <= 0.) { continue; } let a = u.li[i * 4u + 1u].xyz; let b = u.li[i * 4u + 2u].xyz; let n = normalize(cross(a, b)); let dn = dot(rd, n); if (abs(dn) < 1e-4) { continue; } let t = dot(L.xyz - ro, n) / dn; if (t <= 0.) { continue; } let q = ro + rd * t - L.xyz; let x = abs(dot(q, a)) / dot(a, a); let y = abs(dot(q, b)) / dot(b, b); if (x < 1. && y < 1.) { c += L.w * u.li[i * 4u + 3u].xyz * smoothstep(0., .10, (1. - x) * (1. - y)); } } return c;
}
fn fres(c: f32) -> f32 { return .045 + .955 * pow(1. - sat(c), 5.); }
fn lit(p: vec3f, n: vec3f, v: vec3f, al: vec3f, ro: f32, sp: bool, of_: f32) -> vec3f {
  var c = vec3f(0.); for (var i = 0u; i < u.nl; i++) { let A = u.li[i * 4u + 1u]; if (A.w <= 0.) { continue; } let B = u.li[i * 4u + 2u]; let x = r2() * 2. - 1.; let q = u.li[i * 4u].xyz + A.xyz * x.x + B.xyz * x.y; let d = q - p; let l2 = dot(d, d); let l = sqrt(l2); let w = d / l; let co = dot(n, w); if (co <= 0.) { continue; } let nl = cross(A.xyz, B.xyz); let cc = u.li[i * 4u + 3u].w; let ca = dot(normalize(nl), w); let E = u.li[i * 4u + 3u].xyz * (4. * length(nl) * select(abs(ca), smoothstep(cc, mix(cc, 1., .35), ca), cc > 0.) / l2 * co); if (!free(p + n * of_, w, l)) { continue; }
    let hv = normalize(w + v); let F = fres(dot(v, hv)); c += E * al / PI * (1. - F); if (sp && B.w > 0.) { let a2 = sq(ro * ro); let nh = max(dot(n, hv), 0.); let nv = max(dot(n, v), .05); let dd = nh * nh * (a2 - 1.) + 1.; let D = a2 / (PI * dd * dd); let k = ro * ro * .5; let G = 1. / ((nv * (1. - k) + k) * (co * (1. - k) + k) * 4.); c += min(E * D * G * F, vec3f(30.)); } } return c;
}
fn lit1(p: vec3f, n: vec3f, v: vec3f, al: vec3f, of_: f32) -> vec3f {      // the same for what is only seen by reflection: one lamp stands for all of them, the brighter the likelier
  var W = 0.; var q_ = vec3f(0.); var E_ = vec3f(0.); var wp = 1.;
  for (var i = 0u; i < u.nl; i++) { let A = u.li[i * 4u + 1u]; if (A.w <= 0.) { continue; } let B = u.li[i * 4u + 2u]; let x = r2() * 2. - 1.; let q = u.li[i * 4u].xyz + A.xyz * x.x + B.xyz * x.y; let d = q - p; let l2 = dot(d, d); let w = d / sqrt(l2); let co = dot(n, w); if (co <= 0.) { continue; } let nl = cross(A.xyz, B.xyz); let cc = u.li[i * 4u + 3u].w; let ca = dot(normalize(nl), w); let E = u.li[i * 4u + 3u].xyz * (4. * length(nl) * select(abs(ca), smoothstep(cc, mix(cc, 1., .35), ca), cc > 0.) / l2 * co); let m = E.x + E.y + E.z; if (m <= 0.) { continue; } W += m; if (r1() * W < m) { q_ = q; E_ = E; wp = m; } }
  if (W <= 0.) { return vec3f(0.); } let d = q_ - p; let l = length(d); let w = d / l; if (!free(p + n * of_, w, l)) { return vec3f(0.); } return E_ * al / PI * (1. - fres(dot(v, normalize(w + v)))) * (W / wp);
}
fn cosdir(n: vec3f) -> vec3f { let x = r2(); let a = 2. * PI * x.x; let r = sqrt(x.y); return basis(n) * vec3f(r * cos(a), r * sin(a), sqrt(1. - x.y)); }
fn radiance(ro0: vec3f, rd0: vec3f) -> vec3f {

//#ifdef FOLK
  fine = true;
//#endif
//#ifdef INK
  kfi = true;
//#endif
  let h = trace(ro0, rd0, u.zf.x);
//#ifdef FOLK
  fine = false;
//#endif
//#ifdef INK
  kfi = false;
//#endif
  tp = h.t; if (h.k == 0) { return env(ro0, rd0) * u.sky.w + u.bgc.xyz * (1. - u.sky.w); } let p = ro0 + rd0 * h.t; var n = h.n; let v = -rd0; if (dot(n, v) < .02) { n = normalize(n + v * (.02 - dot(n, v))); } let al = h.al; gN = vec4f(n, h.t); gA = vec4f(al, 1.); let ro = h.r; var c = lit(p, n, v, al, ro, true, h.o) + al * h.e; let am = u.sky.xyz * PI * .5;
  let F0 = fres(dot(v, n)); let pr = clamp(F0 / (F0 + max(al.x, max(al.y, al.z))), .28, .80); let am_ = am / PI; if (r1() < pr) {      // either what it mirrors, or what is thrown on it from round about
    let x = r2(); let a = ro * ro; let ct = sqrt((1. - x.y) / (1. + (a * a - 1.) * x.y)); let st = sqrt(max(1. - ct * ct, 0.)); let H = basis(n) * vec3f(st * cos(6.2831853 * x.x), st * sin(6.2831853 * x.x), ct); let R = reflect(rd0, H);
    if (dot(R, n) > 0.) { let F = fres(dot(v, H)); let g = trace(p + n * h.o, R, u.zf.y); var L: vec3f; if (g.k == 0) { L = env(p, R); } else { let q = p + R * g.t; L = lit1(q, g.n, -R, g.al, g.o) + (am_ + g.e) * g.al; } c += min(L, vec3f(40.)) * F / pr; } return c; }
  let w = cosdir(n); var b = am_ + u.bgc.xyz * u.bgc.w; if (u.bounce > 0.) { let g = trace(p + n * h.o, w, u.zf.y * .5); if (g.k > 0) { let q = p + w * g.t; b = (lit1(q, g.n, -w, g.al, g.o) + (am_ + g.e) * g.al) * u.bounce; } } else if (!free(p + n * h.o, w, .35)) { b *= .15; } return c + b * al / (1. - pr);
}
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) g: vec3u) {
  let R = vec2u(u.res); if (g.x >= R.x || g.y >= R.y) { return; } px = g.xy; var s = vec3f(0.); var sN = vec4f(0.); var sA = vec4f(0.);
  for (var i = 0u; i < u.ns; i++) { si = u.s0 + i; dm = 0u; let j = r2(); let q = ((vec2f(g.xy) + j) * 2. - u.res) / u.res.y * u.fov; let w = r1() * u.shut; let cx = mix(u.cx, u.cx1, w); let cy = mix(u.cy, u.cy1, w); let cz = normalize(mix(u.cz, u.cz1, w)); let qf = q * mix(1., u.fov1 / u.fov, w); var rd = normalize(cx * qf.x - cy * qf.y + cz); var ro = mix(u.ro, u.ro1, w);
    if (u.ap > 0.) { let l = r2(); let a = 2. * PI * l.x; let e = sqrt(l.y) * u.ap; let f = ro + rd * (mix(u.fd, u.fd1, w) / dot(rd, cz)); ro += cx * (cos(a) * e) + cy * (sin(a) * e); rd = normalize(f - ro); }
    tw = w; gN = vec4f(0.); gA = vec4f(0.); let L_ = min(max(radiance(ro, rd), vec3f(0.)), vec3f(24.)); sN += gN; sA += gA;
//#ifdef HAZE
    let ex_ = u.hz.x; let te = min(tp, u.hz.y); var add = vec3f(0.); { var nl_ = 0u; var pick = array<u32, 8>(0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u); for (var k = 0u; k < min(u.nl, 8u); k++) { if (u.li[k * 4u + 1u].w > .5) { pick[nl_] = k; nl_ += 1u; } } if (nl_ > 0u) { let k = pick[min(u32(r1() * f32(nl_)), nl_ - 1u)]; let A = u.li[k * 4u + 1u].xyz; let B = u.li[k * 4u + 2u].xyz; let x = r2() * 2. - 1.; let lp = u.li[k * 4u].xyz + A * x.x + B * x.y; let dl = dot(lp - ro, rd); let D = max(length(ro + rd * dl - lp), 1e-3); let ta = atan2(-dl, D); let tb = atan2(te - dl, D); let r = r1(); let tt = D * tan(mix(ta, tb, r)); let t = dl + tt; let pdf = D / ((tb - ta) * (D * D + tt * tt)); let q = ro + rd * t; let v = lp - q; let l2 = dot(v, v); let l = sqrt(l2); let wi = v / l; let nn = cross(A, B); let ar = 4. * length(nn); let ca = abs(dot(normalize(nn), wi)); let cc = u.li[k * 4u + 3u].w; let E = u.li[k * 4u + 3u].xyz * ar / l2 * select(ca, smoothstep(cc, mix(cc, 1., .35), ca), cc > 0.); if (t > 0. && t < te && max(E.x, E.y) > 1e-5 && free(q, wi, l)) { let g_ = u.hz.w; let co = dot(rd, -wi); let ph = (1. - g_ * g_) / (4. * PI * pow(1. + g_ * g_ + 2. * g_ * co, 1.5)); add = E * ph * ex_ * exp(-ex_ * (t + l) * u.hz.z) / pdf * f32(nl_); } } }
    s += L_ * exp(-ex_ * te * u.hz.z) + min(add, vec3f(12.)); }
//#else
    s += L_; }
//#endif
//#ifdef AUX
  { let k2 = 2u * (g.y * R.x + g.x); if (u.s0 == 0u) { aux[k2] = sN; aux[k2 + 1u] = sA; } else { aux[k2] += sN; aux[k2 + 1u] += sA; } }
//#endif
  let k = g.y * R.x + g.x; if (u.s0 == 0u) { acc[k] = vec4f(s, f32(u.ns)); } else { acc[k] += vec4f(s, f32(u.ns)); }
}
