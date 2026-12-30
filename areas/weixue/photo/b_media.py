"""B219 media office. View from the corridor side toward the west windows.

The two 2022-09-21 photos a42ebe408ecdc1cb51 and 1da208c0598a0e93fe
share one camera side. Use the existing B-wing datum, not a second room plan.
"""
from math import pi, cos, sin
from mathutils import Vector, Matrix
import bmesh

component("survey_detail")
MEDIA_REF = ("B219 校友手绘图、面向西窗的两张 2022 年室内照和面向公告栏的补图。"
             "走廊墙两端各有一门。左侧边桌，中央拼桌与格布长桌，右侧紧邻 B218 的墙按补图布置公告栏、"
             "挂钟、钢柜和柜机。标志据校友原稿重制。门扇开向、桌椅间距、柜机下部进风口、背面和吊顶标高按比例估计。")
MEDIA_ROOM = "为学室内 · B219 · 传媒中心"
MEDIA_LABEL = "为学室内 · B219 · 窗帘、文件柜与工作桌"
MEDIA_BASE = W @ pose(B2_AXIS, B2_START - 2*B2_SPAN, B2_FLOOR, pi/2)
MEDIA_BAYS = ((.9185, 2.28), (3.912, 5.274))


def media_openings():
    # The old western sash went through the partition. Keep B218's far jamb,
    # the floor bands and parapet, and all openings on the floor below.
    for shell, label in enumerate(("西天井敞廊 · 西立面", "为学围护 · 西天井敞廊")):
        obj = s.objects[label]
        local = MEDIA_BASE.inverted() @ obj.matrix_world
        shift = local.inverted().to_3x3() @ Vector((1, 0, 0))
        mesh = obj.data
        assert mesh.users == 1 and mesh.uv_layers.get("HHUC_Drips")
        bm = bmesh.new()
        bm.from_mesh(mesh)
        parts = []
        for seed in bm.verts:
            if seed.tag:
                continue
            pending, part = [seed], []
            while pending:
                v = pending.pop()
                if v.tag:
                    continue
                v.tag = True
                part.append(v)
                pending.extend(e.other_vert(v) for e in v.link_edges)
            low, high = (op([local @ v.co for v in part], axis=0) for op in (np.min, np.max))
            if low[1] < 4.19 or low[2] < .81 or high[2] > 3.0 or high[0] > 8.1:
                continue
            if shell and not (3.64 < low[0] < 3.66 and 5.2 < high[0] < 5.21):
                continue
            parts.append((part, low[0]))
        assert len(parts) == (2 if shell else 37), (label, len(parts))
        for part, x0 in parts:
            # Duplicating connected pieces also retains glass slots, per-face
            # rain attributes and the second texture channel used in Unreal.
            if shell:
                spans = [(3.6496, 5.2066, 2.28, 3.912), (3.6496, 5.2066, 5.274, 5.974)]
            elif x0 < 4:
                spans = [(.9185, 3.6496, a, b) for a,b in MEDIA_BAYS]
            else:
                spans = [(5.2066, 7.9378, 5.974, 7.9378)]
            for i, (a, b, c, d) in reversed(list(enumerate(spans))):
                points = part
                if i:
                    geom = part + list({e for v in part for e in v.link_edges}) + list({f for v in part for f in v.link_faces})
                    points = [v for v in bmesh.ops.duplicate(bm, geom=geom)['geom'] if isinstance(v,bmesh.types.BMVert)]
                for v in points:
                    x = (local @ v.co).x
                    # Keep reveal and sill overhangs, remap only the clear span.
                    dx = c-a + min(1, max(0, (x-a)/(b-a))) * (d-c-b+a)
                    v.co += shift * dx
                    if shell:
                        for loop in v.link_loops:
                            # Keep the ceramic courses aligned on the changed piers.
                            normal = local.to_3x3() @ loop.face.normal
                            if abs(normal.y) > .95:
                                loop[bm.loops.layers.uv[0]].uv.x -= dx * normal.y
        bm.normal_update()
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()
        obj["B219西窗"] = MEDIA_REF
        SR_EDITS.add(label)


def media_palette():
    for key, col, rough, metal in [
        ("米灰钢柜", "c2b499", .47, .19), ("柜板内衬", "807868", .63, .08),
        ("暖白塑壳", "e1dfd3", .43, 0), ("打印纸", "eeeae0", .68, 0),
        ("炭黑软胶", "212326", .68, 0), ("息屏玻璃", "142029", .23, .21),
        ("蓝灰格布", "737c82", .94, 0), ("织线", "c6c8c1", .85, 0),
        ("粉色软垫", "e9a6b4", .74, 0), ("枣红烤漆", "93383c", .39, .12),
        ("蓝塑凳", "1286bf", .39, 0), ("亚光银", "a9aba7", .37, .53),
        ("深红按键", "a93948", .51, 0), ("浅粉按键", "efc3cc", .51, 0),
        ("浅蓝遮光布", "d1e9eb", .79, 0), ("格缝", "756f69", .82, 0)]:
        name = "传媒中心 · " + key
        shader = mat(name, col, rough, metal)
        if key == "浅蓝遮光布":
            m = M[name]
            m["HHUC_window"] = "roller"
            m["HHUC_tint"] = list(rgb(col)[:3])
            m["HHUC_opacity"] = .935
            m["HHUC_roughness"] = rough
            shader.inputs["Alpha"].default_value = .935
            m.surface_render_method = 'DITHERED'



def media_m(key):
    return "传媒中心 · " + key


MB_WOOD = media_m("清漆木皮")
MB_EDGE = MB_WOOD
MB_CLOTH = media_m("灰格织物")
MB_ABS = media_m("柜机象牙白外壳")
MB_BOARD = media_m("墨绿板面")
MB_CEILING = media_m("矿棉吸音板")
MB_DARK = "馆内 | 书架实木封板"
MB_WHITE = media_m("暖白塑壳")
MB_PAPER = media_m("打印纸")
MB_STEEL = media_m("钢柜烤漆")
MB_RECESS = media_m("柜板内衬")
MB_BLACK = media_m("炭黑软胶")
MB_SILVER = media_m("亚光银")
MB_WINE = media_m("枣红烤漆")
MB_PINK = media_m("粉色软垫")
MB_BLUE = media_m("蓝塑凳")


def media_round(x, y, z, w, d, h, r, m):
    # Quarter-circle corners on cabinet tops, keys, equipment and edge banding.
    poly([(x + sx*(w/2-r) + r*cos(t), y + sy*(d/2-r) + r*sin(t))
          for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))
          for t in (i*pi/2 + k*pi/8 for k in range(5))], z, h, m)


def media_tube(points, radius, m):
    for a,b in zip(points,points[1:]):
        rod(a,b,radius,m,10)


def media_windows():
    for j, (a,b) in enumerate(MEDIA_BAYS):
        x, w = (a+b)/2, b-a
        bottom = (1.574, 2.136)[j]
        # The bars sit in the outside reveal. A single thin blind hangs inside.
        box(x,4.253,.953,w+.058,.282,.025,MB_WHITE)
        for k in range(1,10):
            u = a+w*k/10
            rod((u,4.377,.975), (u,4.377,2.858), .009, MB_WHITE)
        for z in (1.031,1.996,2.808):
            box(x,4.377,z,w,.018,.024,MB_WHITE)
        for u in (a-.046,b+.046):
            box(u,4.149,2.857,.026,.105,.105,MB_WHITE)
        rod((a-.037,4.129,2.914),(b+.037,4.129,2.914),.037,MB_WHITE,20)
        l, r = a-.024, b+.024
        build([(l,4.092,bottom),(r,4.092,bottom),(r,4.092,2.915),(l,4.092,2.915)],
              [(0,1,2,3)],media_m("浅蓝遮光布"))
        rod((l,4.092,bottom),(r,4.092,bottom),.013,MB_SILVER,16)
        end = a-.042 if j==0 else b+.042
        for u in (end-.011,end+.011):
            rod((u,4.106,1.262),(u,4.106,2.9),.0019,MB_WHITE,6)
        box(end,4.106,1.249,.025,.01,.016,MB_WHITE)
    # Neutral speckled terrazzo in a square grid, local axes follow the walls.
    box(2.87,2.155,.0005,5.605,4.09,.003,media_m("格缝"))
    for i in range(10):
        for j in range(7):
            a,b = max(.068, .27+(i-1)*.60), min(5.672,.27+i*.60)
            c,d = max(.109,.102+j*.6),min(4.201,.702+j*.6)
            box((a+b)/2,(c+d)/2,.0035,b-a-.0028,d-c-.0028,.0045,"英才内装 · 米灰水磨石")
    box(2.87,4.19,.008,5.60,.020,.092,B2_EDGE)
    for u in (.028, 5.712):
        box(u,4.191,0,.056,.022,3.494,B2_WALL)



def media_desk(x, y, length, depth, turn=0, top=.768):
    global T
    T = MEDIA_BASE @ pose(x,y,0,turn)
    for side in (-1,1):
        for z in (-1,1):
            a,b = side*(length/2-.057), z*(depth/2-.055)
            box(a,b,.008,.046,.046,.016,MB_BLACK)
            box(a,b,.024,.048,.048,top-.056,MB_WOOD)
        box(side*(length/2-.057),0,top-.173,.032,depth-.138,.142,MB_WOOD)
        box(0,side*(depth/2-.055),top-.166,length-.14,.023,.137,MB_DARK)
    for side in (-1,1):
        a=side*(length-.148)/4
        box(a,-depth/2+.029,top-.157,(length-.16)/2,.021,.115,MB_WOOD)
        for u in (a-.053,a+.053):
            rod((u,-depth/2+.02,top-.10),(u,-depth/2+.004,top-.10),.0055,MB_SILVER)
        rod((a-.056,-depth/2+.004,top-.1),(a+.056,-depth/2+.004,top-.1),.006,MB_SILVER)
    media_round(0,0,top-.032,length-.005,depth-.005,.025,.016,MB_WOOD)
    media_round(0,0,top-.007,length,depth,.007,.018,MB_EDGE)
    T = MEDIA_BASE


def media_iron(x,width,tall):
    global T
    T = MEDIA_BASE @ pose(x,3.945)
    # Plinth, sliding doors, recessed pulls, bank of drawers, glazed upper shelf.
    box(0,0,.008,width-.043,.365,.06,MB_RECESS)
    box(0,0,.068,width,.422,.915,MB_STEEL)
    box(0,-.211,.09,width-.032,.012,.856,MB_RECESS)
    for side in (-1,1):
        off = side*width*.239
        d = -.234 + side*.008
        box(off,d,.1,width*.478-.003,.016,.56,MB_STEEL)
        box(off+side*(width*.239-.046),d-.009,.30,.027,.007,.103,MB_BLACK)
        box(off+side*(width*.239-.046),d-.014,.315,.018,.004,.077,MB_RECESS)
        for j in range(2):
            z = .675+j*.144
            box(off,-.227,z,width*.474,.018,.138,MB_STEEL)
            box(off,-.238,z+.044,.127,.009,.041,MB_BLACK)
            box(off,-.245,z+.076,.13,.013,.009,MB_SILVER)
            rod((off,-.238,z+.107),(off,-.248,z+.107),.011,MB_SILVER)
    media_round(0,0,.981,width+.005,.44,.021,.005,MB_STEEL)
    if tall:
        box(0,0,1.002,width,.437,.41,MB_STEEL)
        box(0,-.221,1.01,width-.036,.01,.39,MB_RECESS)
        for i in range(3):
            z = 1.014+i*.129
            box(-.211,-.23,z,.398,.016,.123,MB_STEEL)
            box(-.211,-.242,z+.043,.119,.01,.039,MB_BLACK)
            if i==2:
                box(-.211,-.242,z+.082,.067,.008,.036,MB_PAPER)
        box(.205,-.23,1.014,.406,.016,.381,MB_STEEL)
        box(.05,-.242,1.20,.033,.019,.127,MB_BLACK)
        rod((.054,-.249,1.13),(.054,-.265,1.13),.012,MB_SILVER)
        for a,b,tilt in ((.115,1.229,.14),(.18,1.211,-.17),(.28,1.14,.04)):
            base=T
            T = base @ pose(a,-.24,b) @ Matrix.Rotation(tilt,4,'Y')
            box(0,0,0,.052,.002,.071,MB_WINE)
            for z in (.013,.02,.043):
                box(0,-.0016,z,.03,.001,.002,MB_PAPER)
            T = base
        for z in (1.412,1.841):
            box(0,0,z,width,.444,.028,MB_STEEL)
        for u in (-width/2+.016,width/2-.016):
            box(u,0,1.44,.032,.44,.401,MB_STEEL)
        box(0,.205,1.44,width-.06,.017,.402,MB_RECESS)
        for j in (0,1):
            box((j-.5)*.40,-.195+j*.015,1.44,.42,.004,.401,"馆内 | 烟灰窗玻璃")
            box(.002+j*.009,-.199+j*.015,1.44,.008,.01,.402,MB_SILVER)
        # Microphone and compact recorder kept inside the glass cabinet.
        box(.084,-.022,1.44,.281,.169,.047,MB_WHITE)
        rod((-.10,-.051,1.49),(.104,-.051,1.613),.021,MB_BLACK)
        rod((.043,-.051,1.578),(.117,-.051,1.622),.038,MB_BLACK,18)
    T = MEDIA_BASE


def media_storage():
    x,y = 1.315,3.931
    box(x,y,.008,1.76,.41,.066,MB_DARK)
    box(x,y,.074,1.826,.44,.762,MB_DARK)
    for i in range(4):
        u = x+(i-1.5)*.451
        box(u,y-.23,.081,.448,.022,.745,MB_WOOD)
        a=u+(.196 if i%2==0 else -.196)
        rod((a,y-.241,.497),(a,y-.26,.497),.012,MB_SILVER)
    media_round(x,y,.836,1.851,.479,.033,.012,MB_EDGE)
    # The small print leans against the wall. No personal photos or text.
    box(.759,4.083,.869,.785,.022,.479,MB_DARK)
    box(.759,4.069,.896,.73,.01,.427,MB_PAPER)
    box(.759,4.062,.947,.621,.004,.327,MB_EDGE)
    media_iron(2.753,.866,True)
    media_iron(3.531,.679,False)
    # Computer tower on the short file cabinet, monitor on the window desk.
    media_round(3.306,3.944,1.002,.176,.366,.398,.011,MB_BLACK)
    for i in range(3):
        box(3.306,3.759,1.246+i*.044,.146,.005,.032,media_m("息屏玻璃"))
    rod((3.306,3.76,1.117),(3.306,3.751,1.117),.025,MB_SILVER,20)
    rod((3.306,3.75,1.117),(3.306,3.746,1.117),.018,MB_BLACK,20)
    media_desk(4.574,3.811,1.222,.668)
    media_round(4.196,3.83,.768,.235,.177,.018,.023,MB_BLACK)
    box(4.196,3.867,.786,.056,.036,.21,MB_BLACK)
    media_round(4.196,3.828,.864,.464,.051,.292,.009,MB_BLACK)
    box(4.196,3.8005,.884,.438,.004,.261,media_m("息屏玻璃"))
    media_keys(4.205,3.585,.768,False)
    # Multifunction laser printer: feed slot, hinged lid, display and two trays.
    media_round(4.821,3.86,.768,.519,.422,.273,.026,MB_WHITE)
    for j in (0,1):
        box(4.821,3.647,.786+j*.075,.473,.014,.069,MB_WHITE)
        box(4.821,3.638,.842+j*.075,.146,.009,.01,MB_RECESS)
    box(4.821,3.642,.955,.417,.02,.056,MB_BLACK)
    box(4.821,3.609,.941,.364,.115,.013,MB_WHITE)
    media_round(4.821,3.844,1.042,.538,.438,.039,.02,MB_WHITE)
    box(4.821,3.86,1.082,.504,.361,.009,MB_RECESS)
    media_round(4.821,3.86,1.091,.501,.361,.042,.02,MB_WHITE)
    box(4.761,3.835,1.133,.277,.26,.042,MB_WHITE)
    media_round(5.021,3.595,1.042,.108,.060,.033,.006,MB_RECESS)
    box(5.003,3.593,1.075,.054,.038,.002,media_m("息屏玻璃"))
    for x in (5.042,5.061):
        for y in (3.579,3.597,3.612):
            cyl(x,y,1.075,.005,.002,MB_WHITE,10)
    for i in range(13):
        box(5.081,3.85+i*.012,.916,.001,.005,.08,MB_RECESS)
    box(4.821,3.60,.954,.296,.078,.004,MB_PAPER)
    # Small filter coffee maker on the left cupboard.
    media_round(1.191,3.935,.869,.171,.207,.016,.022,MB_BLACK)
    box(1.191,3.996,.885,.132,.053,.281,MB_BLACK)
    cyl(1.191,3.914,.885,.068,.105,"馆内 | 烟灰窗玻璃",20)
    cyl(1.191,3.914,.99,.068,.012,MB_BLACK,20)
    rod((1.191,3.932,1.012),(1.191,3.932,1.172),.062,MB_BLACK,20,.083)
    cyl(1.191,3.932,1.172,.083,.01,MB_SILVER,20)
    media_tube([(1.25,3.91,.985),(1.286,3.91,.983),(1.286,3.91,.916),(1.25,3.91,.913)],.006,MB_BLACK)


def media_seat(x, y, angle, kind):
    # In chair coordinates the occupant looks toward +Y.
    global T
    T = MEDIA_BASE @ pose(x,y,0,angle)
    if kind == "wood":
        for side in (-1,1):
            u = side*.187
            box(u,.177,.008,.039,.041,.436,MB_WOOD)
            box(u,-.165,.008,.039,.041,.428,MB_WOOD)
            rod((u,-.165,.429),(u,-.219,.864),.025,MB_WOOD,8)
            box(u,0,.272,.023,.354,.026,MB_DARK)
            box(u,0,.379,.025,.353,.049,MB_WOOD)
        box(0,.167,.378,.372,.029,.046,MB_DARK)
        media_round(0,0,.424,.427,.399,.032,.015,MB_EDGE)
        base=T
        T = base @ pose(0,-.21,.674) @ Matrix.Rotation(.112,4,'X')
        box(0,0,0,.394,.025,.19,MB_WOOD)
    elif kind == "stool":
        media_round(0,0,.396,.317,.308,.042,.027,MB_BLUE)
        for side in (-1,1):
            for f in (-1,1):
                rod((.146*side,.15*f,.011),(.119*side,.116*f,.405),.024,MB_BLUE,8,.037)
            box(.122*side,0,.349,.039,.236,.049,MB_BLUE)
            box(0,.122*side,.349,.236,.039,.049,MB_BLUE)
        for i in range(-4,5):
            box(i*.029,0,.438,.002,.23,.001,MB_BLUE)
    else:
        pink = kind=="pink"
        tube = MB_WHITE if pink else MB_WINE
        pad = MB_PINK if pink else MB_WINE
        for side in (-1,1):
            u = side*.208
            media_tube([(u,.207,.016),(u,.005,.267),(u,-.183,.463),(u,-.215,.735),
                        (u,-.227,.814),(u-.024*side,-.23,.842)],.012,tube)
            rod((u*.88,-.222,.016),(u*.88,.166,.435),.012,tube)
            rod((u,-.015,.291),(u*1.072,-.015,.291),.014,MB_SILVER)
            for k in (1,-1):
                cyl(u if k==1 else u*.88,.207 if k==1 else -.222,.008,.016,.021,MB_BLACK,10)
        rod((-.185,-.23,.842),(.185,-.23,.842),.012,tube)
        rod((-.182,-.128,.124),(.182,-.128,.124),.01,tube)
        rod((-.207,.135,.105),(.207,.135,.105),.01,tube)
        media_round(0,0,.409,.399,.399,.022,.052,tube)
        media_round(0,0,.431,.392,.383,.024,.054,pad)
        T = T @ pose(0,-.215,.656) @ Matrix.Rotation(-1.43,4,'X')
        media_round(0,-.083,0,.399,.18,.036,.05,pad)
    T=MEDIA_BASE


def media_cloth():
    # One continuous surface. Carry the 49 mm grid over the curved lip and
    # hand the same UVs to Blender and UE. Fold the corners off the drawer pulls.
    x0,y0,z0 = 4.29,2.075,.775
    a,b = .409,.923
    build([(x0+u,y0+v,z0) for u,v in ((-a,-b),(a,-b),(a,b),(-a,b))],
          [(0,1,2,3)],MB_CLOTH)
    for side in (-1,1):
        for axis in (0,1):
            w,L = (a,b) if axis==0 else (b,a)
            # Fix the inner edge to the tabletop. Increase the fold amplitude
            # gradually and give the loose hem a little weight and sag.
            def point(t,k):
                if k<=5:
                    angle = k*pi/10
                    along,drop,g = .017*sin(angle),.017*(1-cos(angle)),0.
                    s = .017*angle
                else:
                    g = (k-5)/5
                    wave = (1-t*t)*(.003*sin(18*t+side)+.004*sin(41*t+axis))
                    along = .017+g*(.007+wave)
                    drop = .017+g*(.096+(1-t*t)*(.003*sin(16*t)+.004*sin(7*t+axis)))
                    s = .017*pi/2+g*.096
                u,v = side*(w+along), t*(L+along)
                p,q = side*(w+s),v
                if axis:
                    u,v,p,q = v,u,q,p
                return (x0+u,y0+v,z0-drop),(x0+p,y0+q)
            steps = round(L*86)
            for j in range(steps):
                t0,t1 = 2*j/steps-1, 2*(j+1)/steps-1
                for k in range(10):
                    pts,uv = zip(point(t0,k),point(t0,k+1),point(t1,k+1),point(t1,k))
                    order = (0,1,2,3) if (side>0) != bool(axis) else (3,2,1,0)
                    build(pts,[order],MB_CLOTH,[uv[i] for i in order])
                p0,p1 = (point(t,10)[0] for t in (t0,t1))
                rod(p0,p1,.0016,media_m("织线"),6)


def media_keys(x,y,z,pink):
    media_round(x,y,z,.35,.122,.011,.005,MB_SILVER if pink else MB_BLACK)
    for j in range(6):
        for i in range(18):
            if j==0 and 4<i<=10:
                continue
            long = j==0 and i==4
            shell = MB_BLACK
            if pink:
                shell = media_m("深红按键" if j==5 or i<1 or i>14 else "浅粉按键")
            box(x+(i-8.5+(3 if long else 0))*.0189,y+(j-2.5)*.019,z+.011,
                .130 if long else .0168,.0167,.007+.0009*j,shell)


def media_laptop(y,raised):
    global T
    T = MEDIA_BASE @ pose(1.957,y,.768,pi/2)
    h=.144 if raised else .037
    for side in (-1,1):
        rod((.126*side,-.098,.006),(.126*side,.094,h),.006,MB_BLACK)
        rod((.126*side,.113,.006),(.126*side,-.092,h),.006,MB_BLACK)
    media_round(0,0,h-.009,.364,.242,.009,.012,MB_BLACK)
    media_round(0,0,h,.358,.239,.017,.009,MB_SILVER)
    box(0,-.064,h+.017,.11,.073,.001,MB_RECESS)
    for i in range(15):
        for j in range(5):
            box((i-7)*.020,.008+j*.019,h+.017,.017,.016,.002,MB_BLACK)
    base=T
    T=base @ pose(0,.109,h+.015) @ Matrix.Rotation(-.18,4,'X')
    box(0,0,0,.356,.01,.217,MB_BLACK)
    box(0,-.006,.012,.339,.003,.196,media_m("息屏玻璃"))
    T=base
    media_round(.015,-.231,0,.534,.191,.002,.012,MB_BLACK)
    media_keys(-.055,-.224,.002,not raised)
    media_round(.185,-.224,.002,.064,.11,.025,.03,MB_BLACK)
    media_round(.185,-.226,.027,.056,.089,.009,.026,MB_BLACK)
    rod((.185,-.253,.034),(.185,-.224,.034),.002,MB_RECESS,6)
    media_tube([(.178,.03,h+.009),(.206,.039,h+.006),(.251,.024,.026),(.276,-.003,.006),
                (.234,-.121,.006),(.184,-.165,.011)],.0023,MB_BLACK)
    T=MEDIA_BASE



def media_camera(x,y,z,angle):
    global T
    T = MEDIA_BASE @ pose(x,y,z,angle)
    media_round(0,0,0,.143,.063,.089,.011,MB_BLACK)
    media_round(-.054,-.026,0,.041,.046,.082,.015,MB_BLACK)
    box(0,0,.088,.055,.041,.017,MB_BLACK)
    cyl(.044,0,.089,.015,.008,MB_SILVER,12)
    for a,b,r,m in ((.026,.049,.04,MB_BLACK),(.049,.053,.041,MB_WINE),(.053,.118,.041,MB_BLACK),
                    (.118,.136,.043,MB_BLACK),(.136,.137,.034,media_m("息屏玻璃"))):
        rod((.009,-a,.044),(.009,-b,.044),r,m,24)
    for i in range(7):
        a=.063+.005*i
        rod((.009,-a,.044),(.009,-a-.002,.044),.042,MB_BLACK,24)
    T=MEDIA_BASE


def media_tables():
    # Joined work surfaces at the left of the aisle, and a separate checked table.
    for y in (1.536,2.58):
        media_desk(2.002,y,1.04,.70,pi/2)
        media_desk(1.349,y,1.04,.592,-pi/2)
    media_desk(.33,2.279,1.702,.487,-pi/2)
    media_desk(4.29,2.075,1.857,.827,-pi/2)
    media_cloth()
    media_laptop(1.54,False)
    media_laptop(2.58,True)
    media_seat(2.581,1.537,1.58,"wood")
    media_seat(2.601,2.55,1.554,"pink")
    media_seat(1.812,3.39,3.085,"red")
    media_seat(3.726,2.49,-1.602,"wood")
    media_seat(3.70,1.43,0,"stool")
    media_seat(.841,2.48,-1.56,"wood")
    media_seat(4.889,1.461,1.57,"red")
    media_seat(4.892,2.065,1.612,"red")
    media_camera(1.88,2.023,.768,.554)
    media_camera(4.166,2.521,.775,-1.081)
    # A compact keyboard on the window end of the checked table.
    media_keys(4.273,1.466,.775,True)
    for side in (-1,1):
        cyl(4.118+side*.086,1.937,.775,.04,.049,MB_BLACK,16)
        cyl(4.118+side*.086,1.937,.824,.032,.006,media_m("息屏玻璃"),16)
    media_tube([(4.118+.099*cos(i*pi/16),1.943+.148*sin(i*pi/16),.801) for i in range(17)],.009,MB_BLACK)
    box(1.65,1.71,.768,.061,.339,.036,MB_WHITE)
    for j in range(4):
        box(1.65,1.608+.059*j,.804,.028,.024,.018,MB_BLACK)
    media_tube([(1.65,1.88,.79),(1.624,1.99,.777),(1.621,2.292,.779),(1.63,3.107,.773),(1.63,3.116,.765),
                (1.63,3.125,.026)],.004,MB_WHITE)
    # Left-side notice board and a low frame on the desk, artwork not identified.
    box(.071,2.342,1.127,.026,1.572,.933,MB_RECESS)
    for z in (1.127,2.047):
        box(.088,2.342,z,.019,1.579,.023,MB_SILVER)
    for y in (1.558,3.127):
        box(.088,y,1.126,.019,.02,.94,MB_SILVER)
    box(.137,2.762,.768,.036,.551,.311,MB_SILVER)
    box(.159,2.762,.779,.008,.524,.287,MB_PAPER)


def media_wall_clock():
    # Coaxial layers on the board wall, the dial faces -Y in this frame.
    global T
    wall = T
    centre = wall @ pose(-.065,0,2.515)
    T = centre
    for start,end,r,material in ((.001,.041,.142,MB_WHITE),(.041,.052,.137,MB_SILVER),
                                 (.052,.054,.129,MB_RECESS),(.054,.056,.125,MB_PAPER)):
        rod((0,-start,0),(0,-end,0),r,material,56)
    for j in range(60):
        a=j*pi/30
        T = centre @ Matrix.Rotation(a,4,'Y')
        big=j%5==0
        box(0,-.057,.106 if big else .113,.0032 if big else .0012,.0015,
            .012 if big else .005,MB_BLACK)
        if big:
            survey_caption(str(j//5 or 12),centre @ pose(.087*sin(a),-.058,.087*cos(a)),
                           .022 if j==0 or j>=50 else .013,.023,MB_BLACK,.001)
    T = centre
    for j,(a,r,w) in enumerate(((.93,.067,.004),(4.73,.104,.0027))):
        y=-.06-.005*j
        rod((-.016*sin(a),y,-.016*cos(a)),(r*sin(a),y,r*cos(a)),w,MB_BLACK,10)
    rod((0,-.067,0),(0,-.072,0),.006,MB_SILVER,16)
    T = wall


def media_notice_print():
    # The artwork is landscape. Keep its 3:2 aspect on the taller white sheet.
    name = "传媒中心 · 物联网院彩带标志"
    if name not in M:
        image = bpy.data.images.load(str(Path(__file__).parent / "b219-media-center.png"),
                                     check_existing=False)
        image.pack()
        image.filepath_raw = "//b219-media-center.png"
        bs = mat(name,"ffffff",.79)
        M[name]["HHUC_print_png"] = True
        tex = node("TexImage",-490,155)
        tex.image = image
        link(tex.outputs["Color"],bs.inputs["Base Color"])
    x,z = .302,1.454
    box(x,-.033,1.061,.915,.002,.789,MB_PAPER)
    build([(x+a*.45,-.035,z+b*.30) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],
          [(0,1,2,3)],name,[(0,0),(1,0),(1,1),(0,1)])


def media_trim(x, y, z, width, depth, height, radius, material):
    """Rounded faceplate in the XZ plane, y is the front face."""
    global T
    original = T
    T = original @ pose(x,y+depth,z) @ Matrix.Rotation(pi/2,4,'X')
    media_round(0,0,0,width,height,depth,radius,material)
    T = original


def media_ac(wall):
    # Reference shows the outlet, controller and energy sticker. The return
    # and kick plate are concealed by the music stand in the photograph.
    global T
    unit = wall @ pose(-1.642,-.264)
    T = unit
    ivory = MB_ABS
    gasket = MB_RECESS
    for x in (-.186,.186):
        for y in (-.125,.125):
            cyl(x,y,.008,.021,.012,MB_BLACK,12)
    media_round(0,0,.020,.452,.308,.027,.014,MB_BLACK)
    media_round(0,0,.047,.478,.344,.027,.018,ivory)
    # Side and back shell with a shallow service joint around the filter.
    media_round(0,.018,.074,.478,.308,1.342,.018,ivory)
    media_trim(0,-.139,.744,.453,.003,1.312,.015,gasket)
    media_trim(0,-.172,1.062,.468,.033,.708,.012,ivory)
    media_trim(0,-.171,.390,.468,.032,.630,.014,ivory)
    # Rounded recessed intake. Louvres angle down over a black filter mat.
    media_trim(0,-.173,.368,.406,.002,.471,.013,gasket)
    media_trim(0,-.174,.368,.394,.001,.459,.009,MB_BLACK)
    for j in range(33):
        T = unit @ pose(0,-.181,.144+.014*j) @ Matrix.Rotation(.42,4,'X')
        box(0,0,-.0016,.391,.014,.0032,ivory)
    T = unit
    for x in (-.117,0,.117):
        box(x,-.175,.140,.004,.002,.457,gasket)
    for x in (-.207,.207):
        media_trim(x,-.172,.673,.025,.001,.008,.003,gasket)
        rod((x,-.171,.102),(x,-.172,.102),.0027,MB_SILVER,10)
    # Vented side panels and the service cover.
    for sign in (-1,1):
        T = unit @ pose(.239*sign,0,0,sign*pi/2)
        media_trim(0,-.001,.443,.178,.001,.584,.009,gasket)
        for j in range(42):
            box(0,-.002,.164+.0134*j,.178,.002,.0102,ivory)
        for u in (-.103,.103):
            rod((u,0,.751),(u,-.001,.751),.003,MB_SILVER)
    T = unit
    # The outlet is a 91 mm cavity with a fan baffle, individual vertical
    # air guides and six pivoting vanes with a curved, tapered section.
    media_round(0,.047,1.416,.478,.25,.309,.017,ivory)
    box(0,-.079,1.416,.438,.002,.309,MB_BLACK)
    for x in (-.227,.227):
        media_round(x,-.122,1.416,.024,.100,.309,.008,ivory)
        box(x*.942,-.123,1.416,.002,.089,.309,MB_BLACK)
    for i in range(-8,9):
        T = unit @ pose(i*.024,-.102,1.416,.12)
        box(0,0,0,.002,.041,.309,MB_BLACK if i%4 else gasket)
    T = unit
    media_round(0,0,1.725,.478,.344,.049,.018,ivory)
    media_round(0,0,1.774,.47,.338,.010,.018,ivory)
    for j in range(6):
        z = 1.443+.051*j
        rod((-.215,-.137,z),(.215,-.137,z),.0038,gasket,10)
        T = unit @ pose(0,-.141,z) @ Matrix.Rotation(.13,4,'X')
        profile = ((-.036,-.004),(-.034,-.006),(-.016,-.003),
                   (.016,-.001),(.020,.001),(-.014,.002),(-.034,-.001))
        points = [(x,y,v) for x in (-.212,.212) for y,v in profile]
        n = len(profile)
        sides = [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        build(points,sides+[tuple(reversed(range(n))),tuple(range(n,2*n))],ivory)
    T = unit
    for x in (-.109,.109):
        box(x,-.181,1.416,.005,.005,.309,MB_SILVER)
        for z in (1.415,1.725):
            box(x,-.17,z,.005,.026,.002,ivory)
    # Inset brushed rim, tinted window, separate push buttons and IR receiver.
    media_trim(0,-.174,1.114,.112,.002,.161,.010,gasket)
    media_trim(0,-.176,1.114,.108,.002,.158,.009,MB_SILVER)
    media_trim(0,-.177,1.133,.085,.001,.090,.005,media_m("息屏玻璃"))
    media_trim(0,-.178,1.137,.063,.001,.047,.003,MB_WHITE)
    rod((0,-.177,1.099),(0,-.178,1.099),.004,MB_BLACK)
    for x in (-.031,-.010,.010,.031):
        rod((x,-.176,1.063),(x,-.179,1.063),.007,ivory,18)
    # Colour bars only. Neither the badge nor the model number is legible.
    media_trim(.157,-.173,1.271,.077,.001,.121,.002,MB_PAPER)
    box(.157,-.1736,1.314,.074,.0006,.015,MB_BLUE)
    for i,m in enumerate((MB_BOARD,MB_BLUE,B2_GOLD,MB_WINE)):
        box(.133+.003*i,-.1736,1.292-i*.009,.022+.006*i,.0006,.007,m)
    for z in (1.220,1.225,1.236,1.241,1.246):
        box(.157,-.1736,z,.057,.0006,.001,gasket)
    T = wall


def media_stand(wall):
    global T
    # Tripod between the mesh back and the print table. Its broadest part is
    # the open folder, so position it using the page edges rather than the pole.
    base = wall @ pose(-1.125,-.713)
    T = base
    for angle in (0,2*pi/3,4*pi/3):
        x,y = .144*cos(angle),.144*sin(angle)
        rod((0,0,.214),(x,y,.018),.007,MB_BLACK)
        cyl(x,y,.008,.010,.017,MB_BLACK,10)
        rod((0,0,.097),(.61*x,.61*y,.094),.003,MB_SILVER)
    cyl(0,0,.046,.012,.459,MB_BLACK,12)
    cyl(0,0,.505,.008,.226,MB_SILVER,12)
    cyl(0,0,.494,.016,.029,MB_BLACK,12)
    rod((-.027,0,.72),(.027,0,.72),.02,MB_BLACK)
    T = base @ pose(0,-.041,.637) @ Matrix.Rotation(-.30,4,'X')
    box(0,0,0,.308,.010,.238,B2_INK)
    box(0,-.025,0,.308,.04,.009,MB_BLACK)
    for sign in (-1,1):
        box(sign*.074,-.010,.009,.145,.009,.224,MB_PAPER)
        for j in range(8):
            box(sign*.074,-.0149,.038+j*.022,.115,.0008,.0008,MB_RECESS)
    T = wall


def media_side_wall():
    # Looking across the checked table. Screen left is the window end.
    global T
    wall = MEDIA_BASE @ pose(5.684,2.17,0,-pi/2)
    # Keep the right end of the bulletin board clear of the door swing.
    T = wall @ pose(-.214,0)
    box(0,-.016,1.063,2.58,.032,1.126,MB_BOARD)
    for x in (-1.299,1.299):
        box(x,-.021,1.05,.018,.042,1.151,MB_RECESS)
    for z in (1.05,2.184):
        box(0,-.021,z,2.58,.042,.018,MB_RECESS)
    box(0,-.048,1.047,2.58,.059,.009,MB_SILVER)
    for u,c in ((1.172,MB_PAPER),(1.052,MB_BLUE)):
        box(u,-.059,1.056,.089,.023,.014,c)
    media_notice_print()
    # Three individually spaced, applied headings above the print.
    for label,centre,step,matl in (("签到表",-.949,.173,"银杏扇叶 · 6"),
                                  ("公告栏",-.267,.207,"醉花樱 · 金叶 2"),
                                  ("记事栏",.928,.168,"橙红框")):
        for i,ch in enumerate(label):
            a=(.102,-.057,.032)[i]
            p=T @ pose(centre+step*(i-1),-.034,1.967+(.006,-.005,.016)[i])
            survey_caption(ch,p @ Matrix.Rotation(a,4,'Y'),step*.86,.157,matl,.002)
    # Small dry-erase pad on the ledge.
    box(-.88,-.054,1.058,.316,.019,.236,MB_SILVER)
    box(-.88,-.065,1.069,.294,.004,.215,MB_WHITE)
    media_wall_clock()
    media_ac(wall)
    # Steel-framed workbench and adjacent sliding-door cabinet under the board.
    T = wall
    for u in (-1.199,.154):
        for d in (-.096,-.446):
            box(u,d,.008,.029,.029,.786,MB_BLACK)
            box(u,d,.008,.038,.038,.026,MB_BLACK)
        box(u,-.271,.156,.029,.372,.024,MB_BLACK)
    box(-.523,-.096,.194,1.35,.026,.029,MB_BLACK)
    for d in (-.415,-.089):
        box(-.523,d,.746,1.425,.033,.047,MB_BLACK)
    media_round(-.523,-.265,.793,1.455,.47,.026,.009,MB_WHITE)
    box(.624,-.237,.008,.751,.385,.051,MB_RECESS)
    box(.624,-.237,.059,.791,.405,.811,MB_STEEL)
    box(.624,-.444,.096,.744,.013,.722,MB_RECESS)
    for side in (-1,1):
        x=.624+side*.172
        depth=-.462-.018*side
        box(x,depth,.1,.361,.017,.707,MB_STEEL)
        box(x-side*.135,depth-.009,.414,.027,.004,.107,MB_BLACK)
    box(.624,-.238,.87,.812,.438,.021,MB_STEEL)
    media_stand(wall)
    # The extra chair visible between the music stand and the red chairs.
    T = MEDIA_BASE @ pose(4.873,2.839,0,1.49)
    for side in (-1,1):
        x=.193*side
        media_tube([(x,-.147,.021),(x,.178,.021),(x,.178,.415),
                    (x,-.147,.424),(x,-.19,.829)],.013,MB_SILVER)
        rod((x,.134,.427),(x,.121,.608),.013,MB_SILVER)
        media_round(x,-.013,.59,.044,.315,.036,.019,MB_EDGE)
    media_round(0,0,.415,.42,.384,.049,.059,MB_BLACK)
    T = T @ pose(0,-.174,.504) @ Matrix.Rotation(.125,4,'X')
    for side in (-1,1):
        box(side*.193,0,0,.022,.034,.402,MB_BLACK)
        box(0,0,.195+side*.194,.381,.033,.022,MB_BLACK)
    for k in range(-23,24):
        box(k*.0078,0,.011,.004,.005,.37,MB_BLACK)
    T = MEDIA_BASE


def media_ceiling():
    # Suspended square panels with narrow recessed joints. Leave the existing
    # fluorescent fittings exposed just beneath the grid.
    box(2.87,2.14,3.471,5.626,4.108,.019,MB_RECESS)
    for i in range(10):
        a,b=max(.057,.47+(i-1)*.60),min(5.683,.47+i*.60)
        for j in range(7):
            c,d=max(.086,.04+j*.60),min(4.198,.64+j*.60)
            box((a+b)/2,(c+d)/2,3.455,b-a-.012,d-c-.012,.016,MB_CEILING)
    for x in (.069,5.671):
        box(x,2.134,3.449,.023,4.095,.006,MB_SILVER)
    for y in (.099,4.174):
        box(2.87,y,3.449,5.578,.023,.006,MB_SILVER)


def media_build():
    global collection, T
    collection = s.objects[MEDIA_ROOM].users_collection[0]
    media_openings()
    media_palette()
    media_finishes()
    T = MEDIA_BASE
    media_windows()
    media_storage()
    media_tables()
    media_side_wall()
    media_ceiling()
    ob = survey_batch(MEDIA_LABEL, MEDIA_REF, floor_space=MEDIA_BASE)
    ob["窗洞"] = [n for bay in MEDIA_BAYS for n in bay]
    ob["房号"] = "B219"
    SR_EDITS.add(ob.name)
    s.objects[MEDIA_ROOM]["模型座位"] = 9
    s.objects[MEDIA_ROOM]["状态"] = "双门、双窗、公告栏和桌椅据校友示意及三张室内照复原"
    # Use the room's existing light and switch schedule. The two reference
    # views show diffuse window light on the desk and bright interior walls.
    centre = MEDIA_BASE @ Vector((B2_SPAN/2, B2_DEPTH/2, 3.358))
    lamp, = [ob for ob in s.objects if ob.type == 'LIGHT' and ob.name.startswith('为学室内 · 格栅灯')
             and (ob.matrix_world.translation-centre).length < .15]
    energy, = [d for d in lamp.data.animation_data.drivers if d.data_path=='energy']
    energy.driver.expression = "18.0*(" + energy.driver.expression + ")"
    lamp.data.color = (.965, .977, 1.)
    lamp["照明依据"] = "按双窗逆光照片估计白天室内反射光，沿用原开关时段"
    T = W


media_build()
