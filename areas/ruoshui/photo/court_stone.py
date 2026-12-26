"""Elliptical dry deck with cutouts, surveyed against the flag axis."""
RS_Y = 38.86
# The middle trench spans about four grid bays, the other two about seven.
RS_RUNS = [(-2.85,8.18,.44),(0.,4.89,.48),(2.85,8.18,.44)]


def rs_remove(name):
    ob = s.objects[name]
    data = ob.data
    bpy.data.objects.remove(ob,do_unlink=True)
    if not data.users:
        bpy.data.meshes.remove(data)


def rs_deck():
    for label in ("深色分格与伸缩缝","椭圆铺地 · 三排铸铁排水箅"):
        rs_remove(label)
    grout = "若水旱喷 · 嵌缝砂浆"
    mat(grout,"49423d",.9)
    # Existing oval now forms the bedding, below the upper 31 mm of stone.
    bedding = s.objects["浅色花岗石铺地"]
    bedding.location.z -= .034
    bedding.material_slots[0].material = M[grout]
    bedding.name = "若水旱喷 · 椭圆砂浆基层"
    rim = s.objects["椭圆广场 · 周圈"]
    rim.material_slots[0].material = M[rs_dark]
    rim.location.z -= .006
    # Clip each piece to the true rim. Joint lines never overlap the grates.
    contour = [(12.38*cos(tau*i/192),7.56*sin(tau*i/192)) for i in range(192)]
    def clip(points,k,limit,side):
        out = []
        for a,b in zip(points,points[1:]+points[:1]):
            da,db = side*(a[k]-limit),side*(b[k]-limit)
            if da>=0:
                out.append(a)
            if (da<0)!=(db<0):
                t = da/(da-db)
                out.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
        return out

    def spans(interval, count, band, divisions):
        for j in range(-count,count+1):
            mid = j*interval
            yield mid-band/2,mid+band/2,True
            step = (interval-band)/divisions
            for k in range(divisions):
                start = mid+band/2+k*step
                yield start,start+step,False

    def tile(a,b,c,d,m):
        a,b,c,d = a+.0018,b-.0018,c+.0018,d-.0018
        if b-a<.009 or d-c<.009:
            return
        points = [(a,c),(b,c),(b,d),(a,d)]
        if max((x/12.38)**2+(y/7.56)**2 for x,y in points)> .999:
            points = contour
            for i,w,sign in [(0,a,1),(0,b,-1),(1,c,1),(1,d,-1)]:
                points = clip(points,i,w,sign)
            if len(points)<3:
                return
        poly([(x,y+RS_Y) for x,y in points],.015,.033,m)

    for a,b,bx in spans(2.36,6,.164,4):
        for c,d,by in spans(2.85,3,.166,5):
            m = rs_dark if bx or by else rs_gray
            for y,l,width in RS_RUNS:
                lo,hi = y-width/2,y+width/2
                if b <= -l or a >= l or c >= hi or d <= lo:
                    continue
                tile(a,b,c,lo,m)
                tile(a,b,hi,d,m)
                tile(a,-l,max(c,lo),min(d,hi),m)
                tile(l,b,max(c,lo),min(d,hi),m)
                break
            else:
                tile(a,b,c,d,m)
    deck = flush("若水旱喷 · 火烧石分块与深色嵌带",.00145)
    deck["格栅净长 m"] = [2*item[1] for item in RS_RUNS]
    deck["依据"] = "东门到国旗航拍、若水广场全景1，尺寸按椭圆长轴推定"
    # Align the grain to the plaza axes rather than Blender world north.
    rs_uv(deck,0)


def rs_uv(ob,turn):
    xf = P.inverted() @ ob.matrix_world
    mesh = ob.data
    loc = np.empty(len(mesh.vertices)*3,"f")
    mesh.vertices.foreach_get("co",loc)
    xy = (loc.reshape(-1,3) @ np.array(xf.to_3x3()).T + np.array(xf.translation))[:,:2]
    uv = xy @ np.array([[cos(turn),sin(turn)],[-sin(turn),cos(turn)]])
    ind = np.empty(len(mesh.loops),"i")
    mesh.loops.foreach_get("vertex_index",ind)
    layer = mesh.uv_layers.active or mesh.uv_layers.new(name="Plaza")
    # Preserve vertical returns wherever a mesh already contains them.
    out = np.empty((len(mesh.loops),2),"f")
    layer.data.foreach_get("uv",out.ravel())
    for face in mesh.polygons:
        if abs(face.normal.z)>.85:
            sl = slice(face.loop_start,face.loop_start+face.loop_total)
            out[sl] = uv[ind[sl]]
    layer.data.foreach_set("uv",out.ravel())
    mesh.update()


rs_deck()
