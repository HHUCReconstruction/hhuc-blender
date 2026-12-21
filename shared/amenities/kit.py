component("facade_tools")
center_sign = True
keep_fine_strokes = True
sign_source = "河苑餐厅原照提取轮廓"
component("lettering")
component("site_furniture")
component("site_palette")
for n, u, v, r, j, h, m in [
    (yellow, "c5a93d", "ffe985", 0.7, 1.4, 0.0015, 0),
    (foot, "6d7182", "92949b", 0.72, 3, 0.001, 0),
    (navy, "181646", "292466", 0.31, 7, 0.00025, 0.53),
    (signblue, "202171", "4f60bd", 0.27, 4, 0.00021, 0.4),
    (black, "1a1918", "393a37", 0.44, 1, 0.0004, 0.31),
    (wal, "e1dfdb", "fcfaf4", 0.82, 7, 0.0007, 0),
    (roofc, "363535", "706a61", 0.67, 10, 0.002, 0),
    (oldw, "a9a69e", "e5e1d7", 0.75, 2, 0.002, 0),
    (char, "757881", "b5b8bc", 0.69, 1, 0.001, 0),
    (lime, "d2cab8", "fffdf5", 0.9, 3, 0.002, 0),
    (wood, "3e2321", "6f3e2d", 0.32, 14, 0.0004, 0.02),
    (rwood, "5a2d2a", "8c5a46", 0.49, 18, 0.0007, 0.02),
    (ochre, "bd9967", "f4dfac", 0.57, 4, 0.0008, 0),
    (red0, "3d1311", "691723", 0.8, 32, 0.0016, 0),
    (chair0, "1d2026", "444851", 0.82, 28, 0.0014, 0),
    (chairb, "162037", "374968", 0.82, 24, 0.0014, 0),
    (cloth, "cdc1a6", "fcf3e2", 0.76, 2, 0.0007, 0),
    (tin, "387da7", "66b8da", 0.51, 4, 0.0007, 0.25),
    (roofr, "915942", "cc907c", 0.66, 2, 0.003, 0.16),
]:
    p = shade(n, u, v, r, j, h, m)
    if n in (signblue, navy):
        p.inputs["Coat Weight"].default_value = 0.45
    if n == cloth:
        q = node("BsdfTranslucent", -95, -600)
        q.inputs[0].default_value = rgb("fdf3dd")
        mm = node("MixShader", 145, -250)
        mm.inputs[0].default_value = 0.33
        link(p.outputs[0], mm.inputs[1])
        link(q.outputs[0], mm.inputs[2])
        link(mm.outputs[0], N.get("Material Output").inputs[0])
for n, c, r, m in [
    (seat, "6ebcb5", 0.34, 0.13),
    (nseat, "244a95", 0.31, 0.16),
    (fl, "eeeae2", 0.32, 0.04),
    (inkblue, "293351", 0.35, 0.25),
    (steel0, "4d5959", 0.4, 0.7),
    (lamp10, "fbfaf0", 0.33, 0),
    ("厅 · 金线灯", "ffe2b3", 0.35, 0),
    ("海苑 · 湖蓝字", "73b1cd", 0.29, 0.36),
    ("海苑 · 陶板", "7b4536", 0.72, 0.07),
    ("河苑 · 蓝檐", "335e87", 0.47, 0.27),
    ("礼堂 · 台口木饰", "906748", 0.47, 0.06),
]:
    p = mat(n, c, r, m)
    if n in (lamp10, "厅 · 金线灯"):
        p.inputs["Emission Color"].default_value = rgb(c)
        p.inputs["Emission Strength"].default_value = 6 if n == lamp10 else 4
tile(tea, "cfc1a8", "e8dbc7", "b2a38f", 0.213, 0.068, 0.0027)
tile("水廊 · 深灰石板", "6a6a66", "98938a", "4c4b48", 0.88, 0.47, 0.003)
tile("河苑 · 灰色立柱", "83878f", "b4b2ad", "4b4947", 0.73, 0.58, 0.006)
glazing(em, "65a7af", 0.194, 0.041)
glazing("海苑 · 连窗", "c4d1cd", 0.064, 0.056)
for k in [
    "ink0",
    "ink1",
    "ink2",
    "ink3",
    "painting0",
    "painting1",
    "painting2",
    "work0",
    "work1",
    "work2",
    "plaque",
    "door",
    "board",
    "notice",
    "exit",
    "red",
    "red2",
    "entryband",
] + ["menu" + str(i) for i in range(6)]:
    photo("实拍 · " + k, k, 0.31 if "menu" in k else 0.09 if k[:3] in ["ink", "pai", "wor"] else 0.015)
component("street_parts")
