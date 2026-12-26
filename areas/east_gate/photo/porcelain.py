"""P1032047 resolves the fine third line previously left on a low-res texture."""
old_sign=s.objects['东门 · 晋陵北路']
collection=old_sign.users_collection[0]
T=W@pose(435.21245,64.707,2.208,pi/2)
blue='东门 · 旧搪瓷蓝'
mat(blue,'246ba9',.37,.23)
# At the survey datum the granite surface is x=435.2125. Use only one
# folded panel and a flat rounded stripe. All three lines are printed.
box(0,-.0021,0,.635,.0042,.418,blue)
def enamel_border():
    pts=[]
    for i,(x,z) in enumerate(((.269,.371),(-.269,.371),(-.269,.047),(.269,.047))):
        for j in range(10):
            a=(i+j/9)*pi/2
            for r in (.021,.027):
                pts.append((x+r*cos(a),-.00454,z+r*sin(a)))
    build(pts,[(j,j+1,(j+3)%80,(j+2)%80) for j in range(0,80,2)],'白漆')
enamel_border()
flush('东门 · 蓝搪瓷门牌与白边',.00038)
for label in ('东门 · 晋陵北路','东门 · 200 号'):
    lettering=s.objects[label]
    for vert in lettering.data.vertices:
        vert.co.z*=.024
    lettering.data.update()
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
arr=((arr-.5*(arr.min(0)+arr.max(0)))/(arr.max(0)-arr.min(0)))*[.503,.055,.00034]
me.vertices.foreach_set('co',arr.astype('f').ravel())
me.materials.append(M['白漆'])
me.name='东门 · 邮政编码213022'
me.update()
postal=bpy.data.objects.new(me.name,me)
collection.objects.link(postal)
postal.matrix_world=T@pose(0,-.00465,.091)@Matrix.Rotation(pi/2,4,'X')
postal['题面']='邮政编码213022'
