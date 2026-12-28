"""Gate directories. Dimensions in metres, X right and -Y toward the reader.

The map is bolted over a separate printed sheet. End caps use the two-colour
scrolls in the side view. The matching artwork on the back is inferred.
"""
import math
from pathlib import Path

component("survey_detail")

# The face direction is defined independently of the road-name plates.
guide_sites = (
    ("西门", -222.18, 59.15, .197, 215, "全景 01、DJI_0317 和 DJI_0923、文体馆广场步行镜头 · 若水路南缘第一个树池外"),
    ("北门", 57.24, 223.80, .229, 125, "全景 24、02、04、DJI_0437、北门步行近景 · 民族餐厅北侧树池尽头"),
    ("东门", 415.28, 51.59, .172, 133, "全景 03 · 警务室斜对面、厚德楼转角，临街为连续低路缘，三道折角踏步在台后"),
)


def guide_finishes():
    for key, label, color in (("guide_front", "校名、校训与校区简介", "dfdfdc"),
                              ("guide_plan", "旧校区总平面图", "a7cfaa"),
                              ("guide_side", "云水纹", "27569c")):
        name = "校园导览 · " + label
        bs = mat(name, color, .53)
        bs.inputs["Specular IOR Level"].default_value = .29
        M[name]["HHUC_print_png"] = True
        tex = node("TexImage", -790, 303)
        img = bpy.data.images.load(str(Path(__file__).parent / (key+".png")), check_existing=True)
        img.pack()
        img.filepath_raw = "//" + key + ".png"
        tex.image = img
        tex.extension = "EXTEND"
        uv = node("TexCoord", -1440, 130)
        link(uv.outputs["UV"], tex.inputs[0])
        link(tex.outputs[0], bs.inputs[0])
        fine = noise(uv.outputs["Object"], 440, -980, -170, 2)
        bump(bs, fine, .000041, .18)
    for name, low, high, rough, metal in (
        ("蓝色折板", "1e437e", "2a589b", .44, .19),
        ("背板", "abb2b3", "ccd2ce", .56, .28),
        ("收口", "192331", "30383d", .60, .27),
        ("铝边", "6b7271", "959792", .47, .62),
        ("拉丝箱身", "888681", "b3b2ac", .47, .75),
        ("垫圈", "60412e", "95613d", .64, .46),
        ("旧螺栓", "2e211d", "70432c", .57, .56),
    ):
        key = "校园导览 · " + name
        bs = mat(key, high, rough, metal)
        coord = node("TexCoord", -1690, 52).outputs["Object"]
        soft = noise(coord, 3.7, -1170, 190, 4)
        link(ramp(soft, low, high, -752, 203, .14, .87), bs.inputs[0])
        if name == "拉丝箱身":
            stretch = node("VectorMath", -1395, -98)
            stretch.operation = "MULTIPLY"
            stretch.inputs[1].default_value = (1, 1, 92)
            link(coord, stretch.inputs[0])
            grain = noise(stretch.outputs[0], 6.7, -1104, -207, 2)
            link(ramp(grain, "9c9c9c", "c3c3c3", -742, -216), bs.inputs["Roughness"])
            bump(bs, grain, .000062, .26)
        else:
            bump(bs, noise(coord, 236, -1090, -233, 3), .000083, .24)
        M[key].diffuse_color = tuple((a+b)*.5 for a,b in zip(rgb(low),rgb(high)))


def guide_skin(cx, cy, z, width, height, thick, edge, print_name):
    """Closed plate with real returns. Map no part of the ink onto its edges."""
    p = [(cx+u*width/2, cy+v*height/2, z+t)
         for t in (0, thick) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
    build(p, [(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], edge)
    build(p[4:], [(0,1,2,3)], print_name, [(0,0),(1,0),(1,1),(0,1)])


def guide_cabinet(base):
    global T
    T = base
    navy, panel, shadow, silver, brush, rust, bolt = (
        "校园导览 · "+q for q in ("蓝色折板","云水纹","收口","铝边","拉丝箱身","垫圈","旧螺栓"))
    # Folded stainless pedestal and a ground-bearing return with a thin bottom seam.
    box(0,0,-.014,1.445,.491,.036,brush)
    box(0,0,.022,1.449,.493,.019,silver)
    box(0,0,.041,1.439,.482,.006,shadow)
    box(0,0,.047,1.450,.496,.653,brush)
    box(0,0,.700,1.452,.497,.008,silver)
    box(0,0,.708,1.420,.467,.018,shadow)
    box(0,0,.726,1.470,.511,.011,navy)
    for u in (-1,1):
        box(.7251*u,.201,.047,.0014,.003,.653,silver)
    # Cross-section follows the two sloping planes and the short turned-in
    # lips at their feet. The long lower apron is a single unbroken blue fold.
    angle = math.radians(57.6)
    c, v = cos(angle), sin(angle)
    nose = (-.431,.852)
    ridge = (nose[0]+c*.752,nose[1]+v*.752)
    back = (.480,1.180)
    section = [nose,(-.350,.737),(.241,.737),back,ridge]
    points = [(x,y,z) for x in (-.827,.827) for y,z in section]
    build(points,[(j,(j+1)%5,(j+1)%5+5,j+5) for j in (0,1,3,4)],navy)
    # A mirrored pair across the blue return keeps the scrolls round on a
    # face over three times as wide as it is tall. Ends match across the fold.
    for a,b,u,v0 in ((-.827,0,.004,.996),(0,.827,.996,.004)):
        build([(a,*section[2]),(a,*back),(b,*back),(b,*section[2])],
              [(0,1,2,3)],panel,[(u,.004),(u,.996),(v0,.996),(v0,.004)])
    # Dedicated cap UVs: image origin on the return, upwards toward ridge.
    # These never reuse or reflect the front type.
    for sign in (-1,1):
        path = section if sign>0 else section[::-1]
        uv = [(.004+.992*(y+.431)/.911,.004+.992*(z-.737)/(ridge[1]-.737))
              for y,z in path]
        build([(.827*sign,y,z) for y,z in path], [tuple(range(5))], panel, uv)
    # Very pale pitched return in the west-gate reverse view. No unverified
    # writing or duplicate map on this plane.
    slope = math.atan2(back[1]-ridge[1],back[0]-ridge[0])
    T = base @ pose(0,ridge[0],ridge[1]) @ Matrix.Rotation(slope,4,"X")
    depth = math.hypot(back[1]-ridge[1],back[0]-ridge[0])
    box(0,depth/2,0,1.636,depth-.037,.006,"校园导览 · 背板")
    # Main face: 8 mm base panel, 5 mm map overlay, washers and hex heads.
    T = base @ pose(0,*nose) @ Matrix.Rotation(angle,4,"X")
    w,h = 1.56,.657
    cy = .066+h/2
    box(0,cy,0,w-.022,h-.022,.005,shadow)
    guide_skin(0,cy,.005,w,h,.008,silver,"校园导览 · 校名、校训与校区简介")
    x0,y0 = (.456-.5)*w,cy+(.5-.875)*h
    sw,sh = .521*w,.712*h
    box(x0+sw/2,y0+sh/2,.013,sw-.016,sh-.016,.002,shadow)
    guide_skin(x0+sw/2,y0+sh/2,.015,sw,sh,.005,silver,"校园导览 · 旧校区总平面图")
    for fx in (.064,.937):
        for fy in (.064,.934):
            x,y = x0+fx*sw,y0+(1-fy)*sh
            cyl(x,y,.020,.0101,.0016,rust,32)
            cyl(x,y,.0216,.0082,.0049,bolt,6)
            cyl(x,y,.0265,.0044,.0009,rust,16)
            cyl(x,y,.0274,.0031,.0005,bolt,16)
    T = base

def guide_corner(gate,z):
    """Extend each existing pavement to a radiused kerb at the street corner."""
    global T
    # u increasing outward along the kerb, v north. West has the opposite hand.
    left,right,low,high,r,side = {
        "西门": (-223.75,-222.20,55.8815,60.2255,1.49,-1),
        "北门": (54.622,58.518,223.058,224.91,1.34,1),
        "东门": (412.99,417.75,45.87,52.334,3.17,1),
    }[gate]
    walk,edge = "广场 · 烧面石","校道 · 路缘石"
    x = (right if side==1 else left)-side*r
    y = high-r
    T = W
    # Grid tiles end on a circular cut. Slightly recessed bedding between them.
    def clip_at_corner(pts):
        for k in range(12):
            a = (k+.5)*pi/24
            def f(q):
                return side*(q[0]-x)*cos(a)+(q[1]-y)*sin(a)-(r-.134)*cos(pi/48)
            pp = []
            for p,q in zip(pts,pts[1:]+pts[:1]):
                fp,fq = f(p),f(q)
                if fp<=0:
                    pp.append(p)
                if (fp>0)!=(fq>0):
                    t = fp/(fp-fq)
                    pp.append(tuple(u+(v-u)*t for u,v in zip(p,q)))
            pts = pp
        return pts
    l,h = left+(.134 if side<0 else 0),right-(.134 if side>0 else 0)
    top = high-.134
    pitch = .378 if gate!="北门" else .42
    nx,ny = round((h-l)/pitch),round((top-low)/pitch)
    dx,dy = (h-l)/nx,(top-low)/ny
    base = clip_at_corner([(l,low),(h,low),(h,top),(l,top)])
    if gate=="东门":
        # Return around the existing shrubs at the back, not through them.
        base[0:1] = [(l,47.89),(414.06,47.89),(414.06,low)]
    poly(base,z-.242,.234,edge)
    if gate=="西门":
        poly(base,z-.008,.008,"西门 · 四瓣压花小方砖")
        nx = 0
    for i in range(nx):
        for j in range(ny):
            a,b = l+dx*i+.0018,low+dy*j+.0018
            c,d = a+dx-.0036,b+dy-.0036
            tile = clip_at_corner([(a,b),(c,b),(c,d),(a,d)])
            if gate=="东门" and a<414.06 and b<47.89:
                if c<=414.06 and d<=47.89:
                    continue
                if c>414.06 and d>47.89:
                    tile = [(414.06,b),(c,b),(c,d),(a,d),(a,47.89),(414.06,47.89)]
                elif c>414.06:
                    tile = [(414.06,b),(c,b),(c,d),(414.06,d)]
                else:
                    tile = [(a,47.89),(c,47.89),(c,d),(a,d)]
            if len(tile)>=3:
                poly(tile,z-.008,.008,walk)
    def point(a,rr):
        return (x+side*rr*cos(a),y+rr*sin(a))
    for i in range(12):
        a,b = i*pi/24+.001,(i+1)*pi/24-.001
        poly([point(a,r),point(b,r),point(b,r-.134),point(a,r-.134)],z-.243,.245,edge)
    for a,b in [((x+side*(r-.067),low),(x+side*(r-.067),y)),
                ((x,high-.067),((left if side==1 else right),high-.067))]:
        length = math.dist(a,b)
        n = max(1,round(length/.80))
        T = W @ pose(*a,0,atan2(b[1]-a[1],b[0]-a[0]))
        for k in range(n):
            box(length*(k+.5)/n,0,z-.243,length/n-.003,.134,.245,edge)
    T = W
    if gate=="西门":
        # The second, smaller object by the trailing edge of the directory
        # is visible from the street and in all five west gate overflights.
        T = W @ pose(-223.31,58.03,z,math.radians(264))
        metal = "校道路名 · 细磨不锈钢"
        liner = "校道路名 · 果皮箱内胆"
        box(0,0,-.005,.811,.381,.074,liner)
        box(0,0,.069,.868,.432,.551,metal)
        box(0,0,.620,.808,.390,.204,liner)
        for u in (-.420,0,.420):
            box(u,0,.620,.033,.431,.204,metal)
        for sgn in (-1,1):
            box(0,sgn*.216,.089,.003,.002,.528,liner)
            box(0,sgn*.216,.619,.87,.008,.028,metal)
        box(0,0,.824,.886,.451,.052,metal)
        T = W
    elif gate=="东门":
        # E03 looks across the asphalt. Paving continues around the corner at
        # one level. The small sector OUTSIDE the kerb belongs to the roadway.
        # Tie its ends into the two surveyed carriageways at different levels.
        arc = [(*point(i*pi/24,r-.012), .048+.044*sin(i*pi/24)) for i in range(13)]
        outer = [(417.88,52.79,.088),(417.88,y,.048)] + arc + [(x,52.79,.088)]
        order = [(i,0,i+1) for i in range(1,len(outer)-1)]
        build(outer,order,"若水路 · 风化混凝土")
        # The three dark riser lines return at the corner behind the sign.
        # Use mitred front and side courses, leaving the planting within them.
        # Only the visible runs are reconstructed. Footprints are estimated.
        x0, y0 = 402.62, low
        for j in range(3):
            a, b = 411.17-j*.33, 49.29-j*.33
            inset = .33 if j<2 else .78
            h = z+(j+1)*.117
            for course in ([(x0,b),(a,b),(a-inset,b-inset),(x0,b-inset)],
                           [(a-inset,b-inset),(a,b),(a,y0),(a-inset,y0)]):
                poly(course,-.056,h+.022,edge)
                poly(course,h-.034,.034,walk)
        # The adjoining lower sidewalk ends at the old tree strip.
        box((x0+left)/2,49.295,-.054,left-x0,.026,.219,edge)
        # Upper stone landing behind the three mitres. The shrubs stay put.
        box((x0+409.73)/2,(47.85+y0)/2,-.062,409.73-x0,47.85-y0,z+.413,walk)
        # The stair turn is west of the directory in the E03 street view.
        # Retain the existing shrub bed inside its eastern return.
        box((411.17+left)/2,48.59,-.064,left-411.17,1.40,z+.064,walk)
        box(411.53,46.88,-.064,.72,2.02,z+.064,walk)


def gate_guides():
    global T,collection
    state = T,globals().get("collection")
    assert not verts
    group("198 | 校门 · 校园导览台")
    guide_finishes()
    for gate,x,y,z,degrees,source in guide_sites:
        base = W @ pose(x,y,z,math.radians(degrees))
        guide_cabinet(base)
        ob = survey_batch("校门导览台 · "+gate,source,.0012)
        ob["中心落点"] = [x,y,z]
        ob["面板旋角"] = degrees
        ob["面板说明"] = "旧校区简介按近照录入，校徽与校训沿用原稿，总平图按旧版重绘。"
        ob["复原范围"] = "按地标估位，尺寸推定。两侧按补图复原云水纹，背部下折板沿用同款图案，排列推定。"
        guide_corner(gate,z)
        survey_batch("校门铺地 · "+gate+"导览台转角",source+"，弧缘及铺装尺寸推定",.0013,
                     floor_space=None if gate=="西门" else W)
    T,collection = state


gate_guides()
