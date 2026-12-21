component("east_palette")
for tag, c1, c2, r, fa, bum, mt in [
    (ice, "9bb3c2", "d2dce0", 0.52, 1.8, 0.0006, 0.16),
    (mid, "728d9f", "aec3ce", 0.6, 1.5, 0.001, 0.08),
    (cloud, "c6c7c6", "f6f4eb", 0.65, 3, 0.0009, 0.01),
    (ash, "aaa39a", "e3ddcf", 0.63, 3, 0.001, 0.0),
    (cream, "cbbdaa", "fff7e7", 0.35, 5, 0.0003, 0),
    (coal, "121619", "3c3939", 0.22, 6, 0.00016, 0.07),
    (floor0, "817d78", "cbc1ac", 0.64, 74, 0.0016, 0),
    (slate, "454646", "757a7f", 0.47, 4, 0.0006, 0.23),
    (sky, "43637d", "7fa1b9", 0.53, 3, 0.0008, 0.36),
    (metal, "b6b9b7", "e7e7e3", 0.39, 5, 0.0003, 0.41),
    (blue, "1e5285", "4b88b9", 0.265, 15, 0.00019, 0.4),
    (brass, "ad7324", "ffe399", 0.275, 21, 0.0002, 0.74),
]:
    p = shade(tag, c1, c2, r, fa, bum, mt)
    if tag in (blue, brass):
        p.inputs["Coat Weight"].default_value = 0.38
for n, c, r, mt in [
    (seam, "657077", 0.6, 0.2),
    (alu, "969c9a", 0.37, 0.65),
    (jade, "31494b", 0.38, 0.51),
    (shadow, "202328", 0.78, 0),
    ("门厅 · 蓝条", "136791", 0.33, 0.35),
    ("门厅 · 门毡", "9c1e24", 0.91, 0),
    ("门厅 · 胡桃木", "704532", 0.49, 0.0),
    ("门厅 · 椅背", "96232a", 0.31, 0.1),
    ("门厅 · 椅面", "242327", 0.39, 0),
    ("门厅 · 天花", "e0dfdb", 0.77, 0),
    (lampglass, "e6d7af", 0.28, 0.11),
    ("东区 · 背光", "eae5d2", 0.32, 0.02),
    ("东区 · 透光顶", "b6c1ba", 0.31, 0.21),
]:
    p = mat(n, c, r, mt)
    if n == "东区 · 背光":
        p.inputs["Emission Color"].default_value = rgb("f6f1dd")
        p.inputs["Emission Strength"].default_value = 3.6
for n, c, d, g, w, h, gap in [
    (pink, "aa9082", "d1baa6", "75615b", 0.8, 0.8, 0.004),
    (pave, "9a9994", "bebbad", "686866", 0.72, 0.72, 0.0036),
    (grid, "555254", "786d66", "595254", 0.5, 0.5, 0.003),
    ("东区 · 小砖", "9e9e98", "cdcbc2", "7b756e", 0.26, 0.13, 0.003),
    ("文体馆 · 墙砖", "adaea8", "cacbc7", "6a6a64", 0.64, 0.32, 0.006),
    ("卓越 · 米黄面砖", "c2b9a5", "decfb7", "aa9f89", 0.195, 0.06, 0.002),
    ("门厅 · 亮面", "d6c8b4", "f1e8d6", "999082", 0.985, 0.985, 0.0023),
    ("门厅 · 浅带", "dcdad6", "f8f7ee", "a5a19c", 0.985, 0.985, 0.0021),
]:
    tile(n, c, d, g, w, h, gap)
    if n.startswith("门厅"):
        M[n].node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.16
component("glazing")
glazing(clear9, "f8fdfb", 0.009, 0.035)
glazing(curtain9, "bfd4d0", 0.103, 0.064)
glazing(tinted, "7aaca8", 0.15, 0.069)
for i, c in enumerate(["203033", "253135", "33414a", "263037", "3a4649", "1a292e", "283f46", "435359"]):
    p = mat("外窗" + str(i), c, R(0.07, 0.146), 0.39)
    p.inputs["Coat Weight"].default_value = 0.46
    p.inputs["Coat Roughness"].default_value = 0.065
for i, c in enumerate(["867f70", "696762", "87867d", "b0ada1", "b0a997", "67665e"]):
    shade("帘" + str(i), c, "c6c2b4", 0.89, 16, 0.0006)
component("photo_material")
for nm, f, st in [
    ("厚德 · 五联画", "art", 0.07),
    ("厚德 · 时钟屏", "clockpanel", 0.287),
    ("厚德 · 易拉宝", "poster", 0.09),
    ("文体馆 · 浮雕图案", "relief", 0.015),
    ("厚德 · 石面实拍", "stones", 0),
]:
    photo(nm, f, st)
component("facade")
center_sign = False
keep_fine_strokes = False
sign_source = "花树旁金字原照轮廓"
component("lettering")
component("site_furniture")
