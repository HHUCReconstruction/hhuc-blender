T = HD
random.seed(9401)
group("83 | 厚德楼 · 海阔石、步道与校道绿化")


def grove9(x, y, w, h):
    for k in range(3):
        plant(
            x + R(-1.125, 1.125),
            y + R(-1.12, 1.12),
            h * R(0.78, 1.05),
            w * R(0.75, 0.96),
            0.006,
            choice(bigtree[:3]),
            "林带 · 补冠",
        )


for x, y, w, h in [
    (-12.38, -19.65, 11.9, 13.28),
    (-24, -20.65, 12, 14.76),
    (-34.51, -20.35, 11.9, 13.73),
    (-43.6, -19.3, 12.37, 14.8),
    (-55.1, -19.268, 12.1, 13.9),
    (-50.6, -24.35, 9.5, 12.4),
    (-65, -18, 12, 15),
    (-11.445, -9.75, 4.7, 5.2),
    (16, -16.9, 6.3, 6.6),
    (23, -18.7, 12.2, 13.7),
    (-25.643, 28.641, 10.3, 13.1),
    (-34.9, 28, 7.8, 10.259),
    (-5.2, 27.41, 11.5, 13.295),
]:
    grove9(x, y, w, h)
for x in np.arange(-72, 67, 7.4):
    if abs(x) > 6:
        grove9(x, -37.41, R(9.6, 13.2), R(12.7, 16.1))
for i in range(37):
    for k in [-1, 1]:
        x = k * R(8.48, 11.5)
        y = R(-20.96, -6.84)
        plant(x, y, R(1.67, 3.13), R(1.34, 3.26), 0, choice(bigtree[:3]), "厚德 · 门前林下组团")
for x in [-15, -16.8, -17.8, -28.459, -49.88, -40.7, -46]:
    for i in range(5):
        bush(x + R(-1, 1), R(-4.62, -3.75), R(1, 1.62), R(1.1, 1.82))
for i in range(209):
    x = R(-36, -7.56)
    y = R(-22.5, -3.1)
    if abs(x + 20.6) < 1.5 or abs(y + 14.86) < 1.54:
        z = 0.059
    else:
        z = 0.081
    a = R(0, tau)
    r = R(0.038, 0.126)
    build(
        [
            (x + r * cos(a + t), y + r * sin(a + t), z + R(0, 0.014))
            for t in [0, 0.69, 2.43, 3.14, 4.14, 5.41]
        ],
        [(0, 1, 2, 3, 4, 5)],
        choice(["门厅 · 胡桃木", "题名石 · 褐红色花岗岩", "花岗岩 | 园石"]),
    )
flush("厚德楼 · 行道树下的落叶")
# A soft directional component for the east and west exteriors.
sun9 = bpy.data.lights.new("校区 · 午后日光", "SUN")
sun9.angle = 0.137
sun9.color = (1, 0.907, 0.8)
so = bpy.data.objects.new("校区 · 午后日光", sun9)
collection.objects.link(so)
so.matrix_world = (
    HD @ pose(0, 0, 53) @ vv(-0.49, 0.73, -0.96).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
sun9.energy = 1.51
