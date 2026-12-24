"""P1032240. The high slots have shadowed horizontal louvres and a centre bar."""
collection=s.objects['东北阶梯教室 · 南立面'].users_collection[0]
slat='为学 · 灰铝通风百叶'
p=mat(slat,'646960',.53,.39)
for x0,x1,y0,y1 in [(7.91,29.99,15.11,22.88),(30,51.09,15.11,26.04)]:
    for north in (False,True):
        if north and x0==30:
            continue
        base=W@pose(x1 if north else x0,y1 if north else y0,0,pi if north else 0)
        T=base
        count=round((x1-x0-.44)/4.83)
        pitch=(x1-x0-.64)/count
        for i in range(count):
            x=.32+(i+.5)*pitch
            if x0==7.91 and not north and abs(x-19.6)<2.875:
                continue
            width=.646*pitch
            scale=(8.62-4.032)/3.64 if x0==30 else 1.
            z=4.032+3.34*scale
            for j in range(9):
                T=base@pose(x,-.091,z+(.018+.042*j)*scale)@Matrix.Rotation(-.38,4,'X')
                box(0,0,0,width-.035,.041,.012,slat)
            T=base
            box(x,-.12,z,.041,.045,.385*scale,'铝窗')
            for side in (-1,1):
                box(x+side*width*.5,-.121,z,.044,.047,.39*scale,'铝窗')
        if not north:
            edge=.19 if x0==30 else x1-x0-.19
            cyl(edge,-.144,.16,.067,7.72,'白漆',16)
            for z in (.46,2.66,4.01,5.64,7.44,7.78):
                cyl(edge,-.144,z,.076,.05,'铝窗',16)
            rod((edge,-.144,7.86),(edge,.021,7.97),.068,'白漆',16)
louvers=flush('为学东院 · 高窗百叶、压边与双落水管')
louvers['依据']='P1032240。按已有高窗开间补叶片，照片以外的重复数量按现有节距推定。'
