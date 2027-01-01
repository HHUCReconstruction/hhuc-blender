"""East front. Local +X is north, +Y points from the street to the stage."""
component("survey_detail")
AC = W @ pose(9.76, 138.61, 0, pi/2)
AC_Z = 1.63
AC_GLASS = "厚德东梯 · 青灰夹胶"
AC_STONE = "厚德实材 · 细凿灰麻石"
AC_TRIM = "活动中心 · 铝灰细砂烤漆"
AC_SKIN = "活动中心 · 冷灰分缝板"
AC_DOOR = "礼堂 · 朱棕防火门"
AC_PAINT = "厚德实材 · 室内米白细涂料"
AC_BASE = "厚德实材 · 银灰水磨石"
AC_NOTE = "东门平视照片、全景 32。十级踏步、三组玻璃门和点支雨篷。"
ac_panel = grain(AC_SKIN, "898f9c", "aaafba", .72, .85, .0005)
# Light mineral bloom and runoff near grade, without darkening the entire building.
ac_pos = node("NewGeometry", -1710, -710).outputs["Position"]
ac_split = node("SeparateXYZ", -1430, -825)
link(ac_pos, ac_split.inputs[0])
ac_fade = node("MapRange", -1170, -824)
ac_fade.inputs[1].default_value = .55
ac_fade.inputs[2].default_value = 4.02
ac_fade.inputs[3].default_value = .52
ac_fade.inputs[4].default_value = .025
link(ac_split.outputs[2], ac_fade.inputs[0])
ac_weather = ramp(noise(ac_pos, 2.25, -1150, -565, 6), "a09c95", "ffffff", -810, -530, .45, .594)
ac_overlay = node("MixRGB", -360, -544)
link(ac_fade.outputs[0], ac_overlay.inputs[0])
link(ac_panel.inputs[0].links[0].from_socket, ac_overlay.inputs[1])
link(ac_weather, ac_overlay.inputs[2])
link(ac_overlay.outputs[0], ac_panel.inputs[0])
for ac_ob in s.objects:
    if ac_ob.type == "LIGHT" and ac_ob.name.startswith(("活动中心 · 檐下反射", "活动中心 · 门前反光")):
        ac_ob.visible_glossy = False
        ac_ob.visible_transmission = False
grain(AC_TRIM, "444b50", "62696c", .43, 4, .00016).inputs["Metallic"].default_value = .45
grain(AC_DOOR, "76352b", "934537", .51, 3, .00017)
group("94 | 大学生活动中心 · 东门、蓝屋顶与舞台塔")
T = AC


def ac_wall(a, b, y, z, top, material, depth=.29):
    if b-a > .0001 and top-z > .0001:
        box((a+b)/2, y, z, b-a, depth, top-z, material)


def ac_pull(x, y, z, height, finish=steel):
    for k in (-1, 1):
        cyl(x, y+k*.078, z, .016, height, finish, 12)
    for h in (z+.11, z+height-.11):
        rod((x, y-.078, h), (x, y+.078, h), .012, finish, 10)


# True reveals in the main facade, including the two small punched windows per side.
box(0, 3.74, 12.11, 22.84, 7.6, .28, roof)
for y in (.068, 7.39):
    box(0, y, 12.38, 22.88, .24, .63, ash)
    box(0, y, 13.01, 22.94, .294, .044, alu)
for side_ac in (-1, 1):
    box(side_ac*11.29, 3.72, 12.38, .26, 7.45, .63, ash)
    box(side_ac*11.29, 3.72, 13.01, .314, 7.53, .044, alu)
    # The front photograph shows two glazed slots and an uninterrupted panel between them.
    for x1, x2 in ((3.32, 5.66), (6.21, 7.57), (8.20, 9.24), (9.87, 11.42)):
        ac_wall(*sorted((side_ac*x1, side_ac*x2)), .147, .05, 12.12, AC_SKIN)
    for low, high in ((.05, 6.9), (7.42, 9.23), (9.75, 12.12)):
        box(side_ac*5.935, .147, low, .55, .29, high-low, AC_SKIN)
    for low in (6.9, 9.23):
        band(side_ac*5.935, .161, low, .55, .52, 1, AC_TRIM, AC_GLASS, 0, .058, .026)
    for x in (7.885, 9.555):
        box(side_ac*x, .147, .05, .63, .29, .89, AC_SKIN)
        box(side_ac*x, .147, 11.56, .63, .29, .56, AC_SKIN)
        band(side_ac*x, .142, .94, .63, 10.62, 1, AC_TRIM, AC_GLASS, 0, .065, .038)
        for j in range(1, 9):
            box(side_ac*x, .113, .94+j*1.18, .63, .065, .038, AC_TRIM)
    for z in np.arange(1.22, 12.08, 1.165):
        for a, b in ((3.32, 7.57), (8.20, 9.24), (9.87, 11.42)):
            if a==3.32 and (6.9 < z < 7.42 or 9.23 < z < 9.75):
                for start,end in ((3.32,5.66),(6.21,7.57)):
                    box(side_ac*(start+end)/2,-.003,z,end-start,.009,.011,seam)
            else:
                box(side_ac*(a+b)/2, -.003, z, b-a, .009, .011, seam)
    # The front wing has three horizontal bands facing the side roads.
    T = AC @ pose(side_ac*11.42, 3.82, 0, side_ac*pi/2)
    for low, high in ((.05, 2.31), (3.745, 6.36), (7.795, 10.16), (11.595, 12.12)):
        box(0, .144, low, 7.06, .29, high-low, AC_SKIN)
    for x in (-3.395, 3.395):
        box(x, .144, .05, .27, .292, 12.07, AC_SKIN)
    for z in (2.31, 6.36, 10.16):
        band(0, .132, z, 6.52, 1.435, 6, AC_TRIM, AC_GLASS, .71, .07, .038)
    T = AC
    # Return around the deeper entrance block, against the hall.
    box(side_ac*10.98, 7.405, .05, .88, .29, 12.07, AC_SKIN)
    box(side_ac*3.81, -.16, 1.49, .98, .58, 4.47, curb)
    for z in np.arange(1.67, 5.94, .55):
        box(side_ac*3.81, -.454, z, .979, .01, .011, seam)
    box(side_ac*3.81, -.466, 2.73, .62, .024, .338, navy)
    plane(side_ac*3.81, -.480, 2.744, .597, .31, "展板印刷 · door")
box(0, .147, 5.33, 6.64, .29, 6.79, AC_SKIN)
box(0, -.011, 6.39, 7.41, .037, 4.772, slate)
for x in np.linspace(-3.81, 3.81, 27):
    box(x, -.178, 5.91, .092, .31, 6.16, metal)
for z in (5.895, 12.04):
    box(0, -.172, z, 7.89, .336, .095, alu)
# One pair of the three doors stands open for the walkthrough.
band(0, .123, 4.346, 6.63, .988, 6, AC_TRIM, AC_GLASS, .56, .074, .039)
box(0, .029, 4.248, 6.68, .159, .162, alu)
for j in range(6):
    k = -1 if j%2 == 0 else 1
    hinge = (j-2.5)*1.106 + k*.553
    T = AC @ pose(hinge, .105, AC_Z, -k*radians(83) if j in (2, 3) else 0)
    x = -k*.553
    band(x, 0, .008, 1.098, 2.611, 1, AC_TRIM, AC_GLASS, 0, .055, .033)
    box(x, -.024, .014, 1.098, .065, .091, AC_TRIM)
    box(x, -.036, 1.128, 1.087, .005, .084, navy)
    ac_pull(-k*.983, -.019, .45, 1.739)
    if j in (0, 1, 4, 5):
        frame(x, -.028, 1.343, .349, .493, .017, .012, signblue)
        plane(x, -.036, 1.358, .317, .461, "展板印刷 · notice")
    if j in (0, 5):
        box(x, -.031, .646, .214, .009, .272, white)
        survey_caption("出" if j == 0 else "进", T @ pose(x, -.039, .79), .131, .142, dark)
T = AC
box(-3.81, -.464, 3.195, .737, .027, .576, brass)
frame(-3.81, -.478, 3.195, .737, .576, .014, .012, brass)
plane(-3.81, -.481, 3.211, .704, .543, "展板印刷 · plaque")
box(3.81, -.459, 3.189, .837, .013, .824, "刀齿 · 朱红漆")
plane(3.81, -.468, 3.203, .814, .797, "展板印刷 · notice")
survey_batch("活动中心 · 十级踏步、玻璃雨篷、竖向百叶及东门", AC_NOTE, .003, True)

# Dark risers, flame-finished nosings and stagger-free joints. No floating metal strips.
for j in range(10):
    y = -5.76 + j*.36
    top = .104 + (AC_Z-.104)*(j+1)/10
    box(0, y+.18, .038, 15.41, .36, top-.038-.042, "水廊 · 深灰石板")
    box(0, y+.18, top-.044, 15.409, .359, .04, grid)
    for i in range(12):
        x = (i-5.5)*1.285
        box(x, y+.168, top-.043, 1.282, .377, .043, AC_STONE)
        for v in (.047, .068):
            box(x, y+v, top-.001, 1.278, .006, .002, grid)
box(0, -.938, .034, 15.418, 2.444, AC_Z-.087, curb)
box(0, -.938, AC_Z-.054, 15.417, 2.444, .05, grid)
for i in range(12):
    for j in range(3):
        box((i-5.5)*1.285, -1.753+j*.814, AC_Z-.053, 1.282, .811, .053, AC_STONE)
survey_batch("活动中心 · 东阶烧面石、深色踢面和平台", AC_NOTE, .002, floor_space=AC)
# Six primary cantilevers and intermediate narrow glazing bars.
for j in range(11):
    x = (j-5)*1.11
    T = AC @ pose(x, -.045, 5.86) @ Matrix.Rotation(.05, 4, "X")
    box(0, -1.716, -.144, .104 if j%2 == 0 else .044, 3.44, .17 if j%2 == 0 else .078, steel0)
    if j < 10:
        for k in range(2):
            yy = -.866-1.72*k
            box(.555, yy, .014, 1.097, 1.705, .014, AC_GLASS)
            for u in (.075, 1.035):
                for v in (yy-.772, yy+.772):
                    cyl(u, v, -.054, .018, .081, steel, 8)
                    cyl(u, v, .026, .034, .009, steel, 10)
    T = AC
    if j%2 == 0:
        rod((x, -.235, 7.437), (x, -3.264, 5.711), .026, steel, 10)
        box(x, -.16, 7.33, .146, .334, .194, alu)
        for z in (7.356, 7.484):
            rod((x, -.33, z), (x, -.364, z), .018, dark, 8)
for y in (-.09, -1.758, -3.483):
    box(0, y, 5.74+y*.05, 11.216, .073, .131, steel0)
box(0, -3.522, 5.624, 11.211, .035, .171, alu)
survey_batch("活动中心 · 点支夹胶雨篷、拉杆与檐槽", AC_NOTE, .002)
