"""DJI_0118, 0175 / 0177 and the street panoramas. South facade order reads west to east."""
RS_PLANS = {
    # centre, south wall, width, depth, bay pattern, west/east returns, return depth, evidence
    2: (89.54, 194.58, 43.74, 12.65, "s"*12, 0, 0, 0, "22、24、63，西端挑廊敞开"),
    3: (89.18, 160.91, 43.44, 12.54, "s"*12, 0, 0, 0, "22、63，西面转角为三面封窗"),
    4: (90.47, 129.11, 38.48, 8.54, "aiaaaia", 11.86, 11.77, 5.624, "西南航拍与乐水园，树后排列推定"),
    6: (145.71, 194.48, 53.08, 10.42, "iasasasai", 0, 0, 0, "64、0118 末帧，浅屋面两处蓝色补顶"),
    7: (145.21, 160.97, 52.67, 10.25, "iasasasai", 0, 0, 0, "0118 第 553 帧，深屋面及直弧相间"),
    8: (144.21, 130.38, 51.52, 8.66, "aaxaasaa", 0, 0, 0, "38、39、0118 第 553 帧，计入首层密栏共六层，凹口西端推定"),
    10: (209.68, 194.72, 42.88, 9.24, "iaiaiaiaia", 0, 0, 0, "0118 首帧，西端小直台到东端宽弧台"),
    11: (209.58, 160.26, 44.88, 8.98, "aaaiaaa", 7.51, 7.64, 7.23, "0118 首帧、67、女生大院，浅色回翼屋面"),
    12: (209.19, 128.81, 45.35, 8.66, "aaaiaaa", 13.24, 13.42, 7.23, "0118 首帧，中央直台与两边各三列弧台，灰黑屋面"),
    14: (273.15, 194.81, 55.12, 8.64, "ai"*5+"a", 12.47, 12.39, 6.514, "海苑视角、40、柏的航拍，北侧转角封窗"),
    15: (272.64, 160.24, 55.38, 8.92, "ai"*5+"a", 12.97, 12.97, 7.23, "柏的宿舍与草坪水池、女生院内全景"),
    16: (272.19, 128.91, 55.08, 8.64, "ai"*5+"a", 12.93, 12.93, 7.23, "0175 第 33 帧、0177 第 473 帧，六弧五直及独立挑檐"),
}


def rs_bays(k, span, seq):
    # No.8 has a two-step notch. Use the surveyed cap joints as its boundaries.
    weights = ([1, 1, .52, 1, 1, .52, 1.24, 1.24] if k==8 else
               [.52 if v=="i" else 1 for v in seq])
    x = -span/2
    for j, (letter, r) in enumerate(zip(seq, weights)):
        w = r*span/sum(weights)
        off = (4.85 if j==2 else 3.54 if j==3 else 0) if k==8 else (
            .765 if k in (6, 7) and j in (0, 8) else 0)
        yield x+w/2, w, letter, off
        x += w


def rs_gallery(length, levels, start=.303, full=True):
    count = max(1, round(length/3.25))
    for i in range(levels):
        z = start+3.12*i
        cuts = []
        for j in range(count):
            x = length*((j+.5)/count-.5)
            w = length/count-(.139 if full else 1.045)
            h = 1.921 if full else 1.584
            cuts.append((x, z+.948, w, h))
            rs_window(*cuts[-1], 4 if full else 3, .433, not i)
        rs_wall(-length/2, length/2, z, z+3.12, cuts, RS_WALL)
        box(0, .138, z-.128, length, .281, .129, RS_EDGE)
        if full:
            box(0, -.017, z+.866, length, .066, .074, RS_EDGE)
    box(0, .138, .017, length, .278, start-.021, RS_BASE)
    for j in range(1, count, 4):
        rs_pipe(length*(j/count-.5), -.096, .117, levels*3.12+.063)


def rs_rear(k, P, w, d, wl, wr, ext, levels):
    global T
    ends = (-w/2, w/2)
    if ext:
        T = P @ pose((wl-wr)/2, d, 0, pi)
        rs_gallery(w-wl-wr, levels)
        for hand, wing in ((-1, wl), (1, wr)):
            x = hand*(w-wing)/2
            T = P @ pose(x, d+ext+1.626, 0, pi)
            rs_gallery(wing, levels)
            for i in range(levels+1):
                box(0, .819, .303+3.12*i-.143, wing+.044, 1.667, .153, RS_EDGE)
            box(0, .799, .303+3.12*levels+.01, wing+.054, 1.692, .062, RS_FELT)
            for v in (-1, 1):
                T = P @ pose(x+v*wing/2, d+ext+.813, 0, v*pi/2)
                rs_gallery(1.626, levels)
                T = P @ pose(x+v*wing/2, d+ext/2, 0, v*pi/2)
                for i in range(levels):
                    z = .303+i*3.12
                    cut = (0, z+.944, 1.181, 1.594)
                    rs_wall(-ext/2, ext/2, z, z+3.12, [cut], RS_WALL)
                    rs_window(*cut, 2)
                    box(0, -.003, z-.043, ext, .012, .026, RS_EDGE)
                box(0, .137, .018, ext, .277, .288, RS_BASE)
        return
    blocks = [(-.242*w, 9.46), (.242*w, 9.46)] if k in (2, 3) else [
        (-.365*w, 4.24), (-.084*w, 4.24), (.26*w, 4.24)]
    a = ends[0]
    reach = 1.86 if k in (2, 3) else .944
    for u, sw in blocks:
        b = u-sw/2
        T = P @ pose((a+b)/2, d, 0, pi)
        rs_gallery(b-a, levels, full=False)
        T = P @ pose(u, d+reach, 0, pi)
        rs_gallery(sw, levels, full=k in (2, 3))
        for v in (-1, 1):
            box(v*(sw-.224)/2, reach/2, .014, .224, reach, .29+levels*3.12, RS_WALL)
        a = u+sw/2
    T = P @ pose((a+ends[1])/2, d, 0, pi)
    rs_gallery(ends[1]-a, levels, full=False)


def rs_end(k, d, side, levels):
    global T
    base = T
    door_side = -1 if k in (2, 3, 6, 7) else 1
    mt = "公寓 · 风化米白墙" if k in (2, 3, 8) else RS_WALL
    # 4 号楼西山墙为普通平窗，只有 2、3 号楼在西端出挑。
    landing = k in (2, 3) and side < 0
    axis = -d*.25 if landing else 0
    box(0, .135, .016, d, .27, .287, RS_BASE)
    for i in range(levels):
        z = .303+3.12*i
        cuts = []
        if k==8 and side>0:
            locs = [(-2.761, 1.209), (.28, 1.278), (2.677, 1.203)]
        elif k in (2, 3):
            locs = [(d*v, 1.226) for v in (-.26, .11, .32)] if side>0 else []
        else:
            locs = [(.189, .854)]
        for u, ww in locs:
            if i==0 and side==door_side and abs(u)<1.57:
                continue
            cut = (u, z+(.927 if ww>1 else 1.083), ww, 1.601 if ww>1 else 1.369)
            cuts.append(cut)
            rs_window(*cut, 2, .342 if ww>1 else 0, not i)
        if not i and side==door_side:
            cuts.append((axis, z, 1.695, 2.363))
            rs_entry(axis, z, 1.695, 2.363, 2, "为学 | 湖蓝漆门", False)
            if not landing:
                box(0, -.597, z+2.486, 2.382, 1.341, .121, RS_EDGE)
                box(0, -.656, z+2.607, 2.417, 1.301, .039, RS_FELT)
            for j in range(2):
                box(axis, -.492-.351*j, .027, 2.016, .998, .276-.131*j, "台阶 | 火烧花岗岩")
        if landing and i:
            # L24 looks south, L22 looks north at the same open gallery end.
            # The three glazed faces at No.3 enclose only the projecting deck.
            cuts.append((axis, z, 1.948, 2.832))
            for hand in (-1, 1):
                x = axis+hand*1.042
                box(x, 3.352, z, .136, 6.168, 2.966, "窗内 · 灰白粉刷")
                box(x-hand*.071, 3.352, z, .012, 6.168, .126, RS_BASE)
            box(axis, 3.224, z-.012, 1.949, 6.45, .014, "窗内 · 旧水磨石")
        rs_wall(-d/2, d/2, z, z+3.12, cuts, mt)
        box(0, -.003, z-.043, d, .012, .025, RS_EDGE)
        if k==8 and side==1 and i in (1, 3, 4):
            rs_ac(-1.841, -.049, z+.323)
        if landing and i:
            box(axis, -.638, z-.15, 2.624, 1.352, .153, RS_EDGE)
            for h0, height in ((0, .247), (.386, .662)):
                box(axis, -1.247, z+h0, 2.614, .131, height, RS_BLUE_TILE)
                for hand in (-1, 1):
                    box(axis+hand*1.246, -.59, z+h0, .127, 1.184, height, RS_BLUE_TILE)
            # Short concrete ties bridge the open drainage slot on all three sides.
            box(axis, -1.272, z+.154, .114, .216, .346, RS_EDGE)
            for hand in (-1, 1):
                x = axis+hand*1.246
                box(x, -.644, z+.154, .214, .115, .346, RS_EDGE)
                for v in (-.058, -1.223):
                    box(x, v, z+.247, .125, .11, .139, RS_BLUE_TILE)
                if k==3:
                    T = base @ pose(axis+hand*1.305, -.65, 0, hand*pi/2)
                    rs_glaze(0, z+1.048, 1.298, 1.922, 2, .437, blind=False, y=.053)
                    T = base
            if k==3:
                rs_glaze(axis, z+1.048, 2.541, 1.922, 3, .437, y=-1.242, blind=False)
    if landing:
        box(axis, -.641, .303+levels*3.12-.147, 2.721, 1.446, .174, RS_EDGE)
    if side==1 or k in (2, 3, 6, 7, 14, 15, 16):
        rs_disc(-1.206 if k==8 else (-d*.5+1.853)*side, 6.476 if k==2 else 5.704)


def rs_dorm(k, spec):
    global T
    x, y, w, d, seq, wl, wr, ext, evidence = spec
    tag = str(k)+" 号楼 · "
    label = tag+"楼体、山墙、楼梯窗及屋顶"
    group(s.objects[label].users_collection[0].name)
    source = "DJI_0118、"+evidence+"。遮挡处窗扇、晾晒与设备分布为同楼推定"
    P = W @ pose(x, y)
    slots = list(rs_bays(k, w, seq))
    levels, top = 6, 19.023
    rs_rand.seed(118000+k)
    rs_rear(k, P, w, d, wl, wr, ext, levels)
    for hand in (-1, 1):
        T = P @ pose(hand*w/2, d/2, 0, hand*pi/2)
        rs_end(k, d, hand, levels)
    T = P
    if k==8:
        # Move the georeferenced cap and its UVs up by precisely one storey.
        s.objects[label].location.z += 3.12
        bpy.context.view_layer.update()
    for j, (u, width, code, off) in enumerate(slots):
        if j and off != slots[j-1][3]:
            old = slots[j-1][3]
            box(u-width/2, (old+off)/2, .022, .209, abs(old-off), top-.022, RS_WALL)
        for i in range(levels+1):
            box(u, (d+off)/2, .303+3.12*i-.162, width, d-off-.02, .154, "窗内 · 顶棚")
        if not (k==8 and j in (2, 3)):
            cyl(u, .558, top+.036, .059, .474, RS_PIPE, 8)
            cyl(u, .558, top+.023, .129, .083, RS_FELT, 10)
    for xa, xb, yy in ((-w/2, w/2, d-.089), (-w/2, w/2, .097)):
        if k==8 and yy<1:
            continue
        rod((xa, yy, top+.527), (xb, yy, top+.527), .012, RS_ALU, 7)
        for u in np.arange(xa+.14, xb, 2.1):
            cyl(u, yy, top+.297, .012, .238, RS_ALU, 6)
    rs_save(label, source, retain=lambda m, a, b, z, dx, dy, dz:
            z > top-.13 and b>y-.39 and dz<1.5,
            正面分组=seq, 影像层数=levels, 正面开间数=len(seq), **{"地上层数（影像估算）":levels})
    # Use the existing names when possible, recording the alias if the old shape was wrong.
    old = {int(o.name[-2:]):o.name for o in s.objects if o.name.startswith(tag) and "阳台组 " in o.name}
    for j, (u, width, code, off) in enumerate(slots, 1):
        T = P @ pose(u, off)
        if code=="x":
            for i in range(levels):
                z = .303+3.12*i
                cut = (0, z+.903, width-.422, 1.749)
                rs_wall(-width/2, width/2, z, z+3.12, [cut], RS_WALL)
                rs_window(*cut, 4)
            box(0, .135, .023, width, .27, .281, RS_BASE)
            rs_save(tag+"凹入楼梯间采光窗", source, 影像层数=levels)
            continue
        name = tag+("弧形" if code=="a" else "平直")+"阳台组 %02d"%j
        rs_bay(k, code, width, levels, j==1, j==len(slots))
        rs_save(name, source, old.get(j), 影像层数=levels, 楼号=k, 自西向东=j, 柱距=width, 阳台形式=code)
    T = W
    print("Residence", k, seq, flush=True)


for rs_number, rs_spec in RS_PLANS.items():
    rs_dorm(rs_number, rs_spec)
