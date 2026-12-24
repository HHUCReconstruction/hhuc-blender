"""Keep the backstage block, side exits, stairs and audience clear of foliage."""
def correct_hall_row():
    bed=s.objects['图书馆 · 球场侧绿带和分段路缘石']
    paint=s.objects['北区 · 外围校道与北排球场参照']
    # Backstage extends 2.2 metres further south than the auditorium.
    # The first two original roots were inside that extension. Use the
    # opposite verge of the same lane. Positions are estimates, not surveyed.
    destinations=[(-33.8,122.39),(-26.75,122.41),(-19.56,127.06),(-13.61,127.05),(-6.31,127.04)]
    trees=[]
    for ob in s.objects:
        if not ob.name.startswith('北区 · 行道树'):
            continue
        x,y,z=inv@ob.matrix_world.translation
        if -36<x<-4 and 126.5<y<128.4:
            trees.append((x,y,z,ob))
    assert len(trees)==5
    for (x,y,z,ob),(a,b) in zip(sorted(trees),destinations):
        delta=Vector((a-x,b-y,0))
        for obj,width,material in ((bed,.69,None),(paint,.13,'水池边 · 树干刷白')):
            xf=inv@obj.matrix_world
            shift=xf.inverted().to_3x3()@delta
            hits=set()
            for f in obj.data.polygons:
                if material and obj.material_slots[f.material_index].material.name!=material:
                    continue
                vs=[obj.data.vertices[j] for j in f.vertices]
                pts=[xf@v.co for v in vs]
                if all(abs(u.x-x)<width and abs(u.y-y)<width and u.z<1 for u in pts):
                    hits.update(f.vertices)
            assert len(hits)==40 if obj==bed else len(hits)>=18,(ob.name,obj.name,len(hits))
            for j in hits:
                obj.data.vertices[j].co+=shift
            obj.data.update()
        ob.location+=W.to_3x3()@delta
        if a<-25:
            continue
        # Train the three crowns away from the wall, preserving their height,
        # bark and leaf meshes. Do not deform the shared data of other trees.
        ob.data=ob.data.copy()
        ob.data.name='礼堂侧树冠 '+ob.name
        xf=np.array(inv@ob.matrix_world,dtype='f')
        raw=np.empty((len(ob.data.vertices),3),dtype='f')
        ob.data.vertices.foreach_get('co',raw.ravel())
        world=raw@xf[:3,:3].T+xf[:3,3]
        offset=world[:,1]-y
        h=np.clip((world[:,2]-.75)/3.3,0,1)
        lean=offset-1.60*h*h*(3-2*h)
        wall=127.31-b
        mask=lean>0
        lean[mask]=wall*np.tanh(lean[mask]/wall)
        raw+=(lean-offset)[:,None]*np.linalg.inv(xf[:3,:3])[:,1]
        ob.data.vertices.foreach_set('co',raw.ravel())
        ob.data.update()
    bpy.context.view_layer.update()
    for _,_,_,ob in trees:
        xf=np.array(inv@ob.matrix_world,dtype='f')
        raw=np.empty((len(ob.data.vertices),3),dtype='f')
        ob.data.vertices.foreach_get('co',raw.ravel())
        xyz=raw@xf[:3,:3].T+xf[:3,3]
        assert not (xyz[:,1]>=np.where(xyz[:,0]<-25.37,125.39,127.36)).any(),ob.name
        print('HALL CLEAR',ob.name,xyz[:,1].max(),flush=True)


correct_hall_row()
# The two existing bars of downlights over the proscenium had no emitters.
# Use three broad pools of warm light. Output is an estimate for a lit stage.
for lateral in [-4.55,0,4.55]:
    src=s.objects['报告厅 · 暖光']
    ob=src.copy()
    ob.data=src.data.copy()
    ob.name='礼堂 · 台口顶光'
    ob.data.name=ob.name
    src.users_collection[0].objects.link(ob)
    ob.location=W@Vector((-21.55,138.61+lateral,8.24))
    ray=W.to_3x3()@Vector((-6.45,-.18*lateral,-5.23))
    ob.rotation_euler=ray.to_track_quat('-Z','Y').to_euler()
    ob.data.size=2.26
    ob.data.animation_data_clear()
    ob.data.energy=94
    ob['灯组']='礼堂 · 舞台照明'
