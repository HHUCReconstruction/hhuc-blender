"""两跑台阶、中央分级水槽、浅池、碎石和踏步石材分缝。"""
T = GYM
# E55 has handrails on the outer edges only. The inner edge is granite.
def gym_rail(x, y, z, length, rise):
    n = max(1, round(length/1.08))
    for i in range(n+1):
        cyl(x, y+i*length/n, z+i*rise/n-.09, .026, 1.051, GY_ALU, 10)
        cyl(x, y+i*length/n, z+i*rise/n-.047, .055, .082, steel, 12)
    for h in (.261, .508, .748, .954):
        rod((x, y, z+h), (x, y+length, z+rise+h), .033 if h>.9 else .018, GY_ALU, 10)


for k in (-1, 1):
    for level in (0, 1):
        y = -19.46 + 7.198*level
        z = .048 + 3.15*level
        for j in range(18):
            v = y + j*.322
            top = z + (j+1)*.175
            box(k*6.812, v+.161, .005, 9.774, .322, top-.005, "文体馆复核 · 踏步立面")
            box(k*6.812, v+.151, top-.032, 9.777, .348, .031, GY_SILL)
            box(k*1.904, v+.162, .028, .188, .326, top+.204, GY_STONE)
        box(k*6.812, y+6.497, .031 if not level else gz-.22, 9.776, 1.402, 3.167 if not level else .22, GY_SILL)
        gym_rail(k*11.628, y+.015, z+.164, 5.791, 2.986)
        gym_rail(k*11.628, y+5.806, z+3.15, 1.392, 0)
        a = (k*1.906, y, z+.35)
        b = (k*1.906, y+5.801, z+3.5)
        rod(a, b, .088, GY_STONE, 4)
        box(k*1.904, y+6.497, z+3.073, .19, 1.402, .353, GY_STONE)
    gym_rail(k*11.628, -5.064, gz, 4.611, 0)
box(0, -2.555, gz-.206, 23.451, 5.048, .206, GY_SILL)
box(0, -12.916, .022, 3.716, 1.437, 3.115, GY_STONE)
box(0, -12.914, 3.127, 3.656, 1.215, .026, "池岸 · 风掠暗水 1")
for level in (0, 1):
    v = -19.46+level*7.198
    for j in range(18):
        box(0, v+j*.322+.161, .025, 3.788, .323, .104+j*.175+level*3.15, GY_GREY)
    for j in range(5):
        x = (j-2)*.724
        rod((x, v+5.86, 3.15*level+3.104), (x, v+5.741, 3.15*level+3.157), .042, steel, 12)
# Bowed granite front and matching curved header. The original was a rectangular block.
for i in range(2):
    y, z = (-19.36, .098) if i==0 else (-6.51, gz)
    sign = 1 if i else -1
    radius = 1.84 if i else 2.147
    def gym_coping(t):
        return (t*radius, y+sign*(1.013+.314*(1-t*t)))
    gym_rim = [gym_coping(t/16) for t in range(-16, 17)]
    poly([(-radius, y), *gym_rim, (radius, y)], z-.031, .104, GY_STONE)
    poly([(-radius+.089, y), *[(x*.943, v-sign*.108) for x,v in gym_rim], (radius-.089, y)], z+.073, .018, "池岸 · 风掠暗水 1")
    for a, b in zip(gym_rim, gym_rim[1:]):
        poly([a, b, (b[0], b[1]-.097*sign), (a[0], a[1]-.097*sign)], z+.069, .253, GY_STONE)
    for k in (-1, 1):
        box(k*(radius-.067), y+sign*.52, z+.057, .136, 1.06, .266, GY_STONE)
    for j in range(5):
        x = (j-2)*.669
        cyl(x, y+.673*sign, z+.073, .103, .116, "若水旱喷 · 氧化黄铜", 16)
        cyl(x, y+.673*sign, z+.189, .081, .007, "灯罩", 16)
survey_batch(GY_FRONT, GY_SOURCE, .003, True, GYM)
for k in (-1, 1):
    for run in (0, 1):
        for i in range(18):
            y = -19.46+run*7.198+i*.322
            z = .048+run*3.15+i*.175
            for j in range(8):
                x = k*(2.118+j*1.262+(i%2)*.51)
                box(x, y+.161, z+.174, .006, .321, .0025, GY_GRID)
                box(x, y-.001, z, .008, .004, .143, GY_GRID)
            box(k*6.812, y+.021, z+.1749, 9.752, .014, .0016, GY_GRID)
            box(k*6.812, y+.046, z+.1749, 9.752, .006, .0016, GY_GREY)
for j in range(-12, 13):
    box(j*.922, -2.582, gz-.001, .007, 5.016, .002, GY_GRID)
for j in range(6):
    box(0, -.445-j*.912, gz-.001, 23.348, .006, .002, GY_GRID)
survey_batch(GY_METAL, GY_SOURCE, .00068, True, GYM)


def gym_scree():
    # Rework the two populations in place. A sheared fracture plane and split
    # edges replace the smooth river-pebble geometry. No floating top layer.
    rng = random.Random(59173)
    stones = sorted((o for o in s.objects if o.name.startswith(("中轴 · 流水叠石", "中轴水景 · 填缝碎石"))),
                    key=lambda o: o.name)
    assert len(stones) == 354
    for i, ob in enumerate(stones):
        old = ob.data
        assert old.users == 1
        q, j = divmod(i, 177)
        row, col = divmod(j, 10)
        cols = 7 if row==17 else 10
        x = ((col+.5+rng.uniform(-.21, .21))/cols-.5)*3.592
        y = -19.46+q*7.198+(.5+row+rng.uniform(-.26, .26))*.322
        z = .116+q*3.15+row*.175
        rx, ry, rz = rng.uniform(.162,.308), rng.uniform(.186,.293), rng.uniform(.127,.276)
        slope = rng.uniform(-.52, .52)
        bm = bmesh.new()
        n = rng.randrange(6, 10)
        for k, scale in ((-.95,.68), (-.246,1), (.532,.87), (.859,.567)):
            for p in range(n):
                a = (p+rng.uniform(-.18,.18))*tau/n
                u = scale*rng.uniform(.778,1.17)
                bm.verts.new((rx*u*cos(a), ry*u*sin(a), rz*(k+slope*cos(a)+rng.uniform(-.25,.23))))
        bmesh.ops.convex_hull(bm, input=list(bm.verts))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        # Fractured, slightly concave faces break up highlights at stair level.
        bmesh.ops.triangulate(bm, faces=list(bm.faces))
        bm.normal_update()
        inner = bmesh.ops.poke(bm, faces=list(bm.faces), center_mode="MEAN_WEIGHTED")
        for v in inner["verts"]:
            v.co += v.normal * rng.uniform(-.024,.014)
        coords = [tuple(v.co) for v in bm.verts]
        bm.verts.index_update()
        tris = [tuple(v.index for v in face.verts) for face in bm.faces]
        bm.free()
        global T
        T = GYM @ pose(x, y, z, rng.uniform(-pi, pi))
        mt = rng.choice(("文体馆复核 · 斑灰角砾", "文体馆复核 · 浅色角砾", "现场 · 馆石 石材 | 青灰", "文体馆复核 · 斑灰角砾"))
        build(coords, tris, mt)
        name = ob.name
        survey_batch(name, GY_SOURCE, .004, True)


gym_scree()
# Keep planted beds outside the undercroft entrances.
for ob in s.objects:
    if not ob.name.startswith(("东区 · 乔木.", "组团 · 灌木.", "体育馆 · 林缘绿带.", "文体馆 · 林下乔木.")):
        continue
    px, py, pz = (GYM.inverted() @ ob.matrix_world).translation
    if 11.8 < abs(px) < 23.45 and -5.21 < py < .46:
        ob.location += GYM.to_3x3() @ Vector((0, -6.831-py, 0))
T = W
