"""Room kit from 空教室(1), 62, 64, 68, 71 and 78. Door swings are static."""
wx_rooms=[]
wx_stairs=[]
wx_lamps=[]
wx_passages=[]
wx_board='窗内 · 墨绿板'
# Subtle broad lamination and independent fine pores. The UVs run along
# the bench and fold around its front band, rather than along campus north.
wx_wood='为学 · 浅榉木桌椅'
wx_seat='为学 · 曲木椅背'
wx_band='为学 · 榉木压边'
wx_metal='为学 · 灰色粉末喷涂桌架'
wx_rim='为学 · 哑光灯盘'
wx_reflector='为学 · 格栅反光铝'
wx_tube_glass='为学 · 乳白荧光灯管'
for name,base,low,high,rough in [
        (wx_wood,'caba91','ad976f','e2d6b7',.48),
        (wx_seat,'bfa77a','98805b','d8c39a',.53),
        (wx_band,'92774e','725735','b9996a',.57)]:
    shader=mat(name,base,rough)
    uv=node('TexCoord',-1280,250).outputs['UV']
    scale=node('VectorMath',-1070,250);scale.operation='MULTIPLY'
    scale.inputs[1].default_value=(2.6,54.,1.)
    link(uv,scale.inputs[0])
    fibres=noise(scale.outputs[0],1.2,-838,280,3)
    pores=noise(scale.outputs[0],5.8,-833,-100,2)
    link(mult(ramp(fibres,low,high,-583,222,.245,.757),ramp(pores,'a69378','fff8ec',-583,-73),.29),shader.inputs[0])
    bump(shader,pores,.000115,.238)
    shader.inputs['Specular IOR Level'].default_value=.33
    shader.inputs['Coat Weight'].default_value=.067
    shader.inputs['Coat Roughness'].default_value=.395
for name,col,r,metal in [(wx_metal,'747979',.435,.31),(wx_rim,'d1d5cf',.47,.23),(wx_reflector,'b9c1c3',.256,.79)]:
    shader=mat(name,col,r,metal)
    speck=noise(node('TexCoord',-1100,0).outputs['Object'],340,-850,0,2)
    bump(shader,speck,.000081,.211)
shader=mat(wx_tube_glass,'e4eae8',.39)
shader.inputs['Emission Color'].default_value=(.845,.94,1.,1.)
shader.inputs['Emission Strength'].default_value=2.35
wx_trim='窗内 · 隐框'
wx_chalk='白漆'
wx_fixture='顶灯'
wx_floor_mat='为学 | 天然石地坪'
wx_tube='为学 · 旧线槽'
wx_steel='拉丝不锈钢'
wx_frame_dark='窗内 · 压条'
wx_cream='窗内 · 暖灰墙裙'
wx_sign='为学 · 通道门牌'
wx_pane='为学 · 窗下磨砂玻璃'
wx_circuit=s.objects['HHUC · 环境控制']
# Most classrooms share a single circuit. Selectively leave rooms unlit
# after hours, while retaining the landing and corridor lights.
def wx_lamp(x,y,z,width,depth,power,label,night=.82,day=1.):
    lamp=bpy.data.lights.new('为学室内 · '+label,'AREA')
    lamp.shape='RECTANGLE'
    lamp.size=width
    lamp.size_y=depth
    lamp.energy=power
    lamp.color=(1.,.949,.865) if label!='格栅灯' else (.878,.945,1.)
    ob=bpy.data.objects.new(lamp.name,lamp)
    collection.objects.link(ob)
    ob.matrix_world=T@pose(x,y,z)
    ob['灯组']='为学楼 · '+label
    drv=lamp.driver_add('energy').driver
    time=drv.variables.new()
    time.name='h'
    time.targets[0].id=wx_circuit
    time.targets[0].data_path='["当地时间"]'
    drv.expression=f'{power:.2f}*({day:.3f}+({night-day:.3f})*min(1,max(0,abs(h-12)-5)))'
    wx_lamps.append(ob)

def wx_ceiling(x,y,h,length=1.24,detail=False):
    # Recessed reflector tray. Only the two cylindrical tubes emit.
    box(x,y,h-.051,length,.347,.05,wx_rim)
    box(x,y,h-.058,length-.024,.315,.008,wx_reflector)
    for sg in (-1,1):
        box(x,y+sg*.171,h-.102,length,.016,.069,wx_rim)
        box(x+sg*(length*.5-.009),y,h-.103,.018,.346,.068,wx_rim)
        u=y+sg*.079
        rod((x-length*.5+.039,u,h-.076),(x+length*.5-.039,u,h-.076),.0145,wx_tube_glass,12 if detail else 8)
        if detail:
            for k in (-1,1):box(x+k*(length*.5-.031),u,h-.094,.032,.041,.042,wx_rim)
    box(x,y,h-.105,length-.013,.012,.054,wx_reflector)
    for j in range(9):
        box(x+(j-4)*length*.104,y,h-.106,.006,.329,.025,wx_reflector)

def wx_door(x,rear=False):
    global T
    saved=T
    # The clear opening has a metal rebate, hinges and the old oval name
    # plate. Swing towards the adjacent wall; never close a route with a leaf.
    for sg in (-1,1):
        box(x+sg*.563,0,0,.057,.204,2.29,wx_base)
        box(x+sg*.536,-.085,.015,.018,.035,2.245,wx_al)
    box(x,0,2.24,1.153,.201,.061,wx_base)
    box(x,-.11,2.41,.363,.042,.124,wx_sign)
    box(x,-.133,2.449,.188,.009,.026,wx_chalk)
    box(x,0,.003,1.075,.22,.019,wx_base)
    sign=-1 if rear else 1
    T=saved@pose(x-sign*.506,.044,.025,sign*1.524)
    xx=sign*.522
    box(xx,0,0,1.04,.055,2.19,wx_blue)
    for z in (.26,1.04,1.93):cyl(0,0,z,.022,.135,wx_steel,8)
    for f in (-1,1):
        box(xx,f*.030,1.815,.211,.011,.082,wx_al)
        box(.928*sign,f*.041,.87,.058,.032,.207,'老铜')
        box(.879*sign,f*.088,1.012,.171,.038,.032,'老铜')
    T=saved

def wx_sliding_window(x,w,y,sill,head,etched):
    # Aluminium double track. Glass sits inside each rebate, with a rubber
    # gasket and the two meeting rails offset in depth, not a flat sheet.
    frame(x,y,sill,w,head-sill,.043,.117,wx_al)
    box(x,y,sill-.025,w+.084,.25,.036,wx_base)
    low=sill+.452 if etched else sill+.044
    high=head-.342
    if etched:
        box(x,y+.012,sill+.045,w-.089,.009,.382,wx_pane)
        box(x,y,sill+.428,w-.069,.101,.047,wx_al)
    box(x,y,high,w-.065,.103,.041,wx_al)
    for sg in (-1,1):
        u=x+sg*(w-.084)*.25
        yy=y+sg*.022
        width=w*.5-.023
        frame(u,yy,low,width,high-low,.027,.036,wx_al)
        frame(u,yy-.002,low+.023,width-.047,high-low-.047,.008,.024,wx_frame_dark)
        box(u,yy,low+.03,width-.061,.008,high-low-.064,wx_glass)
        box(u,y,high+.037,w*.5-.071,.008,head-high-.082,wx_glass)
        box(u-sg*(width/2-.032),yy-.024,low+.163,.016,.012,.101,wx_frame_dark)
    box(x,y,high+.025,.043,.091,head-high-.059,wx_al)
    for d in (-.047,0,.047):box(x,y+d,low-.005,w-.06,.011,.017,wx_al)

def wx_partition(length,h,label):
    south=label.startswith('南院') and ' 1F-' in label
    north=label.startswith('北楼') and ' 1F-' in label
    doors=[1.32]
    if length>=7.12:doors.append(length-1.27)
    openings=[(x-.56,x+.56,0,2.265) for x in doors]
    middle=length/2
    width=min(2.32,length-4.12 if len(doors)>1 else length-2.92)
    if len(doors)==1:middle+=.77
    if width>.7:openings.append((middle-width/2,middle+width/2,1.04,2.71))
    wx_wall(0,length,0,0,h,wx_coat,openings,.165)
    if south:
        wx_wall(0,length,-.089,.001,.134,wx_base,openings,.018)
    else:wx_wall(0,length,-.097,.012,1.065,wx_skirt,openings,.033)
    wx_wall(0,length,.091,.015,.128,wx_base,openings,.022)
    for j,x in enumerate(doors):wx_door(x,j>0)
    if width>.7:
        if north or south:
            wx_sliding_window(middle,width,0,1.04,2.71,north)
            if south:
                for j in range(17):
                    box(middle+(j-8)*(width-.088)/16,-.091,1.058,.019,.027,1.632,wx_trim)
                for z in (1.062,1.917,2.652):box(middle,-.091,z,width,.038,.035,wx_trim)
        else:
            frame(middle,0,1.039,width,1.674,.049,.135,wx_al)
            box(middle,0,1.026,width+.064,.232,.037,wx_base)
            box(middle,0,1.069,width-.079,.019,.431,wx_pane)
            for z in (1.495,2.303):box(middle,0,z,width,.079,.039,wx_al)
            for j in (-1,1):box(middle+j*width/4,0,1.532,width*.5-.039,.014,1.132,wx_glass)
            box(middle,0,1.508,.043,.07,1.176,wx_al)
    if label=='北楼中段 1F-01':
        # Return the wainscot continuously around the exposed corner.
        box(-.035,2.797,.008,.024,5.796,1.057,wx_skirt)
        box(-.035,2.797,1.065,.026,5.796,.014,wx_base)

def wx_row(x,y,z,width,seats,detail):
    # Fixed, folding plywood seats with separate back, under-desk book rack
    # and the shared metal shoe visible at both ends of every bench.
    def board(u,v,t,w,d,h,material):
        first=len(uvs)
        box(u,v,t,w,d,h,material)
        # Use metres of grain in the long direction on the top and front.
        for face in range(6):
            for k,idx in enumerate(faces[face-6]):
                a,b,c=T.inverted()@Vector(verts[idx])
                uvs[first+face*4+k]=(b+.149*x,(a if face<2 else c)+.27*y)
    board(x,y,z+.741,.385,width,.032,wx_wood)
    for sg in (-1,1):board(x+sg*.193,y,z+.741,.004,width,.031,wx_band)
    if detail:
        box(x-.125,y,z+.712,.072,width-.07,.027,wx_metal)
        for sg in (-1,1):
            box(x,y+sg*(width/2-.002),z+.741,.384,.005,.032,wx_band)
        for n in range(6):box(x-.095+.037*n,y,z+.58,.008,width-.096,.009,wx_metal)
    box(x-.114,y,z+.537,.031,width-.061,.191,wx_seat)
    if not detail:box(x+.01,y,z+.578,.265,width-.088,.021,wx_metal)
    box(x+.18,y,z+.263,.075,width-.08,.067,wx_trim)
    for sg in (-1,1):
        v=y+sg*(width/2-.079)
        box(x+.138,v,z+.005,.583,.082,.042,wx_trim)
        box(x,v,z+.037,.064,.057,.691,wx_metal)
        # The return leg stops under the hinge beam, below the seat board.
        box(x+.369,v,z+.035,.059,.048,.361,wx_metal)
        box(x,v,z+.711,.148,.069,.032,wx_metal)
        if detail:
            box(x-.018,v,z+.564,.277,.02,.021,wx_metal)
            for u in (-.101,.366):
                cyl(x+u,v,z+.043,.012,.009,wx_steel,8)
        box(x+.178,v,z+.285,.397,.056,.062,wx_trim)
    box(x+.365,y,z+.379,.058,width-.077,.046,wx_metal)
    for j in range(seats):
        v=y+width*((j+.5)/seats-.5)
        seat=width/seats-.033
        box(x+.35,v,z+.426,.355,seat,.039,wx_seat)
        board(x+.541,v,z+.534,.03,seat,.276,wx_seat)
        board(x+.541,v,z+.808,.031,seat,.004,wx_band)
        if detail:
            for sg in (-1,1):
                q=v+sg*seat*.374
                rod((x+.523,q,z+.599),(x+.56,q,z+.599),.009,wx_steel,10)
                rod((x+.523,q,z+.712),(x+.56,q,z+.712),.009,wx_steel,10)
                rod((x+.363,q-.017,z+.433),(x+.363,q+.017,z+.433),.026,wx_frame_dark,12)
                box(x+.53,v+sg*seat*.492,z+.539,.021,.009,.268,wx_band)
        box(x+.509,v,z+.494,.048,seat*.83,.048,wx_trim)
        for sg in (-1,1):
            q=v+sg*seat*.375
            box(x+.52,q,z+.394,.027,.023,.329,wx_metal)
            box(x+.44,q,z+.392,.168,.026,.034,wx_metal)

def wx_teaching(length,depth,h,tier,rear_aisle=False):
    y=depth*.50
    spread=min(4.42,depth-1.54)
    # Four sliding board panels, tracks, chalk rail and a roller screen.
    box(.126,y,.976,.118,spread,1.693,wx_trim)
    for i in (-1,1):
        for j in (0,1):
            box(.193,y+i*spread*.25,1.02+j*.80,.042,spread*.5-.052,.769,wx_board)
    for z in (.952,1.802,2.65):
        box(.186,y,z,.124,spread+.053,.038,wx_al)
    box(.229,y,.928,.216,spread+.085,.037,wx_al)
    for j in range(4):box(.304,y-.87+j*.133,.971,.014,.083,.015,wx_chalk)
    box(.226,y-spread*.24,2.714,.17,spread*.54,.116,wx_chalk)
    if len(wx_rooms)%3==0:
        box(.277,y-spread*.24,1.233,.013,spread*.51,1.484,wx_chalk)
        box(.276,y-spread*.24,1.221,.039,spread*.516,.036,wx_base)
    box(.816,y,.009,1.45,spread+.228,.115,wx_base)
    box(.823,y,.121,1.455,spread+.24,.026,wx_floor_mat)
    box(1.04,y-.14,.147,.619,1.32,.846,wx_frame_dark)
    box(1.049,y-.14,.973,.725,1.415,.053,wx_wood)
    box(1.37,y-.14,.31,.042,1.238,.52,wx_seat)
    box(.98,y-.39,1.036,.066,.457,.264,wx_trim)
    box(.98,y-.39,1.034,.224,.233,.038,wx_trim)
    box(length*.41,y,h-.452,.411,.288,.122,wx_chalk)
    rod((length*.41,y,h-.34),(length*.41,y,h),.024,wx_trim,8)
    rod((length*.41-.216,y+.068,h-.39),(length*.41-.173,y+.068,h-.39),.049,wx_trim,12)
    rows=max(2,int((length-2.86)/.92))
    # Keep the rear landing clear of the inward-opening corridor door.
    pitch=min(1.04,(length-(3.84 if rear_aisle else 2.76))/rows)
    blocks=3 if depth>=7.2 else 2
    width=(depth-1.35-(blocks-1)*.69)/blocks
    seats=max(2,round(width/.549))
    for j in range(rows):
        x=2.23+j*pitch
        z=min(j//2,4)*.105 if tier else .002
        if tier and z>0:box(x+.183,y,.001,pitch-.002,depth-1.25,z,wx_floor_mat)
        for k in range(blocks):
            yy=y+(k-(blocks-1)*.5)*(width+.69)
            wx_row(x,yy,z,width-.025,seats,rear_aisle)
    return rows*blocks*seats

def wx_office(length,depth):
    # Smaller rooms seen along the transverse galleries have only one door.
    for j in range(max(1,int((length-1.1)/1.78))):
        x=1.13+j*1.78
        y=depth-1.15
        box(x,y,.736,1.451,.702,.045,wx_wood)
        for sg in (-1,1):box(x+sg*.66,y,.021,.057,.635,.715,wx_frame_dark)
        box(x,y+.134,.82,.525,.061,.339,wx_trim)
        box(x,y+.134,.783,.285,.19,.036,wx_trim)
        box(x,y-.17,.786,.417,.151,.016,wx_al)
        box(x,y-.656,.441,.468,.451,.077,wx_base)
        box(x,y-.88,.484,.445,.066,.395,wx_base)
        cyl(x,y-.63,.013,.04,.431,wx_trim,8)
        box(x,y-.63,.018,.428,.387,.042,wx_trim)
    box(length-.351,depth*.5,.01,.503,min(1.46,depth-1.4),1.923,wx_al)
    for off in (-.12,.12):box(length-.624,depth*.5+off,.83,.048,.023,.198,wx_trim)
    return 0

def wx_room(label,base,length,depth,h,kind='教室'):
    global T
    T=base
    wx_partition(length,h,label)
    for x in (.02,length-.02):
        box(x,depth/2,0,.092,depth,h,wx_coat)
        box(x,depth/2,0,.118,depth,.137,wx_base)
    if depth>3.1:
        for x in (.28,length-.28):
            # Small pleats gathered at the ends leave the windows open.
            for j in range(9):
                box(x+(j-4)*.046,depth-.127-.064*(j%2),.266,.049,.083,h-.43,'窗内 · 浅灰帘')
    # In the lecture frame the corridor door is on the observer's left,
    # looking away from the board. Rotate only the teaching furniture,
    # leaving both working door reveals and the exterior windows intact.
    if label=='西南阶梯 1F-01':
        T=base@pose(length,depth,0,pi)
    seats=wx_office(length,depth) if kind=='办公室' else wx_teaching(length,depth,h,kind=='阶梯教室',label=='西南阶梯 1F-01')
    T=base
    for j in range(1,int(length/.61)+1):
        box(.609*j,depth*.5,h-.013,.012,depth,.014,wx_al)
    for j in range(1,int(depth/.61)+1):
        box(length*.5,.609*j,h-.014,length,.012,.014,wx_al)
    for k in range(0 if label=='西南阶梯 1F-01' else max(1,round(length/3.45))):
        for f in ((.5,) if depth<4.45 else (.24,.76) if depth<6.8 else (.18,.50,.82)):
            wx_ceiling(length*(k+.5)/max(1,round(length/3.45)),depth*f,h)
    # P1032240 shows no active classroom lighting behind the dark north windows.
    daylight=0. if label.startswith(('北院西段','北院东段')) else 1.
    wx_lamp(length*.5,depth*.5,h-.136,min(length*.71,7.2),depth*.65,
            round(2.78*length*depth), '格栅灯', .97 if len(wx_rooms)%4==0 else .0,day=daylight)
    ob=flush('为学室内 · '+label+' · '+kind,.0027 if label=='西南阶梯 1F-01' else 0)
    ob['用途推定']=kind
    ob['模型座位']=seats
    local=inv@base
    def mark(x,y):return tuple(round(q,4) for q in local@Vector((x,y,0)))
    ob['门外点']=mark(1.32,-.68)
    ob['门内点']=mark(1.32,.52)
    ob['室内点']=mark(1.32 if label=='西南阶梯 1F-01' else 1.9,depth*.45)
    if length>=7.12:
        ob['后门外点']=mark(length-1.27,-.68)
        ob['后门内点']=mark(length-1.27,.43)
    wx_rooms.append(ob)
    T=W

def wx_stair(label,xf,height):
    global T
    T=xf
    # 18 or 20 risers split evenly, constant goings. The start and return
    # share a landing on the corridor side. Keep the stairwell open above.
    n=10 if height>3.45 else 9
    rise=height/(2*n)
    going=2.86/n
    box(1.7,.085,height-.181,3.46,.254,.181,wx_floor_mat)
    for j in range(n):
        for i in (0,1):
            y=.21+(j+.5)*going
            z=(j+1)*rise if i==0 else height-j*rise
            x=.865+1.666*i
            box(x,y,z-.212,1.572,going+.004,.211,wx_floor_mat)
            box(x,y-going*.5+.022,z-.002,1.515,.037,.006,wx_base)
            for sign in (-1,1):
                if label=='北楼西梯 1' and i==0:continue
                if j%2==0:
                    cyl(x+sign*.726,y,z-.021,.018,.974,wx_steel,8)
    box(1.69,3.807,height*.5-.193,3.326,1.48,.192,wx_floor_mat)
    for i in (0,1):
        x=.865+1.666*i
        a,b=(rise,height/2) if i==0 else (height,height/2+rise)
        for sign in (-1,1):
            if label=='北楼西梯 1' and i==0 and sign<0:continue
            xx=x+sign*.726
            for z,r in ((.939,.034),(.466,.017)):
                rod((xx,.21+going*.5,a+z),(xx,3.07-going*.5,b+z),r,wx_steel,10)
    for x in (0.,3.4):
        if x==3.4 and label=='商院北梯 1':continue
        box(x,2.32,0,.11,4.63,height,wx_coat)
        if x!=0 or label!='北楼西梯 1':box(x,2.32,.02,.137,4.63,.937,wx_skirt)
    if label=='商院北梯 1':
        # Inclined concrete soffits behind the two granite flights.
        for j in (0,1):
            x=.865+1.666*j
            za,zb=(0.,height/2) if j==0 else (height-rise,height/2-rise)
            pts=[(x+dx,y,z+t) for t in (-.198,.01)
                 for dx,y,z in [(-.782,.21,za),(.782,.21,za),(.782,3.07,zb),(-.782,3.07,zb)]]
            build(pts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],wx_coat)
        # The two right-hand bays look directly onto the twin flights.
        box(3.4,2.32,2.99,.11,4.63,height-2.99,wx_coat)
    if label!='商院北梯 1':box(1.7,4.58,0,3.4,.108,height,wx_coat)
    box(1.7,.036,2.81,3.4,.129,height-2.81,wx_coat)
    wx_lamp(1.68,3.73,height-.14,1.38,.48,46,'梯间灯',1.)
    ob=flush('为学楼梯 · '+label)
    ob['下层高差']=height
    ob['每跑踏步']=n
    ob['梯间坐标']=[f for row in inv@xf for f in row]
    wx_stairs.append(ob)
    wx_landing_art(height,label)
    T=W
