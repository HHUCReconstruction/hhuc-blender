"""P1045268 and P1045891. Deep bronze rebates, gaskets and roof feeder loops."""
collection=s.objects['塔楼 · 方形主楼、山墙、退台窗组与侧面检修梯'].users_collection[0]
bronze='英才 · 旧氧化茶色窗框'
p=mat(bronze,'463b35',.34,.71)
base=W@pose(95.85-6.291,-9.925+5.872,0,-pi/2)
for side in (-1,1):
    for origin,w in [(base@pose(side*3.644),3.169),(base@pose(side*5.239,2.136,0,side*pi/2),4.188)]:
        T=origin
        for j in range(5):
            z=8.052+j*3.44
            for i in range(5):
                xx=(i-2)*w/4
                box(xx,-.108,z,.044,.036,3.44,bronze)
                for sign in (-1,1):
                    box(xx+.028*sign,-.085,z,.009,.021,3.44,seal)
            for h in (.682,1.172,3.392):
                box(0,-.103,z+h,w,.036,.032,bronze)
            box(0,-.111,z+.008,w,.076,.026,bronze)
            # P1045268: the sliding lights alternate between two tracks.
            # Leave the pane itself single sided. Recessed corners, stops and
            # glass beads catch highlights independently of the main mullion.
            for col in range(4):
                x=(col-1.5)*w/4
                y=-.127-.031*(col%2)
                width=w/4-.058
                frame(x,y,z+1.208,width,2.155,.036,.048,bronze)
                frame(x,y-.022,z+1.247,width-.074,2.078,.009,.009,seal)
                for dx in (-1,1):
                    box(x+dx*(width/2-.054),y-.027,z+1.261,.035,.019,.024,seal)
                box(x,y-.025,z+1.22,width-.042,.014,.012,bronze)
            for dx in (-1,1):
                box(dx*(w/2-.038),-.146,z+.022,.023,.04,3.4,'英才 | 铝合金窗框')
        if w==3.169:
            for x in [-.81,.768]:
                for offset in (0.,.025):
                    path=[(x+.12*cos(pi*t/20),-.18+offset,25.30-(.43+offset)*sin(pi*t/20)) for t in range(21)]
                    for a,b in zip(path,path[1:]):
                        rod(a,b,.009,seal,6)
T=base@pose(1.898,4.372,30.287)@Matrix.Diagonal((1,1,1.126,1))
for sign in (-1,1):
    for offset in (-.07,.07):
        pts=[(sign*(r+offset),r+.065,z)for r,z in [(2.156,.26),(1.68,1.72),(1.45,3.36),
            (1.36,4.98),(1.268,6.35),(1.07,7.95),(.872,9.32),(.63,10.61),(.48,11.87)]]
        for a,b in zip(pts,pts[1:]):
            rod(a,b,.016,seal,6)
flush('英才塔楼 · 深色压框、橡胶嵌条与馈线')
