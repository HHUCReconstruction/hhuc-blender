"""Face artwork from the campus canteen panoramas. See the accompanying source notes."""
from pathlib import Path
dn_atlases={}
for atlas9 in ("heyuan","haiyuan","feature","murals","identity","minzu","fascias","lightboxes","riverline","upper"):
    file9="dn_"+atlas9+".png"
    image9=bpy.data.images.load(str(Path(__file__).resolve().parent/file9),check_existing=False)
    image9.pack()
    image9.filepath_raw="//"+file9
    name9="餐厅印刷 · "+{"fascias":"食堂彩色门楣","lightboxes":"白底菜品灯片",
                         "riverline":"河苑沿窗灯片","upper":"二楼饮品和橙色门楣",
                         "heyuan":"超市与公益海报","haiyuan":"扬子餐厅灯箱","feature":"菜品与屏幕",
                         "minzu":"民族餐厅绿底门额","identity":"九斗粮、超市和收餐处","murals":"鱼浪和雨伞墙绘"}[atlas9]
    bs9=mat(name9,"ffffff",.446)
    M[name9]["HHUC_print_png"]=True
    tx9=node("TexImage",-440,186)
    tx9.image=image9
    link(tx9.outputs[0],bs9.inputs["Base Color"])
    link(tx9.outputs[0],bs9.inputs["Emission Color"])
    bs9.inputs["Emission Strength"].default_value=.21 if atlas9 in ("haiyuan","fascias","lightboxes","riverline","upper") else (0 if atlas9=="murals" else .072)
    dn_atlases[atlas9]=name9


def dn_print(xf,x,y,z,width,height,atlas,index):
    """Sample only the art inside each panel, including a gutter for mipmaps."""
    global T
    old=T
    T=xf
    cols=1 if atlas in ("haiyuan","murals","identity","minzu","fascias") else 2
    if atlas=="upper" and index<3:cols=1
    edges={"riverline":(0,.25,.5,.75,1),"upper":(0,.25,.5,.75,1),
           "fascias":(0,171/1024,342/1024,.5,683/1024,853/1024,1),
           "lightboxes":(0,342/1024,683/1024,1),"heyuan":(0,.25,.5,.75,1),"haiyuan":(0,.25,.5,.75,1),
           "minzu":(0,1),"identity":(0,342/1024,683/1024,1),"murals":(0,.5,1),"feature":(0,299/1024,671/1024,1)}[atlas]
    row,col=divmod(index,cols)
    u0,u1=col/cols+.004,(col+1)/cols-.004
    v0,v1=1-edges[row+1]+.004,1-edges[row]-.004
    build([(x+u*width,y,z+v*height) for u,v in [(-.5,0),(.5,0),(.5,1),(-.5,1)]],
          [(0,1,2,3)],dn_atlases[atlas],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
    T=old
