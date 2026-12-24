"""Small exposed details at the sports-court door and the round stair wall."""
group("209 | 图书馆 · 门洞收口和雨水管")
# Close the dark sliver between the right hand door jamb and the tiled pier.
angle = atan2(89.118-95.686,-21.107+34.485)
T = W @ pose(-34.485,95.686,0,angle)
masonry = "馆 | 白色小面砖"
box(12.997,0.414,0.055,1.141,0.734,3.486,masonry)
box(12.423,0.225,0.549,0.073,0.354,2.561,"馆 | 黑铝")
box(8.916,0.205,3.119,7.115,0.277,0.052,"馆 | 黑铝")
for i in range(4):
    # Follow both edges of the mitred nosing on the court-side flight.
    knee = 13.13 - 0.084*i
    dy = 1.34 + 0.045*i
    for d in (0.07,0.114):
        front = -2.6685 + i*0.336 + d
        z = 0.1775 + i*0.124
        span((2.58,front),(knee,front),z,0.014,0.002,"勒脚 | 旧水泥")
        span((knee,front),(15.60,front+dy),z,0.014,0.002,"勒脚 | 旧水泥")
flush("转角侧门 · 瓷砖门垛、门套和踏步防滑槽",0.002)
T = W
# From the rear court, the bundle runs down a solid pier. Five inherited
# service lines crossed two glazed openings. Shift their elbows together
# onto the masonry between bays four and five, leaving the window heads free.
conduit = s.objects["架空检修管、天沟与屋面栏杆"]
xf = inv @ conduit.matrix_world
offset = xf.inverted().to_3x3() @ Vector((0,1.076,0))
moved = 0
for vertex in conduit.data.vertices:
    x,y,z = xf @ vertex.co
    if 15.48<x<18.24 and 101.04<y<101.48 and 18.4<z<26.1:
        vertex.co += offset
        moved += 1
assert moved==120, moved
conduit.data.update()
for i in range(5):
    y = 102.156+0.091*i
    rod((15.52,y,18.459),(15.609,y,18.372),0.025,"馆 | 黑铝",8)
for z in (18.67,20.96,23.21,25.77):
    box(15.488,102.338,z,0.021,0.533,0.039,"馆 | 旧铝压边")
    for y in (102.09,102.586):
        box(15.546,y,z,0.121,0.029,0.039,"馆 | 旧铝压边")
# Slender dark return on the circular stair enclosure, visible in the east aerial.
x,y = 28.03,98.41
bottom,top = 7.51, tower_level-0.67
cyl(x,y,bottom,0.053,top-bottom,"馆 | 黑铝",14)
for z in np.arange(bottom+0.16,top-0.08,1.75):
    cyl(x,y,z,0.068,0.065,"馆 | 旧铝压边",14)
    box(27.977,y,z+0.015,0.126,0.15,0.037,"馆 | 旧铝压边")
rod((x,y,top),(27.929,y,top+0.12),0.053,"馆 | 黑铝",14)
rod((x,y,bottom),(28.133,y,7.425),0.053,"馆 | 黑铝",14)
# The rear aerial shows horizontal divisions in the round windows,
# aligned with the opening lights of the adjacent seven-storey facade.
for i in range(7):
    z = (24.97-0.149)/7*(i+0.239+0.578*0.731)
    for j in range(33):
        a = pi/2+j*pi/32
        pt = (0.671+1.335*cos(a),116.832+1.335*sin(a),z)
        if j:
            rod(last_pt,pt,0.021,"馆 | 黑铝",8)
        last_pt = pt
# Complete the end connections of the long rainwater drops on the north
# face of the reading wing. The vertical pipes already belong to the facade.
for j in (1,4,7):
    x = 22.631-j*(22.631+20.47)/8
    y = 99.782+0.304
    rod((x,y,17.80),(x,99.83,18.02),0.052,"馆 | 旧铝压边",12)
    for k in range(5):
        z = 0.813+k*17.916/5
        cyl(x,y,z,0.063,0.053,"馆 | 旧铝压边",16)
        box(x,y-0.125,z+0.01,0.039,0.249,0.031,"馆 | 旧铝压边")
    rod((x,y,0.175),(x,y+0.104,0.098),0.052,"馆 | 旧铝压边",12)
flush("圆弧楼梯间与后院 · 立管、卡箍、泛水弯头及圆窗横档")
