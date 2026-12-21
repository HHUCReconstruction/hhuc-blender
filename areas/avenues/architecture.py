# Material variants are local to the selected exteriors. Do not recolour the whole campus.
random.seed(70421)
group("199 | 三处入口 · 金属收边、铺地与绿化")
gym19 = W @ pose(-183.05, 9.8, 0, pi)
hd19 = W @ pose(358.5, 30.6, 0, pi)
wx19 = W @ pose(42.75, 35.7, 0, pi - atan2(98, 167))
variants = {}


def exterior(old, kind, paving):
    key = (old.name, kind, paving)
    if key in variants:
        return variants[key]
    nm = old.name
    mt = old.copy()
    mt.name = "现场 · " + kind + " " + nm
    variants[key] = mt
    M[mt.name] = mt
    nodes(mt)
    p = N.get("Principled BSDF")
    if nm in (clear9, curtain9, tinted, "大厅玻璃"):
        sm = next(k for k in N if k.type == "MIX_SHADER")
        gl = next(k for k in N if k.type in ("BSDF_GLOSSY", "BSDF_ANISOTROPIC"))
        tr = next(k for k in N if k.type == "BSDF_TRANSPARENT")
        tr.inputs[0].default_value = rgb(
            ("719390" if kind == "厚德" else "919f9f")
            if nm == clear9
            else "93b5b8"
            if nm == curtain9
            else "669298"
            if nm == tinted
            else "9eaeaf"
        )
        gl.inputs[0].default_value = rgb(
            "a1c4d4" if kind == "厚德" else "98adb3" if kind == "文体馆" else "c4d0d5"
        )
        for k in N:
            if k.type == "MATH" and k.operation == "ADD":
                k.inputs[1].default_value = 0.237 if nm != tinted else 0.376
        if nm == "大厅玻璃":
            sm.inputs[0].default_value = 0.227
        v = node("TexCoord", -1944, -244).outputs["Object"]
        wave = noise(v, 0.683, -1603, -238, 4)
        grain19 = noise(v, 26.61, -1515, -439, 4)
        bump(gl, wave, 0.0056, 0.453)
        q = node("MapRange", -979, -304)
        q.inputs["From Min"].default_value = 0.23
        q.inputs["From Max"].default_value = 0.81
        q.inputs["To Min"].default_value = 0.016
        q.inputs["To Max"].default_value = 0.063
        link(grain19, q.inputs["Value"])
        link(q.outputs[0], gl.inputs["Roughness"])
        return mt
    if nm.startswith(("外窗", "窗玻璃 | ")):
        p.inputs["Metallic"].default_value = 0.313
        p.inputs["Roughness"].default_value = R(0.047, 0.115)
        p.inputs["Coat Weight"].default_value = 0.575
        p.inputs["Coat Roughness"].default_value = 0.069
        p.inputs["IOR"].default_value = 1.526
        v = node("TexCoord", -1527, 36).outputs["Object"]
        bump(p, noise(v, 0.631, -1231, 48, 3), 0.0042, 0.437)
        return mt
    v = node("TexCoord", -2042, 569).outputs["Object"]
    scale = node("VectorMath", -1851, 471)
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = (2.52, 2.52, 0.336) if not paving else (1.35, 1.35, 1.35)
    link(v, scale.inputs[0])
    runoff = noise(scale.outputs[0], 1.63, -1638, 442, 5)
    cloudy = noise(v, 0.385, -1691, 715, 6)
    grit = noise(v, 74, -1624, 83, 3)
    pin = p.inputs[0]
    ar = pin.links[0].from_socket if pin.links else None
    if ar is None:
        c = node("RGB", -932, 733)
        c.outputs[0].default_value = pin.default_value
        ar = c.outputs[0]
    rain = ramp(runoff, "5e594f", "ffffff", -1192, 483, 0.269, 0.536)
    col = mult(ar, rain, 0.4 if paving else 0.299, -693, 542)
    col = mult(
        col,
        ramp(cloudy, "948b79", "ffffff", -1346, 810, 0.262, 0.644),
        0.53 if paving else 0.295,
        -457,
        621,
    )
    ao = node("AmbientOcclusion", -1402, 1091)
    ao.samples = 4
    ao.inputs["Distance"].default_value = 0.366 if paving else 0.704
    col = mult(col, ramp(ao.outputs["AO"], "4a443c", "ffffff", -832, 1033, 0.18, 0.91), 0.604, -113, 511)
    if nm in [ice, mid]:
        col = mult(col, "cce4f6", 0.582, -312, 941)
    if kind == "馆石":
        col = mult(col, "938679", 0.881, -317, 956)
    if kind == "文体馆" and nm == floor0:
        col = mult(col, "938e85", 0.823, -313, 958)
    if kind == "文体馆" and nm == brass:
        col = mult(col, "a38659", 0.62, -309, 975)
    if nm == "路面 | 沥青":
        col = mult(col, "635e59", 0.77, -287, 922)
    link(col, pin)
    if nm == brass:
        p.inputs["Metallic"].default_value = 0.898
        p.inputs["Roughness"].default_value = 0.309
    else:
        prev = p.inputs["Normal"].links[0].from_socket if p.inputs["Normal"].links else None
        bump(p, grit, 0.00245 if paving else 0.00075, 0.45, prev)
    return mt


def selected19(o):
    groupid = o.users_collection[0].name.split(" |")[0]
    nm = o.name
    if nm.startswith(("中轴 · 流水叠石", "中轴水景 · 填缝碎石")):
        return "馆石"
    if groupid in ("84", "85") and nm.startswith(("文体馆", "体育馆 · 路灯", "广场 · 锥笼投光灯")):
        return "文体馆"
    if groupid in ("80", "81", "82") or nm.startswith(("厚德楼 · 四层球灯花架", "厚德楼 · 两侧道路")):
        return "厚德"
    if groupid in ("21", "22", "23", "24", "25", "26", "27", "28", "29") and not nm.startswith(
        ("树冠", "复冠", "为学 · tree", "为学 · jacaranda")
    ):
        return "为学"
    return None


swaps19 = {}
pavers19 = [
    pink,
    pave,
    grid,
    floor0,
    "路面 | 沥青",
    "为学 | 天然石地坪",
    "石材 | 青灰",
    "花岗岩 | 园石",
    "石材 | 浅灰",
    "东区 · 小砖",
]
walls19 = [
    ice,
    cloud,
    ash,
    mid,
    cream,
    sky,
    metal,
    brass,
    "文体馆 · 墙砖",
    "为学 | 白釉条砖",
    "为学 | 暖白粉刷",
    "为学 | 灰白石材",
    "为学 | 青灰踢脚",
    "暖灰石檐",
    "为学 | 淡蓝腰线",
    "为学 | 静电喷涂铝框",
    clear9,
    curtain9,
    tinted,
    "大厅玻璃",
    "门厅 · 胡桃木",
]
for ob in list(s.objects):
    if ob.type != "MESH" or ob.name not in keep:
        continue
    kind = selected19(ob)
    if not kind:
        continue
    for slot in ob.material_slots:
        srcmat = slot.material
        if not srcmat:
            continue
        n = srcmat.name
        if not (n in pavers19 + walls19 or n.startswith(("外窗", "窗玻璃 | "))):
            continue
        dest = exterior(srcmat, kind, n in pavers19)
        slot.link = "OBJECT"
        slot.material = dest
        swaps19.setdefault(ob.name, []).append(n)
print("Facades", len(swaps19), "surface finishes", len(variants), flush=True)
(D / "proof/facades.json").write_text(json.dumps(swaps19, ensure_ascii=False, indent=1), "utf8")
# Where the stair runs meet the landings the stone cladding has joints. Offset each course.
T = gym19
for k in [-1, 1]:
    for run in range(2):
        for i in range(18):
            y = -19.46 + run * 7.198 + i * 0.322
            z = 0.048 + run * 3.15 + i * 0.175
            for j in range(8):
                x = (2.092 + j * 1.252 + (i % 2) * 0.51) * k
                box(x, y + 0.161, z + 0.174, 0.007, 0.321, 0.0027, seams)
                box(x, y - 0.001, z, 0.007, 0.002, 0.174, seams)
            box(k * 6.705, y + 0.026, z + 0.175, 9.885, 0.01, 0.0019, curb19)
    for x in [11.889, 13.763, 15.637]:
        for j in range(4):
            T = gym19 @ pose(k * x, -0.409, 7.228 + j * 1.483) @ Matrix.Rotation(pi / 2, 4, "X")
            ring9(0, 0, 0.002, 0.382, 0.014, alu, 40)
    T = gym19
savepart("文体馆 · 圆窗金属收边和楼梯石板接缝", "文体馆前广场全景及正面照片", 0.00075)
T = hd19
for j in range(11):
    x = -6.665 + j * 1.333
    for z in (4.68, 7.727):
        rod((x, -0.126, z), (x, 0.004, z), 0.023, steel, 9)
        for k in [-1, 1]:
            rod((x, -0.104, z), (x + 0.087 * k, -0.098, z + 0.062 * k), 0.011, steel, 7)
            rod(
                (x + 0.087 * k, -0.107, z + 0.062 * k),
                (x + 0.087 * k, -0.039, z + 0.062 * k),
                0.019,
                alu,
                8,
            )
for x in [-8.27, -37.25]:
    for h in range(4):
        box(x, -1.132, 4.41 + 4.101 * h, 0.015, 0.008, 4.1, seam)
for k in [-1, 1]:
    for a, b, h in [
        (9.57, -17.92, 3.24),
        (9.77, -13.81, 2.77),
        (9.38, -9.99, 2.62),
        (11.27, -16.3, 3.46),
        (9.84, -6.9, 2.38),
    ]:
        for j in range(4):
            hedge18(
                "厚德 · 门前小叶灌丛",
                k * a + R(-0.66, 0.66),
                b + R(-0.91, 0.91),
                0.076,
                R(2.761, 3.664),
                R(2.681, 3.415),
                h * R(0.74, 1.13),
                0,
                R(0, tau),
            )
savepart("厚德楼 · 玻璃点支承件与外板拼缝", "门厅近照及 74 号全景", 0.0016)
T = wx19
for x in [-10.61, -7.57, -4.51, -1.45, 1.6, 4.657, 7.71, 10.61]:
    box(x, -1.903, 4.471, 0.011, 0.007, 1.718, seams)
for j in range(4):
    dep = 6.42 - 0.365 * j
    z = 0.023 + j * 0.157
    for u in range(20):
        x = (u - 9.5) * 0.987
        box(x, -dep - 0.001, z, 0.006, 0.003, 0.135, seams)
        if j != 3:
            box(x, -dep + 0.152, z + 0.157, 0.006, 0.358, 0.002, seams)
for x in [-6.45, -3.68, -0.943, 5.31]:
    box(x, -0.193, 0.664, 0.051, 0.32, 0.023, alu)
for x in [-10.13, 10.12]:
    for z in [1.57, 2.747, 3.754]:
        box(x, -0.309, z, 1.053, 0.011, 0.011, seams)
savepart("为学楼 · 檐口伸缩缝、门柱接缝与台阶分块", "正门及 70 号全景", 0.001)
T = W
for l in bpy.data.lights:
    if l.type == "AREA" and l.name.startswith(
        ("厚德 · 门厅天光", "厚德 · 桥下灯", "体育馆 · 大厅", "门厅 · 柔光", "陶板画 · 洗墙")
    ):
        l.energy *= 0.148
