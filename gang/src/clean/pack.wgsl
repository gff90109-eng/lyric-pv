// Three planar HALF3 images padded to 8 bytes/pixel. All use show.wgsl's
// top-left origin, primary ray jitter, lens sample and shutter time.
struct Config { res: vec2u, keep: f32 };
@bind var<uniform> cfg: Config;
@bind var<storage, read> radiance: array<vec4f>;
//#ifdef FINISH
@bind var<storage, read> filtered: array<vec2u>;
@bind var<storage, read_write> result: array<vec4f>;
@bind var<storage, read> guides: array<vec4f>;
fn light(i: u32) -> vec3f {
    let v = filtered[i];
    return max(vec3f(0.), vec3f(unpack2x16float(v.x), unpack2x16float(v.y).x));
}
fn intensity(col: vec3f) -> f32 {
    let l = dot(col, vec3f(.25, .65, .1));
    return sqrt(l / (.18 + l));
}
// Recover narrow specular ridges on continuous surfaces. Estimate contrast
// from the clean image, so noise in a flat patch cannot trigger restoration.
fn restore(pos: vec2u, i: u32, raw: vec3f, rgb: vec3f, w: f32) -> vec3f {
    let surface = guides[2u*i] * w;
    let dirs = array<vec2i,4>(vec2i(1,0), vec2i(-1,0), vec2i(0,1), vec2i(0,-1));
    var lo = intensity(rgb);
    var hi = lo;
    var depth = 0.;
    var confidence = length(surface.xyz);
    for (var k = 0; k < 4; k++) {
        let p = vec2u(clamp(vec2i(pos) + dirs[k], vec2i(0), vec2i(cfg.res)-1));
        let j = p.y * cfg.res.x + p.x;
        let l = intensity(light(j));
        lo = min(lo, l);
        hi = max(hi, l);
        let n = guides[2u*j] * w;
        depth = max(depth, abs(n.w - surface.w));
        confidence = min(confidence, length(n.xyz));
    }
    let stable = smoothstep(.68, .94, confidence) *
                 (1. - smoothstep(.008, .04, depth / max(surface.w, .001)));
    let contrast = smoothstep(.018, .18, hi-lo);
    let limit = .05 + .8*(hi-lo);
    let strength = (.10 + .35*stable) * contrast;
    // Bound isolated outliers and blend in a compressed domain.
    let d = clamp(sqrt(raw) - sqrt(rgb), -vec3f(limit), vec3f(limit));
    let v = sqrt(rgb) + strength*d;
    return v*v;
}
//#else
@bind var<storage, read> guides: array<vec4f>;
@bind var<storage, read_write> planes: array<vec2u>;
fn encode(v: vec3f) -> vec2u {
    return vec2u(pack2x16float(v.xy), pack2x16float(vec2f(v.z, 1.)));
}
//#endif
@compute @workgroup_size(16, 16) fn main(@builtin(global_invocation_id) id: vec3u) {
    if (any(id.xy >= cfg.res)) { return; }
    let i = id.x + cfg.res.x * id.y;
    let a = radiance[i];
    let weight = 1. / max(1., a.w);
    let color = max(a.xyz * weight, vec3f(0.));
//#ifdef FINISH
    let rgb = restore(id.xy, i, color, light(i), weight);
    result[i] = vec4f(mix(max(rgb, vec3f(0.)), color, cfg.keep), 1.);
//#else
    let n = cfg.res.x * cfg.res.y;
    // Misses contribute zero. Keep the AA coverage and length of the
    // averaged world-space shading normal, including the sign of each axis.
    planes[i] = encode(color);
    planes[n + i] = encode(saturate(guides[2u * i + 1u].xyz * weight));
    planes[2u * n + i] = encode(clamp(guides[2u * i].xyz * weight, vec3f(-1.), vec3f(1.)));
//#endif
}
