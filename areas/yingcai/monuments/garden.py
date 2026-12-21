group("70 | 英才楼 · 雕塑周边与树下铺地")
T = Y
greens = []
# Trim only the V6 proxy hedge clumps whose crowns ran through the display.
for o in s.objects:
    if not o.name.startswith("英才 · 绿篱 ·"):
        continue
    x, y, z = H.inverted() @ o.location
    if 1.942 < x < 3.96 and -1.72 < y < 1.64:
        o.scale.x *= 0.716
        o.scale.y *= 0.734
        o.scale.z *= 0.79
        if x < 2.47:
            o.location += H.to_3x3() @ vv(0.337, 0.178, 0)
        greens.append(o.name)
print("Trimmed", greens, flush=True)
T = H
area("东院 · 树冠漫射光", (2.28, -3.54, 4.6), 249, 4.4, (1, 0.95, 0.874), (0, 0, 1.66))
area("东院 · 转角反射", (-2.61, -1.45, 3.56), 165, 3.59, (0.9, 0.95, 1), (0, 0, 1.55))
T = S
area("路口 · 林下反射", (0.6, -2.6, 4.45), 251, 3.68, (1, 0.96, 0.90), (0, 0, 1))
T = Y
