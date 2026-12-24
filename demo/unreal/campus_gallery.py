"""Build the local campus contact sheet. Reference photos stay on the owner's drive."""
from pathlib import Path
from html import escape
import argparse
import json
import os

HERE=Path(__file__).resolve().parent
VIEWS=json.loads((HERE/'roam/CampusViews.json').read_text('utf8'))
SECTIONS=[
('为学楼 · 院名与室内','weixue-iot weixue-cloud weixue-league weixue-classroom weixue-desk weixue-glassmark weixue-glassmark-angle weixue-extinguisher weixue-landing weixue-terrazzo weixue-blue'),
('为学楼 · 室内通道','weixue-cross weixue-gallery weixue-stairs weixue-southhall weixue-turn weixue-business'),
('为学楼 · 楼群与走廊','weixue-roofs weixue-bridge weixue-walk weixue-lobby weixue-rear weixue-hhu'),
('为学楼 · 中庭','weixue-rocks weixue-bed weixue-flowers'),
('重点复核','houde-stair houde-glass weixue-vent yingcai-sign yingcai-frame address west-bridge ruoshui-road ruoshui-square hall'),
('校门与道路','campus east-gate west-gate north-gate west-inscription west-avenue ruoshui-stone ruoshui-plaza'),
('教学楼与实训','weixue weixue-entrance weixue-south yingcai houde zhuoyue engineering sakura zhizheng'),
('图书馆','library library-atrium library-history library-plaque library-stair library-desks library-gallery library-roof library-cover library-rear'),
('活动与体育','student-center student-entrance water-gallery gym gym-south track pool water-tower'),
('园林与水岸','shize-pavilion sculpture leshui leshui-gallery haiyuan-flowers'),
('食堂与宿舍','haiyuan heyuan dining housing dorm-three dorm-room corridor')]
REFS={
    'weixue-glassmark-angle':'e/74_为学楼1后门/cube_faces/face_r',
    'weixue-glassmark':'e/74_为学楼1后门/cube_faces/face_r',
    'weixue-extinguisher':'e/62_为学楼1A/cube_faces/face_f','weixue-desk':'field/课堂画面.png',
    'weixue-cloud':'field/IMG_20211014_073009',
    'weixue-iot':'field/IMG_20211014_073009','weixue-league':'e/66_为学楼1BC交叉/cube_faces/face_f',
    'weixue-landing':'field/梯间剪影.png','weixue-classroom':'field/课堂画面.png',
    'weixue-terrazzo':'e/64_为学楼1B/cube_faces/face_r','weixue-blue':'field/全景78标注.png',
    'library-history':'field/校史陈列馆.png','library-plaque':'field/校史陈列馆.png',
    'weixue-cross':'e/63_为学楼1ABC交叉/cube_faces/face_l',
    'weixue-gallery':'e/62_为学楼1A/cube_faces/face_r',
    'weixue-stairs':'e/62_为学楼1A/cube_faces/face_l',
    'weixue-southhall':'e/71_为学楼1D/cube_faces/face_f',
    'weixue-turn':'e/77_为学楼2连廊2/cube_faces/face_f',
    'weixue-business':'local/商院大厅',
    'weixue-roofs':'oblique/DJI_0860','weixue-bridge':'e/76_为学楼2/cube_faces/face_f',
    'weixue-walk':'e/78_为学楼3/cube_faces/face_f','weixue-lobby':'e/72_为学楼1大厅1/cube_faces/face_l',
    'weixue-rocks':'e/65_为学楼1BC间风景/cube_faces/face_f',
    'weixue-bed':'e/65_为学楼1BC间风景/cube_faces/face_l','weixue-flowers':'3/74',
    'weixue-rear':'e/79_为学楼后门外/cube_faces/face_b','weixue-hhu':'e/74_为学楼1后门/cube_faces/face_l',
    'houde-stair':'a/P1034213-frame','houde-glass':'p/厚德楼东边路','weixue-vent':'a/P1032240',
    'yingcai-sign':'4/p342','yingcai-frame':'a/P1045268','address':'a/P1032047','west-bridge':'p/师泽亭风景',
    'ruoshui-road':'19/p72','ruoshui-square':'d/P1046976','hall':'10/hall','campus':'11/all',
    'east-gate':'p/东门','west-gate':'p/西门外','north-gate':'p/北门外','west-inscription':'p/西门外',
    'west-avenue':'19/w6','ruoshui-stone':'p/旗杆1','ruoshui-plaza':'15/h704_2290',
    'weixue':'p/为学楼1BC间风景','weixue-entrance':'19/weixue','weixue-south':'p/为学楼1BC连廊',
    'yingcai':'y/DJI_0345','houde':'p/厚德楼门口','zhuoyue':'15/p716','engineering':'p/工程中心',
    'sakura':'13/p275','zhizheng':'11/airm','library':'l/old221','library-atrium':'l/main',
    'library-stair':'l/st51.4','library-desks':'l/old571','library-gallery':'l/display',
    'library-roof':'l/old629','library-cover':'l/entry','library-rear':'l/n1378',
    'student-center':'10/centers','student-entrance':'10/center','water-gallery':'10/east',
    'gym':'19/gymfront','gym-south':'p/体育馆西边路','track':'10/track','pool':'d/DSC05327',
    'water-tower':'p/水塔','shize-pavilion':'15/p660','sculpture':'15/stat_detail',
    'leshui':'15/lspond','leshui-gallery':'15/gallery','haiyuan-flowers':'d/P1046049',
    'haiyuan':'10/hai','heyuan':'10/heyuan','dining':'10/one','housing':'11/all',
    'dorm-three':'11/third2','dorm-room':'11/room','corridor':'11/corridor'}
NOTES={
    'weixue-glassmark-angle':'侧看玻璃，校徽和字形能透出门框与树影，磨砂区只留模糊的明暗过渡。全景 74 是这块玻璃的参考，拍摄角度不同。',
    'weixue-glassmark':'全景 74。校徽是磨砂玻璃上的透明留白，双语校名按相同做法推定。旁边为 1F 团委、2F 学生工作办公室楼层牌。',
    'weixue-extinguisher':'全景 62。柜体置于两道门之间，顶部图示和地面贴条按画面概括。另一处参考全景 71，均为位置估计。',
    'weixue-desk':'参考课堂视频中的浅木桌面。座架、铰链与螺钉等遮挡部位为推定。',
    'weixue-cloud':'参考 2021 年实拍的局部重绘三枚卷云与双尾，转为白色薄浮雕沿斜带排列。',
    'weixue-iot':'2021 年 10 月 14 日的实拍能看清校徽、双语院名、斜向蓝色饰带及浅米色墙砖。按回忆暂放在靠近 B 区的一层梯段，具体梯号待核。',
    'weixue-league':'全景 66 的团委右转标识和同处展板。红色方框、箭头和主要标题取自画面，展板小字用排版示意。',
    'weixue-landing':'窗台下的校园剪影在 21 处转角复用。照片未能确认具体梯号，示例窗洞位置为推定。',
    'weixue-classroom':'对照课堂视频 03:21 的木色窗帘盒、灰帘、灯排、后门及柜式空调。样间的开间、座位和所在楼翼为推定。',
    'weixue-blue':'全景 78 所标垂直侧翼。蓝色铺面只延伸到二层开敞段，收口位置按模型推定。',
    'weixue-terrazzo':'对照一层现场与全景 64，浅灰水磨石保留深色分缝和外缘石材。',
    'library-history':'弧形楼梯左侧新增波纹墙和相邻展架，展板内容用已有校园照片示意。',
    'library-plaque':'蓝色波纹立片、校徽、河海大学、校史陈列馆与始建于1915均为几何构件。厚度和尺寸为估算。',
    'weixue-cross':'全景 63 记录了交叉口通向连廊的关系。可从这里向南过西直廊，向北到商院。内部轴线为推定。',
    'weixue-gallery':'全景 62 参考蓝门、米色墙裙、深色线槽和窗下磨砂玻璃。房间暂作占位，未核定房号与大小。',
    'weixue-stairs':'全景 62 远处可见梯段。此处双跑楼梯按各层楼板高差推定，转向和位置尚缺楼层原图。',
    'weixue-southhall':'全景 71 用于核对封闭内廊、侧窗和顶灯。各开间和隔墙为推定。',
    'weixue-turn':'全景 77 用于核对蓝色铺面和栏杆。此处面向折桥转角，可沿走廊进入南楼。',
    'weixue-business':'参考商院大厅旧全景。沿棋盘地面向里，右转接北横廊和楼梯。后侧转折按连通关系补建。',
    'weixue-roofs':'2025 年航片仅核建筑。两道长楼、南院五段屋面和连廊标高用 3DGS 截面作相对校核，没有测绘控制点。',
    'weixue-bridge':'全景 76 从北楼向南看西直廊。核对折角挑台、桥口、两翼高度差与栏板。东侧折桥另见转角视图。',
    'weixue-entrance':'对照雨篷压顶下方和两翼白砖的积灰与竖向雨痕。风化程度由为学楼独立控制，雨迹位置为估计。旧照中的临时横幅未建。',
    'weixue-rocks':'全景 65 正面。核对主峰与配石、草坪、红叶树和弯曲的卵石路。背面的石形与树高按画面推定。',
    'weixue-bed':'全景 65 向左转，远处是英才楼。注意草坪上两块独立的小石、花池西端留出的草地和右侧常绿树。',
    'weixue-flowers':'从东侧回望花池，参考旧全景《为学楼天井-3》。花枝、紫叶灌木和地被较集中，花量和叶色对应一个近似季相。',
    'weixue-walk':'参照全景 78 的绿色面层、褪色虚线和护墙砖。沿外廊斜看窗框内沿和玻璃上的树影，窗内布置按可见范围推定。',
    'weixue-lobby':'全景 72、73。对照门厅灯槽、陶板画与深色地面嵌带。',
    'weixue-rear':'全景 79。檐下三扇窄窗、门口台阶、扶手与停车棚。车棚尺寸为估计。',
    'weixue-hhu':'全景 74。装置背墙连续，通道经垂直的玻璃隔墙进入南院。转角进深和局部线稿为推定。',
    'houde-stair':'原片能确认弧窗、靠窗立柱、平台和栏杆。楼层、背面的梯段和进深按层高推定。',
    'houde-glass':'透过弧窗可见楼梯平台和钢栏。两侧教室按窗框开洞，窗帘开合和靠窗布置为推定。',
    'weixue-vent':'P1032240 局部细节与 DJI_0860 屋面分缝、管位吻合，判断在北院。两侧窗宽、上下窗间距和低矮百叶按砖缝估计。遮挡部分及拍摄站位为推定。',
    'yingcai-sign':'西立面正拍及全景 93。对照中央瓷砖墙上的蓝字，留意“才”的主竖、“英”的两个方孔和“楼”的木字旁。字壳厚度按模型保留，未经实测。',
    'yingcai-frame':'对照金属细框、密封条和挂线。两侧茶色玻璃在日景和暮景中的反射不同。校外楼群按要求不建。',
    'address':'核对东门右侧蓝色门牌的路名、门号、邮编和包边。',
    'west-bridge':'在全景中看桥身两侧的石柱与压顶。水面反射由两种渲染器分别计算。',
    'ruoshui-road':'核对梧桐树干、下部刷白、林荫和路面伸缩缝。路面另参考 2023 年 3 月移动延时。',
    'ruoshui-square':'按英才楼楼顶夏季实拍调整局部草色。检查汀步、旗台与树线，照片拍摄方向不同。',
    'hall':'核对舞台、台口吊灯和座席。修正南墙穿入的树枝，灯光强度为估计值。',
    'campus':'航拍仅覆盖部分校区。模型保留校内建筑和已有道路，校外楼群已移除。',
    'ruoshui-stone':'参考旗杆一带环境，照片不能确认石上每一笔字。',
    'leshui':'照片只覆盖部分岸线，水面反射和水草密度为近似。',
    'gym-south':'原片仅参考文体馆周边道路，南侧附楼的屋面按原模型保留。',
    'weixue-south':'原片为连廊，只覆盖模型中的部分场地。',
    'yingcai':'2023 年 6 月倾斜摄影，主要看院落、体量和屋面退台。',
    'library-cover':'实拍为入口环境。井框与路面高差另用几何截面检查。',
    'library-rear':'2025 年航拍仅用于核对楼体及退廊。未按搬迁后植被布景。',
    'library-roof':'从馆内参考采光顶。基站位于塔楼上方，漫游可继续升高查看。',
    'library-gallery':'核对展廊、开窗和信箱。展板为重新编排的校园照片。',
    'pool':'搬迁后的照片仅参考泳池建筑和围护，水色不作为实测依据。',
    'haiyuan-flowers':'原片为海苑池岸和树线，只作周边环境参考。花期和密度为模拟。',
    'dorm-room':'独立寝室样板，置于场地下方。窗外景色和家具位置仅作示意。',
    'corridor':'独立走道样板。室内照度没有实测，未逐层布置宿舍。',
    'zhizheng':'北部楼群航拍，仅供比对屋面和相邻建筑。',
    'sculpture':'核对两个人物、手势与飞鸟位置。人物五官和衣褶仍为近似。',
    'sakura':'参考树阵、绿篱和题名石。花量按盛花期表现。'}


def build(output,library):
    media=library/'河海大学常州校区影像素材'
    roots={'a':media/'2023 校园实拍（第一批）','d':media/'校园实拍（第二批）/照片',
           'p':media/'2023 全景图 101 张','l':output.parent/'refs',
           'y':media/'倾斜摄影/2306 英才楼倾斜摄影'}
    roots['local']=library/'全景图'
    roots['field']=output.parent/'WeixueInside'/'field'
    roots['e']=Path(os.environ.get('HHUC_PANORAMA_ROOT', library/'全景图')).resolve()
    roots['oblique']=media/'倾斜摄影/2507 全校倾斜摄影 1'
    keys=[k for _,group in SECTIONS for k in group.split()]
    assert len(keys)==len(set(keys)) and set(keys)==set(VIEWS)==set(REFS)
    shots={k:VIEWS[k]['label'] for k in keys}
    more=['evening--east-gate','evening--library','night--library','night--library-atrium','night--dining','night--hall']
    required=[output/(k+'.png') for k in keys+more]+[output/'Blender'/(k+'.jpg') for k in keys]
    missing=[p for p in required if not p.is_file()]
    if missing:
        raise FileNotFoundError(missing[0])
    more.extend(k for k in ('night--library-history','evening--weixue-entrance','night--weixue-entrance','evening--houde-glass','evening--yingcai-frame',
                            'night--weixue-classroom','night--weixue-walk','night--weixue-lobby','night--weixue-hhu','night--houde-glass')
                if (output/(k+'.png')).is_file())
    thumbs={}
    def figure(link,caption,alt,preview=None):
        return (f'<figure><a href="{escape(link)}" target="_blank" rel="noopener">'
                f'<img loading="lazy" decoding="async" src="{escape(preview or link)}" alt="{escape(alt)}"></a>'
                f'<figcaption>{escape(caption)}</figcaption></figure>')
    html=[(HERE/'campus_gallery.html').read_text('utf8').replace('<!--count-->',str(len(keys))).replace('<!--sections-->',
        ''.join(f'<a href="#s{i}">{name}</a>' for i,(name,_) in enumerate(SECTIONS)))]
    for i,(name,group) in enumerate(SECTIONS):
        html.append(f'<section id="s{i}"><h2>{name}</h2>')
        for k in group.split():
            label=shots[k]
            code,stem=REFS[k].split('/',1)
            folder=roots.get(code,library/'HHUC/RealStudy'/('V'+code)/'refs')
            ref=folder/(stem if code=='field' and stem.endswith('.png') else stem+'.jpg')
            html.append(f'<article id="{k}"><h3>{label}</h3><div class="cols">')
            if ref.is_file():
                short='refs/'+k+'.jpg'
                thumbs[short]=str(ref)
                preview=short if (output/short).is_file() else ref.as_uri()
                cap=('实拍全景' if code=='p' else '实拍参考')+'　·　'+stem
                html.append(figure(ref.as_uri(),cap,label+'原片',preview))
            else:
                html.append('<div class="absent">本机缺少此处的实拍参考</div>')
            html.append(figure(f'Blender/{k}.jpg','Blender　/　Cycles',label+' 离线渲染'))
            html.append(figure(f'{k}.png','UE 5.9　/　实时日景',label+' 实机截图'))
            html.append('</div>')
            if k=='weixue-vent' and ref.is_file() and (output/'Blender/weixue-P1032240.jpg').is_file():
                html.append('<details open><summary>P1032240 原始比例对照</summary>'
                            '<div class="cols" style="grid-template-columns:repeat(2,minmax(0,1fr))">'
                            +figure(ref.as_uri(),'实拍 · 北院双管和百叶','P1032240',preview)
                            +figure('Blender/weixue-P1032240.jpg','Blender · 依据 26 个画面特征拟合','北院高窗')
                            +'</div></details>')
            if k=='weixue-roofs' and ref.is_file() and (output/'Blender/weixue-0860.jpg').is_file():
                html.append('<details><summary>展开 DJI_0860 原始画幅与屋面拟合视角</summary>'
                            '<div class="cols" style="grid-template-columns:repeat(2,minmax(0,1fr))">'
                            +figure(ref.as_uri(),'航拍原片 · 仅核对建筑','DJI_0860',preview)
                            +figure('Blender/weixue-0860.jpg','Blender · 27 个角点拟合，保留 4∶3 画幅','斜拍机位复核')
                            +'</div></details>')
            if k in NOTES:
                html.append('<p>'+NOTES[k]+'</p>')
            html.append('</article>')
        html.append('</section>')
    html.append('<section id="night"><h2>暮景与夜景</h2><div class="cols">')
    for k in more:
        period,label=k.split('--')
        caption=shots[label]+'　·　'+('暮景' if period=='evening' else '夜景')
        html.append(figure(k+'.png',caption,caption))
    html.append('</div></section></main></body></html>')
    (output/'index.html').write_text(''.join(html),'utf8')
    (output/'photo-paths.json').write_text(json.dumps(thumbs,ensure_ascii=False,indent=2),'utf8')
    print(len(keys),'pairs,',len(thumbs),'local reference views,',len(more),'evening/night captures')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--library',type=Path,default=HERE.parents[2])
    args=ap.parse_args()
    build(args.output.resolve(),args.library.resolve())
