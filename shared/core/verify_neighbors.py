bpy.context.view_layer.update()
kept = {k: entry for k, entry in keep.items() if k not in changed}
for key, (typ, dat, values, num) in kept.items():
    ob = s.objects[key]
    fp = fingerprint(ob)
    assert (
        fp[:2] == [typ, dat]
        and fp[-1] == num
        and max(abs(a - b) for a, b in zip(values, fp[2])) < tolerance
    ), key
print("Preserved", len(kept), len(changed), flush=True)
