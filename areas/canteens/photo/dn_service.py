"""Haiyuan service elevations, referenced to the 7–9 window group and the 4.976 m grid."""
import json

DN_BAY=4.976
DN_WINDOW=(DN_BAY-.56)/3
DN_BOARD="食堂 · 桌贴蓝"
DN_QUEUE="食堂 · 排队贴"


def dn_box_art(x,y,z,w,h,key,row):
    # Rolled aluminium return and a recessed, backlit print. Dimensions in metres.
    box(x,y+.038,z,w,.076,h,steel0)
    dn_print(T,x,y-.002,z+.012,w-.024,h-.024,key,row)


def dn_queue(x,y,z,blue=False):
    box(x,y,z+.001,.557,.112,.002,DN_BOARD if blue else DN_QUEUE)
    for sign in (-1,1):
        box(x+.232*sign,y,z+.003,.026,.068,.001,dn_top)


def dn_pan(x,y,z,colour):
    box(x,y,z,.383,.456,.073,steel)
    box(x,y,z+.073,.338,.415,.005,colour)
    for side in (-1,1):
        box(x+side*.184,y,z+.069,.023,.47,.013,alu)


def dn_pass(x,level,number):
    # The opening for passing plates sits below the moving glass, not behind a solid pane.
    box(x,3.52,1.39,DN_WINDOW-.044,.013,.84,dn_glass)
    box(x,3.516,1.368,DN_WINDOW,.047,.034,alu)
    box(x,3.5,1.971,DN_WINDOW,.062,.041,metal)
    box(x,3.503,2.227,DN_WINDOW,.047,.049,steel)
    for i in (-1,0,1):
        dn_pan(x+i*.412,3.718,.928,(ochre,slate,rwood,dark)[(number+i)%4])
    for k in (-1,1):
        u=x+k*.32
        box(u,3.418,1.792,.045,.154,.188,steel0)
        dn_screen(u,3.332,1.646,.245)
    box(x,3.449,1.949,.378,.038,.128,DN_BOARD)
    if level:
        rod((x+.133,3.429,2.014),(x+.133,3.407,2.014),.069,DN_QUEUE,24)
    else:
        box(x+.133,3.418,1.948,.122,.024,.132,DN_QUEUE)
    dn_label(str(number),T@pose(x+.133,3.403,2.014),.045 if number<10 else .084,.076,dn_top,.002)


def dn_front_lights():
    # Move whole fittings, including the arms, clear of the new pier line.
    for x in (-9.97,-4.982,0,4.982,9.97):
        cyl(x,1.708,3.379,.024,.641,dark,12)
        for a in np.linspace(.11,pi+.11,3,endpoint=False):
            ends=[(x+k*.519*cos(a),1.708+k*.519*sin(a),3.38-k*.126) for k in (-1,1)]
            rod(*ends,.013,dark,9)
            for end in ends:
                globe(*end,.076,metal)


def dn_prep(x,j):
    # Recessed service side seen behind the glass. Leave the pass unobstructed.
    box(x,5.192,.041,4.39,.298,.845,steel0)
    box(x,5.037,.886,4.391,.583,.048,steel)
    box(x,5.288,1.47,4.395,.102,.042,metal)
    for n in range(3):
        a=x+(n-1)*1.35
        if (j+n)%3==0:
            box(a,4.985,.934,.755,.472,.927,steel)
            box(a,4.738,1.076,.632,.028,.632,slate)
            for u in (-.313,.313):
                cyl(a+u,4.706,1.294,.012,.286,steel,10)
        else:
            for h in (.934,1.514):
                for u in (-.323,0,.323):
                    if h>1 and n==1:continue
                    for m in range(3+((j+n)%3)):
                        base=h+.034*m
                        rod((a+u,5.073,base),(a+u,5.073,base+.056),.087,fl,14,.123)
    for k in (-1,1):
        a=x+k*1.297
        cyl(a,4.183,.928,.132,.227,steel,18)
        cyl(a,4.183,1.155,.141,.018,metal,18)
        cyl(a,4.183,1.173,.027,.029,dark,10)


def dn_service_bay(x,level,j):
    # Windows 7,8,9 share a single sign upstairs, with separate lightboxes downstairs.
    dn_prep(x,j)
    w=3*DN_WINDOW
    box(x,3.91,0,w,1.376,.851,fl)
    box(x,3.807,.851,w,1.527,.077,steel)
    for t in (1,2,3):
        box(x,3.22,t*.213,w,.004,.003,dn_strip)
    for t in range(-7,8):
        box(x+t*.302,3.22,0,.003,.004,.851,dn_strip)
    for t in range(4):
        box(x+(t-1.5)*DN_WINDOW,3.512,.928,.041,.082,1.825,steel)
    for t in range(3):
        dn_pass(x+(t-1)*DN_WINDOW,level,3*j+t+1)
    box(x,4.765,1.994,w,.72,.485,alu)
    box(x,4.41,1.965,w,.036,.03,dark)
    box(x,3.642,2.722,w,.844,1.389,dn_paint)
    box(x,3.224,2.308 if not level else 2.714,w-.06,.044,.559,alu)
    box(x,3.272,2.675,w,.214,.047,steel)
    box(x,3.272,2.661,w-.129,.072,.014,lamp10)
    if level:
        # Leave the unreadable rightmost fascia unlettered.
        if j<3:
            dn_box_art(x,3.13,2.714,w,.581,"fascias",(0,0,1)[j])
        elif j<5:
            dn_box_art(x,3.13,2.714,w,.581,"upper",j-2)
        else:
            box(x,3.173,2.714,w,.086,.581,"海苑 · 门头包边")
        for k in (-1,1):
            a=x+1.022*k
            box(a,3.405,2.583,.064,.115,.145,steel)
            dn_screen(a,3.383,2.191,.79)
    else:
        designs=((4,2,5),(2,4,5),(2,0,None),(4,3,3),(5,2,4),(2,5,4))
        for i,art in enumerate(designs[j]):
            key,row=("haiyuan",3) if art is None else ("lightboxes",art)
            dn_box_art(x+(i-1)*DN_WINDOW,3.13,2.308,DN_WINDOW,.576,key,row)
        box(x,3.279,3.12,.095,.338,.241,steel0)
        dn_screen(x,3.066,3.027,.746)
    for k in (-1,1):
        a=x+k*DN_WINDOW*.5
        box(a,1.485 if level else 1.72,.0005,.021,3.245 if level else 2.775,.0017,dn_gold)
        if level:
            for n in range(17):
                box(a,-.092+n*.188,.0022,.022,.061,.001,dark)


def dn_milk_bar():
    """West return in the first-floor entrance panorama, between the wall and the mint tables."""
    global T
    T=DN_S@pose(-16.158,-.313,DN_SZ[0],pi/2)
    box(0,1.795,0,4.65,.083,3.926,fl)
    for j in range(1,16):
        box(-2.325+j*.29,1.749,0,.004,.009,3.918,dn_strip)
    for j in range(1,13):
        box(0,1.749,j*.294,4.648,.009,.004,dn_strip)
    for k in (-1,1):
        box(k*2.264,.858,0,.13,1.842,3.926,alu)
    box(0,.81,2.767,4.611,1.841,.277,steel)
    dn_box_art(0,-.192,2.743,4.657,.529,"fascias",4)
    for u in (-1.18,0,1.18):
        box(u,.527,2.746,.692,.075,.024,lamp10)
    # Refrigerated cabinet, double door with recessed shelves, metal mullion and gaskets.
    box(-1.49,.475,0,1.371,.74,.147,steel0)
    box(-1.49,.837,.147,1.371,.046,1.754,dn_top)
    box(-1.49,.475,1.883,1.371,.74,.155,"海苑 · 门头包边")
    for j in range(6):
        h=.164+.285*j
        box(-1.49,.471,h,1.329,.663,.027,dn_top)
        for i in range(12):
            a=-2.076+i*.106
            hue=(dn_gold,DN_BOARD,dn_green,DN_QUEUE)[(j+i//4)%4]
            if j in (2,4):
                cyl(a,.256,h+.027,.043,.153,fl,10)
                cyl(a,.256,h+.076,.044,.075,hue,10)
                cyl(a,.256,h+.18,.029,.027,hue,10)
            else:
                box(a,.256,h+.027,.094,.118,.186,fl)
                box(a,.194,h+.056,.089,.008,.066,hue)
                box(a,.253,h+.213,.093,.114,.024,hue)
        box(-1.49,.144,h+.03,1.327,.015,.021,dn_gold)
    for u in (-2.15,-.83):
        box(u,.465,.147,.049,.746,1.736,metal)
    band(-1.49,.117,.147,1.31,1.736,2,steel,dn_glass,0,.046,.027)
    for u in (-1.55,-1.43):
        cyl(u,.058,.803,.014,.401,steel)
    # Glass-fronted pastry case, till and hanging menu.
    box(.692,.436,0,2.98,.842,.749,dn_top)
    box(.692,.43,.749,2.994,.887,.048,wood)
    for h in (.813,1.074):
        box(.154,.374,h,1.849,.572,.019,steel)
        for j in range(7):
            cyl(-.59+.247*j,.267,h+.02,.093,.078,dn_gold if j%3 else rwood,12)
    band(.154,.052,.8,1.89,.584,2,steel0,dn_glass,0,.044,.024)
    box(.154,.367,1.384,1.9,.671,.035,steel0)
    dn_screen(1.54,.213,.806,.456)
    for u in (1.014,1.748):
        cyl(u,.099,2.382,.008,.384,steel)
    dn_box_art(1.381,.066,1.987,1.058,.417,"heyuan",2)


def dn_third_counter():
    """The third-floor panorama shows two screens flanking a single serving counter."""
    box(0,3.84,0,4.426,1.291,.873,dn_top)
    box(0,3.183,0,4.431,.065,.103,wood)
    for i in range(-7,8):
        box(i*.295,3.189,.103,.007,.016,.77,dn_strip)
    box(0,3.83,.873,4.535,1.521,.066,wood)
    band(0,3.592,1.427,4.433,1.645,3,steel,dn_glass,.512,.07,.042)
    for i in range(4):
        box((i-1.5)*1.478,3.575,.933,.041,.066,.502,steel)
    box(0,3.685,3.057,4.456,.69,1.067,dn_top)
    for k in (-1,1):
        u=1.43*k
        box(u,3.343,3.053,.108,.31,.381,steel0)
        dn_screen(u,3.127,2.737,1.131)
        # Blue monitor glass. The live video and its occupants aren't reproduced.
        box(u,3.072,2.774,1.062,.013,.567,inkblue)
        box(8.863*k,3.638,0,12.196,.2,4.107,dn_paint)
        box(8.863*k,3.497,0,12.196,.085,.782,dn_top)
        box(8.863*k,3.491,.783,12.196,.113,.043,wood)
    for j in range(5):
        dn_pan((j-2)*.531,3.715,.939,slate)
    for side in (-1,1):
        for i in range(4):
            box(-3.91+side*.356,1.81,.058+i*.162,.032,1.18,.051,metal)
        box(-3.91+side*.356,1.81,.824,.038,1.18,.048,steel)
        for k in (-1,1):
            cyl(-3.91+side*.356,1.81+k*.558,0,.02,.888,steel)
            box(3.915+side*.938,1.855+k*.302,0,.061,.065,.765,wood)
    box(-3.91,1.81,.87,.807,1.296,.034,steel)
    for j in range(14):
        box(-3.91,1.81,.904+.019*j,.42,.57,.016,wood)
    box(3.915,1.855,.765,2.069,.776,.069,wood)
    for i in range(3):
        cyl(3.385+i*.539,1.89,.834,.192,.437,steel,20)
        cyl(3.385+i*.539,1.89,1.273,.197,.027,dark,20)


def dn_counters(level,z):
    global T
    T=DN_S@pose(0,0,z)
    box(0,5.425,0,30.424,.162,4.11,dn_paint)
    for k in (-1,1):
        box(k*15.065,4.322,0,.271,2.219,4.116,dn_paint)
    for x in ([i*DN_BAY for i in range(-3,4)] if level<2 else [-DN_BAY/2,DN_BAY/2]):
        box(x,3.5,0,.56,1.044,4.118,dn_top)
        box(x,3.49,0,.571,1.083,.168,dark)
        for i in range(1,6):
            box(x,3.5,i*.689,.565,1.048,.004,dn_strip)
        plane(x,2.973,1.339,.41,.74,"实拍 · notice")
    if level==2:
        dn_third_counter()
    else:
        for j in range(6):
            dn_service_bay((j-2.5)*DN_BAY,level,j)
    if level==1:
        dn_front_lights()
    if level==0:
        dn_milk_bar()
    T=DN_S


def dn_wonton(xf):
    """West end of the River serving line, facing the long queue aisle."""
    global T
    T=xf
    box(0,1.388,0,3.147,.133,3.57,dn_paint)
    for u in (-1.467,1.467):
        box(u,.64,0,.2,1.452,3.57,dn_paint)
        box(u,-.105,0,.209,.064,.123,dark)
    box(0,.452,0,2.735,.836,.88,dn_top)
    box(0,.343,.88,2.75,1.109,.061,steel)
    box(0,.319,2.265,2.74,.764,1.292,dn_paint)
    box(0,.021,2.169,2.719,.18,.1,alu)
    band(0,.112,1.482,2.712,.687,3,steel,dn_glass,.0,.05,.031)
    for u in (-.45,.45):
        cyl(u,.112,.941,.016,.543,steel)
        cyl(u,.483,.941,.184,.195,steel)
        cyl(u,.483,1.136,.19,.016,steel0)
    dn_screen(.861,.033,1.694,.418)
    box(0,-.067,2.284,2.737,.075,.715,alu)
    dn_box_art(0,-.173,2.284,2.737,.748,"fascias",5)


def dn_condenser(x,y,front):
    global T
    root=T
    T=root@pose(x,y,0,front)
    for u in (-.357,.357):
        box(u,0,0,.072,.413,.058,steel)
    box(0,0,.058,1.032,.422,1.409,dn_top)
    for h in (.414,1.094):
        rod((-.072,-.208,h),(-.072,-.226,h),.303,slate,36)
        for k in range(5):
            a=k*tau/5+.12
            rod((-.072,-.234,h),(-.072+.216*cos(a),-.234,h+.216*sin(a)),.042,dark,8,.081)
        for r in np.arange(.066,.314,.028):
            for k in range(24):
                rod(*[(-.072+r*cos(t),-.245,h+r*sin(t)) for t in (k*pi/12,(k+1)*pi/12)],.0037,alu,5)
        for a in np.arange(0,tau,.7854):
            rod((-.072,-.248,h),(-.072+.314*cos(a),-.248,h+.314*sin(a)),.004,alu,6)
        rod((-.072,-.242,h),(-.072,-.253,h),.052,metal,16)
    for i in range(20):
        box(.388,-.214,.259+.049*i,.147,.011,.01,dn_join)
    box(.388,-.214,1.31,.167,.012,.065,DN_BOARD)
    T=root


def dn_upper_entry():
    """April and June 2023 photos show the same glazed portal. East side inferred from the left window."""
    global T
    T=DN_S@pose(18.16,.075,DN_SZ[1],pi/2)
    green="英才内装 · 大厅深绿拼石"
    # Polished threshold and green stone cladding with narrow panel joints.
    box(0,-2.161,.0002,8.848,4.306,.005,dn_grit)
    box(0,0,.002,4.617,.501,.009,slate)
    for k in (-1,1):
        for j in range(3):
            box(k*2.142,0,.012+.771*j,.331,.291,.769,green)
    for j in range(5):
        box((j-2)*.923,0,2.325,.92,.291,.422,green)
    box(0,0,2.747,4.613,.233,.368,dn_paint)
    box(0,-.012,2.238,3.958,.143,.087,metal)
    # The photographed doors are closed. Fold the southern pair inward for the walkthrough.
    for a in (.489,1.476):
        box(a,0,.031,.976,.014,2.204,dn_glass)
        for z in (.021,2.151):
            box(a,0,z,.978,.051,.087,wood)
    for u in (.094,1.874):
        cyl(u,-.079,.837,.014,.637,steel,14)
        for h in (.909,1.408):
            rod((u,-.079,h),(u,.013,h),.013,steel)
    for j,(text,w) in enumerate((("二楼开放时间",.466),("早餐 6:30–9:00",.484),
                                 ("中餐 10:30–12:30",.512),("晚餐 4:30–6:30",.49))):
        yc_inside.caption(text,1.404,-.008,1.794-.088*j,w,.064,DN_QUEUE,depth=.001)
    root=T
    for k in range(2):
        T=root@pose(-1.959+.069*k,.014,0,pi/2)
        box(.487,0,.031,.972,.015,2.205,dn_glass)
        for z in (.021,2.151):
            box(.487,0,z,.972,.048,.087,wood)
    T=root
    # Use the same unmodified university seal as the campus entrances.
    u=-1.614
    box(u,-.173,2.894,.632,.111,.636,steel0)
    box(u,-.231,2.905,.609,.011,.613,dn_top)
    crest=json.loads((official_dir/"crest.json").read_text("utf8"))
    yc_inside.caption("",u,-.237,3.287,.392,.39,DN_BOARD,contours=crest,depth=.001)
    yc_inside.caption("河海大学常州校区",u,-.237,3.033,.527,.062,DN_BOARD,depth=.001)
    yc_inside.caption("HOHAI UNIVERSITY",u,-.237,2.968,.333,.026,DN_BOARD,depth=.001)
    box(-.131,-.131,2.874,2.484,.036,.019,alu)
    for k in (-1,1):
        dn_condenser(k*2.814,-1.476,-k*1.171)
    T=DN_S
