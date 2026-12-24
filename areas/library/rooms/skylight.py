"""Double-layer square-pyramid space frame measured against the atrium photographs."""
group("202 | 图书馆 · 玻璃天顶、网架和吊灯")
T = W
# Ring-shaped soffit. No ceiling plane crosses the glazed opening.
poly(south,6.19,0.157,plaster)
for a,b,c,d in [(23.44,26.49,94.15,103.86),(26.49,43.25,103.86,105.88),
                (41.28,43.25,100.46,103.86)]:
    block(a,b,c,d,6.19,6.355,plaster)
for a,b in zip(opening,opening[1:]+opening[:1]):
    span(a,b,6.185,0.168,0.811,plaster)
for a,b in [((22.97,92.285),(35.727,92.285)),((35.727,92.285),(43.26,97.909)),
            ((43.26,97.909),(43.26,105.818)),((43.26,105.818),(22.97,105.818))]:
    span(a,b,6.35,0.085,0.66,ink)
# Underside of gallery in the photograph is off-white.
poly(south,F1-0.357,0.017,plaster)
poly(flare,F1-0.357,0.017,plaster)
for x1,x2,y1,y2 in [(23.43,26.49,94.15,96.60),(23.43,26.49,100.20,103.86),
                    (23.43,43.24,103.86,105.9),(41.28,43.24,100.46,103.86)]:
    block(x1,x2,y1,y2,F1-0.357,F1-0.34,plaster)
flush("采光井 · 斜切天花及回廊底板",0.003)


def joint(x, y, z):
    r = 0.058
    rings = 6
    pts = [(x+r*sin(a)*cos(b), y+r*sin(a)*sin(b), z+r*cos(a))
           for a in np.linspace(0.025,pi-0.025,rings+1)
           for b in np.arange(10)*tau/10]
    build(pts,[(10*i+j,10*(i+1)+j,10*(i+1)+(j+1)%10,10*i+(j+1)%10)
               for i in range(rings) for j in range(10)], "馆内 | 深红球节点")


def edge_y(x):
    return 94.15+max(0,x-34.85)*4.69/6.43


def frame_point(x, y, z):
    return (x,max(y,edge_y(x)),z)


# Larger load-bearing trusses sit below the finer weather glazing.
nx, ny = 11, 8
dx,dy = (41.28-26.49)/nx, (103.86-94.15)/ny
cells = {}
for i in range(nx+1):
    for j in range(ny+1):
        x,y = 26.49+i*dx,94.15+j*dy
        if y+dy <= edge_y(x)+0.02:
            continue
        u = frame_point(x,y,6.91)
        cells[i,j] = u
        rod(u,(u[0],u[1],7.016),0.028,ivory,10,0.048)
        for k in [(i-1,j),(i,j-1)]:
            if k in cells:
                rod(u,cells[k],0.026,ivory,10)
lower = {}
for i in range(nx):
    for j in range(ny):
        corners = [cells.get(k) for k in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
        if None in corners or (i == 0 and j in (2,3,4)):
            continue
        point = (sum(v[0] for v in corners)/4,sum(v[1] for v in corners)/4,6.245)
        lower[i,j] = point
        joint(*point)
        for v in corners:
            rod(point,v,0.016,ivory,10)
        for k in [(i-1,j),(i,j-1)]:
            if k in lower:
                rod(point,lower[k],0.020,ivory,10)
        if i in (0,nx-1) or j in (0,ny-1):
            end = (point[0],point[1],6.975)
            rod(point,end,0.019,ivory,10)
            cyl(*end,0.044,0.028,ivory,10)
flush("采光顶 · 上下弦、四角锥腹杆与红色球节点")
pendants = []
for (i,j), (x,y,z) in lower.items():
    if i in (1,4,7,9) and j in (2,4,6):
        for dx0 in (-0.139,0.139):
            rod((x,y,z),(x+dx0,y,z-0.158),0.009,dark,8)
        box(x,y,z-0.199,0.352,0.245,0.053,dark)
        box(x,y,z-0.206,0.325,0.218,0.012,warm)
        pendants.append((x,y,z-0.226))
for z in (F1-0.362,6.178):
    for x,y in [(x,104.81) for x in (25.4,28,30.6,33.2,35.8,38.4,41)]+[
        (25.3,92.6),(28.6,92.6),(31.9,92.6),(34.45,92.9),(37.1,94.74),(39.3,96.36),
        (42.42,100.21),(42.42,102.77)]:
        cyl(x,y,z-0.022,0.087,0.026,stainless,16)
        cyl(x,y,z-0.023,0.064,0.008,warm,16)
flush("采光井 · 网架方灯与两层嵌灯",0.002)
