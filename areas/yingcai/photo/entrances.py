"""Entrances from panoramas 93/94. The left leaf is open towards the court."""
def yingcai_entrances():
    global T, collection
    saved = T, collection
    origin = W @ pose(95.85, -9.925)
    T = origin @ pose(-18.75, -1.72, 0, -pi/2)
    collection = s.objects['三折绿玻璃 · 西门金字与不锈钢横档'].users_collection[0]
    glass = '英才 | 门厅净玻'
    # Apply optics only after the automatic shallow room pass. These are full
    # depth openings with an actual floor, ceiling and exit on the other side.
    window_optics(M[glass], film=((.845,.92,.912), .048, .086, 0.))
    for i in range(10,14):
        key = '英才 | 玻璃%d · V6' % i
        if key in M:
            window_optics(M[key], film=((.22,.598,.432), .071, .32, 0.))
    pier, rail, blue = '英才 · 红石门套', '英才 · 缎面不锈钢', '英才 · 群青防撞贴'
    granite, lip, carpet = '英才 · 灰麻踏步', '英才 · 麻面防滑槽', '英才 · 门前红毡'
    brass, ink, pale = '英才 · 拉丝院牌', '英才 · 院名黑漆', '英才 · 白色丝印'
    grain(pier, '844e41', 'ae7561', .45, 15, .00034)
    grain(granite, '998f83', 'c7beb2', .67, 41, .0011)
    grain(lip, '625950', '8c8175', .83, 88, .0007)
    grain(carpet, '971824', 'd52633', .92, 64, .00087)
    for key, colour, rough, metal in (
        (rail,'acaba3',.30,.78), (blue,'145595',.41,.04), (brass,'c8b68e',.36,.72),
        (ink,'242023',.51,.11), (pale,'e2e6db',.44,.06)):
        mat(key, colour, rough, metal)

    # The four tread tops end exactly at the existing 540 mm lobby datum.
    rise = (.54-.083)/4
    for i in range(4):
        edge, top = -3.7525+i*.356, .083+(i+1)*rise
        end = edge+.356 if i<3 else -.001
        box(0, (edge+end)/2, .073, 13.193, end-edge, top-.073, granite)
        for offset in (.042,.064,.086):
            box(0, edge+offset, top, 13.161, .009, .0018, lip)
        for j in range(-5,6):
            box(j*1.1, (edge+end)/2, top, .006, end-edge, .001, lip)
            box(j*1.1, edge-.0007, top-rise, .006, .0014, rise, lip)
    for y in (-1.78,-.88):
        box(0, y, .54, 13.183, .007, .001, lip)
    for sign in (-1,1):
        box(sign*1.859, -.344, .542, .018, 1.18, .009, ink)
    box(0, -.344, .541, 3.698, 1.18, .012, carpet)
    steps = flush('英才西门 · 四级灰麻石踏步与红地毡', .0025)
    steps['踏步顶标高'] = [.083+(i+1)*rise for i in range(4)]
    steps['参考'] = '全景93正面、DJI_0375。室内外总高差沿用门厅及广场标高。'

    def pane(a, b, y, low, high):
        build([(a,y,low),(b,y,low),(b,y,high),(a,y,high)], [(0,1,2,3)], glass)

    # Joint between the colonnade, deep red reveals and the soffit.
    for x in (-6.17,-2.074,2.074,6.17):
        box(x,.884,.54,.366,1.56,2.698,pier)
        for side in (-1,1):
            box(x+side*.17,.099,.55,.007,.013,2.65,ink)
    box(0,.344,3.04,12.68,.704,.196,pier)
    box(0,1.289,3.226,12.67,1.55,.135,'檐底 | 灰泥')
    for x in (-4.12,4.12):
        frame(x,.373,.542,3.745,2.504,.066,.12,rail)
        for sign in (-1,1):
            a,b = sorted((x+sign*.006,x+sign*1.816))
            pane(a,b,.37,.604,2.989)
        box(x,.366,.604,.012,.016,2.385,seal)
        box(x,.358,1.458,3.63,.005,.116,blue)
        box(x,.306,.548,3.725,.071,.088,rail)
    frame(0,.361,.541,3.795,2.507,.078,.176,rail)
    pane(-1.82,1.82,.389,2.738,2.978)
    box(0,.316,2.528,3.675,.213,.209,rail)
    box(0,.323,2.509,3.592,.117,.021,seal)
    # Open left half, stacked sliding leaf and fixed right light. The lobby
    # remains visible from the street and the opening is clear to walk through.
    for a,b,y in [(0,.915,.316),(.922,1.816,.316),(.035,1.806,.422)]:
        pane(a,b,y,.616,2.512)
        for z in (.551,2.463):
            box((a+b)/2,y,z,b-a,.059,.063,rail)
    for x in (.009,.92,1.811):
        box(x,.323,.611,.019,.043,1.86,rail)
    box(.911,.305,1.458,1.802,.006,.116,blue)
    for x in (.83,1.01):
        for z in (.884,1.802):
            rod((x,.31,z),(x,.213,z),.014,rail,10)
        cyl(x,.213,.815,.018,1.063,rail,14)
    diffuser = '英才 · 门檐格栅灯'
    light = mat(diffuser,'d6d2c5',.55)
    light.inputs['Emission Color'].default_value = (1,.893,.744,1)
    driver = light.inputs['Emission Strength'].driver_add('default_value').driver
    hour = driver.variables.new()
    hour.name = 'h'
    hour.type = 'SINGLE_PROP'
    hour.targets[0].id = s.objects['HHUC · 环境控制']
    hour.targets[0].data_path = '["当地时间"]'
    driver.expression = '1.8*min(1,max(0,abs(h-12)-5.5))'
    for x in (-4.12,0,4.12):
        box(x,-.522,3.211,.51,.31,.025,rail)
        for i in range(-3,4):
            box(x+.065*i,-.522,3.203,.047,.264,.011,diffuser)
    # The monitoring notice and the college plaque remain. Each one
    # has a separate backing, independent of the glass safety strip.
    for x,y,z,w,h in [(2.074,.081,1.796,.288,.176),(.404,.293,1.791,.51,.359)]:
        box(x,y,z,w,.02,h,blue)
        frame(x,y-.012,z+.012,w-.024,h-.024,.006,.005,pale)
    # Seen from the lobby, the inside of each reveal and the face
    # behind each vase are light stone. Red trim stays on the street side.
    for side in (-1,1):
        box(side*2.074,1.673,.544,.370,.018,2.691,'窗内 · 灰白粉刷')
        box(side*1.884,1.049,.544,.014,1.244,2.691,'窗内 · 灰白粉刷')
    doors = flush('英才西门 · 固定侧窗、半开玻璃门与防撞条',.0023)
    doors['净开口'] = 1.806
    doors['参考'] = '英才楼入口1，左开口通天井，两侧固定大玻璃各一道中缝。'

    title = '河海大学机电工程学院'
    box(-2.074,.071,.885,.342,.063,2.132,brass)
    frame(-2.074,.037,.904,.318,2.093,.007,.008,ink)
    for x in (-2.206,-1.942):
        for z in (.925,2.978):
            rod((x,.027,z),(x,.04,z),.007,rail,8)
    # Use the packed typeface and store actual contours, including counters.
    cu = bpy.data.curves.new('机电竖匾排版','FONT')
    cu.font = next(f for f in bpy.data.fonts if f.name.startswith('SimHei'))
    cu.body = '\n'.join(title)
    cu.align_x, cu.space_line = 'CENTER', 1.06
    cu.resolution_u, cu.extrude = 5, .018
    temp = bpy.data.objects.new('竖匾排版',cu)
    collection.objects.link(temp)
    dg = bpy.context.evaluated_depsgraph_get()
    mesh = bpy.data.meshes.new_from_object(temp.evaluated_get(dg),depsgraph=dg)
    v = np.array([tuple(q.co) for q in mesh.vertices])
    v = (v-v.min(0))/np.ptp(v,axis=0)-.5
    build([(-2.074+x*.197,.039-(d+.5)*.006,1.948+y*1.982) for x,y,d in v],
          [tuple(f.vertices) for f in mesh.polygons],ink)
    bpy.data.objects.remove(temp,do_unlink=True)
    bpy.data.curves.remove(cu)
    bpy.data.meshes.remove(mesh)
    board = flush('英才西门 · '+title)
    board['题字'] = title
    board['依据'] = '全景93，左柱竖匾。字形按项目内嵌黑体排印。'

    # North portal: separate dark recess and three signs on the right jamb.
    collection = s.objects['广场北门 · 独立挑窗与凹入门洞'].users_collection[0]
    T = origin @ pose(46.66-(46.66-.04)/12,15.51,0,pi)
    box(0,3.016,.418,4.29,6.032,.111,'内厅 | 磨光花岗岩')
    box(0,3.24,3.188,4.29,5.48,.065,'窗内 · 顶棚')
    for side in (-1,1):
        box(2.101*side,3.2,.529,.071,5.61,2.659,'窗内 · 灰白粉刷')
    # The inner end opens directly to the main passage.
    for sign in (-1,1):
        box(sign*1.648,6.04,.529,.866,.119,2.66,'窗内 · 暖灰墙裙')
    for z,mat_id,h in ((2.483,ink,.32),(2.127,blue,.323),(1.816,blue,.235)):
        box(2.204,-.046,z,.462,.065,h,mat_id)
        frame(2.204,-.081,z+.018,.426,h-.036,.006,.006,pale)
    flush('英才北门 · 退入门斗与三块标牌', .003)
    T, collection = saved


yingcai_entrances()
