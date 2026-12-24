"""Furnished teaching-room sample from the lecture video at 03:21.
The frame does not establish a historical room number or seat count.
"""
def wx_classroom_detail():
    global T,collection
    room=s.objects['为学室内 · 西南阶梯 1F-01 · 阶梯教室']
    collection=room.users_collection[0]
    # The front of the view is beside the lectern. The furniture, fixed
    # tiering and door clearances are shared with the walkable room.
    T=W@pose(-43.,-19.40,.392,pi)
    h=3.455
    depth=8.43
    L=10.77
    oak='馆内 | 蜂蜜色木皮'
    cloth='窗内 · 浅灰帘'
    chalk='白漆'
    black='窗内 · 隐框'
    steel='为学 | 静电喷涂铝框'
    # This room omits the generic grid. Light rows use the same fixture
    # profile as the other rooms and follow the direction in the video.
    # Shallow timber pelmets and folded fabric on either reveal of the south windows.
    for c in (2.39,7.53):
        box(c,8.292,2.998,3.73,.218,.124,oak)
        rod((c-1.817,8.205,2.965),(c+1.817,8.205,2.965),.015,steel)
        for sg in (-1,1):
            q=c+sg*1.53
            points=[]
            for level,z in enumerate((.302,1.36,2.47,2.957)):
                for j in range(33):
                    t=j/32
                    points.append((q+(t-.5)*(.419-.029*level)+.021*sg*sin(z*2),
                                   8.215+.045*cos(12*pi*t)+.008*sin(t*4+z),z+.008*sin(19*t)))
            fs=[(i,i+1,i+34,i+33) for i in range(99) if (i+1)%33]
            build(points,fs,cloth)
    # Matching staves on the corridor window. Do not cover either doorway.
    for i in range(16):
        box(L/2-1.07+i*.143,.116,1.53,.021,.032,1.138,black)
    box(L/2,.145,2.828,2.708,.215,.119,oak)
    for x in (1.88,5.38,8.88):
        # Five adjacent fluorescent louvres with a rim and transverse fins.
        for j in range(5):
            y=depth/2+(j-2)*1.069
            saved=T
            T=saved@pose(x,y,0,pi/2)
            wx_ceiling(0,0,h,1.061,True)
            T=saved
    # Loudspeaker brackets, wall camera and a cabinet beside the back corner.
    # Rear wall now faces the original first doorway. Preserve face winding.
    T=T@pose(L,depth,0,pi)
    for y in (.279,8.139):
        box(2.081,y,2.573,.262,.283,.435,black)
        box(1.941,y,2.591,.029,.252,.392,'深灰包边')
        for n in range(11):box(1.923,y,2.624+n*.029,.009,.213,.009,black)
    box(10.46,depth-7.556,.012,.414,.578,2.304,chalk)
    box(10.242,depth-7.556,1.915,.024,.49,.31,black)
    for k in range(10):box(10.224,depth-7.556,1.922+k*.031,.023,.484,.012,steel)
    box(10.208,depth-7.556,1.661,.024,.155,.051,'深灰包边')
    rod((10.676,depth-6.73,2.91),(10.43,depth-6.73,2.91),.024,steel)
    cyl(10.431,depth-6.73,2.739,.092,.186,chalk)
    rod((10.39,depth-6.73,2.779),(10.326,depth-6.73,2.751),.041,black)
    ob=flush('为学样间 · 吊顶灯排、窗帘盒和后墙设备')
    ob['参考']='授课画面 03:21。样间位置、尺寸、座席及未入镜部分推定。'
    T=W
wx_classroom_detail()
