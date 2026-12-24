"""P1032240 faces the split roof of the north court, not the bridge portal.

DJI_0860 places the long seam at about 30% of the roof width. Recesses,
window subdivisions and the relative vent heights follow the photograph.
Only the first two bays to either side are fully or partly in the close-up.
"""
from math import pi, sin, cos
from random import Random
from mathutils import Vector, Matrix

wx_seam = 8.24
wx_north_bays = [(-1.02+3.60*j,2.09,5.035,1.697,7.765,.569) for j in range(3)]
wx_north_bays += [(10.52+2.835*j,1.486,5.04,1.66,7.67,.541) for j in range(6)]
wx_north_bays += [(31.98,1.932,5.055,1.68,7.7,.54)]
wx_east_bays = [(32.13+4.182*j,2.295,5.02,1.738,7.72,.475) for j in range(5)]
wx_west_bays = [(-34.49-3.485*j,2.00,5.015,1.701,7.594,.553) for j in range(6)]
wx_photo_bays={'北侧教学楼':wx_north_bays,'东侧报告厅':wx_east_bays,'西南阶梯教室':wx_west_bays}


def wx_front(name,side):
    return name in wx_photo_bays and side==('N' if name=='西南阶梯教室' else 'S')


def wx_photographic_openings(name):
    for x,w,z,h,vent,slot in wx_photo_bays[name]:
        yield (x-w/2,x+w/2,z,z+h)
        yield (x-w/2,x+w/2,vent,vent+slot)
        if name!='北侧教学楼' or x<27:
            yield (x-w/2,x+w/2,1.346,3.081)


def wx_real_windows():
    global T,collection
    collection=wx_shells[0].users_collection[0]
    # Preserve the old grilles facing the OTHER court. Remove the misplaced
    # pipes and the blades hovering in front of the covered bridge entrance.
    old=s.objects['为学东院 · 高窗百叶、压边与双落水管']
    lo,hi,idx,slots=wx_arrays(old)
    wx_crop(old,hi[:,1]<18.)
    old['依据']='原北向窗列。南向的两组高窗改按航片分别布置。'
    alu='为学 | 静电喷涂铝框'
    slat='为学 · 灰铝通风百叶'
    stone='为学 | 灰白石材'
    for name,bays in wx_photo_bays.items():
        north=name=='北侧教学楼'
        west=name=='西南阶梯教室'
        base=W@pose(0,-16.935,0,pi) if west else W@pose(0,31.695 if north else 15.015,0)
        T=base
        for i,(x,w,z,h,vent,slot) in enumerate(bays):
            if west:x=-x
            # Static transom over sliding leaves. Keep the tile jamb flush,
            # with a shadow reveal and a slim aluminium track set behind it.
            for ground in (False,True):
                if ground and north and x>27:continue
                bottom,height=(1.346,1.735) if ground else (z,h)
                frame(x,.077,bottom,w,height,.031,.062,alu)
                bar=bottom+height*.708
                box(x,.066,bar,w,.061,.055,alu)
                box(x,.069,bottom-.03,w+.064,.188,.034,stone)
                for a,b,low,high,ratio in [
                    (x-w/2+.03,x+w/2-.03,bottom+.031,bar,(.084,.207,.744,.91) if north and x<wx_seam else (.19,.50,.81)),
                    (x-w/2+.03,x+w/2-.03,bar+.055,bottom+height-.03,(.24,.76) if w>1.7 else ())]:
                    prev=a
                    for j,f in enumerate((*ratio,1.)):
                        u=a+(b-a)*f
                        yy=.083+.017*(j%2)
                        box((prev+u)/2,yy,low,u-prev-.011,.012,high-low,'现场 · 为学 窗玻璃 | '+str((3,2,3,1)[(i+j)%4]))
                        if f<1:
                            box(u,.065,low,.033,.061,high-low,alu)
                            if low<bar:box(u+.021,.098,low,.019,.044,high-low,alu)
                        prev=u
            frame(x,.065,vent,w,slot,.024,.079,alu)
            if name=='东侧报告厅':
                # Snow-night photo: five centre-divided clerestories. Do not
                # copy the louvre blades of P1032240 onto this facade.
                box(x,.085,vent+.018,w-.043,.014,slot-.036,wx_glass)
                box(x,.059,vent+.016,.036,.069,slot-.032,alu)
                box(x,.067,vent-.034,w+.038,.142,.034,stone)
                continue
            box(x,.128,vent+.014,w-.024,.027,slot-.026,'深灰包边')
            for j in range(11):
                T=base@pose(x,.051,vent+.034+j*(slot-.068)/10)@Matrix.Rotation(-.4,4,'X')
                box(0,0,0,w-.041,.066,.016,slat)
            T=base
            if w>1.7:box(x,.006,vent+.015,.044,.061,slot-.025,alu)
            box(x,.063,vent-.035,w+.033,.155,.035,stone)
        if north:
            # The tile sill stops at the joint. The short cover over the
            # movement gap extends up over the parapet and across the roof.
            box(2.58,-.035,4.889,11.02,.178,.135,wx_tile)
            box(2.58,-.093,4.872,11.02,.08,.022,stone)
            box(wx_seam,-.041,.064,.178,.092,9.24,'铝窗')
            box(wx_seam,-.102,9.251,.87,.249,.077,'为学 · 屋面沥青收口')
            box(wx_seam,5.57,8.829,.298,10.95,.231,'为学 · 屋面沥青收口')
            box(wx_seam,5.57,9.056,.332,10.95,.037,'深灰包边')
            for t in (-1,1):
                box(wx_seam+t*.093,-.051,.076,.018,.113,9.19,slat)
        for x,top in ([(7.78,8.697),(9.096,8.556)] if north else [(32.89,8.45)] if west else [(30.23,8.59)]):
            cyl(x,-.122,.203,.057,top-.203,'白漆',20)
            for zz in (1.13,3.14,5.18,7.195,top-.281):
                cyl(x,-.122,zz,.064,.036,alu,16)
                box(x,-.062,zz+.007,.041,.161,.026,alu)
            box(x,-.116,top-.116,.229,.205,.126,'白漆')
            box(x,-.065,top+.008,.153,.134,.147,stone)
            for side in (-1,1):
                box(x+side*.088,-.06,top,.025,.128,.167,alu)
            rod((x,-.122,.209),(x,-.243,.112),.057,'白漆',16)
        if north:
            # P1032240: localized Virginia creeper at the left reveal, a much
            # shorter trail on the right, and a narrow diagonal repair line.
            rng=Random(2240)
            for anchors in (
                [(8.02,3.68),(7.93,5.34),(7.63,6.61),(7.36,6.94),(7.24,6.73),(6.91,6.76),(6.70,6.66)],
                [(8.09,3.91),(7.78,5.34),(7.4,5.67),(7.14,5.34)],
                [(7.55,5.66),(7.29,5.82),(7.22,6.23),(7.36,6.66),(7.78,6.85),(8.02,6.68)],
                [(8.62,3.88),(8.89,5.04),(9.23,6.28),(8.68,6.17)]):
                for a,b in zip(anchors,anchors[1:]):
                    start=Vector((a[0],-.202,a[1]))
                    stop=Vector((b[0],-.202,b[1]))
                    rod(start,stop,.012,'树身 | 悬铃木',6)
                    for j in range(round((stop-start).length*141)):
                        centre=start.lerp(stop,rng.random())+Vector((rng.uniform(-.12,.12),rng.uniform(-.087,.025),rng.uniform(-.09,.09)))
                        length=rng.uniform(.033,.083)
                        az=rng.uniform(-1.34,1.34)
                        u=Vector((sin(az),-.31,-cos(az)))*length
                        v=Vector((cos(az),rng.uniform(-.5,.5),sin(az)))*length*.616
                        build([centre,centre+u*.57-v,centre+u+Vector((0,-.022,0)),centre+u*.57+v,centre+u*1.61],
                              [(0,1,2),(0,2,3),(1,4,2),(3,2,4)],'绿篱叶0'+str(rng.choice((0,1,2,3,3,4,6))))
            pts=[(9.17,7.73),(9.36,7.88),(9.42,7.974),(9.514,8.007),(9.567,8.14),(9.733,8.295),(9.823,8.36),(10.52,8.363)]
            for a,b in zip(pts,pts[1:]):
                rod((a[0],-.006,a[1]),(b[0],-.006,b[1]),.006,'勒脚 | 旧水泥',5)
        T=W
        ob=flush('为学窗墙 · '+('北院分缝与双管' if north else '西直廊南端高窗' if west else '折桥东侧五开间'))
        ob['来源']='P1032240 / DJI_0860 / 全景76至78。遮挡部分及开间尺寸推定。'
        ob['开间数量']=len(bays)
        if north:
            bpy.context.view_layer.update()
            weixue_wear(s,[ob])
    T=W
