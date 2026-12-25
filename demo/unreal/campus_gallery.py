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
('英才楼 · 实验楼','yingcai yingcai-west yingcai-detail yingcai-path yingcai-north yingcai-garden yingcai-sign yingcai-frame yingcai-return yingcai-oblique'),
('英才楼 · 大厅与题刻','yingcai-foyer yingcai-faculty yingcai-pine yingcai-globe yingcai-junk yingcai-porcelain yingcai-stone yingcai-cutter'),
('英才楼 · 北翼通道','yingcai-rise yingcai-stairs yingcai-landing yingcai-upper yingcai-corridor yingcai-entry yingcai-lobby'),
('英才楼 · 西梯与电梯厅','yingcai-turn yingcai-south yingcai-flight yingcai-lift yingcai-lift-west yingcai-plaza yingcai-esta'),
('英才楼 · 二层天井环廊','yingcai-loop-wall yingcai-loop-west yingcai-loop-turn yingcai-loop-south yingcai-loop-bridge yingcai-loop-north'),
('英才楼 · 科协与大创基地','yingcai-kexie yingcai-kexie-out yingcai-center yingcai-passage yingcai-meeting yingcai-studio yingcai-departments yingcai-workbench yingcai-microscope yingcai-215-door yingcai-215 yingcai-215-n5'),
('英才楼 · EC 与咖啡屋','yingcai-ec yingcai-ec-sign yingcai-ec-lab yingcai-ec-desk yingcai-ec-exit yingcai-window-walk yingcai-coffee yingcai-cane'),
('重点复核','houde-stair houde-glass weixue-vent address west-bridge ruoshui-road ruoshui-square hall'),
('校门与道路','campus east-gate west-gate north-gate west-inscription west-avenue ruoshui-stone ruoshui-plaza'),
('教学楼与实训','weixue weixue-entrance weixue-south houde zhuoyue engineering sakura zhizheng'),
('图书馆','library library-atrium library-history library-plaque library-stair library-desks library-gallery library-roof library-cover library-rear'),
('活动与体育','student-center student-entrance water-gallery gym gym-south track pool water-tower'),
('园林与水岸','shize-pavilion sculpture leshui leshui-gallery haiyuan-flowers'),
('食堂与宿舍','haiyuan heyuan dining housing dorm-three dorm-room corridor')]
REFS={
    'yingcai-foyer':'association/大厅朝天井',
    'yingcai-faculty':'association/学院展墙',
    'yingcai-pine':'association/落地画屏',
    'yingcai-globe':'association/大厅朝天井',
    'yingcai-junk':'association/大厅朝天井',
    'yingcai-porcelain':'association/回看西门',
    'yingcai-stone':'association/心系河海.png',
    'yingcai-cutter':'association/绞刀',
    'yingcai-kexie-out':'association/215与机电训练基地',
    'yingcai-loop-wall':'association/215与机电训练基地',
    'yingcai-loop-west':'association/215与机电训练基地',
    'yingcai-loop-turn':'y/DJI_0273',
    'yingcai-loop-south':'y/DJI_0347',
    'yingcai-loop-bridge':'local/英才楼天井-2-全景',
    'yingcai-loop-north':'local/英才楼天井-5-全景',
    'yingcai-215':'association/215室',
    'yingcai-rise':'association/北梯',
    'yingcai-lift':'association/电梯厅.png',
    'yingcai-lift-west':'association/电梯向科协.png',
    'yingcai-ec':'association/EC蓝门',
    'yingcai-ec-sign':'association/EC门牌',
    'yingcai-ec-lab':'association/EC工位',
    'yingcai-ec-desk':'association/EC侧面',
    'yingcai-center':'association/交流中心',
    'yingcai-studio':'association/科协二层-实拍/进门最左侧',
    'yingcai-meeting':'association/会议室',
    'yingcai-plaza':'association/215与ESTA',
    'yingcai-esta':'association/215与ESTA',
    'yingcai-215-door':'association/215与机电训练基地',
    'yingcai-workbench':'association/科协工位',
    'yingcai-departments':'association/科协总务部桌牌-实拍.png',
    'yingcai-microscope':'association/科协工位',
    'yingcai-passage':'association/会议室前厅',
    'yingcai-215-n5':'association/215室',
    'yingcai-ec-exit':'association/EC工位',
    'yingcai-window-walk':'association/二层示意.png',
    'yingcai-coffee':'association/咖啡屋',
    'yingcai-cane':'association/咖啡屋',
    'yingcai-entry':'e/94_英才楼入口2/cube_faces/face_b','yingcai-lobby':'e/93_英才楼入口1/cube_faces/face_f',
    'yingcai-corridor':'y/DJI_0357','yingcai-stairs':'association/北梯',
    'yingcai-landing':'association/北梯','yingcai-turn':'association/科协',
    'yingcai-south':'local/英才楼天井-5-全景','yingcai-flight':'association/科协','yingcai-kexie':'association/科协',
    'yingcai-upper':'y/DJI_0356',
    'yingcai-west':'e/93_英才楼入口1/cube_faces/face_f','yingcai-detail':'e/93_英才楼入口1/cube_faces/face_f',
    'yingcai-path':'e/93_英才楼入口1/cube_faces/face_l','yingcai-north':'e/94_英才楼入口2/cube_faces/face_b',
    'yingcai-return':'a/P1045891','yingcai-oblique':'y/DJI_0357',
    'yingcai-garden':'local/英才楼天井-5-全景',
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
    'yingcai-foyer':'近排是回归本分、回归常识，远排是回归梦想、回归初心。金色地球仪在天井门左边，红帆船在右边。',
    'yingcai-faculty':'蓝色展墙使用白色河海大学校徽，下方为机电工程学院中英文名和三组理念。对面三排银边蓝牌的左侧是缩小的校徽，未拍清的内文为示意。',
    'yingcai-pine':'木屏在地球仪左后方靠墙落地，画面朝西门。背墙与天井门齐平。画芯据实拍生成，底脚和尺寸为推定。',
    'yingcai-globe':'按实拍建模球体、倾斜转轴、铜圈和绞柱木座，球面地图按照片色调生成。',
    'yingcai-junk':'按天井门旁的木展台、红色帆骨和桅杆估算比例。铭牌小字无法辨认。',
    'yingcai-porcelain':'西门内侧两只瓷瓶按照片轮廓建模，山水纹饰借用生成画芯的局部。',
    'yingcai-stone':'左侧石顶较高，右肩缓缓下落。原笔刻槽保留描金，石脚可见两块黄石。背面和埋深按照片推定。',
    'yingcai-cutter':'东院绞刀头与台座，按照片轮廓恢复“疏浚技术教育部工程研究中心”题刻。',
    'yingcai-215':'215 暂按四对围合工位布置，两列都朝中央开口。组数与间距按室内净宽推定，仅在二楼。',
    'yingcai-rise':'北梯的弧形粉刷墙直接收到窗洞。上方两格固定，下方两扇外开，室内没有贴砖窗套和外凸窗台。五处半层按同一张照片复原，开窗角度为推定。',
    'yingcai-lift':'从西梯二楼北门出来，正对退入墙内的电梯。2F 层牌和按钮板按视频设置。电梯为静态关闭状态。',
    'yingcai-lift-west':'从西梯出来，面向电梯左转，经过消防箱和直角墙，进入广场后右手是科协 A217-1 蓝门。前方能看到与 215 同墙的 ESTA 标志。',
    'yingcai-ec':'电梯右侧的蓝门通向 EC，旁边的灰色双开门沿走廊向东。两处门洞分开。',
    'yingcai-ec-sign':'门号 A217-2，侧牌为「大学生创新实践2室」。两扇门上的手书福字贴图按近照生成。红纸贴合门板压花，保留两侧年画、菱形铁花和门禁。右扇打开，短门厅内另有木门。',
    'yingcai-ec-lab':'由 A217-2 蓝门和内木门进来。前两排双面各 12 位，靠窗一排单面 6 位。主区净宽约 7.50 米，三格连成一排约 5.40 米，左侧柜前通道约 1.48 米，尺寸按实拍推定。北墙一处三格窗，去窗廊走最左侧。',
    'yingcai-ec-desk':'从左侧往两排之间看。每排三大格，每格每面两人。实拍可见弧形侧挡、三抽屉、插座、方凳和网椅。椅凳混排位置为推定，省略个人物品。',
    'yingcai-center':'蓝门进来左转，前厅尽头的木门通向工作室。会议室正门在蓝字旁的侧墙上，两门互相垂直。根据 P1010707 两端的留白，深蓝烤漆字在净墙面居中。主行宽约 2.06 米，两端各留约 52 厘米，均为估算。',
    'yingcai-studio':'从木门往里看，四排八回，开口都朝中央通道。第一排左侧是总务部和创新实践部，右侧是电子技术部和竞赛服务部。第二排左侧是宣传部和软件技术部，右侧整回归主席团。第三、四排不挂牌。',
    'yingcai-meeting':'按修订草图改为矩形，净宽约 5.1 米，进深约 8.8 米，尺寸为推定。依照 2022 年 4 月 25 日录像，中间长桌，两侧奖柜，顶部为分格吊顶与投影仪。相框留空，证书和奖杯为示意。',
    'yingcai-loop-wall':'从 215 门前看向电梯厅，正对的是通向西梯的直角墙，向右沿窗廊走到南楼。墙位按校友红线修正。',
    'yingcai-loop-west':'机电题字左侧直通南楼。原先封路的灰门和背墙已移除。左侧是天井窗，右侧门数与间距为推定。',
    'yingcai-loop-turn':'看向南楼，向左转进入横廊。DJI_0273 显示相连的低楼屋面，转角位置按楼体估算。',
    'yingcai-loop-south':'沿南楼二层向东，到尽头左转上连桥。横廊走向、两侧分隔与灯具按窗跨推定，未取得室内底图。',
    'yingcai-loop-bridge':'向北走过架空车道和中段连廊。天井全景和航片能看到桥身与侧窗，内装为推定。',
    'yingcai-loop-north':'接回北翼内廊，前方是北梯，左转沿北翼经过电梯厅回到科协和 215。接入口按桥体轴线推定。',
    'yingcai-esta':'从挂 STC 牌的方柱右边量到科协门一侧的内墙角，模型净宽 3.78 米。校徽、院名、弧形题字和 ESTA 整组在这段墙上居中，最宽处左右各留约 70 厘米。',
    'yingcai-plaza':'面向 215，右门框紧邻白色方柱，STC 牌装在柱面。从柱边到内墙角，整组题字居中，两边各留约 70 厘米。215 门与 ESTA 中心相距约 3.31 米。右侧是科协蓝门。',
    'yingcai-215-door':'机电工程学院「学生创新与创业训练基地」题字墙与 215 垂直，左端通往南向窗廊。右侧蓝门是 215，侧牌为「大学生创新实践3室」。门距和窗廊门数为推定。',
    'yingcai-departments':'台牌按实拍复原，透明厚底座托住后倾的印刷内页。牌头为「信息学部物联网工程学院学生科协」。背景参考原图生成，英文小字按中文译配。六个部门各占半回，主席团独占第二排右侧整回。七块桌牌只放在前两排。',
    'yingcai-workbench':'证书墙下的长桌铺深绿防静电台垫，放置三组焊台和一台双目显微镜。普通工位不摆放桌面设备。证书只示意版式。',
    'yingcai-microscope':'斜双目镜筒、调焦旋钮、物镜红环、烙铁弹簧架和焊锡卷按照片建模。设备型号、数量、间距与线缆走向为推定。',
    'yingcai-passage':'对照等候区域的椅子、木门、灯和展柜。机位与 2022 年 4 月 11 日录像角度不同。',
    'yingcai-215-n5':'按照片复原 N5、N6 转角、蓝布隔板、浅色台面和方凳。其余工位数量与位置待核对。',
    'yingcai-ec-exit':'柜机左侧的深色木门单独通向窗廊。门的开向与窗跨位置按现有资料推定。',
    'yingcai-window-walk':'从 EC 出来向西，右边是外立面窗。左边先到咖啡屋，再到办公室。直走到会议室后门。手绘图右方为北。',
    'yingcai-coffee':'依据实拍中双人沙发、两侧木几和单椅的比例，咖啡屋与隔壁办公室的净尺寸暂取 3.10 × 4.46 米。弧背沙发、茶几、吧台、灯管和「创梦」照片墙参考实拍。双树干、鸟和照片绳从侧墙延至沙发背墙，墙贴按实拍引导生成，相框都留空。',
    'yingcai-cane':'清漆浅木桌沿进门左手的内窗摆放，四条黑色桌腿。桌面长约 1.26 米，两端比窗台各短约 1.5 厘米。黑色矮圆藤桌配四把藤椅，按校友说明补齐。窗的尺寸与桌椅间距为估算。',
    'yingcai-west':'西门正面。看三开间折面玻璃、实验楼金字、四级踏步和红十字花砖。',
    'yingcai-detail':'左柱为河海大学机电工程学院竖匾。中间半开门通向天井，两侧为固定窗。蓝牌小字和告示内容未辨清。',
    'yingcai-path':'全景93和航拍均可见树列。中间三处树位按两端间距估算，树冠随季节有别。井盖位置依据全景估计。',
    'yingcai-north':'若水广场南侧。核对退入门斗、右侧三块标牌、挑窗及沥青路口弧形侧石。',
    'yingcai-entry':'从内廊向若水广场看。全景 94 位于室外，门斗深度、墙裙、灯具及开门状态为推定。',
    'yingcai-lobby':'西门向北转入首层走廊。全景 93 能确认入口。转角和楼层索引的位置按大厅实拍与现有柱网推定。',
    'yingcai-corridor':'航拍只约束外墙和开间。暂按中间走道、两侧门洞布置，未标房号，房内未陈设。',
    'yingcai-stairs':'从三层进入北梯。实拍中扶手沿梯井布置，两侧靠墙处留空。右侧上行，左侧折返。',
    'yingcai-landing':'在三至四层之间回望。圆灯、上亮窗、深色竖栏与灰色踢脚参考北梯照片，五处平台重复布置。',
    'yingcai-turn':'对照科协上图。二楼西梯朝北开门，门扇各有方窗，门楣上是双格气窗。右侧有一台米黄色柜机。',
    'yingcai-south':'从北门内侧回看天井窗和两跑楼梯。梯段沿东西向，南面为窗。窗格沿用天井立面，梯井在窗跨中的精确位置待核。',
    'yingcai-flight':'沿梯段向东看。扶手、竖栏和水磨石参考科协上图，南侧上行、北侧返回的次序及每跑的级数仍为推定。',
    'yingcai-kexie-out':'站在科协门内面向南方，门外是广场。左侧为电梯厅直角墙和南楼窗廊，前方是机电题字，右侧是 215。实拍供定位，拍摄点与模型机位略有不同。',
    'yingcai-kexie':'出西梯正对电梯，向左走入广场，右转进科协。蓝门朝向广场，门位按照片估算。门楣 A217-1。左侧双面牌为「大学生创新实践1室」「学生科学技术协会」，右侧两块基地牌下方有指纹门禁。',
    'yingcai-upper':'六层走廊，最上层的上行口改为护栏。航拍只确认北翼外部轮廓，未取得楼层图。',
    'yingcai-return':'塔楼后墙的检修门、混凝土挑檐、短爬梯和两角天线。设备尺寸与线缆走向为近似。',
    'yingcai-oblique':'按2023年航拍核对塔楼露台、两侧斜梁开口与底层屋面板列。另见 P1046975。',
    'yingcai-garden':'从天井看门厅另一端和雕塑。全景5用来核对建筑与雕塑的相对位置，树冠、花期及停车情况会随拍摄时间变化。',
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


def yingcai_route(output):
    """The plan marker follows the same local coordinate frame as the model."""
    views=[]
    for name,group in SECTIONS:
        if not name.startswith('英才楼 · ') or name=='英才楼 · 实验楼':
            continue
        for key in group.split():
            title=VIEWS[key]['label']
            code,stem=REFS[key].split('/',1)
            ref=None
            if code=='association':
                file=stem if stem.endswith('.png') else stem+'.jpg'
                if (output.parent/'Yingcai'/file).is_file():
                    position=('bottom' if key=='yingcai-kexie' else 'top') if stem=='科协' else None
                    ref=dict(src='../Yingcai/'+file,position=position,
                             caption='校友手绘平面' if stem=='二层示意.png' else '实拍 · '+Path(file).stem)
            if key.startswith('yingcai-loop-') and code!='association':
                ref=dict(src='refs/'+key+'.jpg',position=None,caption='外部定位 · '+stem) if (output/'refs'/(key+'.jpg')).is_file() else None
            views.append(dict(key=key,title=title,short=title.split(' · ')[-1].split('（')[0],
                              group=name.split(' · ')[-1],pose=VIEWS[key]['pose'],note=NOTES[key],
                              reference=ref,night=(output/('night--'+key+'.png')).is_file()))
    template=(HERE/'yingcai_route.html').read_text('utf8')
    payload=json.dumps(views,ensure_ascii=False,allow_nan=False).replace('<',r'\u003c')
    sheets=[('外围与中庭/index.html','外围、大厅与题刻图集'),
            ('外围与中庭/心系河海-实拍对照.png','心系河海实拍对照'),
            ('外围与中庭/心系河海-UE对照.png','心系河海 UE 调整前后'),
            ('外围与中庭/心系河海-刻槽近景.jpg','心系河海刻槽近景'),
            ('外围与中庭/迎客松位置.png','西门大厅平面图'),
            ('外围与中庭/44-pine-context.jpg','画屏与地球仪'),
            ('外围与中庭/41-pine-angle.jpg','木屏靠墙侧视'),
            ('外围与中庭/45-pine-line.jpg','沿墙看天井门'),
            ('科协蓝门与广场.png','蓝门位置核对'),
            ('学术交流中心-题字对照.png','前厅题字对照'),
            ('学术交流中心-正面.jpg','正看深蓝题字'),
            ('英才楼二层-环廊与直角墙.png','二层环廊路线'),
            ('215标志-生成与上墙.png','215 标志近景'),
            ('北梯窗洞与215方柱.png','北梯窗洞与 215 方柱'),
            ('215门距与方柱.png','215 门距前后对照'),
            ('ESTA题字-中线核对.png','ESTA 整墙居中对照'),
            ('215转角-实拍对照.png','215 与科协入口'),
            ('英才楼二层-布局核对.png','二层平面图'),
            ('科协与215-工位布局.png','两室工位俯视图'),
            ('科协与215-实景对照.png','科协和 215 对照'),
            ('科协工作室-对称工位.png','科协部门分布'),
            ('科协工作室-后两排回看入口.jpg','从未挂牌的后两排回看入口'),
            ('科协工作室-八回俯视.jpg','四排八回俯视'),
            ('科协工作室-共同入口.jpg','共用开口与两侧桌面'),
            ('科协工作室-主席团整回.jpg','第二排右侧主席团整回'),
            ('科协桌牌-印刷.png','七块桌牌展开图'),
            ('科协桌牌-实拍对照.png','总务部桌牌与实拍'),
            ('科协-焊台与烙铁架.jpg','焊台与弹簧架'),
            ('科协工作台-实拍对照.png','工作台与实拍'),
            ('咖啡屋-清漆木桌.jpg','清漆桌面近景'),
            ('EC蓝门-手书福字.jpg','EC 门贴与门板压花'),
            ('EC蓝门-双扇.jpg','两扇门的红纸斗方'),
            ('EC实验室-30位.png','EC 30 位布置图'),
            ('英才楼二层-窗廊与家具.png','EC 至会议室平面图'),
            ('英才楼二层-宽度调整前后.png','房间加宽前后'),
            ('英才楼二层-实拍与新版对照.png','咖啡屋和 EC 实拍对照'),
            ('咖啡屋-走廊内窗与黄桌.jpg','咖啡屋内窗与清漆木桌'),
            ('咖啡屋-创梦与空相框.jpg','创梦墙贴'),
            ('英才楼二层-窗廊俯视.jpg','二层剖切俯视'),
            ('英才楼二层-平面图.pdf','家具平面图 PDF')]
    links='　'.join(f'<a href="../Yingcai/{file}" target="_blank" rel="noopener">{label} ↗</a>'
                   for file,label in sheets if (output.parent/'Yingcai'/file).is_file())
    template=template.replace('<!--floor-plans-->',links)
    (output/'yingcai.html').write_text(template.replace('/*view-data*/[]',payload),'utf8')


def build(output,library):
    media=library/'河海大学常州校区影像素材'
    roots={'a':media/'2023 校园实拍（第一批）','d':media/'校园实拍（第二批）/照片',
           'p':media/'2023 全景图 101 张','l':output.parent/'refs',
           'y':media/'倾斜摄影/2306 英才楼倾斜摄影'}
    roots['local']=library/'全景图'
    roots['association']=output.parent/'Yingcai'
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
                            'night--weixue-classroom','night--weixue-walk','night--weixue-lobby','night--weixue-hhu','night--houde-glass',
                            'evening--yingcai-west','night--yingcai-west','night--yingcai-corridor','night--yingcai-stairs',
                            'night--yingcai-turn','night--yingcai-south','night--yingcai-kexie')
                if (output/(k+'.png')).is_file())
    more.extend('night--'+k for k in keys if k.startswith('yingcai-') and 'night--'+k not in more
                and (output/('night--'+k+'.png')).is_file())
    thumbs={}
    def figure(link,caption,alt,preview=None):
        return (f'<figure><a href="{escape(link)}" target="_blank" rel="noopener">'
                f'<img loading="lazy" decoding="async" src="{escape(preview or link)}" alt="{escape(alt)}"></a>'
                f'<figcaption>{escape(caption)}</figcaption></figure>')
    html=[(HERE/'campus_gallery.html').read_text('utf8').replace('<!--count-->',str(len(keys))).replace('<!--sections-->',
        ''.join(f'<a href="#s{i}">{name}</a>' for i,(name,_) in enumerate(SECTIONS)))]
    for i,(name,group) in enumerate(SECTIONS):
        html.append(f'<section id="s{i}"><h2>{name}</h2>')
        if name.startswith('英才楼 · '):
            html.append('<p><a href="yingcai.html">按位置查看内廊、楼梯和日夜对照 ↗</a></p>')
        for k in group.split():
            label=shots[k]
            code,stem=REFS[k].split('/',1)
            folder=roots.get(code,library/'HHUC/RealStudy'/('V'+code)/'refs')
            ref=folder/(stem if stem.endswith('.png') else stem+'.jpg')
            html.append(f'<article id="{k}"><h3>{label}</h3><div class="cols">')
            if ref.is_file():
                short='refs/'+k+'.jpg'
                thumbs[short]=str(ref)
                preview=short if (output/short).is_file() else ref.as_uri()
                cap=('实拍全景' if code=='p' else '实拍参考')+'　·　'+stem
                if code=='association' and stem=='二层示意.png':
                    cap='校友手绘示意图 · 右侧为北'
                elif code=='association' and stem=='科协':
                    cap='物联网工程学院 · 2022 入学攻略 · 科协'+('下图' if k=='yingcai-kexie' else '上图')
                elif name in ('英才楼 · 北翼通道','英才楼 · 二层天井环廊') and code!='association':
                    cap='仅供外部定位，未拍到室内　·　'+stem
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
    yingcai_route(output)
    (output/'photo-paths.json').write_text(json.dumps(thumbs,ensure_ascii=False,indent=2),'utf8')
    print(len(keys),'pairs,',len(thumbs),'local reference views,',len(more),'evening/night captures')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--library',type=Path,default=HERE.parents[2])
    args=ap.parse_args()
    build(args.output.resolve(),args.library.resolve())
