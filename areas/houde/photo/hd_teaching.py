"""Classroom fittings measured from the 2022 walkthrough, frames 2240–2330.

Local coordinates are in metres. The teaching wall is at x=0. The left
edge of the whiteboard is at negative y relative to its centre.
"""
hd_honey = "馆内 | 蜂蜜色木皮"
hd_enamel = "英才内装 · 瓷瓶白釉"
hd_panel = "窗内 · 灰白粉刷"
hd_trim = "东区 · 氧化铝"


def hd_class_door(x,y,z,swing=0,into=1):
    """One narrow vision lite, a fixed full-width transom and a brass latch."""
    global T
    saved = T
    # Aperture 1.16 x 2.53. Finish each side of the actual wall independently.
    for dx in [-.553,.553]:
        box(x+dx,y,z,.055,.159,2.53,hd_honey)
    for h in [2.04,2.486]:
        box(x,y,z+h,1.075,.139,.044,hd_honey)
    plane(x,y,z+2.083,1.058,.407,"为学后厅 · 雾面玻璃")
    frame(x,y,z+2.082,1.067,.411,.016,.035,hd_trim)
    hd_veneer_leaf(saved@pose(x-.524,y,z,into*swing)@Matrix.Diagonal((1,1,.977,1)),1.048)
    T=saved


def hd_pair_door(x,y,z,opened=False,into=1):
    """Photo IMG_20230518_114459 shows two equal leaves below one clear transom."""
    global T
    saved=T
    for u in (-.783,.783):
        box(x+u,y,z,.054,.162,2.605,hd_honey)
        for side in (-1,1):
            box(x+u,y+side*.081,z,.078,.013,2.617,hd_honey)
    for h in (2.083,2.561):
        box(x,y,z+h,1.529,.148,.044,hd_honey)
    plane(x,y,z+2.124,1.503,.441,"馆内 | 烟灰窗玻璃")
    frame(x,y,z+2.124,1.51,.442,.016,.046,hd_honey)
    for i in (-1,1):
        swing=1.81 if i==-1 and opened else .008
        hd_veneer_leaf(saved@pose(x+i*.754,y,z,(pi if i>0 else 0)-i*into*swing),.752)
    T=saved


def hd_veneer_leaf(xf,width):
    global T
    saved=T
    T=xf
    mid=width*.565
    x0,x1=mid-.083,mid+.083
    latch=width-.077
    # A continuous veneer around the vision opening. A set of four bevelled
    # boxes produced two extra joints between the glass and the top rail.
    outer=[(0,.012),(width,.012),(width,2.072),(0,2.072)]
    opening=[(x0,1.247),(x1,1.247),(x1,1.794),(x0,1.794)]
    corners=[(u,q,v) for q in (-.022,.022) for u,v in outer+opening]
    pieces=[]
    for i in range(4):
        j=(i+1)%4
        pieces.extend([(i,j,4+j,4+i),(8+i,12+i,12+j,8+j),
                       (i,8+i,8+j,j),(4+i,4+j,12+j,12+i)])
    first=len(uvs)
    build(corners,pieces,hd_honey)
    # Bookmatched vertical grain in metres, including the inside reveal.
    for n,(u,v) in enumerate(uvs[first:],first):
        uvs[n]=(v*.69,-u*.69)
    box(mid,0,1.248,.165,.007,.545,hd_glass)
    frame(mid,0,1.242,.177,.557,.013,.047,hd_honey)
    for q in [-1,1]:
        box(latch,.024*q,.855,.043,.008,.194,steel)
        rod((latch,.026*q,.996),(latch,.079*q,.996),.018,steel,12)
        rod((latch,.079*q,.996),(latch-.129,.079*q,.996),.012,steel,12)
    for h in [.207,1.035,1.794]:
        cyl(.004,.023,h,.008,.086,steel,8)
    T=saved


def hd_lift_board(width, mirrored=False):
    """Two independently sliding pairs with a shallow stepped metal surround."""
    # There are two bays, not an uninterrupted white slab or a dark chalkboard.
    w=min(4.98,width-.61)
    left=(width-w)*.5
    panel=(w-.069)*.5
    centre=width*.5
    box(.017,centre,.825,.034,w,2.389,hd_panel)
    for y in [left+.014,centre,left+w-.014]:
        box(.041,y,.828,.036,.027,2.38,hd_trim)
    for h in [.827,3.185]:
        box(.043,centre,h,.046,w,.028,hd_trim)
    # Left pair at almost full height. The lowered right carriage exposes
    # the backing rail and a short white reveal below the sliding leaf.
    for bay,levels in enumerate([(.869,2.01),(1.172,1.722)]):
        y=left+.0225+panel/2+(1-bay if mirrored else bay)*(panel+.024)
        for k,h in enumerate(levels):
            height=((1.137,1.141),(.543,1.142))[bay][k]
            box(.053,y,h,.031,panel,height,hd_trim)
            box(.07,y,h+.019,.007,panel-.042,height-.041,hd_enamel)
        box(.067,y,.841,.085,panel,.021,alu)
        if bay:
            box(.083,y+(1 if mirrored else -1)*(panel*.5-.058),1.247,.018,.039,.118,seal)
            box(.065,y,2.881,.039,panel,.018,metal)
    for y in [left+.043,centre-.022,centre+.022,left+w-.043]:
        box(.07,y,.834,.021,.008,2.341,slate)
    box(.083,centre,.817,.115,w+.013,.023,hd_trim)
    box(.135,centre,.838,.014,w+.013,.028,hd_trim)
    for j in [-1,0,1]:
        y=centre+j*w*.342
        for side in (-1,1):
            box(.055,y+side*w*.113,3.265,.114,.016,.022,hd_trim)
        box(.105,y,3.255,.183,w*.303,.031,metal)
        box(.121,y,3.242,.034,w*.28,.014,hd_panel)


def hd_desk_run(x,y,z,span,places):
    """Pale continuous desks and individual folding seats on dark steel T-legs."""
    step=span/places
    for j in range(0,places,2):
        n=min(2,places-j)
        mid=y+(j+n*.5)*step
        box(x,mid,z+.736,.39,n*step-.004,.031,hd_birch)
        box(x+.18,mid,z+.728,.017,n*step-.005,.015,"为学 · 榉木压边")
        box(x-.173,mid,z+.507,.026,n*step-.008,.222,hd_birch)
        box(x+.011,mid,z+.501,.337,n*step-.012,.028,hd_birch)
    for j in range(places+1):
        u=y+j*step
        if j%2==0 or j==places:
            box(x+.058,u,z+.005,.43,.049,.016,dark)
            box(x+.014,u,z+.019,.049,.038,.721,dark)
            box(x+.481,u,z+.006,.315,.041,.017,dark)
            box(x+.554,u,z+.019,.035,.04,.752,dark)
            box(x+.43,u,z+.342,.234,.039,.069,dark)
        if j<places:
            box(x+.435,u+step/2,z+.407,.302,step-.035,.035,hd_birch)
            box(x+.588,u+step/2,z+.568,.035,step-.019,.195,"为学 · 曲木椅背")
            rod((x+.537,u+.035,z+.388),(x+.537,u+step-.035,z+.388),.019,dark,8)
