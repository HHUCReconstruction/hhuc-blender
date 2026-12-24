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
        if w==3.169:
            for x in [-.81,.768]:
                path=[(x+.12*cos(pi*t/20),-.133,25.30-.43*sin(pi*t/20))for t in range(21)]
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
