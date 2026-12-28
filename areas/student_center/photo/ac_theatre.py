"""Audience photograph: broad side screens, dark proscenium, four lanterns, recessed lights."""
T = AC
AC_HALL = "礼堂内景。银幕、台框、灯架、侧阶和灯笼按实拍比例，舞台纵深和设备尺寸推定。"
ac_stage_wood = "礼堂 · 台口木饰"
ac_black = "礼堂 · 黑色消光幕"
grain(ac_black, "111216", "242227", .92, 4, .0003)
box(0, 39.302, .15, 14.57, 10.713, 2.274, ac_stage_wood)
box(0, 33.915, 1.63, 11.34, .105, .79, wood)
for x in np.arange(-5.31, 5.6, .59):
    box(x, 33.858, 1.694, .009, .008, .668, dark)
box(0, 33.865, 2.385, 11.463, .173, .049, ac_stage_wood)
for k in (-1, 1):
    stairs(k*6.299, 32.518, AC_Z, 1.226, 5, .292, .159, ac_stage_wood)
    for j in range(5):
        box(k*6.299, 32.533+.292*j, AC_Z+(j+1)*.159, 1.221, .011, .003, brass)
    box(k*8.04, 34.899, AC_Z, 4.772, .756, 8.228, AC_OAK)
    box(k*5.729, 34.437, 2.394, .287, .264, 5.914, ac_black)
    box(k*7.978, 34.454, 3.687, 3.365, .107, 1.997, dark)
    box(k*7.978, 34.396, 3.727, 3.283, .014, 1.913, ac_black)
    box(k*6.545, 34.385, 2.773, .486, .253, .746, seal)
    for j in range(7):
        box(k*5.779, 33.135-.036*j, 6.886+j*.231, .841, .593, .219, ac_black)
        box(k*5.779, 32.832-.036*j, 6.903+j*.231, .798, .021, .171, dark)
    for y in (34.84, 37.54, 40.22, 43.24):
        for j in range(17):
            x = k*(5.454+j*.109)
            cyl(x, y+.065*sin(j*1.63), 2.414, .079, 6.284, red0 if y > 35 else ac_black, 10)
        box(0, y, 7.97, 14.04, .245, .713, ac_black)
box(0, 34.727, 8.18, 11.37, .507, 1.758, ac_black)
box(0, 44.427, 2.408, 14.47, .233, 6.99, ac_black)
for i in range(105):
    cyl((i-52)*.134, 44.18+.044*cos(i*2.34), 2.418, .086, 6.744, ac_black, 8)
# Low lectern on the house left. No invented seal or meeting title.
box(-4.38, 34.839, 2.42, .79, .548, .096, wood)
box(-4.38, 34.839, 2.516, .668, .452, .951, ac_stage_wood)
box(-4.38, 34.839, 3.467, .83, .579, .06, wood)
for k in (-1, 1):
    rod((-4.38+.143*k, 34.72, 3.51), (-4.38+.121*k, 34.92, 3.775), .009, dark, 8)
    box(k*9.856, 21.017, 9.087, 1.119, 27.172, .364, frost)
    box(k*9.322, 21.017, 9.422, .073, 27.16, .161, AC_OAK)
    box(k*9.371, 21.017, 9.513, .027, 27.16, .021, "厅 · 金线灯")
    for y in np.arange(8.137, 34.43, 1.172):
        cyl(k*9.691, y, 9.064, .115, .024, alu, 16)
        cyl(k*9.691, y, 9.055, .089, .012, lamp10, 16)
# Shallow folded ceiling. The photograph has no continuous transverse strip lights.
for j in range(5):
    y = 7.586+j*5.405
    build([(x, y+t, z) for x,t,z in ((-9.303,0,9.705),(-9.303,5.405,9.858),
          (9.303,5.405,9.858),(9.303,0,9.705))], [(0,1,2,3)], frost)
    box(0, y, 9.705, 18.607, .044, .205, frost)
    for x in (-6.44, -2.15, 2.15, 6.44):
        cyl(x, y+2.493, 9.743, .122, .051, alu, 16)
        cyl(x, y+2.493, 9.733, .101, .015, lamp10, 16)
for y in (30.481, 30.907):
    for z in (8.68, 8.937):
        rod((-7.12, y, z), (7.12, y, z), .035, ac_black, 10)
    for i in range(30):
        rod((-7.11+.474*i, y, 8.68), (-6.636+.474*i, y, 8.937), .014, dark, 6)
    for x in (-6.58, -2.16, 2.16, 6.58):
        cyl(x, y, 8.926, .013, .94, dark, 8)
for x in np.linspace(-6.934, 6.934, 25):
    rod((x, 30.681, 8.708), (x, 30.681, 8.382), .027, dark, 8)
    rod((x, 30.473, 8.549), (x, 30.844, 8.159), .113, seal, 12, .151)
    rod((x, 30.838, 8.164), (x, 30.887, 8.11), .159, dark, 12)
    rod((x, 30.887, 8.11), (x, 30.895, 8.10), .108, alu, 12)
for x in (-6.946, -4.489, 4.489, 6.946):
    cyl(x, 30.227, 7.878, .011, 1.963, brass, 8)
    for j in range(14):
        a, b = (j-7)*pi/14, (j-6)*pi/14
        rod((x,30.227,7.786+.337*sin(a)), (x,30.227,7.786+.337*sin(b)),
            max(.028,.472*cos(a)), "旗帜", 32, max(.028,.472*cos(b)))
    for z in (7.405, 8.107):
        cyl(x, 30.227, z, .159, .062, brass, 18)
    for j in range(15):
        a = j*tau/15
        cyl(x+.088*cos(a), 30.227+.088*sin(a), 7.164, .013, .259, brass, 6)
survey_batch("礼堂 · 吸声墙、台口、幕翼和吊挂舞台灯", AC_HALL, .002, True)
# Low, broad sources illuminate the backs as seen in the photograph.
for x in (-5.74, 0, 5.74):
    for y in (12.72, 22.44, 29.1):
        survey_light("礼堂观众区 · 顶棚反射", AC, (x, y, 8.991), 176, 157, 4.7, (1, .934, .844))
