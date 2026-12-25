"""Approaches, stair landings and door hardware in the north wing."""


def open_portal(name, origin, width, height):
    """Slide both centre leaves, their bands and handles along a second track.

    The facade pass batches every bay in the elevation. Move only complete
    connected pieces at this doorway, keeping all glass, UVs and slot indices.
    """
    obj=s.objects[name]
    mesh=obj.data
    frame=origin.inverted() @ obj.matrix_world
    rev=frame.inverted()
    bm=bmesh.new()
    bm.from_mesh(mesh)
    selected=set()
    for v in bm.verts:
        x,y,z=frame @ v.co
        if abs(x)<width*.51 and -.17<y<.13 and -.01<z<height+.01:
            selected.add(v)
    panes=0
    while selected:
        component=set()
        stack=[selected.pop()]
        while stack:
            v=stack.pop()
            if v in component:
                continue
            component.add(v)
            stack.extend(e.other_vert(v) for e in v.link_edges)
        selected.difference_update(component)
        xyz=[frame @ v.co for v in component]
        x,y,z=np.array(xyz).mean(0)
        if abs(x)>width*.2 or abs(y)>.162 or not .005<z<height-.01:
            continue
        if max(p.x for p in xyz)-min(p.x for p in xyz)>width*.5:
            # Tracks finish level with the tread instead of forming a low wall.
            if z<.12:
                for v in component:
                    p=frame @ v.co
                    p.z*=.095
                    v.co=rev @ p
            continue
        if len(component)==4:
            panes+=1
        offset=Vector(((1 if x>0 else -1)*(width/4-.112),-.102,0))
        for v in component:
            v.co=rev @ ((frame @ v.co)+offset)
    assert panes==2,(name,panes)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj['中间门扇']='按推定开启，固定边窗保留。'


def finish_passages(a):
    global T,collection
    T=a.origin
    open_portal('广场北门 · 独立挑窗与凹入门洞', T @ pose(42.775,15.165,.529,pi),3.75,2.67)
    for y in (-7.92,-2.759):
        open_portal('天井西端 · 两开间门厅及花岗岩踏步',T @ pose(a.court_glazing_x,y,.54,pi/2),4.77,2.972)
    # Thresholds and returns join the existing recessed stone floor to the hall.
    box(42.775,15.297,.418,3.745,.477,.121,a.tile)
    for sign in (-1,1):
        box(42.775+sign*1.67,9.255,.54,.88,.433,2.65,a.plaster)
        box(42.775+sign*1.205,9.234,.54,.048,.521,2.65,a.trim)
        box(42.775+sign*2.047,12.1,.54,.042,5.248,.135,a.trim)
    for y in (10.523,13.44):
        a.fixture(42.775,y,3.188)
    a.light('北门斗',42.775,12.241,3.011,1.23,2.04,49,76)
    # Exposed conduit and clips in the interior, not on the external glazing.
    for k,(f,t) in enumerate(zip(a.floors,a.floors[1:])):
        start=4.37 if k>=2 else .41
        for dy,r in ((0,.026),(.079,.017)):
            rod((13.02 if k==1 else start,8.772-dy,t-.556),(74.07,8.772-dy,t-.556),r,a.paint,10)
        for x in np.arange(start+.29,74.02,2.52):
            if k==1 and x<13.02:
                continue
            box(x,8.743,t-.604,.048,.284,.026,a.metal)
            box(x,8.865,t-.594,.046,.043,.163,a.metal)
    # Close the rear of the lobby. Walls here screen the existing shaded solids.
    a.wall(-16.32,-5.64,4.214,.54,2.831)
    a.wall(-16.36,-.25,-10.484,.54,2.831)
    for x in (-13.69,-7.05):
        a.light('门厅灯',x,1.55,3.16,3.26,1.22,46,88)
        a.light('门厅灯',x,-7.99,3.16,3.26,1.22,46,88)
    box(-3.68,4.394,2.952,2.55,.152,.421,a.plaster)
    for x in (-4.914,-2.441):
        box(x,4.391,.54,.085,.176,2.415,a.trim)
    box(-3.68,4.391,2.935,2.544,.176,.08,a.trim)
    # A provisional wayfinding sign makes the return visible from the lobby.
    # No department, room number or historical wording is inferred here.
    box(-2.739,9.10,.54,5.8,.048,.112,a.trim)
    box(-5.57,6.82,.54,.041,4.55,.112,a.trim)
    box(-2.739,9.096,.652,5.8,.035,.958,a.dado)
    box(-5.57,6.82,.652,.036,4.55,.958,a.dado)
    box(-2.739,9.089,1.61,5.8,.041,.022,a.metal)
    box(-5.57,6.82,1.61,.041,4.55,.022,a.metal)
    box(-3.585,9.077,2.027,1.245,.076,.353,a.metal)
    box(-3.585,9.034,2.039,1.22,.013,.329,a.blue)
    a.caption('楼梯',-3.773,9.027,2.215,.395,.18,a.white)
    a.caption('STAIRS',-3.776,9.027,2.09,.273,.041,a.white)
    for start,end in [((-.112,0),(.124,0)),((.124,0),(.04,.082)),((.124,0),(.04,-.082))]:
        rod((-3.253+start[0],9.022,2.20+start[1]),
            (-3.253+end[0],9.022,2.20+end[1]),.012,a.white,8)
    for x in (-5.21,-4.32,-3.43,-2.54,-1.65,-.76):
        box(x,6.772,.54,.005,4.594,.0015,a.dado)
    for y in (5.27,6.16,7.05,7.94,8.83):
        box(-2.798,y,.54,5.5,.005,.0014,a.dado)
    # Stainless beads terminate the frame along the sides of the north lobby.
    for sig in (-1,1):
        x=42.775+sig*2.04
        box(x,12.149,.675,.034,5.213,.93,a.dado)
        box(x,12.149,1.605,.039,5.213,.019,a.metal)
        for y in np.arange(9.77,14.8,.611):
            box(x-sig*.017,y,.676,.002,.005,.929,a.tile)
    # Lighting over both directions of the inner lobby.
    ob=flush('英才内廊 · 北门接缝、明管、梯牌与过厅收口')
    ob['依据']='门厅轴线取自全景93、94。转角导视、楼道饰面、管线及门扇状态为推定。'
    yingcai_court_loop(a)
    T,collection=a.saved
    bpy.context.view_layer.update()


def refine_cedars():
    # One independent shared mesh keeps the original trees' trunks, crowns and
    # yaw in place without inheriting the sparse triangular proxy branches.
    ref=s.objects['为学楼环岛 · 塔状常绿树']
    mesh=ref.data.copy()
    mesh.name='英才北翼 · 针叶树冠'
    bounds=np.array(ref.bound_box)
    span=np.ptp(bounds,axis=0)
    for ob in s.objects:
        if not ob.name.startswith(('英才 · 雪松','英才北门 · 雪松')):
            continue
        original=ob.dimensions.copy()
        base=ob.location.copy()
        scale=Vector((original[0]/span[0],original[1]/span[1],original[2]/span[2]))
        base.z-=bounds[:,2].min()*scale.z
        ob.data=mesh
        ob.scale=scale
        ob.location=base
        ob['依据']='针叶冠形为替代素材。树干位置和长宽高沿用原有布置。'
    bpy.context.view_layer.update()


def clear_return_windows(a):
    # Limit just the three intersecting crowns, around the existing trunk axes.
    # Keep the original shared meshes, roots, yaw and overall heights.
    for name in ('英才楼 · tree_small树冠.005','英才楼 · 复冠.004','英才 · 雪松'):
        ob=s.objects[name]
        xf=a.origin.inverted() @ ob.matrix_world
        points=np.empty((len(ob.data.vertices),3),np.float32)
        ob.data.vertices.foreach_get('co',points.ravel())
        edge=(points @ np.asarray(xf.to_3x3()[1])).min()
        assert abs(xf[1][2])<1.e-5 and edge<0
        scale=min(1.,(xf.translation.y-21.355)/-edge)
        assert .45<scale<=1.,(name,scale)
        ob.scale.x*=scale
        ob.scale.y*=scale
        ob['北窗净距']='按二层外墙和窗台控制冠幅，保留原树位与树高。'
    bpy.context.view_layer.update()


finish_passages(yc_inside)
refine_cedars()
clear_return_windows(yc_inside)
