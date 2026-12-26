"""Two stacked auditoria in the west ellipse. Only the lower room number is known."""
T=HD_OVAL
group("80 | 厚德楼 · 五层主翼与两侧教学楼")


def hd_oval(j, offset=0, n=60):
    a = j*tau/n
    return ((12.37+offset)*cos(a),(8.136+offset)*sin(a))


for z,h,mat9 in [(-.042,.655,slate),(4.32,.316,slate),(9.136,.33,roof)]:
    poly([hd_oval(j) for j in range(60)],z,h,mat9)
for j in range(60):
    a,b=hd_oval(j),hd_oval(j+1)
    if j not in range(25,30):
        T=HD_OVAL @ pose((a[0]+b[0])/2,(a[1]+b[1])/2,0,atan2(b[1]-a[1],b[0]-a[0]))
        w=hypot(a[0]-b[0],a[1]-b[1])
        for low,high in [(.306,4.29),(4.38,9.344)]:
            plane(0,0,low,w,high-low,hd_clear)
        box(-w/2,-.024,.283,.052,.102,9.066,alu)
        for h in [.296,4.2,4.466,4.716,8.66,8.903,9.156,9.397]:
            box(0,-.075,h,w+.018,.094,.078,metal)
        T=HD_OVAL
    if j%3==1 and j not in range(24,31):
        cyl(*hd_oval(j,-.53),.51,.146,8.63,hd_tilewall,20)
for j in range(82):
    p0,p1=2.99+j*5.658/82,2.99+(j+1)*5.658/82
    def cap(a,offset):return ((12.37+offset)*cos(a),(8.136+offset)*sin(a))
    poly([cap(p0,-1.614),cap(p0,.26),cap(p1,.26),cap(p1,-1.614)],10.738,.15,metal)
    line9(cap(p0,.272),cap(p1,.272),.05,10.714,.203,alu)
    if j%4==0:
        cyl(*cap(p0,-.66),9.409,.118,1.343,alu,12)
        line9(cap(p0,-1.63),cap(p0,.21),.119,10.66,.099,alu)
hd_batch("西侧附楼 · 椭圆玻璃幕墙、横向饰带与弧形冠檐","航拍与全景 19。两层各留出通向主楼的入口。",replace=True)

group("242 | 厚德楼 · 西侧椭圆附楼与M112")
def hd_link(j):
    u,v=hd_oval(j)
    return (18.41+u*cos(.7)+v*sin(.7),-3.02-u*sin(.7)+v*cos(.7))
# The link meets the curved skin at its actual chord endpoints. Clear opening
# in the main wall is wider than the throat at the auditorium end.
landing=[hd_link(j) for j in range(25,31)]+[(7.29,5.57),(7.29,7.948),(13.863,7.948)]
T=HD
for z in [HD_FLOORS[0],HD_FLOORS[1],8.378]:
    poly(landing,z-.212,.212,hd_tile if z<8 else roof)
for p1,p2 in [(hd_link(30),(7.263,5.57)),(hd_link(25),(13.827,7.95))]:
    line9(p1,p2,.147,.14,8.22,hd_ice)
line9((7.302,5.57),(7.302,7.31),.125,.16,8.12,hd_tilewall)
T=HD_OVAL
