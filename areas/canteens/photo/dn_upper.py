"""Second floor. Align the ticket windows, pier wraps, floor bands and table groups.

P133 and the reverse panorama agree on the position of the tea counter relative
to the western exit. Dimensions inferred from the existing shell and the tile grid.
"""

DN_ROWS=(-.61,-6.56,-10.72)
DN_ARC_ANGLES=(-54,-41,-23,-8,8,23,38,54)
DN_CAFE_ANGLES=(-15,0,15,31,45)
DN_SHADE_ANGLES=(-25,-11,11,27)


def dn_upper_grid():
    global T
    for row,y in enumerate(DN_ROWS):
        end=3-row
        # Parallel inlaid bands meet the two faces of each black column plinth.
        for side in (-1,1):
            box(0,y+.229*side,.0004,2*end*DN_BAY,.133,.0019,dark)
        for col in range(-end,end+1):
            x=col*DN_BAY
            box(x,y,0,.574,.589,4.09,dn_top)
            box(x,y,0,.587,.601,.151,dark)
            for j in range(1,6):
                box(x,y,.152+j*.716,.578,.593,.003,dn_strip)
            for side in (-1,1):
                T=DN_S@pose(x,y,DN_SZ[1],pi if side==1 else 0)
                plane(0,-.298,1.144,.442,.747,"实拍 · notice")
            T=DN_S@pose(0,0,DN_SZ[1])
            if row:
                T=DN_S@pose(x,y,DN_SZ[1],pi/2 if col<0 else -pi/2)
                plane(0,-.291,1.182,.432,.732,"实拍 · notice")
                T=DN_S@pose(0,0,DN_SZ[1])
            if not row and abs(col)<=2:
                box(x,y-.334,2.45,.123,.146,.243,steel0)
                dn_screen(x,y-.424,2.259,1.062)
                cyl(x,y-.419,2.851,.012,1.085,dark,8)
                box(x,y+.302,1.194,.329,.018,.101,DN_BOARD)
    # The red cord at the two yellow small-dish bays ends before window 7.
    for j in range(6):
        x=-14.291+j*1.707
        cyl(x,1.476,0,.151,.034,steel,18)
        cyl(x,1.476,.034,.022,.864,steel,12)
        cyl(x,1.476,.898,.041,.082,steel0,12)
        if j:
            box(x-.8535,1.476,.92,1.635,.013,.039,DN_QUEUE)
    # Downlights and pendants sit between, rather than inside, the piers.
    for col in range(-3,4):
        x=col*DN_BAY
        stop=5.63-sqrt(19.45**2-x*x)
        for y in np.arange(2.392,stop+.32,-1.808):
            if min(abs(y-t) for t in DN_ROWS)<.48:continue
            cyl(x,y,3.902,.067,.019,steel,16)
            cyl(x,y,3.897,.055,.008,lamp10,16)
        for y in (-3.615,-8.695):
            if y<stop+.84:continue
            cyl(x,y,3.323,.018,.592,dark,9)
            for t in (0,pi/3,2*pi/3):
                pair=[(x+k*.515*cos(t),y+k*.515*sin(t),3.329+k*.122) for k in (-1,1)]
                rod(*pair,.012,dark,8)
                for pt in pair:globe(*pt,.072,metal)
    for x in (-12.44,-7.464,-2.488,2.488,7.464,12.44):
        dn_ac(x,-2.823,4.092)
    # In panorama 09 the strings run along the outside blue beams towards the arc.
    for x in (-10.48,10.48):
        for j in range(24):
            y=2.886-j*.379
            z=3.836-.192*sin(pi*j/23)
            if j:
                rod((x,y+.379,prev_z),(x,y,z),.004,steel,6)
            if j<23:
                T=DN_S@pose(x,y,DN_SZ[1],-pi/2)
                dn_flag((0,0,z),.24)
            prev_z=z
        T=DN_S@pose(0,0,DN_SZ[1])


def dn_tea():
    """The west return is a recessed kiosk next to the exit, open in the first panorama."""
    global T
    # On the window side of the second pier row. Compress the rear work area
    # to clear the curved rail and keep the counter between the two pier lines.
    T=DN_S@pose(-10.316,-8.372,DN_SZ[1],pi/2)@Matrix.Diagonal((.79,.735,1,1))
    box(0,1.262,0,4.242,.117,4.083,dn_paint)
    box(0,.67,2.306,4.263,1.252,1.799,dn_paint)
    for side in (-1,1):
        box(side*2.066,.61,0,.161,1.335,3.171,dn_top)
        box(side*1.949,.068,0,.074,.145,2.338,steel0)
        for i in range(3):
            a=side*(1.894-.041*i)
            box(a,.16,.022,.03,.244,2.263,dark)
            box(a,.16,.061,.032,.19,2.164,dn_top)
    box(0,.026,2.265,3.928,.116,.061,steel0)
    dn_box_art(0,-.074,2.322,4.238,.591,"upper",0)
    box(.177,.331,0,3.284,.713,.923,dn_top)
    box(.177,.331,.923,3.325,.752,.045,steel0)
    box(.177,-.033,0,3.278,.041,.074,slate)
    # Dark worktop, left display case, drink urns and a sealer on the right.
    box(-.702,.222,.968,1.503,.499,.22,rwood)
    band(-.702,-.005,1.188,1.482,.212,2,steel,dn_glass,0,.019,.012)
    box(-.702,.206,1.401,1.522,.47,.024,steel)
    for j in range(5):
        x=-1.281+.278*j
        rod((x,.163,1.191),(x,.163,1.335),.065,dn_top,12,.081)
        cyl(x,.163,1.335,.085,.011,alu,12)
    for j in range(3):
        x=.215+j*.293
        cyl(x,.371,.97,.132,.378,steel,20)
        cyl(x,.371,1.348,.137,.023,dark,20)
        box(x,.217,1.036,.054,.081,.067,dark)
    box(1.537,.382,.969,.311,.341,.546,dark)
    box(1.537,.198,1.219,.273,.028,.162,steel0)
    box(1.537,.179,1.292,.139,.011,.054,DN_BOARD)
    box(1.537,.125,.969,.267,.164,.021,metal)
    dn_screen(1.085,.167,.985,.354)
    for h in (1.181,1.725):
        box(0,1.043,h,3.561,.303,.034,dn_join)
        for j in range(12):
            x=-1.485+.262*j
            cyl(x,1.033,h+.034,.072,.165+.037*(j%3),dn_top if j%4 else rwood,12)
    # The exit next to the shop has a transom and paired sliding leaves.
    T=DN_S@pose(-18.014,.097,DN_SZ[1],pi/2)
    box(0,0,2.526,4.643,.126,.598,dn_paint)
    box(0,-.064,2.408,4.614,.121,.139,steel0)
    for sign in (-1,1):
        box(sign*2.249,-.042,0,.069,.126,2.449,metal)
        band(sign*1.742,.008,0,1.005,2.417,1,steel,dn_glass,0,.048,.034)
    box(0,-.096,2.787,.462,.038,.163,dn_green)
    box(0,-.119,2.841,.216,.011,.038,dn_top)
    T=DN_S


def dn_upper_tables(z):
    # The aisle seen in the first panorama points at the second yellow fascia.
    # The reverse view shows two tops butted together opposite windows 7–9.
    positions=[]
    groups=((-11.878,2),(-8.967,2),(-5.485,1),(-3.128,2),(.995,2),
            (4.132,1),(6.341,2),(9.782,2),(12.76,2))
    for row,y in enumerate((-2.014,-3.778,-5.54,-8.263,-10.063)):
        for start,count in groups:
            for j in range(count):
                x=start+j*1.307
                if hypot(abs(x)+.65,5.63-y+.83)>16.683 and not (row==4 and abs(x)<3.2):continue
                if row==4 and abs(x)>3.2:continue
                if x<-11 and row in (1,2):continue
                positions.append((x,y,z,0))
    positions.append((-8.238,-8.263,z,0))
    return positions
