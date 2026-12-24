"""The open stair at the west end of the atrium, seen from the check-in gates.

96.jpg establishes the two straight walls at ground level. The return flight,
curved landing and the central rail are visible in the walk-through at 51–70 s.
"""
T = W
treads = "梯间 | 深棕水磨石"
nosings = "梯间 | 防滑嵌条"
grain(treads,"56453b","998674",0.35,22,0.0002)
mat(nosings,"392f28",0.48,0.18)
cx0,cy0 = 26.27,98.40
radius = 1.82
back,turn,front = 23.57,24.55,26.265
landing_z = (F0+F1)/2
run0 = (front-turn)/7
mid2 = F1+1.304


def arc_point(t,r=radius):
    return (cx0+r*cos(t),cy0+r*sin(t))


def curved_wall(a,b,bottom,top,r=radius,thickness=0.16,material=plaster):
    # Continuous annular strip. Adjacent blocks used to leave vertical stripes.
    points,quads = [],[]
    count = max(4,ceil(48*(b-a)))
    for j,t in enumerate(np.linspace(a,b,count+1)):
        points.extend([(*arc_point(t,w),z) for w,z in (
            (r,bottom),(r,top),(r-thickness,top),(r-thickness,bottom))])
        if j:
            k = (j-1)*4
            for u in range(4):
                v = (u+1)%4
                quads.append((k+u,k+4+u,k+4+v,k+v))
    quads += [(0,1,2,3),tuple(range(4*count+3,4*count-1,-1))]
    build(points,quads,material)


def flight(y0,y1,z0,z1,toward_back):
    # A continuous inclined soffit supports the stepped profile. The eighth
    # riser is the landing itself. No floating treads or dado across the entry.
    start = front if toward_back else turn
    sign = -1 if toward_back else 1
    rise = (z1-z0)/8
    top = []
    for j in range(7):
        z = z0+(j+1)*rise
        a = start+sign*j*run0
        b = a+sign*run0
        top.extend([(a,z-0.032),(b,z-0.032)])
        box((a+b)*0.5,(y0+y1)/2,z-0.032,run0+0.014,y1-y0,0.032,treads)
        box(a+sign*0.028,(y0+y1)/2,z,0.018,y1-y0-0.047,0.002,nosings)
    end = start+sign*7*run0
    profile = top+[(end,z1-rise-0.219),(start,z0-0.218)]
    n = len(profile)
    pts = [(x,y,z) for y in (y0,y1) for x,z in profile]
    polys = [tuple(range(n)),tuple(reversed(range(n,2*n)))]
    polys += [(j,n+j,n+(j+1)%n,(j+1)%n) for j in range(n)]
    if not toward_back:
        polys = [p[::-1] for p in polys]
    # Clad the risers in the same dark terrazzo as the treads. Leave the
    # underside continuous and white, including beneath the landing.
    risers = {2+j for j in (1,3,5,7,9,11,n-1)}
    build(pts,[p for i,p in enumerate(polys) if i not in risers],plaster)
    build(pts,[p for i,p in enumerate(polys) if i in risers],treads)
    box(end-sign*0.004,(y0+y1)/2,z1-rise,0.009,y1-y0,rise,treads)
    # A single guard at the stair well, with a continuous sloping handrail.
    y = y0+0.044 if toward_back else y1-0.044
    for j in (0,3,6):
        x,z = start+sign*(j+0.41)*run0,z0+(j+1)*rise
        cyl(x,y,z,0.021,0.864,stainless,12)
        cyl(x,y,z,0.04,0.055,nosings,12)
    for height,r in ((0.864,0.032),(0.462,0.014)):
        a = (start+sign*0.41*run0,y,z0+rise+height)
        b = (start+sign*6.41*run0,y,z0+7*rise+height)
        rod(a,b,r,stainless,14)
    return (start+sign*0.41*run0,y,z0+rise+0.864),(start+sign*6.41*run0,y,z0+7*rise+0.864)


def half_landing(z,left,right):
    block(back,turn,left,right,z-0.265,z-0.032,plaster)
    block(back,turn,left,right,z-0.032,z,treads)
    block(turn-0.16,turn,left,right,z-0.373,z-0.261,plaster)


# The straight piers are inset from the wider bullnose above. In the old
# photograph the rail is visibly to the right of the centre of the opening.
south_face,north_face = 96.97,99.83
half_landing(landing_z,south_face,north_face)
lo,hi = flight(98.602,north_face,F0,landing_z,True)
lo1,hi1 = flight(south_face,98.472,landing_z,F1,False)
rod(hi,lo1,0.032,stainless,14)
# The upper opening reveals the next incline and the underside of its return.
# Only the visible portion is modelled above the public first-floor gallery.
half_landing(mid2,96.76,100.04)
lo2,hi2 = flight(98.465,100.04,F1,mid2,True)
rod(hi1,lo2,0.032,stainless,14)
# Raking underside looking down from the curved landing.
for y0,y1 in [(96.76,98.335)]:
    pts = [(x,y,z) for y in (y0,y1) for x,z in
           [(turn,mid2-0.207),(front,6.025),(front,6.16),(turn,mid2)]]
    build(pts,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],plaster)
# The arc forms the landing itself. It is solid beneath the upper opening.
start_angle = -0.818
nose = [arc_point(t,radius-0.056) for t in np.linspace(start_angle,pi/2,97)]
landing = [(front,96.60),(27.477,96.60)]+nose+[(front,100.164)]
poly(landing,F1-0.303,0.271,plaster)
poly(landing,F1-0.032,0.032,treads)
block(front,26.45,96.77,100.03,F1-0.462,F1-0.303,plaster)
flush("中庭 · 圆弧塔内双跑楼梯",0.002)

# Straight side returns below the bullnose, an unobstructed recess on the
# left, a black stone base and a picture on the side facing the lockers.
for y in (south_face-0.095,north_face+0.095):
    block(23.45,27.105,y-0.095,y+0.095,F0,F1-0.303,plaster)
    block(23.45,front,y-0.095,y+0.095,F1-0.303,F1,plaster)
    block(23.45,27.13,y-0.1155,y+0.1155,F0,F0+0.154,skirting)
    block(23.45,27.19,y-0.1735,y+0.1735,F0+0.002,F0+0.014,skirting)
block(23.424,back,96.56,100.24,F0,6.19,plaster)
block(back,back+0.026,96.75,100.05,F0,F0+0.154,skirting)
# The only side exit on this landing leads to the south gallery. The
# opposite return is solid and meets the straight north rail without a stub.
block(23.45,26.19,96.57,96.76,F1,6.19,plaster)
block(23.45,26.44,100.04,100.23,F1,6.19,plaster)
block(27.375,27.528,96.54,97.157,F1-0.454,F1+0.756,plaster)
block(27.37,27.536,96.54,97.189,F1+0.756,F1+0.783,ivory)
block(26.45,27.518,96.57,96.76,F1-0.454,F1-0.303,plaster)
curved_wall(start_angle,pi/2,F1-0.454,F1+0.756)
curved_wall(start_angle,pi/2,F1+0.756,F1+0.783,radius+0.008,0.189,ivory)
curved_wall(start_angle,pi/2,F1,F1+0.137,radius-0.158,0.019,skirting)
lintel = 5.646
curved_wall(1.092,pi/2,F1+0.783,lintel)
curved_wall(start_angle,pi/2,lintel,7.022)
curved_wall(-pi/2,start_angle,6.15,7.022)
block(27.375,27.528,96.54,97.157,lintel,6.19,plaster)
poly(landing,lintel,6.16-lintel,plaster)
# Extend the floor to the straight wall inside the right-hand recess.
block(23.57,26.27,south_face,north_face,F0-0.064,F0+0.002,treads)
flush("中庭 · 弧形梯井、开口和半高裙墙")
T = W
