"""Assemble wall and railing bays in the campus frame, one editable mesh per run."""
component("geometry")
M = {m.name: m for m in bpy.data.materials}
group("236 | 外围 · 校界围栏与院墙")
steel = "校门 · 深色轮架"
edge = "北区 · 炭灰压顶"
stone = "校门 · 路缘旧侧石"
grey = "北区 · 阴角旧水泥"
render = "北区 · 浅灰抹面"
concrete = "工训 · 旧混凝土"
dark = "研究生楼 · 炭灰板"
pale = "西门 · 银灰铝板"
sill = "石材 | 青灰"
iron = "东区 · 灰黑铝板"
posts = set()
built = []


def section(x, z, w, depth, height, mat, inset=0.0):
    # Narrow sloping arris on exposed stone edges, independent of bevel LOD.
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    build([(x + a * (w / 2 - t), b * (depth / 2 - t), h)
           for t, h in [(0, z), (inset, z + height)] for a, b in corners],
          [(3, 2, 1, 0), (4, 5, 6, 7)] +
          [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)], mat)


def pier(x, kind):
    if kind == "white":
        section(x, -.22, .349, .357, 2.434, dark)
        section(x, 2.214, .413, .416, .06, edge, .012)
        return
    if kind == "yard":
        section(x, -.22, .36, .413, 2.368, "工训 · 刷白")
        return
    if kind == "wall":
        section(x, -.22, .358, .389, 2.665, render)
        section(x, 2.445, .436, .452, .09, grey)
        section(x, 2.535, .436, .452, .032, grey, .022)
        return
    if kind == "pale":
        section(x, -.22, .158, .21, .64, stone)
        section(x, .42, .088, .094, 1.44, pale)
        section(x, 1.86, .104, .108, .032, pale, .009)
        return
    section(x, -.22, .394, .418, .626, grey)
    section(x, .406, .394, .418, .048, stone, .025)
    section(x, .454, .322, .356, 1.484, dark)
    section(x, 1.938, .334, .367, .036, edge)
    section(x, 1.974, .393, .424, .065, stone)
    section(x, 2.039, .393, .424, .038, stone, .028)


def rail_bay(center, width, light):
    # Use real square pickets. Rails are welded to the back, so their faces
    # remain distinct at grazing angles and the lowest rail ties every rod.
    start = center - width / 2
    section(center, -.22, width - .05, .24, .56, grey)
    section(center, .34, width - .05, .283, .054, stone)
    section(center, .394, width - .05, .283, .019, stone, .013)
    offset = .05 if light else .147
    length = width - 2 * offset
    metal = pale if light else steel
    for z in ([.55, 1.48] if light else [.478, 1.568, 1.746]):
        box(center, .013, z, length, .043, .039, metal)
        for side in [-1, 1]:
            box(center + side*(length/2-.027), .013, z-.024, .056, .062, .086, metal)
    count = max(3, round(length / (.182 if light else .152)) - 1)
    for j in range(count):
        x = start + offset + (j+1)*length/(count+1)
        if light:
            box(x, -.027, .438, .042, .043, 1.31, metal)
            section_tip = 1.748
            box(x, -.027, section_tip, .045, .046, .011, metal)
        else:
            box(x, -.017, .43, .022, .024, 1.414, metal)
            box(x, -.017, 1.841, .034, .033, .022, metal)
            rod((x, -.017, 1.863), (x, -.017, 1.953), .026, steel, 4, .002)
    return count


def panel(center, width, kind):
    if kind == "yard":
        section(center, -.22, width, .19, 2.204, "东区 · 暖灰外墙")
        section(center, 1.984, width, .292, .156, sill)
    elif kind == "white":
        section(center, -.22, width - .16, .222, .421, stone)
        section(center, .201, width - .16, .218, 1.912, render)
        section(center, 2.113, width - .16, .299, .08, dark)
        section(center, 2.193, width - .16, .299, .021, dark, .013)
    else:
        # The first two courses are darker where rain splashes back.
        section(center, -.22, width - .12, .257, .513, "工训 · 坡道挡墙")
        section(center, .293, width - .12, .25, 1.992, grey)
        section(center, 2.285, width - .12, .327, .119, edge)
        section(center, 2.404, width - .12, .327, .025, edge, .015)


def corner_walk(row):
    # The public walk sits outside the chord line. Intersect neighbouring
    # offsets at each joint so the paving does not overlap in the bend.
    i = route.index(row)
    def normal(r):
        p, q = r["a"], r["b"]
        return Vector((p[1]-q[1], q[0]-p[0])).normalized()
    def joint(neighbour):
        n, other = normal(row), normal(neighbour)
        return (n + other) / (1 + n.dot(other))
    p, q = Vector(row["a"]), Vector(row["b"])
    u, v = joint(route[i-1]), joint(route[i+1])
    def strip(t, end, left, right, top, base, material):
        def point(at, distance, level):
            xy = (p + distance*u).lerp(q + distance*v, at)
            pos = T.inverted() @ (W @ Vector((*xy, level)))
            return tuple(pos)
        build([point(at, offset, level) for level in (base, top)
               for at, offset in [(t,left),(end,left),(end,right),(t,right)]],
              [(3,2,1,0),(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)], material)
    strip(0, 1, .07, 3.31, .119, -.21, concrete)
    count = round(row["length"] / .86)
    for j in range(count):
        a, b = (j+.004)/count, (j+.996)/count
        strip(a, b, 3.26, 3.418, .186, .092, stone)
        strip(a, b, 1.48, 1.788, .125, .117, "校门 · 淡黄道线")
        for n in range(4):
            strip(a, b, 1.51+n*.073, 1.54+n*.073, .132, .125, "校门 · 淡黄道线")


def build_run(label, pieces):
    global T
    pickets = bays = 0
    for row in pieces:
        kind, a, b, n = (row[key] for key in ("kind", "a", "b", "bays"))
        T = W @ pose(*a, 0, atan2(b[1] - a[1], b[0] - a[0]))
        length = dist(a, b)
        if kind == "join":
            # The old pier is at a. The end return overlaps the edge of the
            # earlier panel, without laying a second cap on top of the pier.
            section(length / 2, -.18, length+.045, .248, 2.463, grey)
            section(length / 2, 2.283, length+.045, .317, .143, edge)
            continue
        if kind == "old":
            if label.startswith("训练场"):
                # Existing south fence starts at +51 mm. Continue its footing
                # down through the verge, including the pads below the piers.
                section(length/2, -.23, length, .193, .282, sill)
                for x in np.arange(0, length, 4.479):
                    section(length-x, -.23, .36, .413, .281, sill)
            continue
        if label in ("东北临街段", "东北弧角", "晋陵北路北段"):
            corner_walk(row)
        step = length / n
        for j in range(n+1):
            pt = a if j == 0 else b if j == n else None
            # Shared corners have a single pier. Two gate piers are supplied
            # by north_two and the two original south walls have end piers.
            if pt is None or pt not in posts:
                pier(j*step, kind)
                if pt is not None:
                    posts.add(pt)
            if j == n:
                break
            mid = (j+.5)*step
            if kind in ("iron", "pale"):
                pickets += rail_bay(mid, step, kind == "pale")
            else:
                panel(mid, step, kind)
            bays += 1
    ob = flush("校界 · " + label)
    ob["分跨数"] = bays
    ob["竖杆数"] = pickets
    ob["轴线长度"] = round(sum(a["length"] for a in pieces), 3)
    ob["校界分段"] = label
    ob["说明"] = "航片及全景定位。树下走向、具体柱距和高度为估计。"
    built.append(ob.name)


posts.update([(305.3, 244.44), (311.48, 244.44), (234.559, -79.771),
              (173.44, -79.771), (-239.472, -65.67)])
for label in dict.fromkeys(row["label"] for row in route):
    pieces = [row for row in route if row["label"] == label]
    if pieces[0]["bays"] or label in ("训练场东墙", "训练场西墙"):
        build_run(label, pieces)
run_part("north_two")
run_part("west_front")
T = W
