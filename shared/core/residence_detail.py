"""Recessed openings and small fittings for the residential quarter and the south annex."""
import random

component("survey_detail")
RS_ALU = "公寓 · 银灰铝框"
RS_CAP = "不锈钢 · 横向拉丝"
RS_DARK = "东区 · 灰黑铝板"
RS_BACK = "窗内 · 窗间背板"
RS_TRIM = "北门双楼 · 铝合金本色"
RS_WHITE = "白漆"
RS_BASE = "公寓 · 勒脚"
RS_SEAL = "黑色密封胶"
RS_BLUE = "公寓 · 搪瓷蓝"
RS_WALL = "宿舍区 · 米灰细面砖"
RS_BLUE_TILE = "宿舍区 · 浅青灰马赛克"
RS_EDGE = "宿舍区 · 檐下旧砂浆"
RS_PIPE = "宿舍区 · 浅灰落水管"
RS_FELT = "宿舍区 · 泛水卷材"
RS_EDITS = []
RS_ALIASES = {}
rs_rand = random.Random(1750186)
tile(RS_WALL, "dad8ce", "e6e3da", "bdbbb4", .196, .096, .00155)
tile(RS_BLUE_TILE, "b9c5c8", "d9dbd5", "9ca7a7", .048, .048, .00118)
for key, a, b, r, f, dep in [
    (RS_EDGE, "928e84", "d3d0c7", .85, 2.95, .00145),
    (RS_PIPE, "bdbcb6", "e8e7e1", .57, 3.2, .00027),
    (RS_FELT, "292c2e", "5b5651", .83, 6.0, .0013),
]:
    grain(key, a, b, r, f, dep)


def rs_save(label, source, old_name=None, retain=None, **attrs):
    """Keep measured roof UVs, the original grouping and user properties. Unlink only this instance."""
    old_name = old_name or label
    old = s.objects.get(old_name)
    props = {}
    if old:
        group(old.users_collection[0].name)
        mesh = old.data
        for k in old.keys():
            props[k] = old[k].to_list() if hasattr(old[k], "to_list") else old[k]
        if retain:
            survey_remove(old_name, W, lambda *a: not retain(*a))
            idx = len(verts)
            verts.extend(tuple(old.matrix_world @ v.co) for v in mesh.vertices)
            uvs.extend(tuple(v.uv) for v in mesh.uv_layers.active.data)
            for p in mesh.polygons:
                faces.append(tuple(idx + v for v in p.vertices))
                ids.append(mesh.materials[p.material_index].name)
        bpy.data.objects.remove(old, do_unlink=True)
        if not mesh.users:
            bpy.data.meshes.remove(mesh)
        if old_name != label:
            RS_ALIASES[label] = old_name
    ob = survey_batch(label, source)
    for k, v in {**props, **attrs}.items():
        ob[k] = v
    ob["影像依据"] = source
    RS_EDITS.append(label)
    return ob


def rs_glaze(x, z, w, h, n=2, head=.38, metal=RS_ALU, y=.127, blind=True, bars=False):
    """Local wall face y=0. Recess is measured to the centre of the outer sash."""
    if blind:
        box(x, y+.327, z, w+.008, .029, h, RS_BACK)
        if rs_rand.random() < .68:
            c = rs_rand.choice(("窗内 · 浅灰帘", "窗内 · 米色布帘", "窗内 · 青灰布帘"))
            f = rs_rand.uniform(.12, .66)
            hand = rs_rand.choice((-1, 1))
            u = x+hand*w*(1-f)/2
            box(u, y+.24, z+.012, w*f, .029, h-.024, c)
            for j in range(3):
                box(u+hand*w*f*(.35*j-.42), y+.213, z+.02, .037, .03, h-.04, c)
    box(x, y+.031, z+.014, w-.022, .013, h-.029, "窗玻璃 | "+str(rs_rand.randrange(8)))
    frame(x, y, z, w, h, .047, .077, metal)
    for j in range(1, n):
        box(x+w*(j/n-.5), y-.007, z+.044, .042, .071, h-.088, metal)
    if head:
        box(x, y-.012, z+h-head, w-.082, .075, .046, metal)
    if bars:
        for j in range(round(w/.13)):
            box(x-w/2+(j+.5)*w/round(w/.13), y-.1, z, .016, .018, h, RS_TRIM)
        for a in (.21, h-.28):
            box(x, y-.11, z+a, w, .026, .023, RS_TRIM)


def rs_wall(left, right, base, top, cuts, mt, d=.27):
    """Break masonry at the jambs. Each opening is (centre, bottom, width, height)."""
    def piece(a, b, z, hi):
        if b-a > .001 and hi-z > .001:
            box((a+b)/2, d/2, z, b-a, d, hi-z, mt)
    edge = left
    for u, z, w, h in sorted(cuts):
        a, b = u-w/2, u+w/2
        assert a >= edge-.002 and b <= right+.002 and top >= z+h-.002, (left, right, edge, u, z, w, h, top)
        piece(edge, a, base, top)
        piece(a, b, base, z)
        piece(a, b, z+h, top)
        edge = b
    piece(edge, right, base, top)


def rs_window(x, z, w, h, n=2, head=.37, bars=False):
    rs_glaze(x, z, w, h, n, head, bars=bars)
    box(x, .078, z-.034, w+.078, .211, .037, RS_EDGE)


def rs_pipe(x, y, base, h):
    cyl(x, y, base, .053, h, RS_PIPE, 10)
    for t in np.arange(base+.34, base+h-.08, 3.12):
        cyl(x, y, t, .064, .061, RS_TRIM, 10)
        box(x, y*.49, t+.02, .037, abs(y), .022, RS_ALU)
    rod((x, y, base+h-.08), (x, .014, base+h+.05), .053, RS_PIPE, 9)


def rs_ac(x, y, z, hand=1):
    """Condenser, wall brackets, fan guard, pipe bend. y is distance to the rear casing."""
    for k in (-1, 1):
        u = x+k*.267
        box(u, y-.162, z-.046, .036, .462, .046, RS_ALU)
        rod((u, y-.33, z-.054), (u, y+.045, z-.28), .016, RS_ALU, 5)
    box(x, y-.166, z, .743, .334, .509, "旧空调外壳")
    fx = x-.094*hand
    rod((fx, y-.332, z+.249), (fx, y-.345, z+.249), .207, RS_DARK, 20)
    rod((fx, y-.345, z+.249), (fx, y-.358, z+.249), .051, RS_TRIM, 10)
    for j in range(-5, 6):
        box(fx, y-.357, z+.249+.037*j, 2*sqrt(.21**2-(.037*j)**2), .014, .011, RS_PIPE)
    box(x+.241*hand, y-.339, z+.351, .108, .011, .029, RS_ALU)
    u = x+.366*hand
    rod((u, y-.18, z+.11), (u+.112*hand, y-.155, z+.045), .024, RS_PIPE, 6)
    rod((u+.112*hand, y-.155, z+.045), (u+.138*hand, .022, z+.27), .024, RS_PIPE, 6)


def rs_entry(x, z, w, h, n=2, mt=RS_DARK, glass=True):
    box(x, .75, z, w+.022, .034, h, RS_BACK)
    rs_glaze(x, z, w, h, n, .418, mt, .163, False)
    for i in range(n):
        u = x+w*((i+.5)/n-.5)
        if not glass:
            box(u, .153, z+.053, w/n-.054, .05, h-.493, mt)
            box(u, .121, z+1.076, .182, .023, .732, RS_BACK)
            box(u, .098, z+1.096, .147, .024, .69, "外窗3")
        box(u, .118, z+.036, w/n-.04, .048, .138, mt)
        a = u+(1 if i%2 == 0 else -1)*(w/(2*n)-.125)
        rod((a, .042, z+.817), (a, .042, z+1.425), .015, RS_CAP, 8)
        for hh in (.854, 1.391):
            box(a, .09, z+hh, .024, .103, .023, RS_CAP)


def rs_disc(x, z, size=.463):
    for y, r, mt in [(0, 1, RS_ALU), (.061, .955, RS_WHITE), (.073, .886, RS_BLUE)]:
        rod((x, -y, z), (x, -(.061 if not y else .073 if y==.061 else .082), z), r*size, mt, 40)
