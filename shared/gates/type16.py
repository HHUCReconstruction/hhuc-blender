import json

basefont = bpy.data.fonts.load(os.environ["HHUC_FONT_EN"])
component("official_letters")


def title16(gate, xf, pitch, height, thick0):
    for i, (c, idx) in enumerate(zip("河海大学", [[0, 1], [2, 3, 4], [7, 6], [5]])):
        pts = [q for j in idx for q in vec[j]]
        v = np.concatenate(pts)
        zb = v[:, 1].min()
        zt = v[:, 1].max()
        ofs = (35.9 - (zb + zt) * 0.5) * height / 55.41
        ob = glyph16(
            gate + " · 官网页眉原字 " + c,
            xf @ pose((i - 1.5) * pitch, 0, ofs),
            pts,
            (zt - zb) * height / 55.41,
            thick0,
            min(0.0035, height * 0.0023),
        )
        ob["字形出处"] = websrc
        ob["SVG 路径"] = ", ".join("路径_" + str(40210 + j) for j in idx)
        ob["源文件 SHA256"] = sha16
        ob["题字"] = c
        ob["字壳厚度 m"] = thick0


def roman16(x, y, z, width, h):
    txt = "HOHAI UNIVERSITY"
    lens = [
        0.82,
        0.79,
        0.81,
        0.776,
        0.404,
        0.623,
        0.773,
        0.798,
        0.399,
        0.784,
        0.687,
        0.785,
        0.62,
        0.399,
        0.688,
        0.768,
    ]
    pitch = 0.125
    u = width / (sum(lens) + pitch * (len(txt) - 1))
    t = x - width / 2
    for j, c in enumerate(txt):
        w = u * lens[j]
        if c != " ":
            glyph16(
                "东门 · 英文字壳 %02d %s" % (j + 1, c),
                T @ pose(t + w / 2, y, z),
                None,
                h,
                0.054,
                0.00145,
                gold16,
                c,
                w,
            )
        t += w + pitch * u
