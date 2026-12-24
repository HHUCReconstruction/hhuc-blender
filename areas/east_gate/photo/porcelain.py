"""P1032047 resolves the fine third line previously left on a low-res texture."""
old_sign=s.objects['东门 · 晋陵北路']
collection=old_sign.users_collection[0]
T=W@pose(435.278,64.707,2.018,pi/2)
blue='东门 · 旧搪瓷蓝'
mat(blue,'246ba9',.37,.23)
box(0,.003,0,.635,.009,.414,blue)
frame(0,-.003,.019,.596,.377,.006,.002,'白漆')
for x in (-.29,.29):
    for z in (.028,.387):
        rod((x,-.005,z),(x,-.009,z),.006,steel,12)
flush('东门 · 蓝搪瓷门牌与白边',.0007)
cu=bpy.data.curves.new('邮政编码','FONT')
cu.body='邮政编码213022'
cu.font=next(f for f in bpy.data.fonts if 'simhei' in f.name.lower())
cu.align_x=cu.align_y='CENTER'
cu.extrude=.003
tmp=bpy.data.objects.new('邮政编码',cu)
collection.objects.link(tmp)
dg=bpy.context.evaluated_depsgraph_get()
me=bpy.data.meshes.new_from_object(tmp.evaluated_get(dg),depsgraph=dg)
bpy.data.objects.remove(tmp,do_unlink=True)
bpy.data.curves.remove(cu)
arr=np.array([tuple(v.co) for v in me.vertices])
arr=((arr-.5*(arr.min(0)+arr.max(0)))/(arr.max(0)-arr.min(0)))*[.503,.055,.0015]
me.vertices.foreach_set('co',arr.astype('f').ravel())
me.materials.append(M['白漆'])
me.name='东门 · 邮政编码213022'
me.update()
postal=bpy.data.objects.new(me.name,me)
collection.objects.link(postal)
postal.matrix_world=T@pose(0,-.006,.091)@Matrix.Rotation(pi/2,4,'X')
postal['题面']='邮政编码213022'
