"""The 2022 tour shows two different voids. The main bridge overlooks the
lobby. The narrower bays farther along the corridor rise to the barrel light."""
T=HD
group("245 | 厚德楼 · 采光井与二楼文化墙")
hd_cut("厚德楼 · 纵向弧形采光带、机组和卷材屋面",
       lambda x,y,z,w,d,h: w>30 and ((d>22 and 20.70<z<20.74) or (8<y<12.31 and z>20.97)))
for j in range(10):
    a,b=j*pi/10,(j+1)*pi/10
    y,v=10.15+2.15*cos(a),10.15+2.15*cos(b)
    z,q=20.986+.69*sin(a),20.986+.69*sin(b)
    build([(-38.24,y,z),(-38.24,v,q),(-7.24,v,q),(-7.24,y,z)],[(0,1,2,3)],hd_clear)
    for x in (-38.24,-7.24):
        build([(x,y,20.83),(x,y,z),(x,v,q),(x,v,20.83)],[(0,1,2,3)],hd_clear)
for y in (8.,12.30):
    hd_span(-38.25,-7.23,y,20.81,.132,.186,metal)
hd_batch("厚德 · 透光弧顶与泛水","两段航拍中的金属弧肋保留，连续屋面按井口开孔。")

def hd_guard(a,b,z):
    count=ceil(dist(a,b)/1.18)
    for h,r in ((.168,.01),(.383,.01),(.596,.01),(.81,.01),(1.08,.032)):
        rod((*a,z+h),(*b,z+h),r,steel,10)
    for k in range(count):
        x,y=[p+(q-p)*k/count for p,q in zip(a,b)]
        cyl(x,y,z,.021,1.078,steel,10)
        cyl(x,y,z,.056,.029,steel,12)
    line9(a,b,.091,z,.091,coal)
    line9(a,b,.089,z-.238,.236,hd_paint)

for level,z in enumerate(HD_FLOORS):
    if level:
        for a,b in HD_WELLS:
            ring=[(a-.049,8.001),(b+.049,8.001),(b+.049,9.524),(a-.049,9.524)]
            for p,q in zip(ring,ring[1:]+ring[:1]):hd_guard(p,q,z)
    if level<4:
        for y in [6.666,10.906]:
            for j,x in enumerate([-35.5,-30.1,-24.7,-19.3,-13.9,-8.5]):
                hd_fixture(x,y,z+3.77,1.184,.292)
        for j,x in enumerate([-32.7,-22.55,-12.42]):
            hd_lamp(f"采光廊 {level+1}F-{j}",x,10.465,z+3.507,6.911,1.085,57,81,(.932,.967,1))
    # A stripe follows the perimeter, leaving the floor of each well open.
    for y in [7.813,9.716]:
        hd_span(-38.19,-7.26,y,z+.001,.063,.003,coal)
    for x in [-37.03,-24.992,-19.746,-8.788]:
        box(x,8.762,z+.001,.068,1.916,.003,coal)
hd_batch("厚德 · 四层井边护栏和过桥","用户确认井内直通楼顶。分段与间距估计，三处洞口上下对齐。")

# The landing wall, pictures, logo and door share the same continuous dado.
z=HD_FLOORS[1]
# The gallery wall aligns with the adjacent rooms in the 2022 tour.
# All pictures, lettering and the exit door use that wall as their datum.
HD_ART=HD@pose(0,.894,0)
T=HD_ART
hd_wall(-6.764,6.74,10.784,z,3.75,[(3.858,5.811,0,2.463)],hd_paint,.20)
for a,b in [(-6.705,3.858),(5.811,6.702)]:
    hd_span(a,b,10.656,z,.055,1.519,"门厅 · 浅带")
    hd_span(a,b,10.619,z,.04,.093,coal)
    hd_span(a,b,10.622,z+1.518,.026,.012,dark)
    for x in np.arange(a+.936,b,.936):box(x,10.627,z+.093,.004,.005,1.423,hd_paint)
for x in [-6.479,-3.242,3.49]:
    box(x,10.615,z,.449,.199,3.504,hd_paint)
    box(x,10.605,z,.476,.215,.092,coal)
    box(x,10.538,z+.002,.561,.292,.006,coal)
T=HD
for x in [-3.75,3.75]:
    box(x,6.727,z,.559,.52,.105,coal)
    box(x,6.826,z+.003,.711,.538,.005,coal)
    for y in [8.68,9.937]:
        box(x-1.154,y,z+.002,.406,.279,.004,coal)
for x in [-6.465,6.477]:
    box(x,9.053,z+.002,.077,4.811,.004,coal)
box(0,9.05,z+3.38,13.262,5.117,.046,hd_ceiling)
for x in np.arange(-6.122,6.29,1.36):
    for y in (7.464,9.072,10.623):
        cyl(x,y,z+3.372,.078,.01,dark,14)
        cyl(x,y,z+3.37,.053,.004,hd_tube,14)
for x in [-4.48,0,4.48]:
    hd_lamp(f"桥廊筒灯 {x}",x,9.534,z+3.222,3.851,1.72,61,82,(.982,.969,.921))
T=HD_ART
# The 18 mm aluminium section includes its back and mat. The print is
# recessed by 3 mm. Do not stack a second thick box behind the frame.
for x,num in [(-5.741,3),(-4.866,16),(-3.991,23)]:
    box(x,10.680,z+1.861,.753,.007,.631,dark)
    frame(x,10.674,z+1.861,.753,.631,.018,.018,coal)
    render_print(x,10.668,z+1.878,.716,.597,num)
for x in [3.91,5.759]:
    box(x,10.775,z,.104,.338,2.459,hd_wood)
    box(x+(.096 if x<4 else -.096),11.229,z+.017,.061,.905,2.34,hd_wood)
box(4.834,10.773,z+2.363,1.956,.338,.104,hd_wood)
box(4.834,10.672,z+2.637,.432,.024,.182,seal)
box(4.834,10.659,z+2.648,.412,.002,.16,"为学 · 外廊绿色防滑层")
hd_caption("安全出口",HD_ART@pose(4.834,10.6568,z+2.727),.36,.083,"白漆")
hd_batch("厚德 · 二楼三幅校园照、墙裙与出口","2022 课程视频。画框数量和位置按视频，画芯用三张校园模型渲染图代替。",.002)

def hd_mark(file,x,h,w,height):
    # Use the same official vector source as the entrances. Retain counters.
    data=json.loads((official_dir/file).read_text("utf8"))
    cu=bpy.data.curves.new("校标轮廓","CURVE")
    cu.dimensions="2D"
    cu.fill_mode="BOTH"
    for shape in data:
        for path in shape:
            pts=[p for i,p in enumerate(path) if not i or path[i-1]!=p]
            if pts[0]==pts[-1]:pts.pop()
            if len(pts)<3:continue
            sp=cu.splines.new("POLY")
            sp.points.add(len(pts)-1)
            for v,(a,b) in zip(sp.points,pts):v.co=(a,-b,0,1)
            sp.use_cyclic_u=True
    cu.extrude=.115
    ob=bpy.data.objects.new("校名排版",cu)
    collection.objects.link(ob)
    dg=bpy.context.evaluated_depsgraph_get()
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg)
    co=np.array([v.co[:] for v in me.vertices])
    co=(co-co.min(0))/np.ptp(co,axis=0)-.5
    build([(x+a*w,10.680-c*.009,z+h+b*height) for a,b,c in co],
          [tuple(p.vertices) for p in me.polygons],"为学 · 剪影靛蓝")
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.curves.remove(cu)
    bpy.data.meshes.remove(me)

T=HD_ART
hd_mark("crest.json",.302,2.522,.62,.62)
hd_mark("paths.json",1.278,2.604,1.135,.323)
hd_caption("HOHAI UNIVERSITY",HD_ART@pose(1.279,10.6826,z+2.338),1.116,.088,"为学 · 剪影靛蓝")
hd_batch("厚德 · 官方校徽和中英文校名","共享河海大学官方校徽与校名字形，图文位置以视频转身片段为准。")

# Low contrast skyline measured on the turning shot. The image is too small
# for lettering on the individual buildings or the little red notice.
T=HD_ART
profile=[(0,0),(0,10),(20,10),(21,3),(48,3),(54,12),(60,12),(67,22),
    (97,30),(103,18),(102,12),(131,12),(139,17),(144,17),(144,12),(164,11),
    (171,3),(181,3),(183,14),(188,7),(205,11),(217,6),(237,6),(238,15),
    (263,19),(263,26),(270,28),(275,28),(278,16),(293,17),(305,13),
    (305,21),(333,16),(333,7),(354,7),(354,23),(363,23),(363,19),(388,17),
    (388,21),(394,15),(429,15),(428,8),(440,8),(440,13),(457,16),(468,15),
    (471,20),(481,20),(484,12),(515,10),(557,20),(565,12),(579,10),(579,2),
    (588,2),(588,10),(608,8),(618,2),(629,2),(629,19),(637,17),(682,15),
    (691,18),(691,11),(705,23),(719,20),(733,19),(751,9),(769,4),(788,4),
    (801,9),(808,3),(849,4),(850,0)]
def hd_silhouette(outline,material,y=10.6825):
    from mathutils.geometry import tessellate_polygon
    pts=[Vector((-1.163+u*.00503, z+1.531+v*.0064,0)) for u,v in outline]
    if sum(p.x*q.y-p.y*q.x for p,q in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
    build([(p.x,y,p.y) for p in pts],tessellate_polygon([pts]),material)
hd_silhouette(profile,slate)
hd_silhouette([(565,23),(569,34),(577,41),(585,39),(594,46),(604,43),(615,41),
               (624,34),(622,22),(607,25),(600,24),(592,27),(580,24)],slate)
for x,y,w,h in [(6,1,9,7),(68,2,14,13),(253,2,29,5),(474,3,6,13),(638,2,43,10)]:
    hd_silhouette([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],hd_paint,10.681)
for x,y,w in [(303,6,29),(303,10,29),(303,14,29),(520,8,32)]:
    hd_silhouette([(x,y),(x+w,y-3),(x+w,y-1),(x,y+2)],hd_paint,10.681)
box(.313,10.622,z+1.246,.095,.014,.093,"白漆")
hd_batch("厚德 · 二楼校园剪影腰线","依据 2022 视频中的剪影起伏制作，建筑细部为近似。")
T=HD
