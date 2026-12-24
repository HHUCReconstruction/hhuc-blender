"""Panorama 78 looks west onto this transverse two-storey wing."""
# Bridge, shaded side corridor and the marked third floor are three surfaces.
# The exact paint termination at both junctions is hidden from the photo.
wx_west_blue='为学 · 西天井二层蓝色铺面'
wx_resin=M['为学 · 连廊蓝色防滑层'].copy()
wx_resin.name=wx_west_blue
M[wx_west_blue]=wx_resin
wx_resin.diffuse_color=rgb('365b9b')
wx_resin['HHUC_variation']=.067
for nd in wx_resin.node_tree.nodes:
    if nd.label=='日晒与局部积灰':
        nd.inputs[2].links[0].from_node.inputs['To Min'].default_value=.933
    if nd.type=='VALTORGB':
        stops=nd.color_ramp.elements
        if stops[0].color[2]>stops[0].color[0] and stops[-1].color[2]>stops[-1].color[0]:
            stops[0].color=rgb('254480')
            stops[-1].color=rgb('4c73ae')
    if nd.type=='BSDF_PRINCIPLED':
        nd.inputs['Roughness'].default_value=.49
        nd.inputs['Specular IOR Level'].default_value=.31
        nd.inputs['Coat Weight'].default_value=.085
T=W
collection=wx_core_collection
# Eastern face of west wing. Only the open section faces the planted court.
# The upper parapet is rebuilt in independent spans at real openings.
a,b=-16.98,9.409
z=wx_floor[1]
box(-55.045,(a+b)*.5,z-.008,2.183,b-a,.016,wx_west_blue)
for x in (-56.114,-53.975):
    box(x,(a+b)*.5,z+.008,.024,b-a,.0028,wx_base)
for k in range(9):
    y=a+k*(b-a)/9
    box(-55.041,y,z+.008,2.129,.005,.001,wx_trim)
# 64, 66, and the adjoining ground-floor photograph show a pale
# exposed-aggregate strip with a darker margin, not a coloured sports deck.
for x,w,m in [(-55.072,1.764,'工训 · 水磨石'),(-56.036,.16,'走道 · 水磨石'),
              (-54.066,.246,'为学 | 灰白石材')]:
    box(x,(a+b)*.5,wx_floor[0]-.007,w,b-a,.013,m)
for j in range(1,19):
    box(-55.068,a+1.42*j,wx_floor[0]+.006,1.766,.004,.001,wx_base)
# The soffit beams and cable trays are overhead. A hose cabinet rests against
# an opaque pier. Window bars fit the actual room modules, not a guessed grid.
for j in range(7):
    y=-15.8+3.91*j
    box(-55.055,y,7.228,2.24,.165,.298,wx_coat)
for j in range(1,5):
    # Room axis = pi/2. Its corridor-facing wall is at x=-56.23.
    cy=-23.33+(j+.5)*(9.20+23.33)/5+.77
    for k in range(12):
        box(-56.115,cy-1.084+.197*k,z+1.077,.024,.022,1.591,wx_al)
    for dz in (1.095,1.81,2.647):
        box(-56.117,cy,z+dz,.032,2.266,.028,wx_al)
    # Mounted notice frames sit clear of door swings and the barred windows.
    x=-56.119
    y=cy-1.898
    box(x,y,z+1.212,.042,.804,1.186,wx_trim)
    build([(x+.024,y-.373,z+1.246),(x+.024,y+.373,z+1.246),
           (x+.024,y+.373,z+2.363),(x+.024,y-.373,z+2.363)],
          [(0,1,2,3)],'校园影像 · %02d'%(j+9),[(0,0),(1,0),(1,1),(0,1)])
ob=flush('为学西天井 · 首层水磨石与二层蓝色外廊')
ob['依据']='用户在全景78圈出的垂直侧翼。B216只见单独门牌，未推定具体房号。'
T=W
