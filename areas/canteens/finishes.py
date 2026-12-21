group("100 | 北区 · 道路、树阵与周边楼房参照")
T = RIV
area(
    "河苑 · 正门道路反射光", (7.93, -5.711, 8.368), 2410, 10.89, (1, 0.97, 0.903), (-1.847, 4.318, 3.087)
)
area("河苑 · 雨篷下漫反射", (-0.241, 0.43, 3.587), 101, 2.621, (1, 0.95, 0.874), (-4.937, 4.54, 1.941))
area("河苑 · 侧门天空反射", (-36.5, -4.181, 6.3), 1180, 7.016, (1, 0.956, 0.882), (-35.226, 0.19, 2.82))
T = ACT
area("活动中心 · 门前反光", (0.21, -8.976, 8.515), 1580, 11.453, (0.91, 0.945, 1), (0.05, -0.024, 3.119))
for x in [-3.54, 0.012, 3.54]:
    area("活动中心 · 檐下反射", (x, -2.683, 5.244), 86, 2.873, (1, 0.954, 0.862), (x, -0.021, 2.47))
T = SEA
area("海苑 · 西侧天光反射", (-43.4, -19.9, 20.42), 7765, 21.75, (0.932, 0.947, 1), (-29.5, -9.2, 12.54))
T = WC
area("长廊 · 入口天光", (13.785, -4.314, 6.238), 641, 5.421, (1, 0.947, 0.896), (7.971, 0.052, 2.635))
# Add a row of mature trees along the far edge of the service road.
T = W
treestrip((239.504, 248.162), (383.261, 247.899), 22, 14.87, 13.93)
treestrip((383.214, 171.458), (384.029, 243.211), 13, 14.43, 12.28)
for x, y in [(-28.47, 179.02), (-46.6, 183.95), (-51, 178.84), (-27.906, 216.39), (-12.6, 215.403)]:
    tree10(x, y, 10.83, 9.228)
# The rail beyond the corner of the hall follows the road, clear of the stairs.
for y in [128.736, 146.81]:
    for i in range(6):
        bush(22.807 + R(0, 1), y + R(-1.14, 1.453), R(0.847, 1.59), R(1.603, 2.3))
# Muted render tones on the stands and the truncated northern projection.
T = TRI
for i in range(6):
    x = -8.43 + 3.385 * i
    box(x, 12.986, 9.083, 3.272, 0.052, 2.693, slate)
    for j in range(8):
        for k in range(6):
            box(x - 1.388 + 0.394 * j, 12.934, 9.301 + 0.386 * k, 0.195, 0.076, 0.202, shadow)
for y in [3.07, 5.16, 7.22, 9.45, 11.58, 13.71, 15.86]:
    box(0, y, 13.713 - 0.048 * (y - 2.76), 22.53, 0.201, 0.312, ash)
flush("主席台 · 格栅后墙与檐下列梁")
T = SPD @ pose(-40.257, 65.737, 0, pi / 2)
for i in range(3):
    for j in range(2):
        band(-0.79 + j * 2.38, -0.077, 1.011 + i * 3.298, 1.431, 1.674, 2, alu)
flush("看台 · 弧形附楼东端小窗")
# Avoid the softbox shapes in windows and steel sign letters.
for ob in list(s.objects):
    if ob.type == "LIGHT" and ob.name not in keep and ob.data.type == "AREA":
        ob.visible_glossy = False
    if (
        ob.type != "MESH"
        or ob.name in keep
        or not ob.data.uv_layers
        or ob.data.uv_layers.active.name != "Survey UV"
    ):
        continue
    me = ob.data
    targets = {
        i
        for i, m in enumerate(me.materials)
        if m.name in [pink, pave, grid, cream0, "东区 · 小砖", "水廊 · 深灰石板"]
    }
    if not targets:
        continue
    trans = inv @ ob.matrix_world
    uv = me.uv_layers.active
    for face in me.polygons:
        if face.material_index not in targets or abs(face.normal.z) < 0.95:
            continue
        for idx in face.loop_indices:
            v = trans @ me.vertices[me.loops[idx].vertex_index].co
            uv.data[idx].uv = (v.x, v.y)

# Old boundary seats have no collision with the field itself. Keep old data unless a proxy was rebuilt.
