// keeps a picture for later
@bind var a: texture_2d<f32>;
@bind var o: texture_storage_2d<{{FMT}}, write>;
@compute @workgroup_size(8, 8) fn main(@builtin(global_invocation_id) g: vec3u) { textureStore(o, g.xy, textureLoad(a, vec2i(g.xy), 0)); }
