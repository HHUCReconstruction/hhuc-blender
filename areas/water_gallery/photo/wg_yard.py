"""The surface under the sail is asphalt, not a tiled plaza."""
group("97 | 水文化长廊 · 膜结构、钢桁架与后楼")
T = W
WG_GROUND = "全景 48 朝东西两向及地面。两列黄锥和分色短线均为全景拍摄时布置，现场间距为推定。"
wg_yellow = "长廊 · 柠黄软锥"
grain(wg_yellow,"d9af36","f6d45b",.61,10,.00026)
for y,xs_wg in ((161.17,(-31.8,-26.9,-21.9,-16.82,-11.9,-6.8,-1.8,3.36)),
                (155.28,(-30.13,-25.17,-20.48,-15.55,-10.53,-5.42,-.67,4.33))):
    for i, x in enumerate(xs_wg):
        T = W @ pose(x,y,0,sin(i*2.32+y)*.136)
        box(0,0,.096,.349,.343,.037,seal)
        cyl(0,0,.125,.154,.071,black,20)
        rod((0,0,.193),(0,0,.735),.14,wg_yellow,20,.033)
        cyl(0,0,.719,.044,.041,black,12)
        for k in (-1,1):
            rod((0,k*.031,.749),(0,k*.031,.794),.008,dark,6)
        rod((0,-.031,.794),(0,.031,.794),.008,dark,8)
        T = W
        if i+1 < len(xs_wg):
            def wg_cord(t):
                return (x+t*(xs_wg[i+1]-x),y,.781-(.126+.033*cos(i))*sin(pi*t))
            for j in range(16):
                rod(wg_cord(j/16),wg_cord((j+1)/16),.0064,"校道 · 旧白漆",6)
for j in range(27):
    x = -28.53+1.131*j
    for y in (157.09,159.59):
        box(x,y,.0959,.038,.246,.0017,"工训 · 旧黄漆" if j%2 else "食堂 · 桌贴蓝")
# The annex has visible condensers and low brackets at the east end.
for j in range(3):
    x = 3.016+1.382*j
    for k in (-1,1):
        box(x+k*.416,150.37,.093,.109,.748,.216,curb)
    for z in ((.302,1.144) if j==0 else (.302,)):
        box(x,150.37,z,1.172,.467,.818,"窗内 · 暖灰墙裙")
        rod((x-.143,150.606,z+.405),(x-.143,150.632,z+.405),.318,slate,24)
        for i in range(7):
            r = .045+i*.045
            for l in range(22):
                p = lambda t:(x-.143+r*cos(t),150.644,z+.405+r*sin(t))
                rod(p(l*tau/22),p((l+1)*tau/22),.005,alu,5)
        for l in range(4):
            t = l*pi/2
            rod((x-.143,150.647,z+.405),(x-.143+.319*cos(t),150.647,z+.405+.319*sin(t)),.009,alu,6)
        for l in range(9):
            box(x+.374,150.61,z+.269+.033*l,.185,.012,.008,slate)
survey_batch("长廊 · 两列隔离锥、分色短线及东口外机",WG_GROUND,.0014)
