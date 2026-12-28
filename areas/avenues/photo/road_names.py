"""Double-sided wayfinding on the old campus. All dimensions in metres.

The two former single-face samples are superseded in the final survey pass.
The type sheet has eight independent rows with bleed, never mirrored letters.
The pin is the centre of the post at grade, not the centre of a label on a map.
"""
from pathlib import Path

component("survey_detail")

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
    tex.image = bpy.data.images.load(str(Path(__file__).parent / "road_names.png"), check_existing=True)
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


def north_gate_bed():
    # The sign is set into the south end of a stretcher-bond brick bed (L24).
    global T
    T = W @ pose(57.52,215.59,.229,pi/2)
    rng = np.random.default_rng(11024)
    bricks = ("b88d71", "c49c7e", "b48b71", "cba389", "c49878")
    for k,base in enumerate(bricks):
        grain("河苑路牌花池 · 砖%d"%k, "96725a",base,.82,14,.00065)
    mortar = "河苑路牌花池 · 灰缝"
    grain(mortar,"93887b","b8ab9c",.89,37,.0006)
    box(0,0,-.011,2.619,1.023,.221,mortar)
    box(0,0,.207,2.467,.853,.021,"园景实材 · 院内腐殖土")
    for k in range(4):
        for side in (-1,1):
            for along in (True,False):
                length = 2.644 if along else .859
                n = 11 if along else 4
                pitch = length/n
                for i in range(n+(k%2)):
                    a = max(0,(i-.5*(k%2))*pitch)
                    b = min(length,(i+1-.5*(k%2))*pitch)
                    mid = (a+b-length)/2
                    dx,dy = (mid,side*.478) if along else (side*1.276,mid)
                    width,depth = (b-a-.004,.091) if along else (.091,b-a-.004)
                    box(dx+rng.uniform(-.003,.003),dy+rng.uniform(-.003,.003),.001+k*.060,width,depth,rng.uniform(.054,.058),"河苑路牌花池 · 砖%d"%rng.integers(5))
    # Tufts leave the foot of the pole visible in the forward corner.
    shades = ("39512b","546331","697c43","768943")
    for k,col in enumerate(shades):
        mat("河苑路牌花池 · 麦冬叶%d"%k,col,.71)
    for _ in range(168):
        x,y = rng.uniform(-1.19,1.19),rng.uniform(-.38,.38)
        if hypot(x+.98,y+.28)<.098:
            continue
        for j in range(12):
            a = rng.uniform(0,tau)
            radius = rng.uniform(.077,.253)
            height = rng.uniform(.078,.223)
            blade = []
            for k in range(6):
                f = k/5
                w = .0063*(1-f**3)+.00036
                r = radius*f**1.54
                for side in (-1,1):
                    blade.append((x+cos(a)*r-side*w*sin(a),y+sin(a)*r+side*w*cos(a),
                                  .219+height*sin(f*2.47)+.037*f))
            build(blade,[(k,k+2,k+3,k+1) for k in range(0,10,2)],
                  "河苑路牌花池 · 麦冬叶%d"%rng.integers(4))
    survey_batch("北门内 · 求是路牌砖花池与麦冬","全景 24、02 · 花池长度按路牌与台阶比例估计")


def flag_junction(white, silver, dark, gold):
    """Panorama 37. The two bollards stand in the lane, the sign stands off it."""
    global T
    # The diagonal brick tail ran through the asphalt at the mouth of Shushan.
    # Terminate it at the planted strip, keeping the rest of the garden path.
    survey_remove("水园 · 曲线步道 12", W,
                  lambda m,x,y,z,w,d,h: x<184 and y<74.85 and z<.24)
    T=W
    planting=s.objects["水园 · 小径两侧麦冬和草尖"]
    ground=W.inverted()@planting.matrix_world
    local=ground.inverted()
    for pt in planting.data.vertices:
        x,y,z=ground@pt.co
        if 176.5<x<181.02 and 66<y<76.32:
            pt.co=local@Vector((181.33+.19*(y-66),70.68+.46*(y-66)+.21*sin(13*x),.118))
    planting.data.update()
    # Trim the lawn to the curved corner between both surfaced roads.
    edge=[(180.52,75.03),(180.52,70.44)]
    for j in range(1,10):
        a=pi+j*pi/18
        edge.append((181.82+1.30*cos(a),70.44+1.30*sin(a)))
    edge.extend([(184.41,69.14),(184.41,74.09),(183.09,75.03)])
    poly(edge,-.019,.138,grass)
    for a,b in zip(edge[:11],edge[1:12]):
        dist=hypot(b[0]-a[0],b[1]-a[1])
        count=ceil(dist/1.04)
        for j in range(count):
            T=W@pose(a[0],a[1],0,atan2(b[1]-a[1],b[0]-a[0]))
            box((j+.5)*dist/count,-.025,-.009,dist/count-.003,.116,.136,"校道 · 路缘石")
    T=W
    for x in (177.06,178.94):
        cyl(x,73.87,.027,.096,.024,silver,24)
        cyl(x,73.87,.051,.061,.547,silver,24)
        cyl(x,73.87,.598,.062,.048,gold,24)
        cyl(x,73.87,.646,.061,.043,silver,24)
        cyl(x,73.87,.689,.056,.006,dark,24)
    # White tapered CCTV post, rising arm, both the box camera and the dome.
    T=W@pose(182.81,69.73,.119,-pi/2)
    box(0,0,-.012,.288,.288,.044,silver)
    for x in (-.107,.107):
        for y in (-.107,.107):
            cyl(x,y,.032,.014,.026,silver,8)
    rod((0,0,.018),(0,0,4.18),.084,white,24,.052)
    for j in range(4):
        T=W@pose(182.81,69.73,.119,j*pi/2)
        y=.005
        build([(.046,y,.032),(.138,y,.032),(.065,y,.303)] +
              [(.046,-y,.032),(.138,-y,.032),(.065,-y,.303)],
              [(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],white)
    T=W@pose(182.81,69.73,.119,-pi/2)
    for z in (3.34,3.49):
        cyl(0,0,z,.086,.052,silver,20)
    path=[(0,0,3.425),(.59,0,3.586),(1.28,0,3.716),(2.08,0,3.786),(2.96,0,3.813)]
    for a,b in zip(path,path[1:]):
        rod(a,b,.047,white,16,.045)
    cyl(2.88,0,3.531,.035,.363,white,16)
    cyl(2.88,0,3.558,.106,.142,white,24)
    rod((2.88,0,3.501),(2.88,0,3.563),.065,dark,20,.102)
    box(2.36,0,3.83,.23,.137,.148,white)
    box(2.881,0,3.893,.286,.117,.119,white)
    box(2.881,0,4.012,.342,.145,.016,white)
    rod((3.016,0,3.945),(3.048,0,3.945),.049,dark,16)
    survey_batch("书山路 · 旗台岔口路缘、双挡车桩和监控横臂",
                 "全景 37、P075、移动延时 060。挡车桩横跨通道，白杆在果皮箱和路灯之间。",.0017)
    # Keep the walking surface clear. Transform the existing linked instances.
    for ob in s.objects:
        if not ob.name.startswith(("shrub_02.","宿舍 · 乔木.")):
            continue
        x,y,z=(W.inverted()@ob.matrix_world).translation
        if ob.name.startswith("shrub_02.") and 178.7<x<182.01 and 71.5<y<80.5:
            if y>75.8 and x>180.86:
                continue
            dest=(182.08+(x-179)*.76,74.3+(y-72.5)*.81,z)
        elif ob.name.startswith("宿舍 · 乔木.") and 177.9<x<178.8 and 79<y<80:
            dest=(181.58,80.73,z)
        else:
            continue
        ob.location += W.to_3x3() @ (Vector(dest)-Vector((x,y,z)))
        ob["旗台路口复核"]="移出实拍通道，归到东侧绿带。"


def qiushi_limewash():
    """Use the actual bark profile, including the lean and buttress at grade."""
    global T
    T=W
    # Two older rows had separate trees in the same southern pit. Keep the
    # tree fitted to the kerb here, move the duplicate to the planted bank.
    other=s.objects["树冠 145 · 东侧校道"]
    other.location+=W.to_3x3()@(Vector((72.34,54.32,.163))-(W.inverted()@other.matrix_world).translation)
    for name in ("树冠 144 · 东侧校道","花砖路 · 行道树.001"):
        ob=s.objects[name]
        xf=W.inverted()@ob.matrix_world
        mesh=ob.data
        origin=xf.translation
        points=[xf@v.co for v in mesh.vertices]
        for f in mesh.polygons:
            vs=[points[i] for i in f.vertices]
            if min(v.z for v in vs)>=1.17 or max(v.z for v in vs)<.151:
                continue
            if min((v-origin).xy.length for v in vs)>.53:
                continue
            line=[]
            for a,b in zip(vs,vs[1:]+vs[:1]):
                if a.z<1.17:
                    line.append(a)
                if (a.z<1.17)!=(b.z<1.17):
                    line.append(a.lerp(b,(1.17-a.z)/(b.z-a.z)))
            if len(line)<3:
                continue
            # Offset along the radial direction to keep the bark and paint separate.
            shell=[(origin.x+(v.x-origin.x)*1.035,
                    origin.y+(v.y-origin.y-.12*(v.z-origin.z))*1.035+.12*(v.z-origin.z),v.z)
                   for v in line]
            build(shell,[tuple(range(len(line)))],lime)
    # Short slatted bench between the two trunks, facing the road.
    T=W@pose(69.36,54.60,.162,-pi/2)
    timber="海苑 · 栗色木作"
    for u in (-.644,.644):
        for v in (-.191,.174):
            rod((u,v,0),(u,v*.83,.396),.033,black,10)
            cyl(u,v,-.014,.047,.031,black,12)
        rod((u,-.23,.397),(u,.224,.397),.028,black,12)
        rod((u,.166,.391),(u,.291,.815),.026,black,12)
    for j in range(5):
        box(0,-.183+j*.085,.417,1.709,.078,.034,timber)
    for j in range(3):
        T=W@pose(69.36,54.60,.162,-pi/2)@pose(0,.205+.03*j,.538+.102*j)@Matrix.Rotation(-.288,4,"X")
        box(0,0,0,1.709,.032,.086,timber)
    survey_batch("求是路 · 人文河海树干刷白及路边长椅","全景 26、59。沿原树皮外轮廓刷白，木椅长度按树间距估算。",.0013)


def north_pavement():
    """The kerb and the two beds frame the restaurant steps, clear of the doorway."""
    global T
    T=W
    # Leave apertures for three mature trees and the separate sign bed.
    pits=[(56.71,203.038,1.45,1.52),(57.52,209.53,1.31,2.49),
          (57.52,215.59,1.013,2.58),(57.52,221.42,1.31,2.36)]
    walk="广场 · 烧面石"
    kerb="校道 · 路缘石"
    for ob in s.objects:
        if not ob.name.startswith("北区 · 行道树"):
            continue
        x,y,z=(W.inverted()@ob.matrix_world).translation
        if abs(x-56.71)>.1 or not 210.5<y<218.8:
            continue
        dest=pits[1 if y<214 else 3]
        ob.location+=W.to_3x3()@Vector((dest[0]-x,dest[1]-y,.273))
        ob["求是路花池"]="全景 24、02。沿路两树夹一处无树的路牌花池，留出门前通道。"
    x0,x1,y0,y1=54.622,58.38,196.49,222.91
    cuts=[y0]+[y+s*dy/2 for x,y,dx,dy in pits for s in (-1,1)]+[y1]
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        spans=[(x0,x1)]
        if i%2:
            x,y,dx,dy=pits[i//2]
            spans=[(x0,x-dx/2),(x+dx/2,x1)]
        for left,right in spans:
            box((left+right)/2,(a+b)/2,.092,right-left,b-a,.137,walk)
    for j in range(26):
        pitch=(y1-y0)/26
        box(58.447,y0+pitch*(j+.5),.087,.14,pitch-.003,.146,kerb)
    # Kerb return at the north end and a flush approach to the main apron.
    box(56.55,222.984,.095,3.92,.148,.134,kerb)
    ramp_pts=[(x,y,z) for z0,z1 in ((.092,.092),(.112,.229))
              for x,y,z in [(x0,195.03,z0),(x1,195.03,z0),(x1,y0,z1),(x0,y0,z1)]]
    build(ramp_pts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],walk)
    for x,y,dx,dy in (pits[1],pits[3]):
        box(x,y,.108,dx,dy,.333,"园景实材 · 院内腐殖土")
        for side in (-1,1):
            for j in range(4):
                for along in (True,False):
                    n=10 if along else 5
                    length=dy+.13 if along else dx-.056
                    pitch=length/n
                    for k in range(n+j%2):
                        a=max(0,(k-.5*(j%2))*pitch)
                        b=min(length,(k+1-.5*(j%2))*pitch)
                        u=(a+b-length)*.5
                        bx,by=(side*(dx/2+.012),u) if along else (u,side*(dy/2+.012))
                        w,d=(.094,b-a-.004) if along else (b-a-.004,.094)
                        box(x+bx,y+by,.228+j*.06,w,d,.057,"河苑路牌花池 · 砖%d"%((3*k+j+side)%5))
        # Clumps at the perimeter, leaving open soil around the trunk.
        rng=np.random.default_rng(round(y*100))
        for _ in range(123):
            u,v=rng.uniform(-.59,.59),rng.uniform(-dy*.46,dy*.46)
            if hypot(u,v)<.26:
                continue
            for _ in range(9):
                a=rng.uniform(0,tau)
                r,h=rng.uniform(.074,.207),rng.uniform(.086,.191)
                blade=[]
                for f in (0,.25,.5,.75,1):
                    for side in (-1,1):
                        w=side*(.0068*(1-f**3)+.0002)
                        blade.append((x+u+r*cos(a)*f*f-w*sin(a),y+v+r*sin(a)*f*f+w*cos(a),.431+h*sin(f*2.48)))
                build(blade,[(k,k+2,k+3,k+1) for k in range(0,8,2)],"河苑路牌花池 · 麦冬叶%d"%rng.integers(4))
    # The storm grate is on the asphalt side of the kerb, south of the sign.
    box(58.722,213.38,.101,.393,.667,.011,seal)
    for side in (-1,1):
        box(58.722,213.38+side*.323,.109,.399,.021,.008,slate)
    for j in range(13):
        box(58.722,213.082+j*.0495,.108,.398,.018,.009,slate)
    survey_batch("北门内 · 求是路牌人行道、树池及雨水篦","全景 24、02。门前铺地高于沥青，花池与树穴分开。",floor_space=W)


def sign_context():
    """Immediate neighbours of the posts in 49 / 62, 95 and dormitory 54."""
    global T
    white = "校道路名 · 横臂白漆"
    silver = "校道路名 · 细磨不锈钢"
    shadow = "校道路名 · 接缝"
    dark = "校道路名 · 果皮箱内胆"
    gold = "校道路名 · 挡车桩黄环"
    for name,base,r,met in ((white,"d6d8d6",.50,.13),(silver,"a5abae",.38,.67),
                             (dark,"27292a",.65,.18),(gold,"d7a54f",.40,.27)):
        mat(name,base,r,met)
    for x,y,z,yaw,ref,name in (
        (308.84,68.44,.213,pi,"学海路口向北实拍 09-03，白杆在圆角内侧，横臂朝路面","学海路口 · 白色横臂杆"),
        (60.12,30.03,.029,-pi/2,"全景 95 · 为学楼东侧路口，横臂朝南","为学楼东 · 路牌旁白色横臂杆"),
    ):
        T=W@pose(x,y,z,yaw)
        cyl(0,0,-.052,.105,.129,white,24)
        cyl(0,0,.077,.082,.224,white,24)
        rod((0,0,.295),(0,0,4.10),.069,white,24,.042)
        cyl(0,0,4.092,.051,.049,silver,24)
        rod((0,0,4.14),(0,0,4.171),.047,silver,24,.021)
        cyl(0,0,3.722,.059,.085,white)
        rod((0,0,3.764),(.938,0,3.764),.029,white,16)
        rod((.884,0,3.756),(.884,0,3.649),.026,white,12)
        T=T@pose(.884,0,3.62)@Matrix.Rotation(.211,4,"X")
        box(0,0,-.059,.109,.241,.107,silver)
        box(0,.001,.044,.131,.287,.018,white)
        rod((0,-.119,-.006),(0,-.156,-.006),.042,dark,18)
        rod((0,-.152,-.006),(0,-.158,-.006),.03,shadow,18)
        survey_batch(name,ref,.0018)
    # The twin openings are recessed, with a separate inner liner and lid.
    def bin_at(base,label,source):
        global T
        T=base
        box(0,0,-.023,.884,.437,.082,shadow)
        box(0,0,.059,.907,.458,.045,silver)
        for side in (-1,1):
            u=side*.228
            box(u,0,.104,.451,.431,.536,silver)
            box(u,0,.64,.409,.375,.201,dark)
            for j in (-1,1):
                box(u+j*.207,0,.636,.039,.438,.232,silver)
                box(u,j*.216,.627,.413,.012,.031,silver)
                box(u,j*.223,.417,.028,.005,.038,shadow)
                cyl(u+j*.122,0,.063,.014,.031,shadow,8)
        box(0,0,.841,.956,.497,.035,silver)
        box(0,0,.876,.979,.512,.017,silver)
        survey_batch(label,source,.0025)
    bin_at(W@pose(313.09,67.25,.175,-.124),"学海路口 · 双格果皮箱","全景 49 · 近路缘的金属双格箱，侧板和内胆按可见轮廓推定")
    bin_at(W@pose(181.39,69.75,.119,-.24),"书山路 · 旗台岔口双格果皮箱","全景 37 · 靠东侧草地圆角")
    flag_junction(white,silver,dark,gold)
    qiushi_limewash()
    north_pavement()
    # Two removable posts across the branch, with a central walking gap.
    T=W
    for x in (176.21,179.06):
        cyl(x,210.65,.103,.113,.035,silver)
        cyl(x,210.65,.138,.082,.537,silver)
        cyl(x,210.65,.675,.083,.061,gold)
        cyl(x,210.65,.736,.082,.046,silver)
        cyl(x,210.65,.782,.074,.007,shadow)
    survey_batch("书山路 · 宿舍岔口双挡车桩","全景 54 · 随 06 号牌推定位置",.002)


def road_names():
    global T,collection
    before = T,globals().get("collection")
    assert not verts
    for label in ("若水路 · 蓝杆、立体底座与原图牌面","花坛南端 · 蓝杆路牌与实拍牌面"):
        ob = s.objects[label]
        mesh = ob.data
        assert mesh.users==1
        bpy.data.objects.remove(ob,do_unlink=True)
        bpy.data.meshes.remove(mesh)
    for name in ("若水路 · 实拍路名板","路牌 · 26 号全景实拍局部","路牌 · 湖蓝漆"):
        m = bpy.data.materials.get(name)
        if not m or m.users:
            continue
        images = [n.image for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.image]
        bpy.data.materials.remove(m)
        for im in images:
            if not im.users and not im.use_fake_user:
                bpy.data.images.remove(im)
    group("197 | 校道 · 双面路名牌")
    street_finishes()
    for num,kind,x,y,z,yaw,evidence in road_sites:
        zh,en,axis = road_types[kind]
        T = W @ pose(x,y,z,yaw)
        # Positive local X is the reader's right on the -Y side of the plate.
        forward = cos(yaw) if kind==0 else sin(yaw)
        assert abs(forward)>.82
        row = kind*2 + int(forward<0)
        street_post()
        street_case(row)
        ob = survey_batch(f"校道路牌 {num:02d} · {zh}", evidence)
        ob["路牌编号"] = num
        ob["路名"] = zh
        ob["英文路名"] = en
        ob["面向正面时从左到右"] = axis if forward>0 else axis[::-1]
        ob["面向背面时从左到右"] = axis[::-1] if forward>0 else axis
        ob["杆脚坐标"] = [x,y,z]
        ob["位置精度"] = "宿舍区路口推定" if num==6 else "按实拍地标估位"
        ob["外形依据"] = "P213、书山路近景及全景 54、24 · 同款蓝杆、弧边铝盒，尺寸推定"
    north_gate_bed()
    sign_context()
    T,collection = before


road_names()
