"""Views 65 F/L and the reverse view from the B–C walk. Coordinates are local metres."""
from math import pi, tau, sin, cos, sqrt, hypot, atan2
from random import Random
from mathutils import noise as court_noise

T = W
wx_bed = s.objects["白砖花池 · 太湖石组与圆弧嵌边"]
collection = wx_bed.users_collection[0]
# Retain the UV-mapped tile returns and the turf. The old grouped stones included
# an extra peak on the brick apron and an outcrop in the opposite courtyard corner.
def remove_old_stones(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    index = ob.data.materials.find("石峰 · 青灰纹")
    old = [f for f in bm.faces if f.material_index == index]
    assert index >= 0 and old
    bmesh.ops.delete(bm, geom=old, context='FACES')
    # The original solid turf prism showed through the tile at the four
    # returns. Only the horizontal planting surface should carry grass.
    turf=ob.data.materials.find("草地 | 冷季草")
    wall=ob.data.materials.find("花池 · 白色条砖")
    assert turf>=0 and wall>=0
    for f in bm.faces:
        if f.material_index==turf and f.normal.z<.5:
            f.material_index=wall
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()


remove_old_stones(wx_bed)
for label, dark_tone, light_tone in [
    ("浅灰", "545951", "b6b8ae"), ("青灰", "424744", "999d97"),
    ("暗脊", "262827", "747570"), ("苔根", "363a28", "777962")]:
    shader = grain("为学景石 · "+label, dark_tone, light_tone, .82, 3.9, .0028)
    shader.inputs["Specular IOR Level"].default_value = .23
    axes = node("VectorMath", -1750, 420)
    axes.operation = 'MULTIPLY'
    axes.inputs[1].default_value = (7.1, 6.7, .91)
    link(node("TexCoord", -1990, 420).outputs["Object"], axes.inputs[0])
    seams = noise(axes.outputs[0], 3.8, -1410, 410, 5)
    src = shader.inputs[0].links[0].from_socket
    link(mult(src, ramp(seams,"54564f","ffffff",-1060,420,.33,.64),.72,-315,430),shader.inputs[0])
    bump(shader,seams,.009,.48,shader.inputs['Normal'].links[0].from_socket)


def court_limestone(name, blocks, grade):
    """Closed fluted slabs. V runs along the bedding, including the tilted summits."""
    pts, faces_out, ids_out, tex = [], [], [], []
    rng = Random(65113)
    for ix, (x,y,h,rx,ry,az,lean,tilt,shade) in enumerate(blocks):
        n, steps = (96,58) if h>1.6 else (64,36)
        phase=rng.uniform(0,tau)
        ox=ix*5.37
        offset=len(pts)
        perimeter=pi*(3*(rx+ry)-sqrt((3*rx+ry)*(rx+3*ry)))
        arc=[i*perimeter/n for i in range(n+1)]
        for j in range(steps+1):
            v=j/steps
            # Flat lower foot, broken shoulder, and a sloped crest. A constant
            # elliptical taper would give all the smaller stones the same silhouette.
            flank=np.interp(v,[0,.09,.37,.63,.82,.94,1],
                            [.85,1,.99,.91,.79,.48,.072] if h<2.9 else [.88,1,.98,.93,.75,.61,.09])
            for i in range(n):
                a=tau*i/n
                u,t=cos(a),sin(a)
                seam=a+.071*sin(4.1*v+phase)+.021*cos(13*v+phase)
                ridge=(.082*sin(5*seam+phase)+.066*sin(9*seam+2*phase)
                       -.133*max(0,cos(13*seam-phase))**6+.027*sin(25*seam))
                coarse=court_noise.noise(Vector((3.2*u+ox,3.2*t,v*4.8+phase)),noise_basis='PERLIN_NEW')
                chip=court_noise.noise(Vector((11*u,11*t+ox,13*v)),noise_basis='PERLIN_NEW')
                r=flank*(1+ridge+.135*coarse+.045*chip)
                top=v**4
                dx=rx*(r*u+lean*v+.066*sin(v*6.5+phase))
                dy=ry*(r*t+.14*v*sin(phase)+.061*sin(v*8))
                z=grade-.086+(h+.086)*v
                z+=h*(tilt*u*r*top+.043*coarse*flank+.014*chip*flank)
                pts.append((x+cos(az)*dx-sin(az)*dy,y+sin(az)*dx+cos(az)*dy,z))
        for j in range(steps):
            for i in range(n):
                a=offset+j*n+i
                b=offset+j*n+(i+1)%n
                faces_out.append((a,b,b+n,a+n))
                ids_out.append(3 if j/steps<.046+.034*sin(i*tau*4/n+phase) else shade)
                v0=(h+.086)*j/steps
                v1=(h+.086)*(j+1)/steps
                tex.extend(((arc[i],v0),(arc[i+1],v0),(arc[i+1],v1),(arc[i],v1)))
        for start,order in [(offset,reversed(range(n))),(offset+n*steps,range(n))]:
            cap=tuple(start+i for i in order)
            faces_out.append(cap)
            ids_out.append(shade)
            tex.extend(pts[i][:2] for i in cap)
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(pts,[],faces_out)
    for label in ("浅灰","青灰","暗脊","苔根"):
        mesh.materials.append(M["为学景石 · "+label])
    mesh.polygons.foreach_set('material_index',np.array(ids_out,np.int32))
    mesh.polygons.foreach_set('use_smooth',np.ones(len(faces_out),dtype=bool))
    mesh.uv_layers.new(name='沿石理展开').data.foreach_set('uv',np.asarray(tex,np.float32).ravel())
    mesh.update()
    ob=bpy.data.objects.new(name,mesh)
    collection.objects.link(ob)
    ob.matrix_world=W
    ob["参考"]="为学楼1BC间风景 · 65，商学院中庭反向全景"
    ob["置石数"]=len(blocks)
    return ob


# Facing south from the path, the high stone is on the left, with the
# companion behind on the right. The two outliers lead back to the bed.
court_limestone("为学中庭 · 草地峰石与路边双石",[
    (-9.45,-6.17,2.87,.534,.413,-.14,.54,.23,1),
    (-10.32,-6.40,2.12,.423,.35,.34,.37,.21,0),
    (-8.79,-5.98,1.27,.34,.332,-.39,.12,-.19,1),
    (-8.19,-5.35,.70,.33,.244,.25,-.32,.16,0),
    (-8.91,-5.44,1.15,.36,.315,.32,.03,.32,0),
    (-9.51,-5.38,.68,.257,.274,-.22,-.14,.15,1),
    (-10.87,-5.88,1.29,.364,.351,-.41,.07,-.25,0),
    (-10.39,-5.69,1.01,.26,.272,.24,-.37,.16,0),
    (-10.14,-4.89,.78,.35,.276,-.1,-.25,-.2,1),
    (-8.56,-5.10,.28,.32,.211,.1,.1,-.18,2),
    (-9.72,-1.52,.69,.36,.182,.99,.42,-.32,2),
    (-8.14,-2.95,.78,.33,.189,1.09,.32,.27,0)],.029)
court_limestone("为学中庭 · 花池竖峰与配石",[
    (.36,.04,3.04,.218,.207,.16,.32,.16,2),
    (.21,.32,2.45,.23,.152,.08,-.27,-.24,1),
    (.53,.69,1.68,.364,.37,.03,.08,.23,1),
    (1.10,-1.04,1.53,.37,.39,.31,-.44,-.25,0),
    (1.91,-.58,1.01,.32,.263,-.32,.2,-.21,1),
    (1.70,.89,.86,.29,.23,.12,.27,.28,1),
    (-2.75,.04,.79,.284,.252,-.51,-.34,.26,1),
    (-1.92,-.87,.95,.31,.218,.08,.27,.23,0)],.376)
bpy.context.view_layer.update()
