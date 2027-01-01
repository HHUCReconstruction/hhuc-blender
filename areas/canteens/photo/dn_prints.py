"""Redrawn faces and lettering for the campus canteens. See the accompanying source notes."""
from pathlib import Path
dn_atlases={}
for atlas9 in ("heyuan","haiyuan","feature","murals","identity","minzu"):
    file9="dn_"+atlas9+".png"
    image9=bpy.data.images.load(str(Path(__file__).resolve().parent/file9),check_existing=False)
    image9.pack()
    image9.filepath_raw="//"+file9
    name9="餐厅印刷 · "+{"heyuan":"超市与公益海报","haiyuan":"扬子餐厅灯箱","feature":"菜品与屏幕",
                         "minzu":"民族餐厅绿底门额","identity":"九斗粮、超市和收餐处","murals":"鱼浪和雨伞墙绘"}[atlas9]
    bs9=mat(name9,"ffffff",.446)
    M[name9]["HHUC_print_png"]=True
    tx9=node("TexImage",-440,186)
    tx9.image=image9
    link(tx9.outputs[0],bs9.inputs["Base Color"])
    link(tx9.outputs[0],bs9.inputs["Emission Color"])
    bs9.inputs["Emission Strength"].default_value=.21 if atlas9=="haiyuan" else (0 if atlas9=="murals" else .072)
    dn_atlases[atlas9]=name9


def dn_print(xf,x,y,z,width,height,atlas,index):
    """Sample only the art inside each panel, including a gutter for mipmaps."""
    global T
    old=T
    T=xf
    cols=1 if atlas in ("haiyuan","murals","identity","minzu") else 2
    edges={"heyuan":(0,.25,.5,.75,1),"haiyuan":(0,.25,.5,.75,1),
           "minzu":(0,1),"identity":(0,342/1024,683/1024,1),"murals":(0,.5,1),"feature":(0,299/1024,671/1024,1)}[atlas]
    row,col=divmod(index,cols)
    u0,u1=col/cols+.004,(col+1)/cols-.004
    v0,v1=1-edges[row+1]+.004,1-edges[row]-.004
    build([(x+u*width,y,z+v*height) for u,v in [(-.5,0),(.5,0),(.5,1),(-.5,1)]],
          [(0,1,2,3)],dn_atlases[atlas],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
    T=old


def dn_counters(level,z):
    global T
    T=DN_S
    for j in range(7):
        x=(j-3)*4.976
        if level==0:
            if j in (1,3,4):
                dn_print(T,x,3.467,z+2.609,4.711,.582,"haiyuan",3 if j==3 else 2)
            else:
                for k in (-1,1):
                    atlas,index=(("feature",2+j%2) if k<0 else ("heyuan",6))
                    dn_print(T,x+k*1.169,3.467,z+2.604,2.336,.602,atlas,index)
        elif level==1:
            dn_print(T,x,3.467,z+2.592,4.704,.625,"haiyuan",0 if j in (0,1,2,3) else 1)
        else:
            dn_print(T,x,3.319,z+2.653,1.329,.695,"feature",4)
        if level<2:
            for k in (-1,1):
                box(x+k*1.144,3.4,z+1.891,.447,.095,.245,steel0)
                dn_print(T,x+k*1.144,3.342,z+1.91,.413,.211,"feature",5)
        # Visible stainless tracks and the white underside of the practical strip.
        box(x,3.46,z+2.541,4.73,.038,.042,alu)
        box(x,3.457,z+2.521,4.558,.088,.019,lamp10)
    for a in (-9.97,9.97):
        if level==1:
            dn_print(T,a,1.464,z+2.39,1.227,.662,"feature",4)
