letters = json.loads(rd(D / "proof/glyphs.json"))
font9 = bpy.data.fonts.load(os.environ["HHUC_FONT_ZH"])


def sign9(txt, x, y, z, w, h, pitch, m=blue, dep=0.136, orig=False):
    for j, ch in enumerate(txt):
        nm = txt + " · 立体字 " + ch
        cu = bpy.data.curves.new(nm, "CURVE" if orig else "FONT")
        cu.dimensions = "2D"
        cu.fill_mode = "BOTH"
        cu.resolution_u = 8
        if orig:
            for pts in letters["P"][j]:
                if (
                    len(pts) < 3
                    if keep_fine_strokes
                    else (max(a for a, b in pts) - min(a for a, b in pts)) < 0.065
                ):
                    continue
                sp = cu.splines.new("POLY")
                sp.points.add(len(pts) - 1)
                for pt, (a, b) in zip(sp.points, pts):
                    pt.co = (a - 0.5, 0.5 - b, 0, 1)
                sp.use_cyclic_u = True
        else:
            cu.font = font9
            cu.body = ch
            cu.align_x = "CENTER"
            cu.align_y = "CENTER"
            cu.offset = 0.009
        cu.extrude = 0.05
        cu.bevel_depth = 0.0026
        cu.bevel_resolution = 2
        cu.materials.append(M[m])
        ob = bpy.data.objects.new(nm, cu)
        collection.objects.link(ob)
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.curves.remove(cu, do_unlink=True)
        ob = bpy.data.objects.new(nm, me)
        collection.objects.link(ob)
        xyz = np.empty((len(me.vertices), 3), "f")
        me.vertices.foreach_get("co", xyz.ravel())
        a = xyz.min(0)
        b = xyz.max(0)
        xyz = (xyz - (a + b) * 0.5) / (b - a) * [w, h, dep]
        me.vertices.foreach_set("co", xyz.astype("f").ravel())
        me.update()
        ob.matrix_world = (
            T
            @ pose(x + (j - ((len(txt) - 1) / 2 if center_sign else 1)) * pitch, y, z + h / 2)
            @ Matrix.Rotation(pi / 2, 4, "X")
        )
        ob["笔形来源"] = sign_source if orig else "按照片近似，黑体转实体"
        ob["厚度"] = dep
