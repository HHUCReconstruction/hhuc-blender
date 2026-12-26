"""Fit the four existing street trees to the east wall without moving them out of the tree pits."""
def dn_check_crowns():
    row=[]
    for ob in s.objects:
        if not ob.name.startswith("北区 · 行道树") or ob.type!="MESH":continue
        m=DN_R.inverted()@ob.matrix_world
        x,y,z=m.translation
        if not (1.45<x<2.28 and 12<y<36):continue
        row.append((y,ob,m))
    assert len(row)==4
    for y,ob,m in sorted(row,key=lambda item:item[0]):
        # Keep the long axis parallel to the road. Use the natural shorter side of
        # the crown against the glass. The street-side silhouette stays asymmetric.
        pts=np.empty((len(ob.data.vertices),3),dtype=np.float32)
        ob.data.vertices.foreach_get('co',pts.ravel())
        sx,sy,sz=m.to_scale()
        p=pts[pts[:,2]*sz+m.translation.z<9.88,:2]
        x=2.08
        candidates=[]
        for j in range(4):
            a=j*pi/2
            reach=-(p[:,0]*(sx*cos(a))-p[:,1]*(sy*sin(a))).min()
            scale=min(1.,(x-.23)/max(.01,float(reach)))
            candidates.append((scale,a,j))
        fac,a,j=max(candidates)
        scale=(sx,sy*fac,sz,1) if j%2 else (sx*fac,sy,sz,1)
        ob.matrix_world=DN_R@pose(x,y,m.translation.z,a)@Matrix.Diagonal(scale)
        ob["河苑东窗净空"]="在既有树池内调整冠幅及朝向，保留树高和临路侧冠形。"
    bpy.context.view_layer.update()


dn_check_crowns()
