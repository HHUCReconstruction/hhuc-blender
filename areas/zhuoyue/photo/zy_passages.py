"""Both arms of the cross passage continue on every floor, beyond the ring."""
group("250 | 卓越楼 · 各层东西走廊")
for level,z in enumerate(ZY_FLOORS,1):
    above=(ZY_FLOORS+[ZY_ROOF])[level]
    for k in (-1,1):
        T=ZY@pose(k*20.906,ZY0)
        box(0,0,z-.21,9.456,3.116,.21,zy_chip if level==1 else zy_floor)
        box(0,0,above-.951,9.44,3.11,.122,zy_ceiling)
        # Room depths and internal partitions are deliberately left unspecified.
        for side9 in (-1,1):
            T=ZY@pose(k*20.888,ZY0+side9*1.465)
            zy_hall_wall(9.417,z,above-z,[-3.441,.121,3.347])
            box(0,-side9*.158,z+.0006,9.369,.124,.002,zy_black)
        T=ZY
        box(k*25.384,ZY0,z,.19,3.094,above-z,zy_paint)
        for x in (9.31,13.41,17.64,21.03,24.38):
            box(k*x,ZY0,above-.982,.634,.433,.039,alu)
            for j in (-1,0,1):
                box(k*x,ZY0+j*.127,above-.989,.567,.086,.008,zy_led)
        for i in range(1,28):
            box(k*(8.002+i*.617),ZY0,above-.96,.012,2.76,.012,zy_grid)
        if level>1:
            zy_light(f"走廊灯 {level}F-{k}",k*15.77,ZY0,above-1.025,10.9,1.09,95,164)
        else:
            zy_light(f"翼端灯 {k}",k*20.94,ZY0,above-1.025,6.97,1.09,70,118)
    zy_local_uv(zy_batch(f"{level}层 · 东西翼端走廊与门套",0,"天井两端接横廊，翼端长度、房门及灯位推定"))
T=ZY
bpy.context.view_layer.update()
