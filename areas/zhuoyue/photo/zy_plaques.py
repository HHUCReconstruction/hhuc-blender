"""Folded stainless school signs on the two north entrance posts."""
group("249 | 卓越楼 · 首层门厅与两翼通道")
zy_stainless="卓越门厅 · 院牌银色拉丝不锈钢"
zy_print="卓越门厅 · 院牌炭黑丝印"
zy_finish(zy_stainless,"brushed",(211,216,219),.332,.88,.48,112)
mat(zy_print,"191d21",.48,.01)
ZY_RETURN=.032
ZY_BACK=.003
ZY_FACE=-(ZY_RETURN+ZY_BACK)


def zy_folded_sign():
    """Fold a shallow box around the face. All dimensions are in metres."""
    # The recessed backing touches the column. Only a narrow shadow joint
    # remains visible behind the four steel returns.
    box(0,-ZY_BACK/2,.823,.453,ZY_BACK,2.473,dark)
    radius=.0028
    rings=[]
    for j in range(5):
        a=j*pi/8
        rings.append((ZY_FACE+radius*(1-cos(a)),radius*(1-sin(a))))
    rings.extend([(-ZY_BACK-.0012,0),(-ZY_BACK,.0012)])
    p=[]
    for y,inset in rings:
        u=.237-inset
        lo,hi=.814+inset,3.305-inset
        p.extend([(-u,y,lo),(u,y,lo),(u,y,hi),(-u,y,hi)])
    quads=[(0,1,2,3)]
    for ring in range(len(rings)-1):
        for j in range(4):
            a=4*ring+j
            b=4*ring+(j+1)%4
            quads.append((a,a+4,b+4,b))
    quads.append(tuple(range(len(p)-1,len(p)-5,-1)))
    build(p,quads,zy_stainless)


def zy_printed_text(text,x,z,w,h,vertical=False):
    curve=bpy.data.curves.new("院牌底稿","FONT")
    curve.body=text
    curve.font=next(f for f in bpy.data.fonts if f.name.startswith("SimHei")) if not vertical else bpy.data.fonts.get("Bfont Regular",curve.font)
    curve.resolution_u=6
    obj=bpy.data.objects.new(curve.name,curve)
    collection.objects.link(obj)
    bpy.context.view_layer.update()
    ev=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh=ev.to_mesh()
    pts=np.array([v.co[:] for v in mesh.vertices])
    u,v=(((pts[:,:2]-.5*(pts[:,:2].max(0)+pts[:,:2].min(0)))/np.ptp(pts[:,:2],axis=0))*[w,h]).T
    # Reading down the left of each plaque, with the English baseline at left.
    if vertical:u,v=v,-u
    build([(x+a,ZY_FACE-.00044,z+b) for a,b in zip(u,v)],[tuple(f.vertices) for f in mesh.polygons],zy_print)
    ev.to_mesh_clear()
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(curve)


for zy_side,zy_name,zy_en in ((-1,"商学院","Business School of Hohai University"),
        (1,"河海大学物联网工程学院","College of Internet of Things Engineering, Hohai University")):
    # The two metal-clad posts replace narrow mullions at the outer edges of
    # the glazed vestibule. They are beyond the swing of the double doors.
    T=ZY@pose(zy_side*(.319+5*1.054),-.402,zf)
    box(0,.080,0,.515,.16,3.446,steel)
    for dx in (-.252,.252):box(dx,.004,0,.009,.010,3.436,alu)
    zy_folded_sign()
    for j,char in enumerate(zy_name):
        size=.166 if len(zy_name)==3 else .156
        zy_printed_text(char,.057,3.126-j*2.143/(len(zy_name)-1),size,size)
    zy_printed_text(zy_en,-.141,2.058,1.89 if zy_side<0 else 2.185,.068 if zy_side<0 else .061,True)
    ob=zy_batch("北门院牌 · "+zy_name,.00061,"毕业照定位，按校友回忆采用银色金属。折边与背板尺寸推定，英文依校方资料。")
    ob["中文"]=zy_name
    ob["英文"]=zy_en
    ob["金属折边深度毫米"]=round(1000*ZY_RETURN)
    ob["含背板凸出毫米"]=round(-1000*ZY_FACE)
T=ZY
