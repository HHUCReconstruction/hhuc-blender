from mathutils import Quaternion
import hashlib

random.seed(426062)
EE = W @ pose(435.1, 58.526, 0, pi / 2)
WW = W @ pose(-235.236, 65.21, 0, -pi / 2)
NN = W @ pose(59.749, 243.65, 0, pi)


def addmat(n, a, b, f=4.6, r=0.67, dep=0.001, met=0):
    shade(n, a, b, r, f, dep, met)
    return n


mah = addmat("校门 · 紫红花岗岩", "512f32", "955f57", 37, 0.389, 0.00078, 0.084)
mah2 = addmat("校门 · 棕红石材侧面", "3c2222", "75403c", 41, 0.441, 0.001, 0.082)
wine = addmat("西门 · 酒红刻字石", "2a151a", "713633", 43, 0.306, 0.00063, 0.21)
gm = addmat("校门 · 外露不锈钢", "686965", "cacbc4", 15, 0.242, 0.00015, 0.83)
burn = addmat("校门 · 深色轮架", "191a18", "40423f", 17, 0.42, 0.001, 0.46)
fresh = addmat("校门 · 淡黄道线", "be913c", "f7da79", 23, 0.617, 0.0009)
paint = addmat("校门 · 白线", "b2b0a3", "f4f2e7", 38, 0.71, 0.001)
gneiss = [
    addmat("东门 · 米灰麻石 %02d" % i, a, b, 18, 0.59, 0.0016)
    for i, (a, b) in enumerate(
        [
            ("938a7f", "d7d1c8"),
            ("a19a90", "d8d4ce"),
            ("99948c", "e5e0d6"),
            ("a0998e", "cfcac2"),
            ("9b9892", "d8d6ce"),
        ]
    )
]
soot = addmat("东门 · 旧石水迹", "4b4742", "938d7f", 5, 0.792, 0.0035)
spand = addmat("北门 · 深灰磨光板", "342e2e", "615d58", 29, 0.354, 0.00045, 0.15)
sides = addmat("北门 · 银灰干挂墙板", "818283", "b2b1ae", 5, 0.55, 0.0004, 0.12)
azure = addmat("北门 · 翠色反射玻璃", "1a6059", "317b74", 1.13, 0.132, 0.00005, 0.239)
eastpaint = addmat("东门 · 值班室米黄墙", "bd9863", "eac488", 8, 0.74, 0.0013)
wpanel = addmat("西门 · 银灰铝板", "747779", "b1b7b8", 1.4, 0.41, 0.00039, 0.287)
bstr = addmat("校门 · 路缘旧侧石", "72736e", "bcb9b0", 32, 0.8, 0.0019)
lineg = addmat("校门 · 黑灰分格缝", "454442", "696864", 14)
lampblue = addmat("校门 · 蓝漆", "0d2853", "21598d", 9, 0.45, 0.0005, 0.25)
rojo = addmat("校门 · 红色警示", "861414", "d03722", 19, 0.34, 0.00037, 0.25)
brong = addmat("校门 · 金字包边", "734514", "b68337", 11, 0.31, 0.00028, 0.74)
p0 = shade("校门 · 锻制钛金字面", "9c631e", "ffe29c", 0.186, 1.97, 0.00031, 0.861)
gold16 = "校门 · 锻制钛金字面"
p0.inputs["Coat Weight"].default_value = 0.33
p0.inputs["Coat Roughness"].default_value = 0.123
p0.inputs["Emission Color"].default_value = rgb("f3c871")
p0.inputs["Emission Strength"].default_value = 0.097
# Slight draw waviness changes highlights across the polished, folded sheet.
tex16 = node("TexCoord", -1690, -526).outputs["Object"]
dimple16 = noise(tex16, 1.423, -1193, -748, 2)
bump(p0, dimple16, 0.012, 0.284)


def finish14(mm, title, smooth=True, xf=None):
    if mm.v:
        return assign13(title, mm.mesh(title, smooth), W if xf is None else xf)


component("gate_prism")


def normal16(n):
    return n.startswith(
        (
            "北区 · 行道树",
            "宿舍 · 乔木",
            "东区 · 乔木",
            "林带 · 补冠",
            "组团 · 灌木",
            "广场 · 修剪球木",
            "广场 · 球冠",
            "地被 · 鸢尾状",
            "水园 · 乔木",
        )
    )


gone = []
for ob in list(s.objects):
    if ob.type != "MESH" or not normal16(ob.name):
        continue
    x, y, z = inv @ ob.matrix_world.translation
    if (
        ob.name
        in {
            "林带 · 补冠.099",
            "林带 · 补冠.100",
            "林带 · 补冠.101",
            "东区 · 乔木.117",
            "东区 · 乔木.139",
        }
        or (419 < x < 459 and 39 < y < 77)
        or (-254 < x < -220 and 45 < y < 82)
        or (27 < x < 94 and 245.1 < y < 260.8)
    ):
        gone.append(ob)
        changed.append(ob.name)
lampob = s.objects["北区 · 外围校道与北排球场参照"]
lm = inv @ lampob.matrix_world
delta = lm.to_3x3().inverted() @ vv(10.923, -2.291, 0)
num16 = 0
for pt in lampob.data.vertices:
    xx, yy, zz = lm @ pt.co
    if abs(xx - 59.325) < 2.71 and abs(yy - 259.331) < 0.25:
        pt.co += delta
        num16 += 1
assert 50 < num16 < 105, num16
lampob.data.update()
lampob["北门校准"] = "仅将斑马线正中的路灯移到照片左侧隔离带"
changed.append(lampob.name)
print("shift lamp", num16, flush=True)
bpy.data.batch_remove(ids=gone)
print("clear sites", len(gone), flush=True)
for n in ["police", "street", "adN", "redN", "westN", "booth", "badge"]:
    photo("校门 · " + n, n, 0.12)
