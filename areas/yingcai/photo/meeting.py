"""Student association meeting room, April 2022 video.

The central table, projector, stepped ceiling and case construction are visible.
The trophy forms are approximate. All competition photo mounts stay blank.
"""


def yingcai_meeting(area):
    global T
    a,l,w=area.a,area.l,area.w
    f=l.f
    T=a.origin @ pose(YingcaiNorthRooms.meeting_east,11.93,f,pi/2)
    base=T
    dx,dy=8.76,YingcaiNorthRooms.meeting_east-YingcaiNorthRooms.meeting_west
    # Local X follows the room north. Leave the last bay on the east open
    # to the back door. The west wall belongs to the studio partition.
    # Both side walls run full depth. Only the last 1.06 m opens to the glazed walk.
    box(3.794,-.07,0,7.588,.14,l.h,a.plaster)
    box(3.794,-.009,0,7.588,.044,.116,a.trim)
    mid=dy/2
    for u in (.148,dx/2,dx-.148):
        box(u,dy/2,2.907,.296,dy,.535,a.plaster)
    for v in (.153,dy/2,dy-.153):
        box(dx/2,v,2.907,dx,.306,.535,a.plaster)
    for u in (dx*.25,dx*.75):
        for v in (dy*.25,dy*.75):
            box(u,v,3.069,dx*.5-.286,dy*.5-.298,.378,a.plaster)
            for d in (-1,1):
                box(u+d*(dx*.25-.209),v,3.004,.121,dy*.5-.303,.069,a.plaster)
                box(u,v+d*(dy*.25-.214),3.004,dx*.5-.306,.128,.068,a.plaster)
    for j,u in enumerate(np.linspace(.154,dx-.154,11)):
        for i,v in enumerate((.154,dy/2,dy-.154)):
            cyl(u,v,2.887,.073,.022,w.silver,24)
            cyl(u,v,2.884,.057,.005,a.lid if (j+i)%4 else w.jamb,24)
    for v in (14.19,18.47):
        a.light('会议室筒灯',YingcaiNorthRooms.meeting_mid,v,f+2.825,4.578,1.14,104,164).data.color=(.911,.958,1.)
    cyl(4.38,mid,2.603,.023,.297,w.silver,12)
    box(4.38,mid,2.513,.279,.36,.117,a.dark)
    rod((4.241,mid+.10,2.568),(4.207,mid+.10,2.568),.045,a.metal,16)
    rod((4.207,mid+.10,2.568),(4.199,mid+.10,2.568),.032,w.jamb,16)
    for j in range(4):
        x=2.445+j*1.290
        box(x,mid,.718,1.286,1.282,.052,a.oak)
        box(x,mid,.601,1.253,1.208,.12,l.wood)
        for u in (x-.495,x+.495):
            for d in (-1,1):
                y=mid+d*.49
                cyl(u,y,.012,.021,.432,w.silver,12)
                cyl(u,y,0,.031,.025,w.jamb,12)
                for sgn in (-1,1):
                    rod((u,y,.345),(u+sgn*.094,y+.039*d,.685),.012,w.silver,9)
    for d in (-1,1):
        for i in range(7):
            x,y=2.179+i*.727,mid+d*(.912+.031*(i%2))
            box(x,y,.42,.423,.397,.031,area.honey)
            # Curved one-piece plywood backs, with exposed steel fixings.
            pts=[]
            for edge in (-1,1):
                for j in range(19):
                    u=(j-9)*.0228
                    v=y+d*(.211-.044*(u/.21)**2+.008*edge)
                    pts.extend([(x+u,v,.545+.025*(u/.21)**2),(x+u,v+d*.036,.838-.029*(u/.21)**4)])
            quads=[]
            for j in range(18):
                i=j*2
                quads.extend(((i,i+2,i+3,i+1),(38+i,39+i,41+i,40+i),(i+1,i+3,i+41,i+39),(i,i+38,i+40,i+2)))
            quads.extend(((0,1,39,38),(36,74,75,37)))
            build(pts,quads,area.honey)
            for sgn in (-1,1):
                for off in (-1,1):
                    rod((x+sgn*.175,y+off*.163,.004),(x+sgn*.157,y+off*.147,.424),.013,w.jamb,10)
                rod((x+sgn*.158,y+d*.176,.414),(x+sgn*.158,y+d*.188,.763),.013,w.jamb,9)
    # White lockers below green-edged glass. Keep the doorway end clear.
    for side in (0,1):
        T=base @ (pose(dx,0,0,pi) if not side else pose(0,dy))
        start,end=(1.585,dx-1.125) if not side else (.312,dx-.485)
        length=end-start
        count=10 if not side else 13
        for i in range(count):
            u=start+(i+.5)*length/count
            span=length/count
            box(u,-.207,.018,span-.003,.394,.821,a.paint)
            box(u,-.009,.853,span,.017,.474,YCEntry.zinc)
            box(u,-.404,.064,span-.009,.022,.758,YingcaiECLab.desk)
            rod((u+.096,-.416,.755),(u+.096,-.439,.755),.016,a.metal,12)
            box(u,-.207,.842,span,.432,.024,w.silver)
            w.pane(u,-.419,.867,span-.008,.462)
            box(u,-.206,1.327,span,.431,.018,w.silver)
            box(u-span/2,-.418,.866,.013,.018,.463,a.metal)
            if (i+side)%2==0:
                box(u,-.22,.866,.181,.129,.048,l.wood)
                box(u,-.287,.87,.111,.005,.026,area.gold)
                cyl(u,-.221,.912,.048,.038,area.gold,20)
                cyl(u,-.221,.951,.017,.109,area.gold,16)
                rod((u,-.221,1.046),(u,-.221,1.161),.034,area.gold,24,.079)
                cyl(u,-.221,1.161,.086,.011,area.gold,24)
                for d in (-1,1):
                    path=[(u+d*(.051+.057*sin(t)),-.221,1.096+.054*cos(t))
                          for t in np.linspace(0,pi,12)]
                    for p,q in zip(path,path[1:]):
                        rod(p,q,.006,area.gold,7)
            else:
                box(u,-.181,.867,.316,.043,.254,w.wine)
                box(u,-.206,.884,.285,.011,.219,area.warm)
                box(u,-.213,1.051,.133,.006,.018,w.wine)
                for j in range(5):
                    box(u,-.213,.929+j*.021,.227-.011*(j%2),.005,.005,w.plinth)
                rod((u+.081,-.215,.935),(u+.081,-.218,.935),.022,w.red,14)
            # Preserve the frame and mat, leaving the photograph out.
            frame(u,-.022,1.52,.384,.289,.019,.033,w.wine)
            box(u,-.018,1.537,.351,.021,.257,a.white)
    T=a.origin
    ob=flush('英才科协 · 会议长桌、双侧奖柜、比赛相框与投影')
    ob['净宽']=dy
    ob['净深']=dx
    ob['平面']='矩形。东墙与窗廊后门共线，长桌两侧留通道。'
    ob['依据']='20220425_104335。会议室尺寸、展品、座位数与吊顶灯数推定。相框留空。'
