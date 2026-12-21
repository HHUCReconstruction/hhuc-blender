def photo(n, f, strength=0):
    p = mat(n, "9a9076", 0.53)
    q = node("TexImage", -570, 275)
    q.image = bpy.data.images.load(str(D / "refs" / (f + ".jpg")), check_existing=True)
    link(q.outputs[0], p.inputs[0])
    if strength:
        link(q.outputs[0], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = strength
