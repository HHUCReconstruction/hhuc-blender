"""Portable I-heart-T installation. Letter dimensions follow the supplied evening view."""
import json
component("survey_detail")


def wx_iot():
    global T,collection
    collection = s.objects["为学正门 · 四级折角台阶"].users_collection[0]
    front = W @ pose(42.75,35.7,0,pi-atan2(98,167))
    # Stationary glazed bay and pier west of the centre leaves. The granite
    # tread extends beyond both ends of the plinth.
    T = front @ pose(-1.91,-.683,.651)
    ref = "为学楼夜景 I ♥ T 照片。正门左侧固定玻璃旁摆放，位置与尺寸为推定。"
    cyan,red,white,trim,ink = ["为学物联 · "+n for n in ("湖蓝灯面","红心灯面","透白灯面","石墨包边","校徽蓝")]
    mat(trim,"233137",.37,.53)
    # The blue print on the translucent face still passes some light at night.
    for name,color,light,peak in ((cyan,"189ca7","00dad8",1.42),(red,"b21637","ff0945",.99),
                                  (white,"edece3","dcf7ff",2.35),(ink,"047185","0292ac",.58)):
        p = mat(name,color,.39,.14) if name==ink else mat(name,color,.354)
        if name!=ink:
            p.inputs["Specular IOR Level"].default_value = .16
        p.inputs["Emission Color"].default_value = rgb(light)
        dr = p.inputs["Emission Strength"].driver_add("default_value").driver
        var = dr.variables.new()
        var.name = "h"
        var.targets[0].id = s.objects["HHUC · 环境控制"]
        var.targets[0].data_path = '["当地时间"]'
        dr.expression = f"{peak}*min(1,max(0,(abs(h-12)-5.7)*1.45))"

    def mould(path,material,y,thickness):
        global T
        old = T
        T = old @ pose(0,y,0) @ Matrix.Rotation(pi/2,4,"X")
        poly(path,0,thickness,material)
        T = old

    def tray(path):
        mould(path,trim,.085,.135)
        mould(path,red,-.05,.009)

    def capsule(x,z,w,h):
        radius = h*.5
        return [(x+k*(w-h)*.5+radius*cos(a),z+radius*sin(a)) for k in (1,-1)
                for i in range(25) for a in (pi*(i/24-.5)+(0 if k==1 else pi),)]

    def tube(x,z,w,h):
        for off,paint,y,d in ((.017,trim,.085,.135),(0,cyan,-.05,.009)):
            mould(capsule(x,z,w+off,h+off),paint,y,d)
    box(0,.004,0,2.53,.324,.146,trim)
    box(0,.004,.143,2.557,.337,.019,trim)
    for x,z,w,h in [(-.825,.25,.104,.68),(.395,.165,.139,1.023)]:
        box(x,.017,z,w+.014,.134,h,trim)
        box(x,-.053,z,w,.011,h,cyan)
    tube(-.825,.23,.468,.127)
    tube(-.825,.973,.468,.143)
    tube(0,1.223,2.364,.196)
    # The photographed diffuser has rounded shoulders and a short flat foot.
    # Mirror the measured half profile, keeping the centre notch only once.
    half = []
    for a,b,c,d in (((0,.621),(.087,.803),(.326,.738),(.326,.549)),
                    ((.326,.549),(.326,.407),(.192,.273),(.055,.171)),
                    ((.055,.171),(.048,.166),(.044,.166),(.038,.166))):
        for t in np.linspace(0,1,25,endpoint=False):
            u = 1-t
            half.append(tuple(u**3*i+3*u*u*t*j+3*u*t*t*k+t**3*l for i,j,k,l in zip(a,b,c,d)))
    half.append((.038,.166))
    tray([(-.189+x,z) for x,z in half] + [(-.189-x,z) for x,z in half[:0:-1]])
    box(-.189,.006,.162,.081,.105,.006,trim)
    box(.826,.012,.992,.031,.104,.142,trim)
    box(.826,-.052,.992,.026,.012,.142,cyan)
    # Reuse the campus' verified vector crest, including the lettering and 1915.
    paths = [ring for entry in json.loads((official_dir/"crest.json").read_text("utf8")) for ring in entry]
    rim = max(paths,key=lambda q:np.ptp(np.asarray(q)[:,0]))
    center = (np.min(rim,axis=0)+np.max(rim,axis=0))*.5
    extent = np.ptp(np.asarray(rim),axis=0)
    def fit(pt,width):
        a,b = (np.asarray(pt)-center)*width/extent
        return .826+a,.793-b
    mould([fit(pt,.435) for pt in rim],trim,.041,.092)
    mould([fit(pt,.428) for pt in rim],white,-.05,.01)
    cu = bpy.data.curves.new("物联灯面校徽","CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = .001
    for path in paths:
        q = cu.splines.new("POLY")
        q.points.add(len(path)-1)
        for v,pt in zip(q.points,path):v.co = (*fit(pt,.423),0,1)
        q.use_cyclic_u = True
    def cast(cu,adjust,color=white):
        ob = bpy.data.objects.new("灯片",cu)
        collection.objects.link(ob)
        bpy.context.view_layer.update()
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh = ev.to_mesh()
        build(adjust(np.asarray([v.co[:] for v in mesh.vertices])),[tuple(f.vertices) for f in mesh.polygons],color)
        ev.to_mesh_clear()
        bpy.data.objects.remove(ob,do_unlink=True)
        bpy.data.curves.remove(cu)
    cast(cu,lambda points:[(x,-.061-z,y) for x,y,z in points],ink)
    cu = bpy.data.curves.new("灯面英文","FONT")
    cu.body = "Internet of Things"
    cu.offset = .003
    cu.extrude = .006
    def letters(pts):
        pts = (pts-pts.min(0))/np.ptp(pts,axis=0)
        return [(-1.037+u*.895,-.059-v*.002,1.167+t*.102) for u,t,v in pts]
    cast(cu,letters)
    ob = survey_batch("为学正门 · 物联之心与悬挂校徽",ref)
    ob["图案"] = "I ♥ T · Internet of Things"
    # The face diffuses light forwards. Keep the lower edges out of the
    # projected beam so the proxy cannot paint a white bar across the letters.
    for key,x,z,color,watts,size,angle in (
        ("左侧蓝光",-.8,.45,(.004,.245,1.),14.,.42,-1.08),
        ("红心",-.19,.495,(1.,.003,.076),22.,.52,-1.08),
        ("右侧蓝光",.426,.54,(.002,.305,1.),14.,.46,-1.08),
        ("横梁背光",-.04,1.13,(.001,.27,1.),6.7,.96,pi/2),
        ("心形背光",-.2,.472,(1.,.004,.095),2.36,.48,pi/2)):
        xf = T @ pose(x,-.109 if angle<0 else .125,z) @ Matrix.Rotation(angle,4,"X")
        name = "为学物联 · "+key
        survey_light(name,xf,(0,0,0),0,watts,size,color)
        area = s.objects[name].data
        area.spread = 1.71 if angle<0 else 2.18
        if key=="横梁背光":
            area.shape = "RECTANGLE"
            area.size,area.size_y = 1.87,.204
    T = W


wx_iot()
