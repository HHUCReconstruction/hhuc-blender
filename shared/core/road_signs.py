"""Double-sided wayfinding on the old campus. All dimensions in metres.

Only the final double-sided signs are built, with no intermediate photo plates.
The type sheet has eight independent rows with bleed, never mirrored letters.
The pin is the centre of the post at grade, not the centre of a label on a map.
"""

road_types = (
    ("若水路", "Ruoshui Road", "西东"),
    ("书山路", "Shushan Road", "南北"),
    ("学海路", "Xuehai Road", "南北"),
    ("求是路", "Qiushi Road", "南北"),
)
# id, type, easting, northing, grade, rotation of local right axis, survey notes
road_sites = (
    (1, 0, -213.57, 59.47, .242, pi, "西门内文体馆侧树池 · 全景 01"),
    (2, 0, 30.55, 59.78, .030, pi, "图书馆前往西门的林荫道南缘 · 照片 31、全景 25"),
    (3, 0, 186.24, 55.32, .175, pi-.0165, "旗台东面，工训侧首根灯旗旁 · 全景 37、移动延时 049"),
    (4, 0, 297.521, 53.34, .175, pi-.0165, "厚德楼西侧 · 全景 49、P213、移动延时 232"),
    (5, 0, 420.42, 66.23, -.020, -.0165, "东门警务室旁停车带尽头 · 全景 03、校友确认"),
    (6, 1, 181.21, 211.87, .064, -pi/2, "宿舍区往研究生公寓岔口 · 全景 54，具体路口推定"),
    (7, 1, 180.99, 72.97, .119, -pi/2, "旗台东北，书山路东侧草地 · 梅花尽头有书山 39 秒、全景 37"),
    (8, 1, 175.94, 32.58, .126, -pi/2, "工训西门台阶北侧两棵树之间 · 全景 36、13、校友确认"),
    (9, 2, 308.56, 70.58, .165, -pi/2, "学海路口向北实拍 09-03，蓝杆紧靠东北角路缘，在白杆与第一棵树之间。距离按影像推算"),
    (10, 3, 67.59, 58.015, .172, -pi/2-.565, "人文河海四联灯左边的麦冬树穴，朝斜路口 · 全景 26、82、59、25，校友确认"),
    (11, 3, 57.80, 214.61, .457, pi/2, "河苑东面民族餐厅台阶左侧，砖花池南端 · 全景 24、02"),
    (12, 3, 60.45, 29.17, .029, pi/2, "为学楼东侧与英才楼之间的路口 · 2023 年全景 95"),
)


def street_finishes():
    # P213: cool off-white enamel, dark main legend and a faded blue rule.
    # The lettering is printed on the solid case itself, including the reverse.
    name = "校道路名 · 双面丝印"
    bs = mat(name, "e5e7e4", .49)
    bs.inputs["Specular IOR Level"].default_value = .32
    M[name]["HHUC_print_png"] = True
    tex = node("TexImage", -1020, 312)
    tex.image = bpy.data.images.load(str(road_names_input), check_existing=True)
    tex.image.pack()
    tex.image.filepath_raw = "//road_names.png"
    coordinates = node("TexCoord", -1500, 40)
    link(coordinates.outputs["UV"], tex.inputs[0])
    fine = noise(coordinates.outputs["Object"], 321, -1034, -156, 2)
    cloud = noise(coordinates.outputs["Object"], 16.4, -1034, -418, 3)
    dust = ramp(fine, "afa994", "ffffff", -765, -100, .22, .39)
    link(mult(tex.outputs[0], dust, .44), bs.inputs[0])
    link(ramp(cloud, "aaacad", "c8c7c4", -720, -408), bs.inputs["Roughness"])
    bump(bs, fine, .000073, .22)
    for title, lo, hi, rough, metal in (
        ("蓝色烤漆", "144a90", "2868ad", .41, .13),
        ("蓝边折板", "164382", "2e609b", .46, .14),
        ("铝盒折边", "bfc4c0", "e0e1da", .53, .22),
        ("接缝", "283342", "525c62", .62, .24),
    ):
        title = "校道路名 · " + title
        bs = mat(title, hi, rough, metal)
        xyz = node("TexCoord", -1390, 90).outputs["Object"]
        tone = noise(xyz, 5.7, -961, 212, 4)
        tooth = noise(xyz, 285, -961, -289, 3)
        link(ramp(tone, lo, hi, -606, 172, .12, .88), bs.inputs[0])
        bump(bs, tooth, .000092, .33)
        M[title].diffuse_color = tuple((a+b)*.5 for a,b in zip(rgb(lo),rgb(hi)))


def street_post():
    # One continuous coated tube and the turned socket below its rectangular shoe.
    blue = "校道路名 · 蓝色烤漆"
    crease = "校道路名 · 接缝"
    profile = ((-.105,.043), (1.695,.043), (1.697,.043), (1.698,.050),
               (1.700,.052), (1.794,.052), (1.798,.055), (1.801,.057))
    n = 40
    rings = [(r*cos(tau*j/n),r*sin(tau*j/n),z) for z,r in profile for j in range(n)]
    polys = [tuple(range(n-1,-1,-1))]
    finishes = [blue]
    for k in range(len(profile)-1):
        for j in range(n):
            a,b = k*n+j,k*n+(j+1)%n
            polys.append((a,b,b+n,a+n))
            finishes.append(crease if k in (1,2) else blue)
    polys.append(tuple(range(len(rings)-n,len(rings))))
    finishes.append(blue)
    build(rings,polys,blue)
    ids[-len(polys):] = finishes
    box(0,0,1.801,.411,.099,.064,blue)
    box(0,0,1.865,.395,.081,.003,crease)


def street_case(row):
    # Circular folds at all four corners and a rolled lip on both large faces.
    # map local X / Z to the separate print strips, keeping both normals outward.
    w,h,z = 1.122,.340,1.868
    edge = "校道路名 · 铝盒折边"
    ink = "校道路名 · 双面丝印"
    contour = []
    for a,b,start in ((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi)):
        for j in range(5):
            theta = start + j*pi/8
            contour.append((a*(w/2-.0065),h/2+b*(h/2-.0065),cos(theta),sin(theta)))
    rings = [[(cx+r*dx,y,z+cz+r*dz) for cx,cz,dx,dz in contour]
             for y,r in ((-.049,.004),(-.0483,.0058),(-.0465,.0065),
                         (.0465,.0065),(.0483,.0058),(.049,.004))]
    n = len(contour)
    walls = []
    for k in range(len(rings)-1):
        for j in range(n):
            a,b = k*n+j,k*n+(j+1)%n
            walls.append((a,a+n,b+n,b))
    points = [p for ring in rings for p in ring]
    walls.extend([tuple(range(n)),tuple(range(len(points)-1,len(points)-n-1,-1))])
    build(points,walls,edge)
    ids[-2:] = [ink,ink]
    print_uv = []
    for side,face in zip((1,-1),walls[-2:]):
        band = row if side==1 else row^1
        print_uv.extend((.5 + side*points[j][0]/w*1584/2048,
                         1-(512*band+16+480*(1-(points[j][2]-z)/h))/4096) for j in face)
    uvs[-2*n:] = print_uv
    # A pressed blue hood emerges from the left cheek, with a shallow bow
    # tapering into the right corner. The white case covers the inner return.
    rim = [(-.534,z+.028),(.493,z+.028),(.493,z+h-.012)]
    for j in range(29):
        t = j/28
        rim.append((.478-1.059*t,z+h-.006+.031*t+.017*sin(pi*t)))
    for j in range(1,15):
        t = j/14
        rim.append((-.581-.011*sin(pi*t)+.023*t*t,z+h+.025-.332*t))
    count = len(rim)
    corners = [(x,y,zz) for y in (-.030,.030) for x,zz in rim]
    polys = [tuple(range(count)),tuple(range(2*count-1,count-1,-1))]
    polys.extend((i,i+count,(i+1)%count+count,(i+1)%count) for i in range(count))
    build(corners,polys,"校道路名 · 蓝边折板")


def place_road_signs(numbers):
    global T,collection
    before = T,globals().get("collection")
    assert not verts
    group("197 | 校道 · 双面路名牌")
    if "校道路名 · 双面丝印" not in M:
        street_finishes()
    for num,kind,x,y,z,yaw,evidence in road_sites:
        if num not in numbers:
            continue
        zh,en,axis = road_types[kind]
        T = W @ pose(x,y,z,yaw)
        # Positive local X is the reader's right on the -Y side of the plate.
        forward = cos(yaw) if kind==0 else sin(yaw)
        assert abs(forward)>.82
        row = kind*2 + int(forward<0)
        street_post()
        street_case(row)
        ob = flush(f"校道路牌 {num:02d} · {zh}")
        ob["影像依据"] = evidence
        ob["路牌编号"] = num
        ob["路名"] = zh
        ob["英文路名"] = en
        ob["面向正面时从左到右"] = axis if forward>0 else axis[::-1]
        ob["面向背面时从左到右"] = axis[::-1] if forward>0 else axis
        ob["杆脚坐标"] = [x,y,z]
        ob["位置精度"] = "宿舍区路口推定" if num==6 else "按实拍地标估位"
        ob["外形依据"] = "P213、书山路近景及全景 54、24 · 同款蓝杆、弧边铝盒，尺寸推定"
    T,collection = before
