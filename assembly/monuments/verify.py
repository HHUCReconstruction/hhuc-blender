bpy.context.view_layer.update()
kept = {k: entry for k, entry in keep.items() if k not in greens}


def verify(kept):
    for key, (typ, dat, values, num) in kept.items():
        ob = s.objects[key]
        assert ob.type == typ and (ob.data.name if ob.data else "") == dat, (key, dat)
        assert (
            max(abs(a - b) for a, b in zip(values, [float(q) for row in ob.matrix_world for q in row]))
            < 0.000025
        ), key
        if typ == "MESH":
            assert len(ob.data.vertices) == num


verify(kept)
print("Preserved", len(kept), flush=True)
