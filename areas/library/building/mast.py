"""Pre-move rooftop station, inferred from the two oblique aerials and the west view."""
# The July 2025 roof has lost its mast. The thin shaft, upper outriggers and
# lightning rod are scaled from the earlier window pitches, not the SOG outliers.
MX, MY = 17.98, 110.19
station = W @ pose(MX, MY, HT)
T = station
iron = "塔架 | 风化镀锌钢"
grain(iron, "49443f", "918f86", 0.49, 14.0, 0.0004).inputs["Metallic"].default_value = 0.68
wire = "塔架 | 馈线护套"
mat(wire, "242422", 0.64)
radome = "陶瓷天线罩"
mat("塔架 | 蓝色箍圈", "38708d", 0.44, 0.18)
box(0, 0, 0, 1.27, 1.27, 0.033, roofWall)
for i in (-1,1):
    for j in (-1,1):
        x, y = i*0.344, j*0.344
        box(x,y,0.033,0.448,0.448,0.207,"石材 | 青灰")
        box(x,y,0.24,0.367,0.367,0.036,iron)
        for dx in (-0.129,0.129):
            for dy in (-0.129,0.129):
                cyl(x+dx,y+dy,0.276,0.024,0.057,steel,6)
base = flush("基站塔 · 四墩锚栓及防水座",0.005)
base["屋面标高"] = HT
base["位置依据"] = "搬迁前航拍，塔楼靠后院一侧，塔位及锚座尺寸估计"

# The centre line stays plumb while the four corner chords taper slightly.
bays, pitch = 16, 0.905
def leg(a,b,k):
    r = 0.344 - k*0.009
    return (a*r,b*r,0.276+k*pitch)

for a in (-1,1):
    for b in (-1,1):
        rod(leg(a,b,0),leg(a,b,bays),0.045,iron,10,0.03)
    for turn in (False,True):
        def joint(b,k):
            return leg(a,b,k) if turn else leg(b,a,k)
        for k in range(bays+1):
            rod(joint(-1,k),joint(1,k),0.024,iron,8)
            if k<bays:
                for b in (-1,1):
                    rod(joint(b,k),joint(-b,k+1),0.016,iron,7)
head = leg(1,1,bays)[2]
box(0,0,head,0.51,0.51,0.047,iron)
cyl(0,0,head+0.047,0.061,0.486,iron)
cyl(0,0,head+0.533,0.025,17.8-head-0.533,steel,10)
spine = flush("基站塔 · 钢桁架与避雷针")
spine["屋面以上估高"] = 17.8
spine["中心线"] = [MX,MY]
# Three faces of antennas, blue collars and individual pole clamps. Each
# bracket reaches the core and the panel, including on the lower tier.
for i in range(3):
    T = station @ pose(0,0,0,0.18+i*tau/3)
    for level,(z,reach,height) in enumerate(((6.87,0.96,1.44),(10.03,1.19,1.94),(13.18,1.15,1.23))):
        cyl(reach,0,z-0.29,0.036,height+0.83,iron,10)
        for dz in (0.16,height-0.18):
            rod((0,0,z+dz),(reach+0.115,0,z+dz),0.031,iron,8)
            cyl(reach,0,z+dz-0.041,0.058,0.082,steel,10)
        rod((0,0,z-1.13),(reach,0,z+0.16),0.027,iron,8)
        box(reach+0.131,0,z,0.169,0.326,height,radome)
        for dz in ((0.075,height*0.38) if level==1 else (0.07,)):
            box(reach+0.131,0,z+dz,0.174,0.334,0.045,"塔架 | 蓝色箍圈")
        if level==2:
            cyl(reach,0,z+height+0.54,0.014,0.84,steel,8)
flush("基站塔 · 三向分层天线和抱箍",0.009)

T = W
for x,y in [(16.57,98.31),(22.37,111.83),(21.73,100.86)]:
    box(x,y,HT,0.357,0.357,0.248,"石材 | 青灰")
    box(x,y,HT+0.248,0.289,0.289,0.039,iron)
    end = Vector((x,y,HT+0.287))
    top = Vector((MX,MY,HT+9.326))
    rod(end,top,0.009,iron,6)
    rod(end.lerp(top,0.017),end.lerp(top,0.057),0.023,steel,8)
flush("基站塔 · 三处拉索与屋面锚座")

T = station
for i in range(4):
    u = -0.126+i*0.082
    rod((u,-0.302,0.43),(u,-0.192,14.28),0.026,wire,8)
    rod((u,-0.302,0.43),(u,-0.95,0.216),0.026,wire,8)
    rod((u,-0.95,0.216),(u,-2.28,0.216),0.026,wire,8)
box(0,-2.28,0,0.57,0.406,0.33,iron)
for i in range(3):
    T = station @ pose(0,0,0,0.18+i*tau/3)
    for z,reach in ((6.87,0.96),(10.03,1.19),(13.18,1.15)):
        points = [(reach+0.13,0,z),(reach+0.13,0,z-0.37),
                  (reach+0.02,0,z-0.51),(0.69,0,z-0.62),(0.19,0,z-0.92)]
        for a,b in zip(points,points[1:]):
            rod(a,b,0.021,wire,7)
flush("基站塔 · 馈线回弯和接线箱")
at()
