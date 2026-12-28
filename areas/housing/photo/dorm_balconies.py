"""Opening rhythm comes from the roof, divider and condenser positions, not a repeating kit."""
component("residence_detail")


def rs_strip(path, z, wid, height, mt):
    # A continuous strip avoids both corner gaps and stretched UVs on an arc.
    pts = []
    fs = []
    uv = []
    for j, (x, y) in enumerate(path):
        pts.extend([(x, y, z), (x, y+wid, z), (x, y+wid, z+height), (x, y, z+height)])
        if not j:
            continue
        a = (j-1)*4
        for e in range(4):
            b = (e+1)%4
            fs.append((a+e, a+4+e, a+4+b, a+b))
    fs += [(0, 1, 2, 3), tuple(range(len(pts)-1, len(pts)-5, -1))]
    build(pts, [tuple(reversed(q)) for q in fs], mt)
    # Keep the tile courses continuous as the outward normals rotate.
    start = len(uvs)-len(fs)*4
    run = 0
    for j in range(len(path)-1):
        nxt = run+dist(path[j], path[j+1])
        p = start+16*j+12
        uvs[p:p+4] = [(run, z), (nxt, z), (nxt, z+height), (run, z+height)]
        run = nxt


def rs_washing(x, y, z, w, k):
    """A bent clothes rail with a few independently draped sleeves, hems and hangers."""
    rod((x-w/2, y, z), (x+w/2, y, z), .017, RS_CAP, 7)
    for v in (-1, 1):
        a = x+v*(w/2-.14)
        rod((a, y, z), (a, y, z+.326), .012, RS_TRIM, 6)
    if rs_rand.random() < (.65 if k in (7, 10) else .235):
        return
    n = rs_rand.randint(2, 6)
    pitch = min(.46, (w-.28)/n)
    for j in range(n):
        u = x+(j-(n-1)/2)*pitch+rs_rand.uniform(-.048, .048)
        a = rs_rand.uniform(.136, min(.249, pitch*.53))
        b = rs_rand.uniform(.54, 1.125)
        col = "晾晒 · %02d" % rs_rand.choice((0, 0, 1, 2, 3, 4, 5, 6, 8, 10, 11, 15, 17))
        rod((u, y, z+.014), (u, y, z-.141), .008, RS_DARK, 5)
        twist = rs_rand.uniform(-.85, .85)
        points = []
        for row, (dz, radius) in enumerate(((.108, .36), (.19, 1.2), (.37, 1.05), (b, .89))):
            for t in range(7):
                f = t/3-1
                q = f*a*radius
                points.append((u+q+.032*sin(dz*5), y+q*twist+.027*sin(t*2.5+row*.48),
                               z-dz-.026*(f*f if row<2 else sin(t+row))))
        fs = [(j, j+7, j+8, j+1) for j in range(21) if j%7 != 6]
        build(points, fs, col)


def rs_bay(k, shape, pitch, levels, edge, last):
    arc = shape == "a"
    paired = pitch > 4.7
    continuous = k in (2, 3)
    half = pitch/2-(.081 if continuous else .318 if paired else .264)
    reach = 1.54 if continuous else (1.362 if arc else 1.478)
    curve = .731 if arc else 0
    count = 20 if arc else 1
    def at(t):
        return -reach-curve*(1-t*t)
    path = [(half*(2*i/count-1), at(2*i/count-1)) for i in range(count+1)]
    outline = [(-half, .025), *path, (half, .025)]
    wall_mt = "公寓 · 风化米白墙" if continuous else RS_WALL
    tile_mt = "公寓 · 灰白水刷石" if continuous else RS_BLUE_TILE
    top = .303+3.12*levels
    box(0, .135, .018, pitch, .27, .285, RS_BASE)
    if continuous:
        box(-pitch/2+.073, -.728, .045, .146, 1.572, top-.018, wall_mt)
        if last:
            box(pitch/2-.073, -.728, .045, .146, 1.572, top-.018, wall_mt)
    else:
        rs_pipe(-pitch/2+.048, -.121, .207, top-.253)
        if last:
            rs_pipe(pitch/2-.052, -.121, .207, top-.253)
    for i in range(levels):
        z = .303+i*3.12
        cuts = []
        for sign in ((-1, 1) if paired else (1,)):
            span = half if paired else 2*half
            centre = sign*half/2 if paired else 0
            door = centre+sign*(span*.5-.53)
            ww = min(1.723, span-1.286)
            win = centre-sign*(span*.5-.136-ww/2)
            cuts.extend([(door, z, .834, 2.453), (win, z+.816, ww, 1.637)])
            rs_glaze(door, z, .834, 2.453, 1, .394)
            box(door, .104, z+.04, .753, .044, .708, RS_PIPE)
            rs_window(win, z+.816, ww, 1.637, 2 if ww < 1.55 else 3)
            if i > 0 or continuous:
                rs_washing(centre, -reach+.197, z+2.647, span-.13, k)
        rs_wall(-pitch/2, pitch/2, z, z+3.12, cuts, wall_mt)
        if paired:
            box(0, -.5*(reach+curve-.205), z, .131, reach+curve-.191, 3.012, wall_mt)
        poly(outline, z-.149, .153, RS_EDGE)
        poly(outline, z+.004, .018, "窗内 · 旧水磨石")
        for a in (-1, 1):
            box(a*(half-.059), -reach/2, z+.011, .117, reach-.002, 1.035, tile_mt)
            box(a*(half-.059), -reach/2, z+1.046, .126, reach, .029, RS_CAP)
        if not i:
            rs_strip(path, z-.139, .139, 1.195, tile_mt)
            for j in range(round(half*2/.123)):
                t = (j+.5)/round(half*2/.123)*2-1
                box(half*t, at(t)+.04, z+1.035, .016, .019, 1.961, RS_TRIM)
            for h in (1.076, 2.66):
                rs_strip(path, z+h, .039, .031, RS_TRIM)
            for a in (-1, 1):
                for j in range(11):
                    box(a*(half-.039), -reach*(j+.5)/11, z+1.037, .018, .018, 1.958, RS_TRIM)
        else:
            rs_strip(path, z-.149, .147, .417, tile_mt)
            rs_strip(path, z+.396, .132, .646, tile_mt)
            for t in ((-.88, -.32, .32, .88) if paired else (-.69, .69)):
                box(half*t, at(t)+.038, z+.145, .134, .209, .404, RS_EDGE)
                box(half*t, at(t)-.065, z+.144, .136, .018, .406, RS_PIPE)
        rs_strip(path, z+1.041, .15, .036, RS_CAP)
        if not continuous:
            for j in range(2 if paired and not edge and rs_rand.random()>.24 else 1):
                # Units stand on the outer ends of the returns, never across the room windows.
                u = (-half+.029) if not edge else (-half+.13)
                rs_ac(u, -.641, z+1.784+j*.604, 1)
                for v in (-.261, .261):
                    box(u+v, -.322, z+1.733+j*.604, .042, .682, .048, RS_ALU)
        if last and rs_rand.random()<.9:
                rs_ac(half-.069, -.037, z+.587, -1)
        elif continuous and rs_rand.random()<.72:
            rs_ac(half-.49, -.049, z+.263)
    poly(outline, top-.165, .262, tile_mt)
    if not continuous:
        rs_strip(path, top-.187, .153, .492, tile_mt)
        poly(outline, top+.097, .065, RS_FELT)
        for a in (-1, 1):
            box(a*(half-.07), -reach/2, top+.084, .14, reach, .218, RS_EDGE)
        rs_strip(path, top+.305, .153, .021, RS_EDGE)
    else:
        box(0, -reach+.094, top-.12, pitch, .218, .786, wall_mt)
        box(0, -reach+.094, top+.666, pitch, .25, .055, RS_EDGE)
