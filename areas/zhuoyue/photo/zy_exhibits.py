"""The entrance side and the HHUC side of the display share a single wall."""
group("248 | 卓越楼 · 首层展览与字母坐凳")
zf=ZY_FLOORS[0]
zy_rust="卓越实材 · 暗红铜"
zy_red="卓越实材 · 印刷暖红"
zy_sea="卓越实材 · 展板底蓝"
zy_rose="英才内装 · 红木漆"
zy_gold="英才内装 · 大厅黄铜"


# Wall facing the north doors. Stone cheeks and the spine behind the picture boards.
box(0,7.261,zf,3.444,1.55,2.965,zy_wall)
box(0,6.467,zf,3.12,.048,2.958,zy_green)
for k in (-1,1):
    box(k*1.671,6.65,zf,.182,.456,2.962,zy_wall)
    box(k*2.698,7.238,zf,.297,1.698,2.961,zy_wall)
    for i in range(1,5):
        box(k*2.698,6.384,zf+.59*i,.298,.012,.007,zy_grid)
# Free-standing wooden cases flanking the central column, seen from the well.
# The depth is estimated from the 52 cm reveal between the wall and column.
# Display fronts are slightly recessed. The two vases stay in their own bays.
def zy_cabinet(side):
    global T
    base=ZY@pose(side*1.106,8.036,zf,pi)
    T=base
    timber="厚德实材 · 浅榉木清漆"
    width=1.328
    depth=.469
    clear=width-.048
    # Recessed foot, solid plinth, continuous back and two 24 mm side cheeks.
    box(0,-.212,.001,width-.075,.405,.076,timber)
    box(0,-depth/2,.077,width,depth,.025,timber)
    box(0,-.011,.102,clear,.021,2.269,timber)
    for j in (-1,1):
        box(j*(width-.024)/2,-depth/2,.102,.024,depth,2.269,timber)
    box(0,-.24,2.371,width+.012,.478,.032,timber)
    # Lower storage cupboard. Paired inset timber doors with a narrow finger pull.
    box(0,-.222,.102,clear,.376,.395,timber)
    for j in (-1,1):
        box(j*(clear/4+.001),-.455,.105,clear/2-.005,.019,.381,timber)
        x=j*.066
        for dx in (-.036,.036):
            rod((x+dx,-.465,.428),(x+dx,-.483,.428),.004,zy_steel,10)
        rod((x-.04,-.484,.428),(x+.04,-.484,.428),.006,zy_steel,12)
    # The graduation photo shows staggered dark covers, shallow pockets and
    # a partly empty top row. The individual publications are unidentified.
    for i in range(5):
        z=.497+i*.374
        box(0,-.241,z,clear,.438,.022,timber)
        box(0,-.459,z+.021,clear,.013,.035,timber)
        # Backrest fixed to each shelf. The publications rest against it.
        tilt=radians(-16)
        stand=base@pose(0,-.395,z+.022)@Matrix.Rotation(tilt,4,"X")
        T=stand
        box(0,.009,.001,clear-.009,.017,.266,timber)
        for j in range(4):
            if (i*4+j+(2 if side>0 else 0))%11 in (4,9) or (i==4 and j!=(1 if side>0 else 2)):
                continue
            num=1+(i*7+j*5+(11 if side>0 else 0))%24
            x=(j-1.5)*.305+.011*sin(7*num)
            w=.254+.017*cos(num*5)
            height=.204+.038*sin(num*4.7)
            T=stand@pose(x,-.004,.004,.015*sin(num))
            box(0,-.007,.001,w,.014,height,zy_cap)
            render_print(0,-.0146,.004,w-.004,height-.006,num)
        T=base
    T=ZY


for side in (-1,1):
    zy_cabinet(side)
zy_batch("中柱两侧 · 落地木质陈列柜与青花瓶壁龛",.0015,
         "按毕业合照推定两侧陈列柜、下柜和倾斜层架，册页使用校园模型渲染图")
# Conference banner from the foyer panorama. Reconstruct the legible heading only.
box(0,6.418,zf+.768,3.033,.038,1.538,alu)
box(0,6.397,zf+.797,2.974,.009,1.48,zy_sea)
for k in range(3):
    for i in range(50):
        x=-1.47+i*2.94/50
        def zy_ribbon(x):
            return (x,6.389,zf+1.017+.095*sin(x*2.31+k*.56)+k*.048)
        rod(zy_ribbon(x),zy_ribbon(x+2.94/50),.005,zy_cap,6)
zy_batch("孔子像后 · 湖绿色墙面与薄框展布",.003)
for message,x,z,w,h,m in [("2020年度中国高等教育博览会",-.711,2.068,1.243,.085,zy_cap),
                        ("“校企合作 双百计划”双走访活动",0,1.815,2.522,.147,zy_red),
                        ("走访地点：河海大学",0,1.574,1.352,.145,zy_red)]:
    zy_caption(message,ZY@pose(x,6.387,zf+z),w,h,m)
zy_batch("全景可辨的活动题头")


def zy_turning(label,material,atlas):
    # Ring sections, front UV projection and a plain reverse on the wood figure.
    statue=(label=="木雕")
    img=atlas
    w,h=img.size
    buf=np.empty(w*h*4,"f")
    img.pixels.foreach_get(buf)
    pixels=buf.reshape(h,w,4)
    li,ri=(0,w//2) if statue else (w//2,w)
    mask=pixels[:,li:ri,:3].mean(2)<(.32 if statue else .701)
    rows=np.where(mask.sum(axis=1)>10)[0]
    bot,top=rows.min()+3,rows.max()-3
    height=1.531 if statue else 1.793
    unit=height/(top-bot)
    n=72
    rings=[]
    for iz in np.linspace(bot,top,170 if statue else 92):
        row=np.where(mask[round(iz)])[0]+li
        a,b=row.min()+5,row.max()-5
        radius=(b-a)*.5*unit
        u=(iz-bot)/(top-bot)
        for i in range(n):
            angle=i*tau/n
            v=sin(angle)
            x=radius*v
            y=-radius*cos(angle)
            if statue:
                def lobe(c,r):return exp(-((u-c)/r)**2)
                relief=(.081*lobe(.723,.061)*exp(-(x/.14)**2)+.054*lobe(.807,.066)*exp(-(x/.062)**2)
                        +.026*lobe(.892,.021)*exp(-(x/.021)**2)+.011*lobe(.908,.024)*cos(x*39)
                        +.076*lobe(.517,.246)*exp(-((abs(x)-.186)/.068)**2)
                        +.014*sin(73*x+u*2.5)*(1-u))
                y=y*(.652+.197*lobe(.89,.101))-relief*max(cos(angle),0)
                px=(a+b)*.5+v*(b-a)*.5
            else:
                # Repeat the in-glaze landscape around the back as on a turned vessel.
                px=(a+b)*.5+sin(angle)*(b-a)*.5
            rings.append(((x,y,u*height),(px/w,iz/h)))
    q=len(rings)//n
    start=len(verts)
    verts.extend(tuple(T@Vector(v)) for v,uv in rings)
    for j in range(q-1):
        for i in range(n):
            k=(i+1)%n
            face=(j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i)
            faces.append(tuple(start+p for p in face))
            ids.append(zy_rose if statue and n*.25<=i<n*.75 else material)
            uvs.extend(rings[p][1] for p in face)
    for j in (0,q-1):
        span=list(range(j*n,(j+1)*n))
        if j==0:span.reverse()
        faces.append(tuple(start+p for p in span))
        ids.append(zy_rose if statue else zy_cap)
        uvs.extend(rings[p][1] for p in span)
    if not statue:
        cyl(0,0,height+.0003,radius*.86,.002,zy_black,56)
        ring9(0,0,height,radius*.94,.008,zy_cap,64)


def zy_art():
    global T
    path=Path(__file__).resolve().parent/"zy_foyer.png"
    atlas=bpy.data.images.load(str(path),check_existing=False)
    atlas.pack()
    atlas.filepath_raw="//zy_foyer.png"
    for label,rough in [("青花瓷",.205),("木雕",.411)]:
        name="卓越实材 · "+label
        bs=mat(name,"ffffff",rough)
        M[name]["HHUC_print_png"]=True
        tex=node("TexImage",-470,140)
        tex.image=atlas
        link(tex.outputs[0],bs.inputs["Base Color"])
        if label=="木雕":
            T=ZY@pose(.16,5.885,zf+.536)
            zy_turning(label,name,atlas)
        else:
            for k in (-1,1):
                T=ZY@pose(k*2.15,7.31,zf+.004)
                zy_turning(label,name,atlas)
        ob=zy_batch("先师孔子木雕" if label=="木雕" else "壁龛中的落地青花瓶",0,
                    "全景中面部打码，按实拍轮廓及生成的木雕、青花纹理近似")
        for f in ob.data.polygons:
            if len(f.vertices)==4:
                f.use_smooth=True
        T=ZY


zy_art()
