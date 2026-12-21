T = EE


# The photo taken from inside the campus shows a short bilingual fascia on the back. Keep the long fascia facing the drive.
def embossed18(name, xf, material, font, txt, width, height):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = txt
    cu.font = font
    cu.extrude = 0.01
    cu.bevel_depth = 0.001
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    temp = bpy.data.objects.new(name, cu)
    collection.objects.link(temp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(temp.evaluated_get(dg), depsgraph=dg)
    bpy.data.objects.remove(temp, do_unlink=True)
    bpy.data.curves.remove(cu)
    pts = np.array([v.co[:] for v in me.vertices])
    mi = pts.min(0)
    ma = pts.max(0)
    pts = ((pts - (mi + ma) / 2) / (ma - mi)) * [width, height, 0.014]
    me.vertices.foreach_set("co", np.array(pts, dtype="f").ravel())
    me.update()
    me.materials.append(M[material])
    ob = bpy.data.objects.new(name, me)
    collection.objects.link(ob)
    ob.matrix_world = xf @ Matrix.Rotation(pi / 2, 4, "X")
    ob["题面"] = txt
    return ob


font18 = bpy.data.fonts.load(os.environ["HHUC_FONT_ZH"], check_existing=True)
yf0 = EE @ pose(12.535, 4.441, 3.951, pi / 2)
embossed18(
    "东门 · 校内一侧公安字样", yf0 @ pose(-0.985, -0.004, 0), white, font18, "公 安", 0.884, 0.282
)
embossed18(
    "东门 · 校内一侧英文字样", yf0 @ pose(0.775, -0.004, 0), white, font18, "POLICE", 1.839, 0.263
)
for label, xf, ww in [
    ("校内", EE @ pose(8.76, 6.698, 3.954, pi), 5.992),
    ("车道", EE @ pose(5.022, 3.818, 3.954, -pi / 2), 4.915),
]:
    embossed18(
        "东门 · " + label + "警务室蓝檐题名",
        xf @ pose(0, -0.004, 0),
        white,
        font18,
        "常州市公安局河海大学警务室",
        ww,
        0.286,
    )
for side, xf in [
    ("临街", EE @ pose(4.509, -0.097, 3.288)),
    ("校内", EE @ pose(4.509, 0.242, 3.288, pi)),
]:
    T = xf
    box(0, 0, -0.001, 0.563, 0.008, 0.391, bblue)
    embossed18(
        "东门 · " + side + "灯箱公安", xf @ pose(0, -0.01, 0.272), white, font18, "公 安", 0.356, 0.116
    )
    embossed18(
        "东门 · " + side + "灯箱英文", xf @ pose(0, -0.01, 0.109), white, font18, "POLICE", 0.446, 0.094
    )
T = EE
# Letter faces reproduce the two large lines which can be read on both address photos. The fine bottom imprint stays photographic.
blueAddr = gr("东门 · 门牌蓝色搪瓷", "15477c", "235793", 17, 0.31, 0.00028, 0.24)
box(6.181, -0.172, 2.166, 0.585, 0.009, 0.235, blueAddr)
embossed18("东门 · 晋陵北路", EE @ pose(6.181, -0.181, 2.342), white, font18, "晋陵北路", 0.338, 0.08)
embossed18("东门 · 200 号", EE @ pose(6.181, -0.181, 2.234), white, font18, "200", 0.161, 0.075)
back18 = gr("东门 · 警校联动标牌", "14203b", "1f3965", 2.735, 0.413, 0.00037, 0.161)
T = EE @ pose(6.086, 4.928, 0, pi)
box(0, -0.003, 1.145, 0.916, 0.009, 1.181, back18)
for line0, h0 in [("警校联动", 2.131), ("共创平安", 1.775)]:
    embossed18("东门 · " + line0, T @ pose(0, -0.012, h0), white, font18, line0, 0.804, 0.211)
# Fine ridges, stains and an inspection cover keep the faded box junction from reading as a fresh sheet.
T = EE
rr = "东门 · 磨旧沥青"
p = mat(rr, "665e55", 0.84)
v = node("TexCoord", -1600, 11).outputs["Object"]
aa = noise(v, 0.824, -1180, 476, 5)
grainA = noise(v, 81, -1280, -193, 4)
grainB = noise(v, 276, -1146, -484, 2)
tone = ramp(aa, "58534f", "9c9285", -781, 434, 0.21, 0.777)
dot = ramp(grainA, "3b3633", "ffffff", -808, 98, 0.308, 0.543)
pin = ramp(grainB, "797774", "ffffff", -751, -185, 0.316, 0.6)
mid = ramp(noise(v, 22.7, -1300, 699, 3), "514940", "ffffff", -800, 704, 0.252, 0.501)
link(mult(mult(mult(tone, dot, 0.72, -558, 288), pin, 0.564), mid, 0.514, -264, 401), p.inputs[0])
gn = bump(p, grainA, 0.0057, 0.78)
bump(p, grainB, 0.0022, 0.675, gn)
box(0.63, -10.38, 0.068, 36.627, 16.671, 0.0206, rr)
for x, y in [(-7.031, -11.823), (12.798, -13.568)]:
    cyl(x, y, 0.087, 0.422, 0.009, ss18, 64)
    cyl(x, y, 0.092, 0.387, 0.011, burn, 64)
    cyl(x, y, 0.101, 0.355, 0.006, slate, 64)
    for j in range(19):
        xx = (j - 9) * 0.037
        d = sqrt(0.344**2 - xx**2)
        box(x + xx, y, 0.106, 0.011, 2 * d, 0.004, ss18)
        box(x, y + xx, 0.107, 2 * d, 0.011, 0.004, burn)
for j in range(3):
    box(1.184, -0.18 - 0.076 * j, 0.087, 7.13, 0.024, 0.014, slate)
for k in [-1, 1]:
    x = 1.265 * k
    box(x, 4.732, 0.092, 0.584, 0.616, 0.031, slate)
    for j in range(6):
        box(x, 4.513 + j * 0.087, 0.124, 0.5, 0.019, 0.009, bstr)
# Two curb joints in the foreground, with asphalt showing between panels.
for x in [-13.201, 6.301]:
    for j in range(13):
        box(x, -17.862 + 1.287 * j, 0.087, 0.017, 1.221, 0.002, ss18)
for x in [-13.538, 4.873]:
    y = -10.33
    for j in range(25):
        xx = x + R(-0.126, 0.132)
        yy = y + R(-0.25, 0.07)
        line9((x, y), (xx, yy), R(0.003, 0.011), 0.0887, 0.0008, ss18)
        x = xx
        y = yy
savepart("东门 · 校门外沥青、铸铁井盖和导轨", srcE, 0.0004)
T = W
