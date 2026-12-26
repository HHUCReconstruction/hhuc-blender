"""Open the tower, keep the surveyed perimeter and the original window recesses."""
def zy_shell_drop(m,x,y,z,w,d,h):
    if (w>55 and d>18) or (m==zy_sand and w>55 and h>32):
        return True
    # The back of the central north wall used to continue behind the wing
    # windows. Keep the hole-cut skin only between the two projecting towers.
    if m==zy_sand and abs(y-.139)<.002 and d<.002 and abs(x)-w/2>15.36:
        return True
    if z>42.74 and abs(x)<5.6 and 7.4<y<15.1:
        return True
    # The earlier HVAC rows crossed the two new roof enclosures.
    return z>42.735 and (7.5<y<21 and abs(x)<15.7 or 2<y<8 and 14<x<21) and h<1.9


def zy_gate_drop(m,x,y,z,w,d,h):
    if y>1.06:
        return True
    if .54<z<4.09 and y>-.61 and abs(x)<8.87:
        return True
    if m=="门厅 · 蓝条" and w>12:
        return True
    return False


group("246 | 卓越楼 · 结构与屋顶")
zy_shell=next(o for o in s.objects if o.name.startswith("卓越楼 · 九排标准层"))
zy_base=next(o for o in s.objects if o.type=="MESH" and o.name.startswith("广场 · 锥笼投光灯")
             and any(c.name.startswith("87 |") for c in o.users_collection) and o.data.materials.find("东区 · 透光顶")>=0)
zy_cut(zy_shell,zy_shell_drop)
zy_cut(zy_base,zy_gate_drop)
# Clip the long horizontal bands too. The wing already has its own facade.
def zy_trim_overlap():
    xf=ZY.inverted()@zy_shell.matrix_world
    back=xf.inverted()
    for face in zy_shell.data.polygons:
        if zy_shell.data.materials[face.material_index].name!=zy_sand:continue
        vs=[zy_shell.data.vertices[i] for i in face.vertices]
        local=[xf@v.co for v in vs]
        if not all(abs(p.y-.139)<.002 for p in local):continue
        for vert,p in zip(vs,local):
            if abs(p.x)>16.27:
                p.x=copysign(16.27,p.x)
                vert.co=back@p
    zy_shell.data.update()
zy_trim_overlap()
# Retain the door landing and expose the surveyed four risers. The landing is
# part of the first cage batch in the academic pass, so it is rebuilt here.
box(0,1.51,.029,32.49,4.776,.551,pave)
for sign in (-1,1):
    # Stop the infill behind the 1.82 m window bays on all four elevations.
    box(sign*21.268,6.028,.014,10.13,5.913,42.53,zy_sand)
    box(sign*21.268,16.251,.014,10.13,8.276,42.53,zy_sand)
    box(sign*25.895,ZY0,.014,.876,3.205,42.53,zy_sand)
    box(sign*13.09,1.44,.47,6.55,.18,7.77,zy_paint)
box(0,20.517,.02,52.662,.404,42.55,zy_sand)
box(0,2.28,8.312,52.662,.62,34.41,zy_sand)
# The first occupied floor is flush with both door thresholds.
box(0,9.985,.255,32.42,20.36,.327,zy_chip)
box(0,1.72,4.475,32.32,.16,3.84,zy_paint)
zy_closure=zy_batch("门厅地坪与外围墙身")
zy_local_uv(zy_closure)
for i,z in enumerate(ZY_FLOORS[1:]+[ZY_ROOF],2):
    top= i==12
    hx,hy=(28.345,11.61) if top else (16.203,10.262)
    cy=11.016 if top else 10.16
    z0=z-(.268 if top else .201)
    m=zy_roof if top else zy_floor
    a,b=cy-hy,cy+hy
    if top:
        for lo,hi in ((a,ZN-.085),(ZS+.085,b)):
            box(0,(lo+hi)/2,z0,2*hx,hi-lo,z-z0,m)
        for side9 in (-1,1):
            box(side9*(hx+ZX+.085)/2,ZY0,z0,hx-ZX-.085,2*ZD+.17,z-z0,m)
    else:
        # Cross passage to the two return stairs. Leave both flights open.
        for lo,hi in ((a,ZN-.085),(ZS+.085,b)):
            box(0,(lo+hi)/2,z0,2*(ZX+.085),hi-lo,z-z0,m)
        for side9 in (-1,1):
            for left,right,lo,hi in ((ZX+.085,9.61,a,b),(14.43,hx,a,b),
                                     (9.61,14.43,a,12.188),(9.61,14.43,15.166,b)):
                box(side9*(left+right)/2,(lo+hi)/2,z0,right-left,hi-lo,z-z0,m)
    zy_local_uv(zy_batch("屋面四边开口" if top else f"{i}层环廊楼板",0,
                          "玻璃顶以下连续挑空，电梯及普通房间内部未细分"))
# Two rooftop equipment rooms either side of the low lantern and its flashing.
for k in (-1,1):
    x=k*10.634
    box(x,10.954,ZY_ROOF,8.08,6.86,3.01,zy_paint)
    box(x,10.954,ZY_ROOF+3.01,8.12,6.91,.061,zy_roof)
    for dy in (-3.42,3.42):
        box(x,10.954+dy,ZY_ROOF+3.07,8.176,.14,.32,zy_paint)
    for dx in (-4.,4.):
        box(x+dx,10.954,ZY_ROOF+3.07,.15,6.74,.32,zy_paint)
    for j in range(3):
        box(x-2.34+j*2.34,11.44,ZY_ROOF+3.08,1.6,1.1,.65,alu)
        for t in range(6):
            box(x-2.34+j*2.34,10.876,ZY_ROOF+3.17+t*.078,1.46,.05,.036,dark)
for x in (-5.49,5.49):
    box(x,ZY0,ZY_ROOF,.19,5.486,.61,alu)
for y in (ZY0-2.66,ZY0+2.66):
    box(0,y,ZY_ROOF,10.85,.18,.61,alu)
for i in range(9):
    box((i-4)*1.384,ZY0,43.246,.063,5.523,.167,dark)
for j in range(6):
    box(0,ZY0+(j-2.5)*1.08,43.289,11.116,.055,.128,dark)
for i in range(8):
    for j in range(5):
        x,y=(i-3.5)*1.384,ZY0+(j-2)*1.08
        vent=i in (2,5) and j in (1,3)
        z=43.401+(.077 if vent else 0)
        if vent:
            for k in (-1,1):
                box(x+k*.674,y,z-.105,.045,1.082,.12,alu)
                box(x,y+k*.521,z-.105,1.31,.038,.12,alu)
        build([(x+dx,y+dy,z) for dx,dy in ((-.69,-.54),(.69,-.54),(.69,.54),(-.69,.54))],[(0,1,2,3)],zy_open)
zy_local_uv(zy_batch("八乘五玻璃采光顶与两侧机房",.003,"航拍可见四个开启扇，梁下收口根据仰照推算"))
# The replacement plant is grouped on the west and south roof edges.
for x,y,nx,ny in ((24.07,10.71,2,10),(-7.32,19.06,10,2),(20.67,1.44,6,1)):
    for i in range(nx):
        for j in range(ny):
            xx=x+(i-(nx-1)/2)*1.466
            yy=y+(j-(ny-1)/2)*1.341
            box(xx,yy,42.755,1.162,1.026,1.24,cloud)
            cyl(xx,yy,43.996,.416,.017,dark,20)
            for r in (.13,.22,.32,.41):
                ring9(xx,yy,44.019,r,.008,metal,20)
            for q in range(4):
                t=q*pi/4
                rod((xx-.41*cos(t),yy-.41*sin(t),44.02),(xx+.41*cos(t),yy+.41*sin(t),44.02),.011,metal,7)
zy_batch("屋顶机组与风扇护圈")
