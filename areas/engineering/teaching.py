"""Three surveyed elevations. Local X points south and Y into the building.

The room depths and the upper circulation are inferred from the floor directory.
Openings are built into the walls so they never receive generic window scenery.
"""
N12, S12, depth12 = -20.71, 28.63, 8.71
levels12 = (.551, 4.405, 8.259)
pane12 = "工训 · 中性薄玻璃"
cloth12 = "工训 · 垂褶浅帘"
tread12 = "工训 · 灰麻石踏步"
floor12 = "工训 · 门厅水磨石"


def wall_bay12(a, b, z0, z1, x, low, w, h, count, barred=False):
    """A 20 cm reveal with the glazing behind the front arris."""
    left, right = x-w/2, x+w/2
    for r, t in ((a, left), (right, b)):
        if t-r > .001:
            rect10(r, t, 0, .205, z0, z1-z0, pl)
    rect10(left, right, 0, .205, z0, low-z0, pl)
    rect10(left, right, 0, .205, low+h, z1-low-h, pl)
    band(x, .094, low, w, h, count, zinc, pane12, .724, .083, .042)
    box(x, .067, low-.055, w+.10, .31, .055, iv)
    box(x, -.082, low-.069, w+.097, .018, .021, base12)
    for edge in [left+.031, right-.031]:
        box(edge, .034, low+.033, .012, .014, h-.068, joint)
    if barred:
        for t in np.arange(left+.07, right, .135):
            box(t, -.078, low, .012, .019, h, metal)
        for k in [.164, h*.68, h-.103]:
            box(x, -.083, low+k, w, .028, .022, metal)
    # Draw lengths vary by window. Keep the campus planting random sequence stable.
    draw = choice([0, 0, 0, 0, 0, .126, .19, .25, .38, .61])
    if draw and z0 > 4:
        curtain12(left+.03, .293, low-.083, w*draw, h+.14)


def curtain12(start, y, z, w, h):
    n = max(5, int(w/.032))
    for i in range(n):
        def edge(k):
            return (start+w*k/n, y+.028*sin(k*1.43)+.011*sin(k*.41), .012*sin(.45*k))
        x, a, dz = edge(i)
        xx, b, dd = edge(i+1)
        build([(x,a,z+dz), (xx,b,z+dd), (xx,b,z+h), (x,a,z+h)],
              [(0,1,2,3)], cloth12)


def wing12(a,b):
    global T
    count = round((b-a)/3.56)
    step = (b-a)/count
    T = HT
    for k, floor in enumerate(levels12):
        bottom, top = (floor-.16 if k else .038), floor+3.694
        if k == 2:
            top = 12.229
        for j in range(count):
            lo = a + step*j
            u = lo + step*.5
            if abs(u) < 7.58:
                if not k:
                    # The entrance sidelights sit higher than the adjacent workshop windows.
                    wall_bay12(lo,lo+step,bottom,top,5.574*(1 if a>0 else -1),1.406,2.062,1.921,3)
                elif k == 2:
                    rect10(lo,lo+step,0,.205,bottom,top-bottom,pl)
                continue
            wall_bay12(lo,lo+step,bottom,top,u,1.255+3.854*k,step-.407,2.044,4)
            if (k*3+j)%5 == 0 and k and abs(u)>13:
                vents12(u+step*.296,-.229,floor+.057)
    # The blue-grey dado is continuous except at the two entrance bays.
    box((a+b)/2,-.012,.057,b-a,.03,1.175,base12)
    for z,dep in [(4.49,.127),(8.348,.193)]:
        box((a+b)/2,-.051,z,b-a,dep,.146,iv)
    for x in np.arange(a+.1,b-.2,8.326):
        if abs(x)>7.81:
            pipe12(x,-.194,.123,12.126)


def court_wall12():
    global T
    T = HT @ pose(0,depth12,0,pi)
    centres = [u for u in np.arange(-26.882,20.23,3.484) if not -4.9<u<5.106]
    for u in centres:
        a,b = (max(-S12,u-1.742), min(-N12,u+1.742))
        for k, floor in enumerate(levels12):
            wall_bay12(a,b,floor-.16 if k else .038, floor+3.694 if k<2 else 12.229,
                       u,floor+.729,2.541,1.938,3,not k)
    l=max(u for u in centres if u<0)+1.742
    r=min(u for u in centres if u>0)-1.742
    for a,b in ((l,-3.77),(3.786,r),(-S12,min(centres)-1.742),(max(centres)+1.742,-N12)):
        if b>a:
            rect10(a,b,0,.205,.038,12.191,pl)
    for k,z in enumerate([5.52,9.148]):
        for u in [-2.036,1.922]:
            wall_bay12(-3.77 if u<0 else 0,0 if u<0 else 3.786,4.329 if not k else 8.099,
                       8.099 if not k else 12.229,u,z,3.026,1.821,4)
    for i in [-1,1]:
        T = HT @ pose(N12 if i<0 else S12,4.355,0,i*pi/2)
        for k,z in enumerate((1.437,5.265,9.066)):
            wall_bay12(-4.355,4.355,.038 if not k else levels12[k]-.16,
                       levels12[k]+3.694 if k<2 else 12.229,-1.607,z,1.436,1.819,2,k==0)
            box(0,-.024,z-.849,8.74,.057,.061,base12)
        box(0,-.036,.042,8.72,.079,1.172,base12)
        if i>0:
            vents12(.248,-.216,.343)
    T = HT


def strip12(w,count,z,h,y,split):
    # One thin pane per light. Slightly varying gasket widths follow the sliding frames.
    for i in range(count):
        u = -w/2 + w/count*(i+.5)
        plane(u,y,z,w/count,h,pane12)
        g = choice([.009,.009,.011,.012,.012,.01,.01,.008,.008])
        box(u-w/count*.5+.026,y-.023,z+.045,g,.013,h-.09,joint)
    for x in np.linspace(-w/2,w/2,count+1):
        box(x,y-.016,z,.046,.082,h,zinc)
    for zz in (z,z+h*split,z+h-.048):
        box(0,y-.017,zz,w+.017,.091,.048,zinc)


def upper_porch12():
    global T
    # Continuous second-floor floorplate above the four piers. Line the
    # sides separately and leave the front open behind the curtain track.
    rect10(-7.435,7.435,-3.943,.05,4.311,.094,ceil12)
    for side in (-1,1):
        box(side*7.306,-1.979,4.405,.272,4.0,3.854,pl)
        box(side*6.987,-3.924,4.317,.771,.228,4.028,iv)
    for u in (-2.319,0,2.319):
        cyl(u,-2.619,4.298,.155,.026,metal,24)
        cyl(u,-2.619,4.294,.13,.022,dim,24)
    for z,h,n in ((4.321,1.135,'drip13'),(7.548,.851,'drip12')):
        box(0,-4.043,z,14.865,.174,h,pl)
        pic(0,-4.132,z+.002,14.849,h-.004,n)
    # A shallow outer channel, glazed transom, then a folded textile curtain inside.
    for x in np.linspace(-6.595,6.595,19):
        box(x,-4.019,5.448,.044,.104,2.105,zinc)
    for z in (5.445,6.942,7.51):
        box(0,-4.029,z,13.24,.109,.052,zinc)
    plane(0,-4.001,5.45,13.19,2.10,pane12)
    rod((-6.68,-3.756,7.57),(6.68,-3.756,7.57),.019,metal)
    for i,gap in enumerate((.03,.02,.19,.06,.012,.11,.04,.27,.04,.035,.02)):
        curtain12(-6.59+i*1.20,-3.762,5.39,1.197-gap,2.166)
    # Third floor returns are glazed around both corners.
    rect10(-7.445,7.445,-4.077,0,8.099,.16,iv)
    strip12(12.891,21,8.404,3.31,-2.643,.725)
    box(0,-2.648,8.259,12.99,.134,.15,iv)
    for side in [-1,1]:
        T = HT @ pose(side*6.487,-1.306,0,side*pi/2)
        strip12(2.651,5,8.403,3.31,-.004,.725)
        box(0,0,8.259,2.65,.156,.151,iv)
        box(0,0,11.885,2.65,.16,.346,pl)
    T = HT
    box(0,-2.637,11.884,13.12,.163,.347,pl)
    rect10(-6.66,6.66,0,.204,11.813,.416,pl)
    rect10(-3.77,3.77,0,.204,8.095,.164,iv)
    for x in [-5.243,5.243]:
        box(x,.102,8.257,2.98,.204,3.641,pl)
    # The third-floor front bay opens onto the central landing.
    for x in (-2.968,2.968):
        box(x,.102,8.257,1.625,.204,3.623,warm)
    box(0,.102,11.013,4.32,.202,.866,warm)
