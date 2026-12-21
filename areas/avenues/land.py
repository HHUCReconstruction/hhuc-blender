random.seed(61219)
group("195 | 校道 · 板缝、路缘与停车带")
seams = gr("若水路 · 嵌缝沥青", "3d3732", "847e74", 52, 0.86)
curb19 = gr("校道 · 路缘石", "797771", "b3b0a3", 29, 0.83)
soil19 = gr("校道 · 林下腐殖土", "2d281c", "70603e", 9, 0.95)
bluegreen = gr("西园 · 树池绿石", "42635b", "8aaca0", 35, 0.845)
rim19 = [
    bluegreen,
    gr("西园 · 旧青绿石", "37534b", "81a599", 32, 0.81),
    gr("西园 · 浅青绿石", "537268", "90aea0", 29, 0.82),
    bluegreen,
]


def flowerpave():
    mt = "西门 · 四瓣压花小方砖"
    p = shade(mt, "978471", "cdbba3", 0.82, 3.62, 0.0014)
    u, v = np.meshgrid(
        np.linspace(-0.5, 0.5, 512, endpoint=False), np.linspace(-0.5, 0.5, 512, endpoint=False)
    )
    d = np.sqrt(u * u + v * v)
    # One repeat of the grooved concrete paver, with four lobes and diagonal grooves across its corners.
    t = np.arctan2(v, u)
    groove = np.minimum(0.5 - np.maximum(abs(u), abs(v)), abs(d - (0.237 + 0.058 * np.cos(4 * t))))
    groove = np.minimum(groove, abs(abs(u) + abs(v) - 0.752) * 0.707)
    groove = np.minimum(groove, abs(d - 0.088))
    height = np.clip((groove - 0.002) * 181, 0, 1)
    im = bpy.data.images.new("西园 · 砖面压纹高度", width=512, height=512, float_buffer=False)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(
        np.stack((height, height, height, np.ones_like(u)), axis=-1).astype("f").ravel()
    )
    im.update()
    im.pack()
    uv = node("TexCoord", -1760, -622)
    scale = node("VectorMath", -1520, -632)
    scale.operation = "SCALE"
    scale.inputs[3].default_value = 1 / 0.316
    link(uv.outputs["UV"], scale.inputs[0])
    pattern = node("TexImage", -1250, -670)
    pattern.image = im
    link(scale.outputs[0], pattern.inputs[0])
    output = pattern.outputs[0]
    base = p.inputs[0].links[0].from_socket
    link(
        mult(base, ramp(output, "423831", "ffffff", -738, -670, 0.015, 0.98), 0.836, -455, 336),
        p.inputs[0],
    )
    bump(p, output, 0.0029, 0.75, p.inputs["Normal"].links[0].from_socket)
    return mt


pressed19 = flowerpave()
gold19 = gr("校道 · 旧黄漆", "be8a32", "ffdb69", 28, 0.711)
pave19 = gr("若水路 · 风化混凝土", "80796f", "b5b1a6", 0.93, 0.827, 0.003)
asphalt19 = gr("西门 · 旧沥青", "484646", "706f6e", 0.74, 0.88, 0.003)
for mt in (pave19, asphalt19):
    nodes(M[mt])
    p19 = N.get("Principled BSDF")
    tex19 = node("TexCoord", -1702, -235).outputs["Object"]
    big = noise(tex19, 0.149, -1481, 453, 6)
    sm = noise(tex19, 44.3, -1367, -537, 3)
    a19 = mult(
        p19.inputs[0].links[0].from_socket,
        ramp(big, "797366", "fffef9", -980, 563, 0.276, 0.682),
        0.48,
        -481,
        332,
    )
    finer = noise(tex19, 164, -1540, -859, 2)
    b19 = mult(a19, ramp(sm, "5a534e", "fffef8", -802, -540, 0.307, 0.641), 0.43, -172, 99)
    link(
        mult(b19, ramp(finer, "383630", "ffffff", -769, -912, 0.316, 0.61), 0.434, -217, -624),
        p19.inputs[0],
    )
    bump(p19, finer, 0.0019, 0.63, bump(p19, sm, 0.003, 0.42))


def strip19(x1, x2, ya, yb, z1, z2, mt):
    build([(x1, ya(x1), z1), (x2, ya(x2), z2), (x2, yb(x2), z2), (x1, yb(x1), z1)], [(0, 1, 2, 3)], mt)


def eastoffset(offset):
    return lambda x: cy(x) + offset


for a, b, z0, z1 in [(176.6, 181, 0.042, 0.149), (181, 412, 0.149, 0.149), (412, 416.4, 0.149, 0.095)]:
    strip19(a, b, eastoffset(-6.49), eastoffset(6.49), z0, z1, pave19)
for a, b, z0, z1 in [(-226, -220, 0.092, 0.121), (-220, -32, 0.121, 0.121), (-32, -25, 0.121, 0.061)]:
    strip19(a, b, lambda x: 60.15, lambda x: 74.5, z0, z1, asphalt19)
for v in [-3.22, 0, 3.22]:
    line9((181, cy(181) + v), (412, cy(412) + v), 0.013, 0.148, 0.0026, seams)
for x in np.arange(183.3, 411.4, 5.16):
    line9((x - 0.106, cy(x) - 6.48), (x + 0.106, cy(x) + 6.48), 0.011, 0.148, 0.0025, seams)
savepart("两条校道 · 路面与缩缝", "若水路 P170、P634，西门全景 1、7", 0)
eastbands = {
    -1: [(181.5, 297.9), (309.5, 348.6), (368.68, 413.1)],
    1: [(181.8, 196.61), (198.6, 221.82), (224.3, 297.3), (310.1, 343.85), (346.36, 412.4)],
}
westbands = {
    -1: [(-222.2, -199), (-171.5, -146.89), (-136.74, -71.95), (-66.21, -29)],
    1: [(-222.2, -195.17), (-192.11, -145.26), (-136.35, -42.4)],
}
for side, bands in eastbands.items():
    for a, b in bands:
        x = (a + b) / 2
        T = W @ pose(x, cy(x), 0, -0.016499)
        box(0, side * 7.92, -0.055, b - a, 2.89, 0.23, "草地 | 冷季草")
        nn = round((b - a) / 0.974)
        for j in range(nn):
            box(
                (b - a) * ((j + 0.5) / nn - 0.5),
                side * 6.527,
                0.049,
                (b - a) / nn - 0.007,
                0.142,
                R(0.181, 0.189),
                curb19,
            )
T = W
for side, bands in westbands.items():
    for a, b in bands:
        x = (a + b) / 2
        box(
            x,
            58.045 if side < 0 else 76.62,
            -0.092,
            b - a,
            4.327,
            0.289,
            pressed19 if side < 0 else "铺地 | 刷面",
        )
        nn = round((b - a) / 0.98)
        for j in range(nn):
            box(
                a + (b - a) * (j + 0.5) / nn,
                60.145 if side < 0 else 74.513,
                0.028,
                (b - a) / nn - 0.007,
                0.161,
                0.188,
                curb19,
            )
savepart("两侧路缘 · 入口处留空", "全景 6、7、48、49、56", 0.0035)
for i in range(2):
    for a, b in [(-212, -148), (-135, -48)] if i == 0 else [(319, 343), (350, 403)]:
        for x in np.arange(a, b, 3.01 if not i else 5.96):
            if not i:
                line9((x, 74.33), (x + 2.44, 69.77), 0.093, 0.12, 0.003, gold19)
                box(x + 2.44, 69.77, 0.12, 0.93, 0.091, 0.003, gold19)
            else:
                line9((x, cy(x) + 6.37), (x - 0.034, cy(x) + 4.272), 0.078, 0.149, 0.003, gold19)
                line9((x, cy(x) + 4.272), (x + 5.93, cy(x + 5.93) + 4.272), 0.069, 0.149, 0.003, gold19)
savepart("西门北侧斜车位与厚德楼对面沿街车位", "全景 7、56、68，P498", 0)
T = W
for a, b in westbands[-1]:
    box((a + b) * 0.5, 60.307, 0.12, b - a, 0.179, 0.0025, curb19)
    for x in np.arange(a + 0.21, b - 0.13, 0.867):
        box(x, 60.306, 0.121, 0.005, 0.168, 0.0024, seams)
for x, y0, y1 in [(-141.1, 60.11, 74.51), (-68.72, 60.11, 74.51)]:
    for k in range(3):
        u = x + R(-1.48, 1.48)
        v = R(y0 + 0.26, y1 - 2.01)
        p0 = (u, v)
        for j in range(22):
            p1 = (p0[0] + R(-0.069, 0.069), p0[1] + R(0.024, 0.101))
            line9(p0, p1, R(0.002, 0.009), 0.121, 0.0017, seams)
            p0 = p1
savepart("西门 · 路沿排水槽及路口裂缝", "全景 6、7", 0.0005)
