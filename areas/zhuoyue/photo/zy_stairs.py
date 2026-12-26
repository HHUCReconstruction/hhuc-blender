"""Provisional return stairs under the two rooftop cores, tied to actual floor Z."""
group("250 | 卓越楼 · 各层东西走廊")


def zy_stair_run(k,y,x0,x1,bottom,top,edge):
    n=11
    dx=(x1-x0)/n
    rise=(top-bottom)/n
    for j in range(n):
        x=k*(x0+dx*(j+.5))
        z=bottom+(j+1)*rise
        box(x,y,z-.206,abs(dx)+.0006,1.392,.206,zy_floor)
        for t in (.04,.067):
            box(x+k*dx*(t/abs(dx)-.5),y,z+.0008,.012,1.322,.002,zy_black)
        for off in (-.068,.068):
            cyl(x+off,edge,z,.009,.928,zy_steel,8)
    for h,r in ((.111,.012),(.951,.031)):
        rod((k*x0,edge,bottom+h+rise/2),(k*x1,edge,top+h+rise/2),r,zy_steel,12)
    # Underside of the stair, just below the individual treads.
    angle=-atan2((top-bottom),abs(x1-x0))*k*(1 if x1>x0 else -1)
    return angle


for index,z in enumerate(ZY_FLOORS):
    above=(ZY_FLOORS+[ZY_ROOF])[index+1]
    for k in (-1,1):
        for a,b in ((6.83 if index==0 else 7.92,8.052),(9.52,16.216)):
            box(k*(a+b)/2,12.079,z,b-a,.173,above-z,zy_pearl)
        box(k*8.786,12.079,z+2.568,1.468,.173,above-z-2.568,zy_pearl)
        for x in (8.06,9.51):
            box(k*x,12.079,z,.054,.211,2.59,zy_grid)
        box(k*8.786,12.079,z+2.544,1.498,.21,.055,zy_grid)
        box(k*14.54,13.675,z,.198,3.158,above-z,zy_paint)
        box(k*11.224,15.244,z,6.72,.15,above-z,zy_paint)
        if not index:
            box(k*7.955,13.671,z,.155,3.177,above-z,zy_paint)
        # The far landing is midway between the departures, independent of floor height.
        if index<10:
            half=(z+above)/2
            box(k*13.709,13.677,half-.19,1.44,2.977,.19,zy_floor)
            for y,x0,x1,lo,hi,edge in ((12.914,9.61,12.99,z,half,13.571),
                                       (14.443,12.99,9.61,half,above,13.794)):
                angle=zy_stair_run(k,y,x0,x1,lo,hi,edge)
                T=ZY@pose(k*11.3,y,(lo+hi)/2-.14)@Matrix.Rotation(angle,4,"Y")
                box(0,0,-.09,hypot(x1-x0,hi-lo),1.396,.134,zy_paint)
                T=ZY
            rod((k*12.99,13.571,half+1.036),(k*12.99,13.794,half+1.036),.031,steel,12)
        if index==10:
            for x in (9.61,12.99):
                for i in range(11):
                    cyl(k*x,12.26+i*.132,z,.011,1.026,steel,9)
                rod((k*x,12.2,z+1.026),(k*x,13.64,z+1.026),.03,steel,12)
            rod((k*9.61,13.671,z+1.026),(k*12.99,13.671,z+1.026),.031,steel,12)
            box(k*13.709,13.677,z-.201,1.44,2.977,.201,zy_floor)
        zy_light(f"梯厅 {index+1}F-{k}",k*8.865,13.673,above-.467,1.07,1.345,23,42)
        box(k*8.865,13.673,above-.377,1.052,.254,.051,zy_led)
    zy_local_uv(zy_batch(f"{index+1}层 · 双侧梯厅与折返梯",0,"根据天井、楼层及两侧屋面结构推定，梯跑朝向待核实"))
T=ZY
bpy.context.view_layer.update()
