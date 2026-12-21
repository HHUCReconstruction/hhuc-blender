component("path_samples")


def omit14(o):
    changed.append(o.name)
    bpy.data.objects.remove(o, do_unlink=True)
