"""The planters turn with the foyer. The barred window and side walls do not.

IMG_20230824_205330 and the pre-move entry panorama show the clipped groups
below the window, with a deeper mass on either side of the granite steps.
Re-use the existing shrubs and remove their overlap with the two solid wings.
"""
def wx_entry_beds():
    front=W@pose(42.75,35.7,0,pi-atan2(98,167))
    positions={}
    # The generic shrub assets contain mostly bare stems. Alternate them with
    # the clipped evergreen foliage already present along this same entrance.
    crowns=[s.objects[f'为学 · 绿篱 ·.{i:03}'].data for i in (161,162,166)]
    def place(ob,p,spread,height):
        # Set crown radii in metres and keep every linked plant mesh intact.
        world=ob.matrix_world
        pts=np.empty((len(ob.data.vertices),3),np.float32)
        ob.data.vertices.foreach_get('co',pts.ravel())
        v=pts@np.asarray(world.to_3x3()).T
        r=spread/np.max(np.linalg.norm(v[:,:2],axis=1))
        ob.scale.x*=r
        ob.scale.y*=r
        ob.scale.z*=height/np.ptp(v[:,2])
        p.z-=float(np.min(v[:,2]))*height/np.ptp(v[:,2])
        ob.location=p
        positions[ob.name]=ob
    # Use the existing picket beds, centred 1.02 m from the doors. Keep the
    # inside ends low enough to leave the side lights readable from the road.
    for side in (-1,1):
        for prefix,count,z in [('为学 · 绿篱',9,.654),('为学 · shrub',8,.672)]:
            row=[]
            for ob in s.objects:
                if ob.type!='MESH' or not ob.name.startswith(prefix):continue
                x,y,h=front.inverted()@ob.matrix_world.translation
                if 9.93<side*x<12.8 and -2.<y<.32 and abs(h-z)<.004:row.append(ob)
            assert len(row)==count,(prefix,side,len(row))
            for j,ob in enumerate(sorted(row,key=lambda a:a.name)):
                if count==8 and j%2==0:ob.data=crowns[j%3]
                u=j/(count-1)
                x=side*(7.02+u*2.01)
                y=-1.02+(.104 if count==9 else -.167)+.066*sin(3.71*j)
                place(ob,front@Vector((x,y,.694)),.55+.088*cos(j*2.39),
                      .84+1.02*u+.135*sin(j*1.77)+(0 if count==9 else .09))
        row=[]
        for ob in s.objects:
            if not ob.name.startswith('为学 · shrub'):continue
            x,y,h=front.inverted()@ob.matrix_world.translation
            if 12.82<side*x<16.42 and -3.12<y<.50 and abs(h-.038)<.003:row.append(ob)
        assert len(row)==18,(side,len(row))
        # Follow the edge outside the cut granite steps. The corner window
        # at y=31.13 and north wall at y=42.75 must stay behind the foliage.
        for j,ob in enumerate(sorted(row,key=lambda a:a.name)):
            if j%3!=1:ob.data=crowns[(j//2)%3]
            u=(j%9)/8
            if side<0:
                x=54.39+4.14*u
                y=32.29+.69*(j//9)+.087*sin(j*2.8)
                height=1.63+.89*u+.16*cos(j*1.88)
            else:
                x=30.11+3.85*u
                y=43.96+.79*(j//9)+.084*sin(j*2.2)
                height=2.13+.51*u+.18*cos(j*1.86)
            # Compute the step underneath from the same footprint as entry.py.
            local=front.inverted()@W@Vector((x,y,0))
            grade=.023
            for k in range(4):
                edge=14.35-.37*k
                depth=6.42-.365*k
                if abs(local.x)<edge and -local.y<depth-max(0,abs(local.x)-edge+3.68)*2.21/3.68:
                    grade=.18+.157*k
            place(ob,W@Vector((x,y,grade-.007)),.823+.112*sin(3.62*j),height)
    bpy.context.view_layer.update()
    for ob in positions.values():
        mat=W.inverted()@ob.matrix_world
        pts=np.empty((len(ob.data.vertices),3),np.float32)
        ob.data.vertices.foreach_get('co',pts.ravel())
        x,y,z=(pts@np.asarray(mat.to_3x3()).T+np.asarray(mat.translation)).T
        assert not ((x>51.54)&(x<57.68)&(y<31.14)).any(),ob.name
        assert not ((x<34.16)&(y<42.75)).any(),ob.name
    print('Weixue entrance planting checked',len(positions),flush=True)

wx_entry_beds()
