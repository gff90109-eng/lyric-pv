// the painting itself begins to heave. what is painted on it rides along, and where a wave stands up the paint turns white
//#include common.wgsl
struct P { win: vec4f, src: vec4f, fig: vec4f, bowl: vec4f, heave: vec4f, fc: vec2f, t: f32, sc: f32, amp: f32, foam: f32, turn: f32, chop: f32, flip: f32, mask: f32, fold: f32, seed: f32, gx: f32, yel: f32, calm: vec4f, S: array<vec4f, 1> };
// win: what is made, src: what the old picture covers; sc: how big the sea is; bowl: about where, from how far on, how steep it goes up; heave: a ring of water that runs out: where, how far it has come, how high; mask: only inside his mouth; calm: a quiet place (x, z, r, how quiet)
@bind var<uniform> u: P;
@bind var sL: sampler;
@bind var aC: texture_2d<f32>;
@bind var aR: texture_2d<f32>;
@bind var tF: texture_2d<f32>;
@bind var oC: texture_storage_2d<rgba16float, write>;
@bind var oR: texture_storage_2d<rgba32float, write>;
const FH = .42;
fn vn2(p: vec2f, s: f32) -> f32 { let i = floor(p); let f = p - i; let w = f * f * (3. - 2. * f); let k = vec2i(i); let q = u32(i32(s) + 4096); return mix(mix(hi2(k, q).x, hi2(k + vec2i(1, 0), q).x, w.x), mix(hi2(k + vec2i(0, 1), q).x, hi2(k + vec2i(1, 1), q).x, w.x), w.y); }
fn fold(x: vec2f) -> vec2f { let y = (x + 1.) / 4.; return 1. - abs(4. * fract(y) - 2.); }
struct W { h: f32, d: vec2f, c: f32, s: vec2f };      // how high, how far things are carried along, how much of a crest, along it and across it
fn train(p: vec2f, a: f32, l: f32, am: f32, wa: f32, s: f32) -> W {
  var o: W; let d = vec2f(sin(a), cos(a)); let n = vec2f(d.y, -d.x); let v = 1.05 * sqrt(l); let q = p - d * v * .45 * u.t; let bend = (gn2(p / (l * 1.9) + vec2f(s, .13 * u.t), u32(s)) * 1.35 + gn2(p / (l * .75) + vec2f(-s, .2 * u.t), u32(s) + 7u) * .42) * wa; let f = 6.2831853 * (dot(p, d) - v * u.t) / l + bend * 2.;
  let g = sat(.62 + 1.05 * gn2(q / (l * 1.6) + s * 3.1, u32(s) + 3u)); let x = abs(sin(f * .5)); let k = 1. - sqrt(x * x + .0016); let lean = .5 + .5 * sin(f - .9); o.h = am * (.35 + .65 * g) * (1.75 * pow(k, 1.25) - .62); o.d = d * (-sin(f)) * am * .75 * (.35 + .65 * g); let side = sin(f); o.c = pow(k, 1.6) * g * (.75 + .25 * side); o.s = vec2f(dot(p, n), sin(f * .5) * sign(cos(f * .5)) * l); return o;
}
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) gi: vec3u) {
  let n = vec2f(textureDimensions(oC)); let k = vec2i(gi.xy); if (f32(k.x) >= n.x || f32(k.y) >= n.y) { return; } let w = u.win.xy + ((vec2f(gi.xy) + .5) / n * 2. - 1.) * u.win.zw; let tx = 2. * u.win.z / n.x;
  var on = 1.; if (u.mask > .5) { let d = rot2(-u.fig.w) * (w - u.fig.xy) / u.fig.z; let p = vec2f(d.x * u.flip, -d.y); let q = vec2f(p.x - u.fc.x + FH, u.fc.y + FH - p.y) / (2. * FH); on = 0.; if (all(abs(q - .5) < vec2f(.495))) { let F = textureSampleLevel(tF, sL, q, 0.); on = smoothstep(.0, .035, F.x) * smoothstep(.002, -.010, F.y); } }
  let p = w / u.sc; let a = u.turn; var W1 = train(p, a, 2.9, .30, 1., 11.); let W2 = train(p + 7., a + .75, 1.75, .13, 1., 23.); let W3 = train(p - 3., a - .55, .88, .055 * u.chop, .9, 37.); let W4 = train(p + 1.7, a + .25, .43, .022 * u.chop, .8, 53.); let W5 = train(p + 5.7, a - 1.1, .27, .012 * u.chop, .8, 67.);
  var am = u.amp * on; if (u.calm.z > 0.) { am *= 1. - u.calm.w * smoothstep(u.calm.z, u.calm.z * .3, length(w - u.calm.xy)); }
  var h = (W1.h + W2.h + W3.h + W4.h + W5.h) * am * u.sc; let D = (W1.d + W2.d + W3.d * .8 + W4.d * .6) * am * u.sc; var cr = max(W1.c, max(W2.c * .80, W3.c * .62)) ;
  if (u.heave.w != 0.) { let r = length(w - u.heave.xy) - u.heave.z; let ri = exp(-sq(r / (.42 * u.sc))); h += u.heave.w * ri; cr = max(cr, ri * sat(u.heave.w * 2.2) * .92); }
  var far = 0.; if (u.bowl.w > 0.) { let r = max(length((w - u.bowl.xy) * vec2f(.80, 1.)) - u.bowl.z, 0.); far = u.bowl.w * r * r / (1. + .16 * r); }
  // what lies there, carried along
  let q0 = (w - D - u.src.xy) / u.src.zw; let q1 = select(q0, fold(q0), u.fold > .5 || max(abs(q0.x), abs(q0.y)) > 1.) * .5 + .5; var c = textureSampleLevel(aC, sL, q1, 0.); let z = textureSampleLevel(aR, sL, q1, 0.).x;
  // the crest breaks: white, torn by the bristles across it
  let ma = p - D / u.sc; let s1 = vn2(vec2f(ma.x * 21., ma.y * 2.6) + 40., 71.); let s2 = vn2(vec2f(ma.x * 55., ma.y * 5.) + 40., 73.); let s3 = vn2(ma * 3.1 + vec2f(.0, u.t * .4), 75.); let s4 = vn2(ma * 9.5, 77.); let tear = .46 * s1 + .22 * s2 + .22 * s3 + .10 * s4; let x = cr * (.80 + .20 * am / max(u.amp, 1e-3)) * u.foam - .34 - .62 * tear; let aa = max(.022, tx / u.sc * 3.); var m = smoothstep(-aa, aa, x) * on;
  let thick = (.010 + .040 * sat(x * 4.)) * (.5 + .9 * s1) * u.sc * .9; h += thick * m; var col = vec3f(1., 0., 0.); if (u.yel > 0.) { col = mix(col, vec3f(0., 1., 0.), step(1. - u.yel, vn2(ma * vec2f(5., 1.1) + 9., 79.) * .7 + s1 * .3)); } let was = c.xyz; c = vec4f(mix(c.xyz, col, m * (1. - max(was.x, max(was.y, was.z)) * .0)), c.w);
  // furrows of the big brush, bent with the water
  let f1 = vn2(vec2f(ma.y * 46. + 6. * W1.h, ma.x * .5), 81.) - .5; let f2 = vn2(vec2f(ma.y * 118. + 9. * W1.h, ma.x * .9), 83.) - .5; let fine = smoothstep(.35, .12, tx / u.sc * 46.); h += (.012 * f1 + .006 * f2) * u.gx * u.sc * fine * (1. - .5 * m) * on;
  textureStore(oC, k, c); textureStore(oR, k, vec4f(z + h + far, far, m, 0.));
}
