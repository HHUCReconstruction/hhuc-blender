iv = "为学 | 白釉条砖"
bl = "为学 | 淡蓝腰线"
fr = "为学 | 静电喷涂铝框"
pl = "为学 | 暖白粉刷"
sc = "为学 | 灰白石材"
gr = "为学 | 青灰踢脚"
rd = "为学 | 天然石地坪"
ye = "为学 | 浅米护墙砖"
door = "为学 | 湖蓝漆门"
tile(iv, "e1dfdb", "ebeae7", "93918e", 0.058, 0.185, 0.0029)
tile(bl, "a8b2be", "bec9d1", "777d82", 0.056, 0.174, 0.0028)
tile(ye, "e6d9be", "e1d4bc", "ac9b88", 0.059, 0.182, 0.0029)
tile("横纹面砖", "deddd9", "e7e6e3", "888781", 0.218, 0.075, 0.0025)
tile(rd, "ada295", "bcb4a7", "6d6157", 0.76, 0.76, 0.0027)
tile("内厅 | 磨光花岗岩", "786e64", "948679", "564d43", 0.78, 0.78, 0.0015)
M["内厅 | 磨光花岗岩"].node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.24
tile("屋面 | 灰色隔热板", "827b6d", "978e80", "49413b", 0.58, 0.58, 0.005)
grain(pl, "dcdad5", "f6f4ee", 0.81, 3, 0.00048)
grain(sc, "afa59a", "e2d9cb", 0.37, 29, 0.0014)
grain(gr, "383b3a", "6d6b63", 0.31, 32, 0.00065)
grain("暖灰石檐", "9f9c95", "d9d6d0", 0.55, 36, 0.0011)
grain("卵石混凝土", "8f826c", "d2c3ab", 0.74, 33, 0.0045)
grain("户外木", "463931", "8c7362", 0.64, 18, 0.0019)
for n, c, r, mt in [
    (fr, "bec0bd", 0.36, 0.5),
    (door, "234c66", 0.47, 0.19),
    ("蓝色烤漆楼名", "314f7b", 0.55, 0.068),
    ("字架 | 角钢", "353637", 0.46, 0.63),
    ("防撞条 | 蓝", "2473a6", 0.34, 0.2),
    ("旧空调外壳", "d3cec0", 0.46, 0.26),
    ("深色嵌带", "25211f", 0.27, 0.39),
    ("顶灯", "ffe8c6", 0.28, 0),
    ("内檐阴影", "595650", 0.81, 0),
    ("灰蓝隔板", "8393a3", 0.5, 0.35),
    ("遮阳伞 | 藕灰", "ab919a", 0.8, 0),
    ("铸铁桌椅", "282528", 0.34, 0.56),
    ("亮白钢", "eceae3", 0.35, 0.32),
    ("老铜", "a08a61", 0.35, 0.62),
]:
    p = mat(n, c, r, mt)
    if n == "顶灯":
        p.inputs["Emission Color"].default_value = rgb("ffecd0")
        p.inputs["Emission Strength"].default_value = 3.4
for i, c in enumerate(["343e42", "515759", "424747", "232c31", "788084", "657071", "30373b", "a3a3a1"]):
    p = mat("窗玻璃 | " + str(i), c, R(0.098, 0.21), 0.18)
    p.inputs["Coat Weight"].default_value = 0.26
    p.inputs["Coat Roughness"].default_value = 0.13
p = mat("大厅玻璃", "b4c3c5", 0.071, 0.02)
p.inputs["Transmission Weight"].default_value = 0.96
q = node("BsdfTransparent", -208, 610)
q.inputs[0].default_value = (0.49, 0.56, 0.59, 1)
g = node("BsdfGlossy", -208, 791)
g.inputs["Roughness"].default_value = 0.067
mx = node("MixShader", 90, 620)
mx.inputs[0].default_value = 0.14
link(q.outputs[0], mx.inputs[1])
link(g.outputs[0], mx.inputs[2])
link(mx.outputs[0], N.get("Material Output").inputs[0])
component("area_lights")

# Walking surfaces from 76–78. The bridge is coated, with no square tile grid.
grain("为学 · 连廊蓝色防滑层", "39739b", "729bb2", .75, 1.1, .0016)
grain("为学 · 褪色蓝面", "618d9f", "85aabc", .78, 2., .0012)
grain("为学 · 外廊绿色防滑层", "306a56", "548771", .74, 1.4, .0012)
grain("为学 · 隔离虚线", "acbc88", "dae0b7", .67, 3.1, .0006)
grain("为学 · 屋面沥青收口", "393734", "615d58", .86, 2.1, .003)
grain("为学 · 窗下磨砂玻璃", "52736f", "829a93", .39, 2.5, .0005)
mat("为学 · 消防箱漆面", "973833", .48, .11)
mat("为学 · 通道门牌", "244968", .44, .13)
mat("为学 · 防尘垫", "902b35", .92)
mat("为学 · 旧线槽", "3e3d39", .61, .23)
