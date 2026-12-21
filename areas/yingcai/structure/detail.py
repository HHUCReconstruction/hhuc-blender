group("53 | 英才楼 · 压顶、分格缝与屋面排气")
at()
for a, b, c, d, z in [
    (-18.48, -6.36, -20.39, 20.78, N2 + 0.046),
    (-6.33, -0.36, -20.36, -0.67, N2 + 0.046),
    (-6.24, 12.73, 16.93, 20.78, N2 + 0.046),
    (31.491, 45.34, -25.89, -7.94, N3 + 0.127),
    (-21.05, -6.32, -37.83, -21.511, N3 + 0.127),
    (55.99, 68.31, -34.81, -19.653, N3 + 0.127),
    (49.63, 64.81, -53.747, -41.16, N3 + 0.127),
]:
    for xx in np.arange(a + 0.64, b - 0.29, 1.32):
        box(xx, (c + d) / 2, z, 0.032, d - c, 0.007, ze)
    for yy in np.arange(c + 0.791, d - 0.423, 5.2):
        box((a + b) / 2, yy, z, b - a, 0.027, 0.008, ze)
    for j in range(max(3, round((b - a) * (d - c) / 47))):
        x = R(a + 0.51, b - 0.51)
        y = R(c + 0.407, d - 0.392)
        box(x, y, z, 0.406, 0.376, 0.126, ze)
        box(x, y, z + 0.127, 0.44, 0.413, 0.059, ir)
for a, b, c, d in [
    (55.43, 74.02, 0.234, 6.683),
    (3.566, 46.04, -51.124, -34.373),
    (65.73, 85.94, -53.998, -40.696),
]:
    z = N6 if c > 0 else N2 if a > 50 else N5
    for x in np.arange(a + 0.24, b, 3.081):
        box(x, (c + d) / 2, z + 0.016, 0.081, d - c, 0.022, ze)
    for y in np.arange(c + 0.354, d, 3.225):
        box((a + b) / 2, y, z + 0.022, b - a, 0.095, 0.021, ze)
for x in [-17.66, -9.87, -6.55]:
    for y in [12.761, 16.991]:
        cyl(x, y, N2 + 0.048, 0.081, 0.635, ir)
        cyl(x, y, N2 + 0.669, 0.13, 0.062, ir)
for y in [15.22, 1.089]:
    box(34.041, y, N6 + 0.24, 54.04, 0.112, 0.123, co)
for j in range(25):
    x = R(8.4, 72.43)
    y = R(1.624, 14.92)
    if 45 < x < 53:
        continue
    box(x, y, N6 + 0.032, 0.316, 0.316, 0.096, ze)
    box(x, y, N6 + 0.13, 0.291, 0.295, 0.031, ir)
flush("屋顶 · 卷材接缝、集热基础与排气帽", 0.004)
# Reduce the specular glare in shaded glazing and introduce local streaking below the sills.
for mname in [iv, wt, ht]:
    m = M[mname]
    nodes(m)
    p = N.get("Principled BSDF")
    orig = p.inputs[0].links[0].from_socket
    c = node("TexCoord", -1955, -859)
    mapping = node("VectorMath", -1677, -833)
    mapping.operation = "MULTIPLY"
    mapping.inputs[1].default_value = (5.89, 5.89, 0.374)
    link(c.outputs["Object"], mapping.inputs[0])
    q = noise(mapping.outputs[0], 1, -1333, -893, 4)
    r = ramp(q, "726457", "fffefa", -950, -863, 0.24, 0.623)
    link(mult(orig, r, 0.278, -427, -788), p.inputs[0])
for mname in [gl + str(i) for i in range(7)]:
    p = M[mname].node_tree.nodes.get("Principled BSDF")
    p.inputs["Coat Weight"].default_value = 0.245
    p.inputs["Roughness"].default_value = 0.204
# A touch of reflected light under the eastern tree canopy.
area("东院反光", (67.7, -6.16, 6.46), 1020, 6.3, (0.974, 0.958, 0.945), (62.44, -12.44, 1.14))
