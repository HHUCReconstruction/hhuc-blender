"""The blue door on the right of the lift, then a glazed-head timber door.
The cross-corridor fire doors are independent of this entrance.
"""


EC_FU='英才内装 · EC门贴手书福字'


def ec_fu_paper(u,sign):
    """A thin taped print draped across the two pressed beads of the door."""
    # The square is cut on its diagonals in UV space. The printed face must
    # stay upright when the second leaf swings open, without mirroring the ink.
    centre=u+(-.019 if sign>0 else .008)
    height=1.772 if sign>0 else 1.758
    angle=-.021 if sign>0 else .017
    half=.186
    n=24
    points=[]
    uv=[]
    for j in range(n+1):
        for i in range(n+1):
            x=(i-j)/n
            y=(i+j)/n-1
            dx=half*(x*cos(angle)-y*sin(angle))
            z=height+half*(x*sin(angle)+y*cos(angle))
            # Paper bridges the arch but is in contact with the painted
            # steel at the taped ends. Preserve the tension across its centre.
            t=z+1.08*(dx+centre-u)**2
            bend=max(0,min(1,(t-1.741)/.039,(1.959-t)/.033))
            ripple=(1-x*x-y*y)*(.00055*sin(14*x+4*y)+.00027*cos(23*y-7*x+sign))
            points.append((centre+dx,-.0286-.0118*bend-ripple,z))
            uv.append((.5+.498*x,.5+.498*y))
    for j in range(n):
        for i in range(n):
            k=j*(n+1)+i
            ids=(k,k+1,k+n+2,k+n+1)
            build([points[v] for v in ids],[(0,1,2,3)],EC_FU,[uv[v] for v in ids])


def ec_outer_leaf(a,w,lobby,hinge,angle,sign):
    global T
    T=a.origin @ pose(hinge,9.017,lobby.f,angle)
    # Local u points from hinge to latch. The pressed panel has two arched beads.
    blue=lobby.blue
    u=sign*.319
    box(u,0,.022,.637,.055,2.083,blue)
    for inset in (0,.028):
        half=.247-inset
        base=1.822-inset
        arch=[(u-half,.982+inset),(u-half,base-.038),(u-half+.028,base)]
        arch.extend((u+(half-.055)*cos(v),base+.083*sin(v)) for v in np.linspace(pi,0,19))
        arch.extend(((u+half-.028,base),(u+half,base-.038),(u+half,.982+inset),arch[0]))
        for (l,z),(r,t) in zip(arch,arch[1:]):
            rod((l,-.03,z),(r,-.03,t),.008,blue,8)
    for j in (-1,1):
        frame(u+j*.134,-.029,.185,.203,.704,.018,.014,blue)
    for z in (.165,1.038,1.871):
        cyl(0,.028,z,.012,.109,w.silver,12)
    for side in (-1,1):
        box(.558*sign,side*.034,.853,.058,.024,.239,w.brass)
        rod((.558*sign,side*.04,.989),(.558*sign,side*.106,.989),.017,w.brass)
        rod((.558*sign,side*.106,.989),(.449*sign,side*.106,.989),.016,w.brass)
    # Bronze escutcheon and the recessed glass eye below the paper.
    for depth,radius,finish in ((.034,.024,w.brass),(.036,.019,a.dark),
                                (.039,.016,w.brass),(.042,.012,a.dark)):
        rod((u,-.028,1.517),(u,-depth,1.517),radius,finish,32)
    for side in (-1,1):
        for k in range(3):
            dx=side*(.012+.004*k)
            rod((u+dx,-.033,1.511),(u+dx*.54,-.033,1.482+.004*k),.0013,w.brass,8)
    ec_fu_paper(u,sign)
    T=a.origin


def yingcai_ec_entry(lobby):
    global T
    a,w,f,h=lobby.a,lobby.w,lobby.f,lobby.h
    x,y=lobby.ec_x,9.02
    from pathlib import Path
    paper=mat(EC_FU,'d41b30',.77)
    tex=node('TexImage',-410,164)
    tex.image=bpy.data.images.load(str(Path(__file__).parent/'refs'/'yingcai-ec-fu.png'),
                                  check_existing=True)
    if not tex.image.packed_file:
        tex.image.pack()
    tex.extension='EXTEND'
    link(tex.outputs['Color'],paper.inputs['Base Color'])
    M[EC_FU]['HHUC_print_png']=True
    for side in (-1,1):
        box(x+side*.679,y,f,.079,.198,2.654,lobby.blue)
    box(x,y,f+2.105,1.41,.185,.078,lobby.blue)
    box(x,y,f+2.582,1.41,.182,.072,lobby.blue)
    box(x,y,f+2.654,1.435,.168,h-2.654,a.plaster)
    # Short vertical bars below an interwoven diamond grille.
    box(x,y,f+2.247,1.302,.026,.012,lobby.blue)
    for j in range(21):
        u=x+(j-10)*.061
        box(u,y,f+2.18,.008,.013,.141,lobby.blue)
        for d in (-1,1):
            length=min(.165,.637-(u-x)*d)
            rod((u,y+d*.005,f+2.317),(u+d*length,y+d*.005,f+2.317+1.62*length),.0044,lobby.blue,7)
    for j in range(4):
        for d in (-1,1):
            u=x+d*.636
            z=f+2.359+j*.094
            if z<f+2.58:
                rod((u,y-d*.005,z),(u-d*(f+2.58-z)/1.62,y-d*.005,f+2.58),.0044,lobby.blue,7)
    box(x,y,f+.005,1.366,.186,.006,lobby.blue)
    ec_outer_leaf(a,w,lobby,x-.64,0,1)
    ec_outer_leaf(a,w,lobby,x+.64,-pi/2,-1)
    # A217-2 is legible in the second close-up. The brass badge is elliptical.
    for width,height,v,m in ((.061,.023,.096,w.jamb),(.059,.021,.098,w.brass),(.054,.018,.1,w.jamb),(.053,.017,.102,w.cream)):
        pts=[(x+width*cos(u),y-v,f+2.144+height*sin(u)) for u in np.linspace(0,tau,44,endpoint=False)]
        build(pts,[tuple(range(44))],m)
    a.caption('A217-2',x,y-.103,f+2.144,.088,.02,a.dark)
    YCEntry.fin(a,w,x-.826,y-.082,f,'大学生创新实践2室','A217-2',2.008)
    YCEntry.reader(a,w,x+.937,y-.081,f+1.214,False)
    YCEntry.reader(a,w,x+1.064,10.68-.081,f+1.214,False)
    # The second door has a separate dark frame, a transom and a paper reminder.
    for u in (x-1.192,x+1.264):
        box(u,9.85,f,.122,1.66,h,a.plaster)
        box(u,9.85,f,.143,1.66,.136,w.plinth)
    inner=x+.254
    for l,r in ((9.26,inner-.591),(inner+.591,15.58)):
        w.wall(l,r,10.68,f,h)
    box(inner,10.68,f+2.534,1.183,.161,h-2.534,a.plaster)
    for side in (-1,1):
        box(inner+side*.551,10.68,f,.086,.199,2.538,lobby.wood)
    for z in (2.121,2.452):
        box(inner,10.68,f+z,1.146,.19,.084,lobby.wood)
    w.pane(inner,10.68,f+2.205,1.018,.247)
    T=a.origin @ pose(inner+.523,10.689,f,pi/2)
    box(.514,0,.019,1.026,.053,2.096,lobby.wood)
    for side in (-1,1):
        frame(.515,side*.03,.179,.812,1.729,.025,.018,lobby.wood)
        box(.928,side*.032,.865,.052,.017,.202,w.silver)
        rod((.928,side*.038,1.),(.928,side*.093,1.),.019,a.metal,10)
        rod((.928,side*.093,1.),(.797,side*.093,1.),.014,a.metal,10)
    box(.699,-.03,1.411,.245,.005,.165,a.white)
    a.caption('请随手关门',.699,-.034,1.517,.195,.04,a.dark)
    a.caption('THANKS',.699,-.034,1.46,.116,.023,a.dark)
    T=a.origin
    obj=flush('英才电梯厅 · EC蓝门、门禁与内木门')
    obj['侧牌']='大学生创新实践2室'
    obj['门牌']='A217-2'
    obj['门贴']='参照 A217-2 近照生成手书福字、两侧年画与上下小标。两扇门的红纸分别贴合压花。'
    obj['依据']='蓝门左扇关闭，右扇打开。进入后另有木门。门间净距和内门开启角推定。'
    YingcaiECLab(lobby).build()
