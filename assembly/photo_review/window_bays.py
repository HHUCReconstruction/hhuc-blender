"""Build shallow, three-dimensional rooms behind closed facade bays.
Room depth, curtain draw and furnishings are inferred, not survey data.
"""
import random
from math import sin, pi
from zlib import crc32


def dress_bay(bay, emit):
    """x points right, y inward, z up. Faces point into the visible space."""
    l,r,b,t = bay.rect
    w,h = r-l,t-b
    depth=bay.depth
    seed=random.Random(crc32((bay.host.name+str(bay.index)).encode()))
    school = bay.group in ('26','27','37','80','86','41','42','43','44','45','140')
    tower = bay.tower
    dorm = bay.group in {str(i) for i in range(112,128)}
    def quad(points, material):
        emit([bay.world(l+x,y,b+z) for x,y,z in points],"窗内 · "+material)
    def vertical(a,c,y,z0,z1,m):
        quad([(a,y,z0),(c,y,z0),(c,y,z1),(a,y,z1)],m)
    def shelf(a,c,start,stop,z,m,flip=False):
        q=[(a,start,z),(c,start,z),(c,stop,z),(a,stop,z)]
        quad(q[::-1] if flip else q,m)
    def wall(x,start,stop,z0,z1,m,flip=False):
        q=[(x,start,z0),(x,stop,z0),(x,stop,z1),(x,start,z1)]
        quad(q[::-1] if flip else q,m)
    # A narrow dark seal, plaster reveals and a recessed sill, not a black
    # sheet across the opening. Avoid z-fighting with the existing frame.
    near=.003
    jamb=min(.135,depth*.22)
    for start,stop,finish in ((near,.022,"边封"),(.022,jamb,"灰白粉刷")):
        wall(0,start,stop,0,h,finish)
        wall(w,start,stop,0,h,finish,True)
        shelf(0,w,start,stop,0,finish)
        shelf(0,w,start,stop,h,finish,True)
    # Full depth rooms and real stairs occupy the north wing of Yingcai.
    # Keep the seals and jambs. An artificial room would block the windows.
    if bay.group=='41':
        return
    if tower:
        vertical(-.008,w+.008,.105,0,min(h,1.153),"窗间背板")
        vertical(0,w,.122,min(h,1.156),min(h,1.202),"压条")
    if h<.65 or w<.42:
        vertical(-.003,w+.003,jamb+.02,-.01,h+.01,"暖灰墙裙")
        return
    ext=min(.32,w*.18) if not tower else .012
    lo=-.21 if not tower else -.02
    hi=h+.105
    # Side walls return on the inside of the opening. These extra centimetres
    # allow a view along the curtain rail when walking parallel to the window.
    for side in (0,1):
        x1,x2=(-ext,0) if not side else (w,w+ext)
        quad([(x1,jamb,lo),(x1,jamb,hi),(x2,jamb,hi),(x2,jamb,lo)],"暖灰墙裙")
        wall(w+ext if side else -ext,jamb,depth,lo,hi,"灰白粉刷",bool(side))
    shelf(-ext,w+ext,jamb,depth,lo,"旧水磨石")
    shelf(-ext,w+ext,jamb,depth,hi,"顶棚",True)
    # Seal the upper and lower returns against missing light leaks.
    for z0,z1 in ((lo,0),(h,hi)):
        quad([(-.001,jamb,z0),(-.001,jamb,z1),(w+.001,jamb,z1),(w+.001,jamb,z0)],"暖灰墙裙")
    vertical(-ext,w+ext,depth,lo,hi,"灰白粉刷")
    vertical(-ext,w+ext,depth-.012,lo,.19*h,"暖灰墙裙")
    if bay.tall:
        # Double-height green glazing with recessed floor edge and guardrail.
        z=h*.49
        shelf(0,w,.37,depth,z,"旧水磨石")
        shelf(0,w,.37,depth,z-.14,"顶棚",True)
        vertical(0,w,.37,z-.14,z,"暖灰墙裙")
        vertical(0,w,.42,z+.96,z+1.01,"隐框")
        for j in range(9):
            x=.04+(w-.08)*j/8
            vertical(x-.012,x+.012,.434,z,z+.963,"隐框")
        return
    if w>.64 and h>.8 and depth>.6 and not tower:
        if school and seed.random()<.68:
            # Rear chalkboard, metal chalk tray and a painted reveal.
            x0=w*seed.uniform(.04,.19)
            x1=w*seed.uniform(.73,.97)
            z0=h*.22
            z1=h*.69
            vertical(x0,x1,depth-.034,z0,z1,"隐框")
            vertical(x0+.026,x1-.026,depth-.04,z0+.025,z1-.025,"墨绿板")
            shelf(x0,x1,depth-.097,depth-.04,z0+.015,"压条")
        else:
            left=seed.uniform(.04,.32)*w
            right=min(left+.72,w-.017)
            vertical(left,right,depth-.039,lo,h*.82,"木饰面" if dorm else "暖灰墙裙")
            vertical(left+.045,right-.045,depth-.048,.47*h,h*.77,"磨砂隔断")
        if w>1.03:
            length=min(w*.74,1.59)
            x0=(w-length)*seed.random()
            y0=depth*.56
            z0=.085
            shelf(x0,x0+length,y0,y0+.365,z0,"木饰面")
            vertical(x0,x0+length,y0,z0-.08,z0,"木饰面")
            vertical(x0+length*.16,x0+length*.43,y0+.274,z0,z0+.22,"隐框")
    if h<1.08 or w<.48 or depth<.45:
        return
    # Model folded fabric with continuous geometry; neighbouring lights share
    # the same curtain instead of showing independent random tint squares.
    cloth=seed.choice(["纱帘","米色布帘","浅灰帘","青灰布帘"] if dorm else
                      ["纱帘","浅灰帘","浅灰帘","米色布帘"])
    draw=seed.random()
    if tower and draw<.58:
        return
    if not school and not dorm and draw<.58:
        return
    if draw<.21:
        coverage=seed.uniform(.055,.16)
    elif draw<.79:
        coverage=seed.uniform(.24,.55)
    else:
        coverage=seed.uniform(.68,.965)
    if tower:
        coverage*=.52
    a=seed.uniform(.18,.84)
    y=min(depth*.48,seed.uniform(.21,.35))
    bottom=.017 if not tower else 1.17
    if bottom>h-.1:
        return
    vertical(-.017,w+.017,y+.055,h-.024,h+.008,"隐框")
    for left,width in ((True,a*coverage*w),(False,(1-a)*coverage*w)):
        if width<.05:
            continue
        count=max(4,min(56,round(width/.043)))
        phase=seed.uniform(0,pi)
        def fold(i):
            f=i/count
            x=(0 if left else w-width)+width*f
            d=y+.037*sin(phase+i*1.24)+.009*sin(i*.73)
            return (x,d,bottom+.007*sin(phase+i*1.24)),(x,d+.013,h+.009)
        low,high=fold(0)
        for j in range(1,count+1):
            ll,hh=fold(j)
            quad([low,ll,hh,high],cloth)
            low,high=ll,hh
