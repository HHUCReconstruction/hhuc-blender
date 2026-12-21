component("plant_math")
wood13 = "醉花樱 · 灰褐疏皮"
twig13 = "醉花樱 · 紫褐嫩枝"
calyx = "醉花樱 · 花萼"
bud = "醉花樱 · 深粉花蕾"
pollen = "醉花樱 · 花药"
honey = "醉花樱 · 花丝"
core = "醉花樱 · 花心"
bark13 = "醉花樱 · 横皮孔"
p = shade(wood13, "312a27", "8a786d", 0.846, 7.8, 0.0028)
v = node("TexCoord", -1522, -744).outputs["Object"]
sc = node("VectorMath", -1354, -600)
sc.operation = "MULTIPLY"
sc.inputs[1].default_value = (3.1, 3.1, 23.77)
link(v, sc.inputs[0])
nn = noise(sc.outputs[0], 3.8, -1098, -631, 4)
link(
    mult(
        p.inputs[0].links[0].from_socket,
        ramp(nn, "382a24", "fff8f1", -735, -616, 0.294, 0.627),
        0.613,
        -389,
        -618,
    ),
    p.inputs[0],
)
bump(p, nn, 0.005, 0.69)
for name, c, ro in [
    (twig13, "503433", 0.74),
    (calyx, "913e41", 0.56),
    (bud, "c85478", 0.56),
    (pollen, "e7b453", 0.71),
    (honey, "ffe6cb", 0.61),
    (core, "d8938d", 0.71),
    (bark13, "96857c", 0.73),
]:
    mat(name, c, ro)
whites = []
reds = []
greens = []
for j, (lo, hi) in enumerate(
    [
        ("eddde7", "fffefe"),
        ("faf3ff", "ffffff"),
        ("e4c0cc", "fff6fe"),
        ("f6e8f2", "ffffff"),
        ("f3ebf6", "fffdf9"),
    ]
):
    whites.append(living("醉花樱 · 早樱花瓣 %d" % j, lo, hi, "fff5fd", 0.416, 0.618, 74))
for j, (lo, hi) in enumerate(
    [("bd4f79", "f6bbce"), ("d55b85", "ffcada"), ("a82c61", "f29db9"), ("d57a96", "ffd6df")]
):
    reds.append(living("醉花樱 · 海棠花瓣 %d" % j, lo, hi, "ffaec8", 0.312, 0.62, 66))
for j, (lo, hi) in enumerate(
    [
        ("556223", "aaa947"),
        ("4f581f", "b28a42"),
        ("7b4330", "ae733e"),
        ("2f511c", "7a932c"),
        ("526822", "acba53"),
    ]
):
    greens.append(living("醉花樱 · 初生叶 %d" % j, lo, hi, "90a532", 0.282, 0.66, 13))
component("plant_mesh")
