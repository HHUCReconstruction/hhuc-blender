"""Leaf cohorts for the eastern double row, including the three original crowns."""
import bpy

# Spring opening, start of yellowing, last leaf, spring and autumn sRGB.
# The film shows mixtures within the row. Exact timing per pigment is inferred.
PLANE_PHASES = (
    (.206, 2.195, 2.455, "789437", "ad8432"),
    (.041, 1.970, 2.734, "a0b742", "e7b73b"),
    (.098, 2.051, 2.638, "8ca832", "d6a12e"),
    (.159, 2.135, 2.570, "78962c", "c8a038"),
    (.127, 1.944, 2.797, "a6bc45", "d48524"),
    (.084, 2.113, 2.510, "90aa37", "c79736"),
    (.025, 1.927, 2.703, "b6c74b", "efc54a"),
    (.184, 2.026, 2.661, "789837", "dca02d"),
)


def plane_driver(socket, expression):
    driver = socket.driver_add("default_value").driver
    var = driver.variables.new()
    var.name = "s"
    var.type = "SINGLE_PROP"
    var.targets[0].id = bpy.data.objects["HHUC · 环境控制"]
    var.targets[0].data_path = '["季节"]'
    driver.expression = expression


def plane_pigment(index, source):
    from mathutils import Color
    _, turn, _, green, yellow = PLANE_PHASES[index]
    def linear(code):
        return tuple(Color(tuple(v/255 for v in bytes.fromhex(code))).from_srgb_to_scene_linear())
    mat = source.copy()
    mat.name = "若水路 · 梧桐叶色 %02d" % index
    mat["plane_phase"] = index
    mat["plane_spring"] = linear(green)
    mat["plane_autumn"] = linear(yellow)
    nt = mat.node_tree
    # Preserve summer pigment, texture and transmission on both faces.
    for kind, field, y in (("BSDF_PRINCIPLED", "Base Color", 340), ("BSDF_TRANSLUCENT", "Color", -180)):
        surface = next(n for n in nt.nodes if n.type == kind)
        dest = surface.inputs[field]
        original = dest.links[0].from_socket
        for i, (tag, expression) in enumerate((
            ("plane_spring", "max(0,min(1,(0.60-s)*2.65))"),
            ("plane_autumn", f"max(0,min(1,(s-{turn})*3.52))"),
        )):
            mix = nt.nodes.new("ShaderNodeMixRGB")
            mix.label = tag
            mix.location = (-490+210*i, y)
            nt.links.new(original, mix.inputs[1])
            mix.inputs[2].default_value = (*mat[tag],1.)
            plane_driver(mix.inputs[0], expression)
            original = mix.outputs[0]
        nt.links.new(original, dest)
    return mat


def plane_visibility():
    # Filter the prototypes before instancing. Transparent surfaces would
    # exhaust the ray depth in winter and leave black, leaf-shaped shadows.
    graph = bpy.data.node_groups.new("若水路 · 展叶与落叶", "GeometryNodeTree")
    graph["plane_visibility"] = True
    for direction in ("INPUT","OUTPUT"):
        graph.interface.new_socket(name="Geometry", in_out=direction, socket_type="NodeSocketGeometry")
    def node(kind, x, y):
        n = graph.nodes.new(kind)
        n.location = (x,y)
        return n
    link = graph.links.new
    season = node("ShaderNodeValue", -680, 0)
    plane_driver(season.outputs[0], "s")
    mask = node("FunctionNodeBooleanMath", -50, 100)
    mask.operation = "OR"
    for k, (name, op) in enumerate((("plane_bud","LESS_THAN"),("plane_drop","GREATER_THAN"))):
        attr = node("GeometryNodeInputNamedAttribute", -680, 250-440*k)
        attr.data_type = "FLOAT"
        attr.inputs["Name"].default_value = name
        compare = node("FunctionNodeCompare", -340, 190-300*k)
        compare.data_type = "FLOAT"
        compare.operation = op
        link(season.outputs[0],compare.inputs[0])
        link(attr.outputs["Attribute"],compare.inputs[1])
        link(compare.outputs[0],mask.inputs[k])
    delete = node("GeometryNodeDeleteGeometry", 170, 360)
    delete.domain = "FACE"
    link(node("NodeGroupInput", -100, 400).outputs[0],delete.inputs["Geometry"])
    link(mask.outputs[0],delete.inputs["Selection"])
    link(delete.outputs[0],node("NodeGroupOutput", 410, 360).inputs[0])
    return graph


def bind_plane_seasons():
    import numpy as np
    # Western broadleaf trees use the original paint. Do not edit it in place.
    pigments = {f"行道 · 盛夏叶色 {i:02d}": plane_pigment(i,bpy.data.materials[f"行道 · 盛夏叶色 {i:02d}"])
                for i in range(len(PLANE_PHASES))}
    graph = plane_visibility()
    for pool in ("若水路 · 二球悬铃木 五月枝叶", "若水路 · 掌状叶 枝叶库", "若水路 · 掌状叶 预览库"):
        entries = bpy.data.collections[pool].objects
        assert len(entries) == 8
        for ob in entries:
            mesh = ob.data
            assert mesh.users == 1 and not ob.modifiers
            intervals = []
            for slot, paint in enumerate(mesh.materials):
                if paint.name in pigments:
                    mat = pigments[paint.name]
                    mesh.materials[slot] = mat
                    start, _, end, _, _ = PLANE_PHASES[mat["plane_phase"]]
                    intervals.append((start, end))
                else:
                    intervals.append((-1,5))  # bare twigs survive the full cycle
            ids = np.empty(len(mesh.polygons),dtype=np.int32)
            mesh.polygons.foreach_get("material_index",ids)
            for i, name in enumerate(("plane_bud","plane_drop")):
                attr = mesh.attributes.new(name,"FLOAT","FACE")
                attr.data.foreach_set("value",np.array(intervals,dtype=np.float32)[ids,i].copy())
            ob.modifiers.new(graph.name,"NODES").node_group = graph


bind_plane_seasons()
