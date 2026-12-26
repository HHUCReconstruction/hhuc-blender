"""Supply tangent frames on the exact triangulated FBX used by the UE importer.

Narrow return faces on long slabs can have coincident UV corners. Keep the
primary tile UV, positions, winding and split normals intact. Re-triangulation
would change some bevels, so use Blender's final per-corner FBX arrays.
"""
import numpy as np


def _length(x):
    return np.linalg.norm(x, axis=-1, keepdims=True)


def _frames(points, uv, normals):
    e1, e2 = points[:, 1] - points[:, 0], points[:, 2] - points[:, 0]
    a, b = uv[:, 1] - uv[:, 0], uv[:, 2] - uv[:, 0]
    det = a[:, :1] * b[:, 1:] - a[:, 1:] * b[:, :1]
    sign = np.where(det < 0, -1., 1.)
    t = (e1 * b[:, 1:] - e2 * a[:, 1:]) * sign
    # The longer geometric edge supplies the direction where no UV slope exists.
    longest = np.where(_length(e1) > _length(e2), e1, e2)
    t = np.where(abs(det) > 1.e-14, t, longest)
    face = np.cross(e1, e2)
    face = np.where(_length(face) > 1.e-15, face, (0., 0., 1.))
    n = np.where(_length(normals) > .5, normals, face[:, None, :])
    n /= _length(n)
    t = t[:, None, :] - n * (n * t[:, None, :]).sum(axis=2, keepdims=True)
    bad = _length(t)[..., 0] < 1.e-12
    if bad.any():
        axes = np.eye(3)[np.argmin(abs(n[bad]), axis=1)]
        t[bad] = np.cross(axes, n[bad])
    t /= _length(t)
    cross = sign[:, None, :] * np.cross(n, t)
    for vec in (t, cross):
        assert np.isfinite(vec).all() and np.min(_length(vec)) > .999
    return t, cross


def _write_copy(element, factory):
    """Keep typed properties and array precision when reserialising Blender FBX."""
    types = dict(B='bool', C='char', Y='int16', Z='int8', I='int32', L='int64',
                 F='float32', D='float64', R='bytes', S='string', i='int32_array',
                 l='int64_array', f='float32_array', d='float64_array',
                 b='bool_array', c='byte_array')
    dest = factory(element.id)
    for code, value in zip(element.props_type, element.props):
        getattr(dest, 'add_' + types[chr(code)])(value)
    dest.elems.extend(_write_copy(child, factory) for child in element.elems)
    return dest


def supply_frames(path):
    from io_scene_fbx import parse_fbx, encode_bin
    from io_scene_fbx.fbx_utils import elem_empty, elem_data_single_int32, elem_data_single_string
    root, version = parse_fbx.parse(str(path))

    def child(parent, name):
        return next(node for node in parent.elems if node.id == name)

    def array(parent, name):
        return np.asarray(child(parent, name).props[0])

    geom = child(child(root, b'Objects'), b'Geometry')
    assert not any(e.id == b'LayerElementTangent' for e in geom.elems)
    indices = array(geom, b'PolygonVertexIndex').reshape(-1, 3).copy()
    assert (indices[:, :2] >= 0).all() and (indices[:, 2] < 0).all()
    indices[:, 2] ^= -1
    points = array(geom, b'Vertices').reshape(-1, 3)
    tex = child(geom, b'LayerElementUV')
    norm = child(geom, b'LayerElementNormal')
    uv = array(tex, b'UV').reshape(-1, 2)
    uv_index = array(tex, b'UVIndex').reshape(-1, 3)
    normals = array(norm, b'Normals').reshape(-1, 3)
    # Blender can share a normal across every corner of a smooth vertex.
    # Expand only the lookup for _frames, preserving the original FBX layer.
    mapping = child(norm, b'MappingInformationType').props[0]
    ni = array(norm, b'NormalsIndex')
    if mapping == b'ByPolygonVertex':
        ni = ni.reshape(indices.shape)
    elif mapping in (b'ByVertice', b'ByVertex'):
        assert ni.size == len(points)
        ni = ni[indices]
    elif mapping == b'ByPolygon':
        ni = np.broadcast_to(ni.reshape(len(indices), 1), indices.shape)
    else:
        raise ValueError(f'Unsupported FBX normal mapping {mapping!r} in {path}')
    tangent = np.empty((len(indices), 3, 3), dtype=np.float64)
    bitangent = np.empty_like(tangent)
    for offset in range(0, len(indices), 65536):
        chunk = slice(offset, offset+65536)
        tangent[chunk], bitangent[chunk] = _frames(
            points[indices[chunk]], uv[uv_index[chunk]], normals[ni[chunk]])
    with encode_bin.FBXElem.enable_multithreading_cm():
        out = _write_copy(root, encode_bin.FBXElem)
        geo = child(child(out, b'Objects'), b'Geometry')
        layer = child(geo, b'Layer')
        for name, field, data in ((b'LayerElementTangent', b'Tangents', tangent),
                                  (b'LayerElementBinormal', b'Binormals', bitangent)):
            entry = elem_data_single_int32(geo, name, 0)
            elem_data_single_int32(entry, b'Version', 101)
            elem_data_single_string(entry, b'Name', child(tex, b'Name').props[0])
            elem_data_single_string(entry, b'MappingInformationType', b'ByPolygonVertex')
            elem_data_single_string(entry, b'ReferenceInformationType', b'Direct')
            elem_empty(entry, field).add_float64_array(data.ravel())
            ref = elem_empty(layer, b'LayerElement')
            elem_data_single_string(ref, b'Type', name)
            elem_data_single_int32(ref, b'TypedIndex', 0)
    temp = path.with_suffix('.basis.tmp')
    encode_bin.write(str(temp), out, version)
    temp.replace(path)
