"""South elevation, from panorama 48 and the frontal close-ups of the inscription."""
component("survey_detail")
WG = W @ pose(-17.08, 162.71)
WG_NOTE = "全景 48、诗牌及花格正面。四面花格第一面透空，三幅画朝南。水字为三道贯通洞，收边及深度推定。"
WG_INK = "长廊 · 水字乌色金属收边"
WG_RED = "长廊 · 暗朱细边"
grain(WG_INK, "303032", "444445", .38, 6, .00013).inputs["Metallic"].default_value=.48
grain(WG_RED, "753b34", "9e594f", .52, 9, .00016)
group("96 | 水文化长廊 · 粉墙黛瓦、诗文与透空花格")
wg_left = "长廊 · 水字深槽、校训和四方原迹诗牌"
wg_right = "长廊 · 四面透空花格、三幅山水与端墙"
survey_remove(wg_left, WG, lambda m,x,y,z,w,d,h:
              (-4.281 < x < -2.001 and .199 < z < 3.044 and w < 1.15)
              or (m == wood or m.startswith("展板印刷 · ink")) and -2.1 < x < 2.13 and y < .01)
survey_remove(wg_right, WG, lambda m,x,y,z,w,d,h:
              y < -.64 or (2.74 < x < 10.59 and (m == black or m.startswith("展板印刷 · painting"))))
T = WG
# A narrow reveal follows both sides of each stroke. Build continuous strips,
# without the previous dark backplate and its coincident internal faces.
def wg_ribbon(a, b, material):
    n = len(a)
    build(a+b, [(i,i+1,n+i+1,n+i) for i in range(n-1)], material)


def wg_profile(t):
    # Ends slightly wider than the throat with a rounded turn just above mid-height.
    if t <= .625:
        return .34+.471*(1+cos(pi*t/.625))*.5
    return .34+.565*(1-sqrt(max(0,1-((t-.625)/.259)**2)))


wg_centre = -3.141
for k in (-1,1):
    def wg_edge(f, y):
        return [(wg_centre+k*f(i/64), y, .209+2.836*i/64) for i in range(65)]
    wg_limits = (lambda t:.084, lambda t:wg_profile(t)-.085, lambda t:wg_profile(t)+.085, lambda t:1.137)
    for i in (0,2):
        a, b = wg_limits[i:i+2]
        wg_ribbon(wg_edge(a,.003), wg_edge(b,.003), wal)
        wg_ribbon(wg_edge(b,.355), wg_edge(a,.355), wal)
        for f in (a,b):
            wg_ribbon(wg_edge(f,.003),wg_edge(f,.355),WG_INK if f != wg_limits[-1] else wal)
        for t in (0,1):
            z = .209+2.836*t
            build([(wg_centre+k*f(t),y,z) for f,y in ((a,.003),(b,.003),(b,.355),(a,.355))],
                  [(0,1,2,3)],wal)
    for i in (0,1,2):
        f = wg_limits[i]
        lip = lambda t:f(t)+(-.017 if i==1 else .017)
        wg_ribbon(wg_edge(f,-.001), wg_edge(lip,-.001), WG_INK)
        wg_ribbon(wg_edge(f,-.001), wg_edge(f,.009), WG_INK)
    # Top of each curling opening, as seen against the backing facade.
    x_end = wg_centre+k*wg_profile(1)
    box(x_end,.178,2.716,.171,.351,.329,wal)
    box(x_end,.177,2.705,.198,.358,.013,WG_INK)
box(wg_centre,.179,3.033,.201,.357,.014,WG_INK)
for i,(x,z,w,h) in enumerate(((-1.407,.617,.985,1.432),(.022,1.735,1.306,.684),
                              (.022,.343,1.331,.736),(1.496,.615,.976,1.438))):
    box(x,-.007,z,w,.022,h,WG_RED)
    plane(x,-.019,z+.009,w-.018,h-.018,"展板印刷 · ink"+str(i))
    frame(x,-.019,z,w,h,.012,.009,WG_RED)
    for a in (-1,1):
        for b in (-1,1):
            u, v = x+a*(w/2-.015), z+h/2+b*(h/2-.015)
            rod((u,-.022,v),(u,-.026,v),.006,brass,8)
survey_batch("长廊 · 三道贯通水纹与嵌装诗牌",WG_NOTE)
# Original dark, openwork ice-crack lattice. Narrow flat bars, not round pipes.
def wg_bar(a, b, y=.127, width=.023):
    dx, dz = b[0]-a[0], b[1]-a[1]
    r = width/(2*hypot(dx,dz))
    pts = [(x+sign*dz*r, v, z-sign*dx*r) for v in (y-.019,y+.019)
           for (x,z),sign in ((a,-1),(a,1),(b,1),(b,-1))]
    build(pts,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],black)


for j in range(4):
    x = 2.939+1.867*(j+.5)
    frame(x,.131,.497,1.519,2.466,.037,.057,black)
    frame(x,.123,.779,.889,1.899,.029,.052,black)
    for k in (-1,1):
        for y1,y2,sideways,n in ((.497,2.963,True,11), (x-.4445,x+.4445,False,5)):
            def wg_pt(f, outer):
                v = y1+(y2-y1)*f
                if sideways:
                    return (x+k*(.742 if outer else .444),v if outer else .779+f*1.899)
                return (v,1.73+k*(1.217 if outer else .944))
            for i in range(n):
                a,b = wg_pt(i/n, i%2),wg_pt((i+1)/n, (i+1)%2)
                wg_bar(a,b)
                if (i+j)%3 == 0:
                    mid = tuple((u+v)*.5 for u,v in zip(a,b))
                    wg_bar(mid,wg_pt((i+.93)/n, i%2))
        for t in (-1,1):
            wg_bar((x+k*.743,1.73+t*1.217),(x+k*.444,1.73+t*.944))
    if j:
        box(x,.121,.808,.852,.031,1.842,black)
        frame(x,.104,.798,.874,1.862,.017,.029,black)
        plane(x,.103,.822,.824,1.814,"展板印刷 · painting"+str(j-1))
survey_batch("长廊 · 冰裂纹扁铁花格和三面夹画框", WG_NOTE, .0013)
# Stand-off visible in the end-wall profile is only a few millimetres.
for ch_wg in "水文化长廊":
    let_wg = s.objects[ch_wg+" · 立体字 "+ch_wg]
    assert let_wg.users_collection[0].name.startswith("96 ")
    for v in let_wg.data.vertices:
        v.co.z *= .016/.042
    let_wg.data.update()
    let_wg["厚度"] = .016
    let_wg.location += W.to_3x3() @ Vector((0,.006,0))
T = W
