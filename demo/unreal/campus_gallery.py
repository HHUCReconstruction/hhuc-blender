"""Build the local campus contact sheet. Reference photos stay on the owner's drive."""
from pathlib import Path
from html import escape
import argparse
import json
import os

HERE=Path(__file__).resolve().parent
VIEWS=json.loads((HERE/'roam/CampusViews.json').read_text('utf8'))
SECTIONS=[
('为学楼 · 院名与室内','weixue-iot weixue-cloud weixue-league weixue-classroom weixue-desk weixue-glassmark weixue-glassmark-angle weixue-extinguisher weixue-landing weixue-terrazzo weixue-blue weixue-b-stair weixue-b-hall weixue-b218 weixue-b219 weixue-b219-in'),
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
('若水广场','ruoshui-plaza ruoshui-square ruoshui-flag ruoshui-axes ruoshui-ground ruoshui-look ruoshui-bird ruoshui-curtain ruoshui-fountain ruoshui-drain ruoshui-stone ruoshui-brick ruoshui-garden'),
('若水广场 · 植被季相','ruoshui-bloom ruoshui-october ruoshui-march ruoshui-seed ruoshui-island ruoshui-white'),
('求是路与春花','qiushi-row weixue-wisteria weixue-bridge-vine leshui-plums ruoshui-shrubs'),
('厚德楼','houde-bridge houde-crest houde-well houde-skylight houde-whiteboard houde-lectern houde-lecture houde-window houde-seating houde-classroom houde-lobby houde-lobby-stair houde-entry houde-gallery houde-hallway houde-stair houde-arc houde-middle houde-westlink houde-m112 houde-stage houde-window-m112 houde-meeting houde houde-north-steps houde-forecourt houde-inscription houde-glass houde-roof houde-south houde-pit'),
('重点复核','weixue-vent address address-edge west-bridge ruoshui-road'),
('校门与道路','campus east-gate west-gate north-gate west-inscription west-avenue west-cainiao'),
('校门导览台','guide-west guide-north guide-east'),
('校道路牌','road-01 road-02 road-03 road-04 road-05 road-06 road-07 road-08 road-09 road-10 road-11 road-12'),
('外围与北二门','north-two north-two-road perimeter-graduate perimeter-haiyuan perimeter-northeast perimeter-east perimeter-yard perimeter-south perimeter-stand perimeter-walk'),
('卓越楼','zhuoyue-seats zhuoyue-down zhuoyue-up zhuoyue-court zhuoyue-close zhuoyue-lobby zhuoyue-ding zhuoyue-name zhuoyue-return zhuoyue-ring zhuoyue-wing zhuoyue-stair zhuoyue-entry zhuoyue-schools zhuoyue-business zhuoyue-iot zhuoyue-plate-edge zhuoyue-roof zhuoyue'),
('教学楼','weixue weixue-entrance weixue-heart weixue-south zhizheng'),
('工程训练中心','engineering engineering-west engineering-plates engineering-entrance engineering-hall engineering-doors engineering-cabinet engineering-stairs engineering-landing engineering-upstairs engineering-road engineering-gate engineering-court engineering-workshop engineering-roofs engineering-yard engineering-ramp sakura'),
('图书馆','library library-atrium library-history library-plaque library-stair library-desks library-gallery library-roof library-cover library-rear'),
('学生活动中心','student-center student-lane student-entrance student-foyer hall-aisle hall'),
('水文化长廊','water-gallery gallery-east gallery-poems gallery-lattice gallery-roof'),
('文体馆与运动场','gym gym-south track pool water-tower'),
('园林与水岸','west-arch west-buyun west-cranes west-birds west-azalea west-lilies shize-pavilion shize-script sculpture west-portraits west-reader west-huts rose-petals rose-walk rose-gate rose-pot rose-yard leshui leshui-gallery leshui-flowers leshui-bridge leshui-entry leshui-tablet haiyuan-orchid haiyuan-flowers'),
('河苑餐厅','heyuan he-entry he-one he-yellow he-market he-window he-minzu he-south-arches he-minzu-room he-two he-bench he-fish he-booth'),
('海苑餐厅','haiyuan hai-front hai-west hai-east dining hai-mint hai-two hai-round hai-three hai-wood hai-arc hai-stair-west hai-mural hai-stair-east hai-glass'),
('宿舍区','housing dorm-three dorm-room corridor')]
REFS={
    'weixue-b-stair':'field/物联直廊','weixue-b-hall':'field/物联直廊',
    'weixue-b218':'field/团委B218','weixue-b219':'field/传媒中心B219',
    'weixue-b219-in':'field/传媒中心室内20220921.png',
    'west-cainiao':'field/西门菜鸟驿站',
    'guide-west':'local/1-全景',
    'guide-north':'local/24全景',
    'guide-east':'e/03_北门门内/北门门内_10000x5000',
    'road-01':'local/1-全景',
    'road-02':'local/25-全景',
    'road-03':'local/37-全景',
    'road-04':'local/49-全景图',
    'road-05':'e/03_北门门内/北门门内_10000x5000',
    'road-06':'e/54_宿舍区3/宿舍区3_10000x5000',
    'road-07':'local/37-全景',
    'road-08':'local/36-全景',
    'road-09':'local/49-全景图',
    'road-10':'local/26-全景',
    'road-11':'local/24全景',
    'road-12':'p/英才楼-为学楼路口',
    'leshui-entry':'local/乐水园-2-全景图','leshui-tablet':'local/乐水园-8-全景图','haiyuan-orchid':'e/18_厚德楼-二食堂小路/cube_faces/face_f',
    'houde-inscription':'9/rock',
    'west-buyun':'gardens/clip0_17.6','west-birds':'gardens/clip11_9.5',
    'west-azalea':'gardens/clip1_10.7','rose-pot':'gardens/clip73_3.1','weixue-heart':'19/weixue',
    'rose-petals':'gardens/rose1_65.57','west-lilies':'gardens/clip6_14.1',
    'west-arch':'gardens/clip1_19.7','west-cranes':'gardens/clip6_14.1','west-huts':'gardens/clip3_1.0',
    'rose-walk':'gardens/clip68_3.4','rose-gate':'gardens/clip73_3.1','rose-yard':'gardens/clip74_1.6',
    'leshui-flowers':'gardens/clip115_14.6','leshui-bridge':'15/lspond',
    'zhuoyue-seats':'zy/seat.png',
    'zhuoyue-close':'zy/seat.png',
    'zhuoyue-ding':'zy/ding-ref.png',
    'zhuoyue-name':'zy/title-ref.png',
    'zhuoyue-down':'zy/down',
    'zhuoyue-up':'zy/up',
    'zhuoyue-court':'zy/seat.png',
    'zhuoyue-lobby':'e/95_卓越楼大厅/cube_faces/face_f',
    'zhuoyue-return':'e/95_卓越楼大厅/cube_faces/face_b',
    'zhuoyue-ring':'zy/down',
    'zhuoyue-wing':'zy/down',
    'zhuoyue-stair':'flight2/DJI_0374',
    'zhuoyue-schools':'zy/schools.png',
    'zhuoyue-business':'zy/schools.png',
    'zhuoyue-iot':'zy/schools.png',
    'zhuoyue-plate-edge':'zy/schools.png',
    'zhuoyue-entry':'e/96_卓越楼门口/cube_faces/face_f',
    'zhuoyue-roof':'flight2/DJI_0374',
    'houde-bridge':'hd/vr2165',
    'houde-crest':'hd/vr2385',
    'houde-well':'hd/well',
    'houde-skylight':'hd/vid5-2',
    'houde-whiteboard':'hd/vr2300',
    'houde-lectern':'hd/lectern',
    'houde-lecture':'hd/lecture',
    'houde-window':'hd/curtain',
    'houde-seating':'hd/seats',
    'houde-classroom':'hd/vr2260',
    'houde-lobby-stair':'p/厚德楼大厅',
    'houde-north-steps':'flight2/DJI_0399',
    'houde-forecourt':'flight2/DJI_0398',
    'houde-lobby':'e/15_厚德楼大厅/cube_faces/face_b',
    'houde-entry':'p/厚德楼大厅',
    'houde-gallery':'hd/bridge',
    'houde-hallway':'d/P1046206',
    'houde-stair':'hd/stair',
    'houde-arc':'a/P1034213-frame',
    'houde-middle':'d/P1046208',
    'houde-westlink':'hd/vid5-2',
    'houde-m112':'hd/m112-front.png',
    'houde-stage':'hd/m112-stage.png',
    'houde-window-m112':'hd/m112-windows.png',
    'houde-meeting':'hd/m112-back.png',
    'houde':'p/厚德楼门口',
    'houde-glass':'p/厚德楼东边路',
    'houde-roof':'hd/vid4-2',
    'houde-south':'d/P1046208',
    'houde-pit':'d/P1046210',
    'north-two':'e/01_北二门/cube_faces/face_b',
    'north-two-road':'flight2/DJI_0387',
    'perimeter-graduate':'e/86_研究生楼/cube_faces/face_l',
    'perimeter-haiyuan':'e/01_北二门/cube_faces/face_b',
    'perimeter-northeast':'flight2/DJI_0418',
    'perimeter-east':'p/东门',
    'perimeter-yard':'flight2/DJI_0369',
    'perimeter-south':'oblique/DJI_0752',
    'perimeter-stand':'flight2/DJI_0617',
    'perimeter-walk':'flight2/DJI_0676',
    'engineering-west':'12/port',
    'engineering-plates':'12/front',
    'engineering-entrance':'12/plaqueL',
    'engineering-hall':'12/hallwide',
    'engineering-doors':'12/entry',
    'engineering-cabinet':'12/displays',
    'engineering-stairs':'12/fgate',
    'engineering-landing':'12/plan12',
    'engineering-upstairs':'12/plan12',
    'engineering-road':'12/fly',
    'engineering-gate':'12/fence',
    'engineering-court':'12/inner',
    'engineering-workshop':'12/inner',
    'engineering-roofs':'12/over',
    'engineering-yard':'12/lot',
    'engineering-ramp':'12/ramp',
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
    'weixue-vent':'a/P1032240',
    'yingcai-sign':'4/p342','yingcai-frame':'a/P1045268','address':'a/P1032047','address-edge':'a/P1032047','west-bridge':'p/师泽亭风景',
    'ruoshui-ground':'d/P1046976','ruoshui-look':'p/旗杆2',
    'ruoshui-bloom':'sq/99','ruoshui-october':'sq/21','ruoshui-march':'sq/30',
    'ruoshui-seed':'sq/43','ruoshui-island':'sq/14','ruoshui-white':'sq/51',
    'qiushi-row':'p/英才楼-为学楼路口','weixue-wisteria':'p/为学楼1C风景',
    'weixue-bridge-vine':'spring/2023-04-09_a924a0377a71bee068',
    'leshui-plums':'p/旗杆东边大路','ruoshui-shrubs':'sq/Q02',
    'ruoshui-flag':'p/旗杆1','ruoshui-axes':'p/旗杆2','ruoshui-bird':'d/P1046976',
    'ruoshui-brick':'2/branchview','ruoshui-garden':'2/walkview','ruoshui-drain':'2/stoneview',
    'ruoshui-fountain':'2/walkview','ruoshui-curtain':'2/stoneview',
    'ruoshui-road':'19/p72','ruoshui-square':'d/P1046976','hall':'10/hall','campus':'11/all',
    'east-gate':'p/东门','west-gate':'p/西门外','north-gate':'p/北门外','west-inscription':'p/西门外',
    'west-avenue':'19/w6','ruoshui-stone':'p/旗杆1','ruoshui-plaza':'15/h704_2290',
    'weixue':'p/为学楼1BC间风景','weixue-entrance':'19/weixue','weixue-south':'p/为学楼1BC连廊',
    'yingcai':'y/DJI_0345','zhuoyue':'15/p716','engineering':'p/工程中心',
    'sakura':'13/p275','zhizheng':'11/airm','library':'l/old221','library-atrium':'l/main',
    'library-stair':'l/st51.4','library-desks':'l/old571','library-gallery':'l/display',
    'library-roof':'l/old629','library-cover':'l/entry','library-rear':'l/n1378',
    'student-center':'10/centers','student-entrance':'10/center','water-gallery':'10/west',
    'student-lane':'e/32_礼堂门口/cube_faces/face_l','student-foyer':'10/center',
    'hall-aisle':'10/hall','gallery-east':'10/east','gallery-poems':'10/water',
    'gallery-lattice':'10/wtext','gallery-roof':'e/48_水文化长廊/cube_faces/face_u',
    'gym':'19/gymfront','gym-south':'p/体育馆西边路','track':'10/track','pool':'d/DSC05327',
    'water-tower':'p/水塔','shize-pavilion':'15/p660','sculpture':'15/stat_detail','west-reader':'15/scLeft','west-portraits':'15/stat_detail','shize-script':'15/szmask',
    'leshui':'15/lspond','leshui-gallery':'15/gallery','haiyuan-flowers':'d/P1046049',
    'housing':'11/all',
    'dorm-three':'11/third2','dorm-room':'11/room','corridor':'11/corridor'}
NOTES={
    'ruoshui-bloom':'从旗台北侧向东，对比夏末黄花与秋季果序。树种暂按栾树型推定。',
    'ruoshui-october':'10 月实拍可见旗台和草花。切换到初秋或深秋查看，花丛边界为推定。',
    'qiushi-row':'深秋看路牌和英才楼路口之间六个树池。树种未定，中间两处按可见白干与相邻间距估位。',
    'weixue-bridge-vine':'切到紫藤花期，从蓝面连廊看越过白栏的花枝。4 月 9 日原片从楼上俯拍，根部被挡，位置按挑台推定。',
    'weixue-wisteria':'切到紫藤花期。方柱、横梁和垂花以天井全景及 2023 年 4 月 4 日的照片为依据。',
    'leshui-plums':'冬末沿砖路朝书山路看红梅，身后有白梅。位置按 2022 年 2 月 22 日的视频推定。',
    'ruoshui-shrubs':'春季长出红梢。影像可见修剪球灌，石楠的品种判断和暮春白花均为推定。',
    'ruoshui-march':'3 月实拍里的五瓣紫花，位置推定。切换到春芽与草花查看。',
    'ruoshui-seed':'4 月步石北侧的草穗，切换到春芽与草花查看。',
    'ruoshui-island':'9 月树池长叶间的紫色穗状花序，切换到夏末或初秋查看。',
    'ruoshui-white':'6 月题名石下可见零星白色花头，按夏季草坪推定。',
    'weixue-b-stair':'左侧短梯通往绿门，右侧院牌贴在封闭小房间窗下。下行经过房间底部，转弯位置与踏步数按影像推定。',
    'weixue-b-hall':'沿蓝色外廊直走，右手依次经过 B216、B217、楼梯口、B218 和 B219。',
    'weixue-b218':'团委办公室。用入学攻略的门口近照核对金色椭圆门牌和左侧锁具。室内暂留空。',
    'weixue-b219-in':'左边是木质拼桌，右边是灰格桌。公告栏和挂钟按补图布置在灰格桌旁。桌长、椅位和门扇开启方向为推定。',
    'weixue-b219':'传媒中心。校友确认与 B218 等大，朝向同一条内廊的两扇门分布在墙的两端。',
    'west-cainiao':'进西门右转，文体馆西侧靠围墙。门头和货架参照 2022 级入学攻略，进深和树位为推定。',
    'guide-west':'文体馆一侧，导览台斜放在树池外的圆弧转角。',
    'guide-north':'河苑民族餐厅北端。简介和地图分成两块，四角螺栓固定。',
    'guide-east':'厚德楼一侧，斜对门卫。侧面云水纹按补图复原，背面排布推定。',
    'road-01':'西门内人行道的树池，靠文体馆一侧。',
    'road-02':'图书馆向西门的林荫道南缘。',
    'road-03':'旗台东面第一根灯旗旁，朝向随道路略偏转。',
    'road-04':'厚德楼西侧限速牌附近，与近景 P213 对照。',
    'road-05':'东门内停车带尽头，路名经校友确认。',
    'road-06':'书山路通往研究生公寓的岔口，具体位置按背景楼体推定。',
    'road-07':'沿若水路朝旗台看，右侧是通往宿舍的书山路。蓝杆在双挡车桩旁的东侧草地，靠近双格果皮箱。',
    'road-08':'工训西门台阶北侧，靠两棵树之间。',
    'road-09':'从若水路向北看，蓝色路牌在右侧白杆后方，左侧树下是乐水园题名石。',
    'road-10':'站在为学楼门前看人文河海，蓝杆在四联灯左侧、刷白树干旁的麦冬树穴里。',
    'road-11':'从北门往南走，右手是河苑东墙。11 号在民族餐厅双拱台阶左侧、独立花池的南端。',
    'road-12':'为学楼东侧与英才楼西侧之间，白色横臂杆旁。',
    'leshui-entry':'沿若水路向园内看，方亭以东的弯道是推定入口。全景只作园路和树木参考。',
    'leshui-tablet':'从若水路入园，题石在小路左侧，左前方有一株小树。近照确认了左右关系，具体路口按全景和路缘开口推定。',
    'haiyuan-orchid':'全景 18 可见东岸配石、路口石墩和沿岸芦叶，青绿色阴刻沿石面起伏。',
    'houde-inscription':'主楼北草地，浅金阴刻、砂砾石面和小配石。未辨清的小款留空。',
    'houde-bridge':'视频转身前，玻璃栏板朝向门厅，另一侧是三幅黑框校园照。画芯采用校园模型渲染图。',
    'houde-crest':'校徽和校名采用学校官方矢量轮廓。腰线上的建筑剪影据视频近似，无法辨认的小告示未复刻。',
    'houde-well':'现场截图中红箭头所指位置为挑空。分段、净宽及过桥间距按窗轴推定。',
    'houde-skylight':'航拍可见弧形采光带。一楼至弧顶没有封板，井口分段仍待核对。',
    'houde-whiteboard':'视频中左侧为木门和高窗，白板右侧滑板落低。讲桌独立放在地台上，台阶高度和教室所在楼层为推定。',
    'houde-lectern':'2023 年 5 月近照中，讲桌与白板之间能站人。两扇木门各带一条竖窗，上方共用一块气窗。讲桌的宽度、地台边界和高差按照片估计。',
    'houde-lecture':'窗边照片能看到投影幕。暂按讲台近照把幕布放在白板左侧，两组照片是否在同一间教室拍摄仍待确认。',
    'houde-window':'对照实拍制作帘褶、栏杆和横向分格。窗帘开合与桌距按照片估计。',
    'houde-seating':'实拍可见三块座区、两条过道和后排靠窗的木门。按十排推定，后门外的小平台和踏步没有影像依据。',
    'houde-classroom':'三楼南排普通教室按长窗带推定，宽约 10.3 米。左图用来核对桌椅和窗带，无法确认拍摄楼层及房间分隔。',
    'houde-lobby-stair':'从时钟屏右侧进入，向上折返到二楼桥廊。全景只拍到入口，梯段和平台按层高推定。',
    'houde-north-steps':'从北侧石坪看平台，台阶从两端沿窗下行。扶手样式和踏步数量按影像估计。',
    'houde-forecourt':'航拍可辨认平台前的矩形石坪和三条斜向园路。2025 年照片只用于建筑和硬质场地定位，植被沿用早期模型。',
    'houde-lobby':'正对时钟屏，左侧黑石门套内是实墙，右侧进去上楼。两翼从侧门进入。楼梯折返位置按楼层高度推定。',
    'houde-entry':'正门中间两扇玻璃门打开，侧面保留固定玻璃和拉手。',
    'houde-gallery':'二楼临空玻璃栏板带金属压顶，桥下保留筒灯。',
    'houde-hallway':'走廊木门、踢脚和地面黑线参照实拍，进深和开间据外窗估计。',
    'houde-stair':'根据楼梯平台照片核对偏心立柱、横杆、内侧竖杆和水磨石。',
    'houde-arc':'实拍可辨弧窗和转角，背后的梯段长度、踏步高度为推定。',
    'houde-middle':'外墙可见两道窄窗。梯间位置与折返方向按走廊和退台推定。',
    'houde-westlink':'西侧附楼首层用途已确认。连廊、门口和门牌按现有外形推定。',
    'houde-m112':'一楼 M112。从中央过道看投影幕、讲桌和侧门。活动照片可见白椅套、木长桌和条形吊顶，未加入临时横幅。',
    'houde-stage':'从舞台回看，两侧是棕色褶帘和落地窗，后方保留双入口和内窗。后门位置和窗幅按照片估算。',
    'houde-window-m112':'侧看落地窗、竖灯和连排长桌。白椅套正面使用项目中的校徽和校名，枣红滚边绕过椅背。',
    'houde-meeting':'左图拍摄于一楼 M112。二楼沿用一楼的座区、舞台和窗帘布置，未标房号。每层 12 排、162 席为估计。',
    'houde':'正门左侧长窗下是架高平台，两侧下阶，梯前有一片石坪和三条斜向园路。栏杆形式和台阶尺寸为推定。',
    'houde-glass':'半圆玻璃窗内有独立平台、偏心立柱和折返梯。',
    'houde-roof':'航拍可见主楼连续采光带、退台和西侧斜置的椭圆附楼。',
    'houde-south':'卓越楼方向看厚德楼，南墙按照片补成对高窗和长窗开口。',
    'houde-pit':'保留橙色方向箭头、蓝牌和红色横管。只建至照片能看见的平台。',
    'north-two':'全景 01 与第二组 DJI_0387 确认位置。拱顶双扇门按照片闭合，门柱外不放临时货架。',
    'north-two-road':'研究生楼与海苑之间的通道，外侧接人行横道，门西为车棚。',
    'perimeter-graduate':'全景 86 可见白色实墙、深色立柱、压顶和水泥通道。',
    'perimeter-haiyuan':'方管车棚沿白墙布置，铁门另一侧换成浅色金属栏杆。',
    'perimeter-northeast':'航拍可见沿街墙柱和转角退让。折线、栏高与树冠下的细部为估计。',
    'perimeter-east':'晋陵北路一侧用低墙和通透铁栏，杆距与柱头细节为推定。',
    'perimeter-yard':'蓝色弧棚在校内。棚后接实墙，南侧不留通道。',
    'perimeter-south':'由实训场南界接到为学楼后巷，折点按建筑和现有南界推定。',
    'perimeter-stand':'临街房本身构成校界。按看台长度推定开间，未还原具体商户和店名。',
    'perimeter-walk':'两端栏杆收在山墙，檐下保留人行道、树池和店铺出入口。',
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
    'weixue-vent':'P1032240 局部细节与 DJI_0860 屋面分缝、管位吻合，判断在北院。两侧窗宽、上下窗间距和低矮百叶按砖缝估计。遮挡部分及拍摄站位为推定。',
    'yingcai-sign':'西立面正拍及全景 93。对照中央瓷砖墙上的蓝字，留意“才”的主竖、“英”的两个方孔和“楼”的木字旁。字壳厚度按模型保留，未经实测。',
    'yingcai-frame':'对照金属细框、密封条和挂线。两侧茶色玻璃在日景和暮景中的反射不同。窗外的街区只做远景。',
    'address-edge':'沿墙看搪瓷门牌。按实拍将牌面厚度估作 4.2 毫米，白边和文字按印刷层处理。',
    'address':'核对东门右侧蓝色门牌的路名、门号、邮编和包边。',
    'west-arch':'由水面看贯通拱洞、两侧条石与坡顶栏板。',
    'west-buyun':'从鹤池看桥心浅灰石板。步雲橋三字阴刻，刻深根据影像推定。',
    'west-birds':'展翼鹤为深色长颈，俯首鹤的深色喙尖落在浮叶上方。背面和旧漆分布按侧面推定。',
    'west-azalea':'竹后石岸有紫红花丛，按春季杜鹃建模。株数、品种和桥南位置为推定。',
    'rose-pot':'沿花圃内道向西看，右侧的白栅栏、叠盆和缸栽红花树按补照建模。',
    'weixue-heart':'参考夜间照片。复用校徽矢量轮廓，临时灯牌摆位推定，晚间亮起。',
    'west-cranes':'对照航拍中的展翼和俯首两只鹤，睡莲分布随季节变化。',
    'west-huts':'池边蓝顶双风帽和邻屋，立面遮挡处按航拍推定。',
    'rose-walk':'为学楼南小路向西看，粉白蔷薇沿南侧铁格攀爬。',
    'rose-gate':'沿花架内侧的草缝石板路看灰瓦院门。',
    'rose-yard':'灰瓦门背后的温室和倚墙披棚，后院格局推定。',
    'leshui-flowers':'折梁之间留出空隙，白花主要分布在廊架两端。',
    'leshui-bridge':'低拱桥身、红砖错缝和桥边水草。',
    'west-bridge':'在全景中看桥身两侧的石柱与压顶。水面反射由两种渲染器分别计算。',
    'ruoshui-road':'核对梧桐树干、下部刷白、林荫和路面伸缩缝。路面另参考 2023 年 3 月移动延时。',
    'ruoshui-square':'按英才楼楼顶夏季实拍调整局部草色。检查汀步、旗台与树线，照片拍摄方向不同。',
    'student-center':'可从屋顶核对礼堂、后台高跨、北侧附房与两排五跨膜峰的位置。',
    'student-lane':'按全景 32 核对黄网格、石椅和北侧棕榈。树根位置和路灯间距为推定。',
    'student-entrance':'十级石阶通向玻璃门，雨篷拉杆和竖向百叶按正面实拍布置。',
    'student-foyer':'门厅平进，从左右两侧入场。参考图只拍到门外，门厅饰面和侧门宽度未实测。',
    'hall-aisle':'观众席两侧直通前排，门厅与通道之间没有内楼梯。疏散门位置按外墙开间推定。',
    'hall':'双屏、灯架、红灯笼、软座和吸声带按内景复原。暂排 22 排、每排 28 席，座号和照明强度为推定。',
    'water-gallery':'从东口向西看礼堂附房、花格和诗墙。路锥与短线采用全景 48 拍摄时的布置。',
    'gallery-east':'向东回看礼堂北侧出口、外机和高窗。门窗内退，墙裙与窗下实墙相接。',
    'gallery-poems':'水字三道开口贯穿墙身，薄框诗牌按正面近照排列。收边和墙厚为推定。',
    'gallery-lattice':'四面冰裂纹花格，一面透空，三面夹画。扁铁节点按图估算。',
    'gallery-roof':'全景 48 向上可见膜下桁架、吊灯和拉索，节点尺寸与光通量为推定。',
    'campus':'航拍仅覆盖部分校区。校外街区按 2023 年地图和航拍概建。',
    'ruoshui-flag':'运行中观察旗尾的起伏。旗杆一侧固定，五星印在布面上。照片只用来确定旗台位置。',
    'ruoshui-ground':'沿草缝核对汀步。近处有零散草簇，参考图仅用于判断草坪色斑和通行方向。',
    'ruoshui-look':'从草坪一侧平视旱喷，核对树荫、草地与喷水范围。',
    'ruoshui-axes':'看汀步与椭圆铺地的关系，远端题名石在步道轴线右侧。',
    'ruoshui-bird':'过中心的格栅短，两侧长。格栅长度和间距按航拍估计。',
    'ruoshui-drain':'砖缝、箅板、铜喷嘴与贴地灯盘。喷嘴数量按可见间距推算。',
    'ruoshui-fountain':'从题名石后的林下看向旗台。日景用自然光照亮水花，暮景与夜景加入暖色投光。实拍用于核对树列和步道。',
    'ruoshui-curtain':'从草坪正对三条格栅。三种光照下都能看到五束主喷水柱和两道内拱水帘。',
    'ruoshui-brick':'红灰砖双块交替编织，路缘沿草坪转弯。实拍取自园路分岔。',
    'ruoshui-garden':'核对卵石小径、树池和弧脚水磨石坐凳，树冠与夏季航拍对照。',
    'ruoshui-stone':'对照正面照看主石宽底、右肩与配石，近看原笔阴刻和落款。',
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
    'sculpture':'scRight 是师生与飞鸟的侧面。眼镜、手势、外套和鸟翼按正背面核对。人物五官与衣褶推定。',
    'west-reader':'scLeft 对应低头捧书的坐像。正面参考 2021 年 1 月视频，背面和座石进深推定。',
    'west-portraits':'眼镜和手势按实拍校正。五官、衣纹由生成的白石研究图推定，分别烘焙石色、法线和粗糙度。',
    'shize-script':'師澤亭从右向左读，金字出木面约 5 毫米，遮挡处笔形推定。',
    'west-lilies':'水面留出倒影，浮叶层仅保留一套。叶群分布和花量推定。',
    'rose-petals':'粉白复瓣与花药，开花密度随藤蔓高度变化。',
    'sakura':'环坛白花和弧道低叉粉花分批开放，保留草坪绿冠与疏枝。外围树位和品种为推定。'}


NOTES.update({
    'zhuoyue-seats':'四个字母采用湖蓝色软包、圆弧座边和同色滚边。按本次取舍，字母间留空，省去照片里不易辨认的黑色物件。',
    'zhuoyue-down':'从十一层南侧护栏向下看。地面的深色分格延伸至陈列柜，中央包柱贯通到顶。',
    'zhuoyue-up':'先按室内仰照确定切角、通柱和深色分格，再用屋顶航片校核玻璃顶与两侧机房。竖幅渲染保留实拍的长边。',
    'zhuoyue-court':'中柱两侧的陈列柜与柱面大致齐平，两边留出青花瓶壁龛。陈列册页采用校园模型渲染图。',
    'zhuoyue-close':'从字母座凳看向双列木柜。柜体深约 47 厘米，层板角度、下柜门和把手按照片推定。',
    'zhuoyue-name':'题座保留隶书「先師孔子」，根据照片重制成浅浮雕金字。上下模糊的小字和落款均省略。',
    'zhuoyue-ding':'四足方鼎有弯耳、折沿、分节足环和四面浮雕。铸纹与黑漆座上的圆纹为近似复原，未补写模糊的文字。',
    'zhuoyue-lobby':'孔子像、青花瓶按大厅全景重建。原图面部被打码，木雕与青花纹理由生成图近似，横幅仅复原可辨标题。',
    'zhuoyue-return':'从内侧绕过展墙，经玻璃双开门回到前坪。门扇设为开启，便于漫游。',
    'zhuoyue-ring':'二至十一层按同一套包梁、五道横杆和金属扶手复原。走廊宽度按照片估计。',
    'zhuoyue-wing':'从西侧长廊向天井看。两翼通道按外墙进深推定，房间仅保留分隔、门和窗边可见部分。',
    'zhuoyue-stair':'两侧楼梯的具体位置与梯跑方向缺少室内实拍，按屋面结构暂设。航片仅供定位。',
    'zhuoyue-schools':'面向北门，左柱是商学院，右柱是河海大学物联网工程学院。毕业合照用于定位，银色金属材质按校友回忆复原。',
    'zhuoyue-business':'商学院。左列英文按校方英文名称排印，牌面尺寸与字距按照片估算。',
    'zhuoyue-plate-edge':'斜看不锈钢折边与柱面的接缝。合照看不清侧面，暂估折边深 32 毫米，背板厚 3 毫米。',
    'zhuoyue-iot':'河海大学物联网工程学院。英文参考校方资料，未能逐字辨认原牌。',
    'zhuoyue-entry':'北立面按全景 96 和西北角照片校正。白色竖框之间区分浅灰面砖、中灰窗间板和蓝灰镀膜玻璃。',
    'zhuoyue-roof':'比较天窗、两侧机房和机组位置。2025 年航拍只用于核对硬质结构。',
    'zhuoyue':'对照西北角实拍与航拍，核对银灰山墙、两翼竖向收边和中部窗带。光照及机位与实拍有差异。',
    'engineering-west':'对照四根门柱、三道台阶、二楼浅色帘和三楼后退的转角玻璃。',
    'engineering-plates':'左牌为「河海大学常州校区工程训练中心」，右牌为「江苏省实验教学示范中心」。两块竖牌贴柱安装，折边深度约 12 毫米，英文小字和折边尺寸为推定。',
    'engineering-entrance':'校道一侧七个树池延续原有位置，入口一跨留通。',
    'engineering-hall':'「求实　创新　厚德　博学」采用重制的烤漆立体字。展板使用河海大学官方校徽，楼层分隔及正文小字保留实拍。',
    'engineering-doors':'玻璃门朝室内开启，保留蓝色防撞带。中柱和固定玻璃上的两处临时告示已移除。',
    'engineering-cabinet':'「拓路前行　领跑未来」下方是两块工程教育认证展板，中缝的水印和两侧题头均使用河海大学校徽。',
    'engineering-stairs':'实拍可见楼梯起步和固定玻璃。踏步数、栏杆细节和灯位按层高推定。',
    'engineering-landing':'楼梯走向参考入口，折返平台与净高按楼层图和层高推定。',
    'engineering-upstairs':'依楼层图布置单侧走廊，门洞、房间进深和灯具为推定，未按设备清单布置。',
    'engineering-road':'沿西立面看行道树、墙裙、路缘和窗台。',
    'engineering-gate':'对照门垛、双扇铁门、门内针叶树与柏油路。',
    'engineering-court':'航拍可见两座工场之间的狭长树岛和环通路，树种与个别树位为推定。',
    'engineering-workshop':'工场开间与卷帘门细部为推定，未复原内部机床。',
    'engineering-roofs':'对照两座低拱屋盖、主楼平屋顶分缝、彩钢附房和林带。',
    'engineering-yard':'现浇地坪保留大板分缝、黄黑弯线和场边排水。',
    'engineering-ramp':'参考双向坡道、墙上泄水位置和训练场南侧树线。',
})


# Canteen references remain local. Full panoramas can contain identifiable people.
REFS.update({
    'heyuan': '10/heyuan',
    'he-entry': 'dn/rf0',
    'he-one': 'dn/rf1',
    'he-yellow': 'dn/rf1',
    'he-market': 'dn/rf2',
    'he-window': 'dn/rf3',
    'he-minzu': 'dn/minzu.png',
    'he-south-arches': 'e/90_一食堂入口/cube_faces/face_r',
    'he-minzu-room': 'd/P1045028',
    'he-two': 'e/89_一食堂二楼/cube_faces/face_b',
    'he-bench': 'd/P1045028',
    'he-fish': 'dn/guide0',
    'he-booth': 'dn/guide0',
    'haiyuan': '10/d704_23',
    'hai-front': 'e/08_二食堂出口/cube_faces/face_f',
    'hai-west': 'e/08_二食堂出口/cube_faces/face_f',
    'hai-east': 'e/11_二食堂入口/cube_faces/face_f',
    'dining': '10/one',
    'hai-mint': 'e/12_二食堂一楼/cube_faces/face_f',
    'hai-two': '10/two',
    'hai-round': 'e/09_二食堂二楼/cube_faces/face_r',
    'hai-three': '10/three',
    'hai-wood': '10/three',
    'hai-arc': 'e/09_二食堂二楼/cube_faces/face_f',
    'hai-stair-west': 'e/08_二食堂出口/cube_faces/face_f',
    'hai-mural': 'dn/guide1',
    'hai-stair-east': 'e/11_二食堂入口/cube_faces/face_f',
    'hai-glass': 'e/12_二食堂一楼/cube_faces/face_r',
})
NOTES.update({
    'heyuan': '转角窗与侧窗嵌进墙内，蓝色立体字贴墙。两端圆弧止于外侧，内侧为平直白墙和瓷砖墙裙。',
    'he-entry': '蓝筐在回望大门的左侧，绿色轮桶在右。转角门上有亮窗，两端是楼梯。梯跑转向按层高推定。',
    'he-one': '黄色弯板连体椅、白色方格顶和灰色水磨石。一楼桌排间距按侧窗开间估算。',
    'he-yellow': '薄桌面下设斜撑，座面与靠背做成连续弯板。',
    'he-market': '靠东梯的店面右侧敞开，左侧是饮料柜、卧柜、收银台与零食架。商品、后墙进深和柜数为推定，中文店名留空。',
    'he-window': '红色等候线与转角灯箱按实拍布置。饮料档口的店名留空，饮品图案按照片近似重绘。',
    'he-minzu': '北门全景 24、02 中的双拱在河苑东墙北端。面对餐厅时左拱是绿牌玻璃门，右拱是固定窗，求是路牌在左侧花池。泳池一侧没有入口。台阶与海报尺寸按画面估算。',
    'he-south-arches': '全景 90 里，南面两拱在中线交接。对照拱脚侧板、浅色内衬和黄色包边，右侧入口下部被车遮挡。',
    'he-minzu-room': '按校友指定，白桌蓝凳采用河苑二楼款式。左图只参考桌椅，三列四排共 12 桌，室内分隔和桌数为推定。',
    'he-two': '横跨餐区的双细杆上间隔吊黑灯和红灯笼，窗边为蓝色连凳。排数及盆栽位置推定。',
    'he-bench': '按二楼近照复原连续蓝色凳板、方管框架、桌边包圆和窗下瓷砖。',
    'he-fish': '本地全景可见红椅。鱼浪墙按左图的第 6 张重绘，东翼具体位置和后期是否保留均未核实。',
    'he-booth': '按左图 7、8 重建双向窗、回形凹顶、木壳绿卡座和黑椅圆桌。实际分区范围和桌数未核实。',
    'haiyuan': '航拍与两侧全景共同定位弧形餐厅和东西楼梯。',
    'hai-front': '入口绿字按照片读作“扬子餐厅”。塔楼保留海苑餐厅楼名。',
    'hai-west': '竖窗旁的西梯为橙底白字「九斗粮餐厅」。主入口另挂「扬子餐厅」。展板内容、梯跑与转向推定。',
    'hai-east': '在弧幕末端的凹廊右侧上楼。左手玻璃门通一楼，楼上是直段幕墙。',
    'dining': '一楼薄荷绿靠背、米黄抛光砖，黑色格栅间悬挂中国结。',
    'hai-mint': '座背后有三道弯管。座位和桌板由同一副黑色钢架支承。',
    'hai-two': '蓝色条形吊顶、多臂吊灯、柱上电视和彩色档口。文字取自本地全景，档口间隔和排列为估算。',
    'hai-round': '四枚带翻边的圆凳靠横梁连成一组，中间为桌板立撑。',
    'hai-three': '三层使用深色木作、软垫座椅和玻璃桌面。厅内挂旗、电视参照旧全景。',
    'hai-wood': '木框靠背在软垫上方留提手孔，桌上有玻璃覆面和纸巾盒。',
    'hai-arc': '弧背橙椅、黑色单柱桌、横栏和笼形吊灯。2018 年图 15、16 对应全景 09 的窗边，桌数按弧长估算。',
    'hai-stair-west': '竖向窗带旁的梯厅。外部入口已确认，梯间布置按体量推定。',
    'hai-mural': '左图 18 确认彩绘在一至二楼之间。树影、小熊与雨伞按照片重绘，西梯位置为推定。',
    'hai-stair-east': '东楼梯独立从凹廊进入，内部折返方向与平台尺寸为推定。',
    'hai-glass': '圆柱、落地玻璃和吊顶按一楼全景对照，窗外可见前坪。',
})


def canteen_route(output,thumbs):
    folder=output.parent/'Canteens'
    folder.mkdir(exist_ok=True)
    items=[]
    for name in ('河苑餐厅','海苑餐厅'):
        for key in dict(SECTIONS)[name].split():
            photo=thumbs.get('refs/'+key+'.jpg')
            source='河苑二楼实拍 · 仅参考桌椅' if key=='he-minzu-room' else '外景定位 · 梯跑推定' if key.startswith('hai-stair') else '航拍参考' if key=='haiyuan' else (
                '校区新闻中心 · 2018 年资料' if REFS[key].startswith('dn/guide') else '实拍参考')
            items.append(dict(key=key,title=VIEWS[key]['label'],note=NOTES[key],source=source,
                              reference=Path(photo).resolve().as_uri() if photo else None,
                              night=(output/('night--'+key+'.png')).is_file()))
    template=(HERE/'canteen_route.html').read_text('utf8')
    payload=json.dumps(items,ensure_ascii=False).replace('<',r'\u003c')
    (folder/'index.html').write_text(template.replace('/*view-data*/[]',payload),'utf8')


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


def engineering_route(output,library):
    """Keep local photographs outside the repository and outside the model."""
    keys=[k for k in VIEWS if k.startswith('engineering-')]
    closeups={
        'plates': [('thin','竖牌侧面'),('clear','玻璃门与中柱'),('left','左牌'),('right','右牌')],
        'doors': [('clear','玻璃门与中柱')],
        'hall': [('letters','立体字'),('boards','简介与楼层图')],
    }
    items=[]
    for key in keys:
        code,stem=REFS[key].split('/',1)
        picture=library/'HHUC/RealStudy'/('V'+code)/'refs'/(stem+'.jpg')
        ident=key.removeprefix('engineering-')
        details=[dict(src='../Campus/Blender/engineering-'+stem_id+'.jpg',title=label)
                 for stem_id,label in closeups.get(ident,())
                 if (output/'Blender'/('engineering-'+stem_id+'.jpg')).is_file()]
        items.append(dict(id=ident,title=VIEWS[key]['label'].removeprefix('工训 · '),
                          details=details,
                          note=NOTES[key],blender='../Campus/Blender/'+key+'.jpg',
                          ue='../Campus/'+key+'.png',photo=picture.as_uri() if picture.is_file() else '',
                          caption='门厅楼层图' if stem=='plan12' else '航拍参考' if stem in ('inner','over') else '实拍参考'))
    if (output/'Blender/engineering-night.jpg').is_file() and (output/'night--engineering-west.png').is_file():
        items.append(dict(id='night', title='夜间入口', note='门廊与楼梯照明按时段模拟。未找到同机位夜间实拍。',
                          blender='../Campus/Blender/engineering-night.jpg',ue='../Campus/night--engineering-west.png',
                          photo='',caption=''))
    folder=output.parent/'Engineering'
    folder.mkdir(exist_ok=True)
    template=(HERE/'engineering_route.html').read_text('utf8')
    payload=json.dumps(items,ensure_ascii=False).replace('</','<\\/')
    (folder/'index.html').write_text(template.replace('/*view-data*/[]',payload),'utf8')


def houde_route(output,thumbs):
    """Keep source images on the local drive. Only emit links and captions."""
    folder=output.parent/'Houde'
    folder.mkdir(exist_ok=True,parents=True)
    details={
        'houde-lobby':[('lobby-wall','屏幕左侧石墙')],
        'houde-lobby-stair':[('lobby-turn','转向二楼桥廊')],
        'houde-north-steps':[('north-low','石坪看平台'),('north-right','平台另一侧')],
        'houde-bridge':[('bridge-frames','相框侧面'),('bridge-exit','出口标志')],
        'houde-whiteboard':[('whiteboard-detail','滑轨与讲桌'),('lectern-platform','讲台与前排间距'),
                            ('whiteboard-side','门与走廊高窗'),
                            ('field/vr2240','视频里的木门与高窗')],
        'houde-lectern':[('field/lectern','4∶3 原照'),('lectern-reference','4∶3 前排视角 · Blender'),
                          ('lectern-detail','控制台与柜门'),('lectern-side','地台侧面'),
                         ('lectern-teacher','教师视角'),('lectern-clock','墙钟和摄像头')],
        'houde-classroom':[('classroom-door','木门近景'),('classroom-aisle','从左侧过道看白板'),
                           ('classroom-rear','从讲台回望')],
    }
    items=[]
    for key in dict(SECTIONS)['厚德楼'].split():
        source=thumbs.get('refs/'+key+'.jpg')
        code,stem=REFS[key].split('/',1)
        if code=='hd' and stem.startswith('vr'):
            caption='2022 年虚拟现实课程作业 · '+{'vr2165':'二楼走廊','vr2385':'校徽墙','vr2260':'桌椅与窗带参考','vr2300':'白板教室'}[stem]
        elif code=='flight2':
            caption='倾斜航拍局部 · '+stem+'（点开看原片）'
        elif code=='hd' and stem.startswith('vid'):
            caption='屋面航拍 · 仅供建筑定位'
        elif key=='houde-meeting':
            caption='一楼 M112 实拍 · 供二楼布局参考'
        elif code=='hd':
            caption='校友提供的现场影像'
        elif code in ('e','p'):
            caption='现场全景 · '+('厚德楼大厅' if code=='e' else stem)
        else:
            caption='现场影像 · '+stem
        items.append(dict(key=key,title=VIEWS[key]['label'].split(' · ',1)[-1],
                          note=NOTES[key],source=caption,reference=Path(source).resolve().as_uri() if source else None,
                          compareFloors=key=='houde-meeting' and (folder/'m112-matched.jpg').is_file(),
                          aligned=bool(key=='houde-forecourt' and source and
                                       (folder/'north-flight-0398.jpg').is_file()),
                          details=[(path+'.jpg',label) for path,label in details.get(key,())
                                     if (folder/(path+'.jpg')).is_file()],
                          night=(output/('night--'+key+'.png')).is_file()))
    template=(HERE/'houde_route.html').read_text('utf8')
    payload=json.dumps(items,ensure_ascii=False).replace('<',r'\u003c')
    (folder/'index.html').write_text(template.replace('/*view-data*/[]',payload),'utf8')


def zhuoyue_route(output,thumbs):
    folder=output.parent/'Zhuoyue'
    folder.mkdir(exist_ok=True)
    items=[]
    for key in dict(SECTIONS)['卓越楼'].split():
        photo=thumbs.get('refs/'+key+'.jpg')
        items.append(dict(key=key,title=VIEWS[key]['label'].split(' · ')[-1],note=NOTES[key],
                          corner=key=='zhuoyue-plate-edge' and (folder/'zhuoyue-corner.jpg').is_file(),
                          source='毕业照 · 仅供定位' if key=='zhuoyue-plate-edge' else '航拍定位' if REFS[key].startswith('flight') else '实拍参考',
                          reference=Path(photo).resolve().as_uri() if photo else None,
                          night=(output/('night--'+key+'.png')).is_file()))
    template=(HERE/'zhuoyue_route.html').read_text('utf8')
    payload=json.dumps(items,ensure_ascii=False).replace('<',r'\u003c')
    (folder/'index.html').write_text(template.replace('/*view-data*/[]',payload),'utf8')


def build(output,library):
    media=library/'河海大学常州校区影像素材'
    roots={'a':media/'2023 校园实拍（第一批）','d':media/'校园实拍（第二批）/照片',
           'p':media/'2023 全景图 101 张','l':output.parent/'refs',
           'y':media/'倾斜摄影/2306 英才楼倾斜摄影'}
    roots['spring']=library/'增量-20261227'/'照片'
    roots['gardens']=Path(os.environ.get('HHUC_GARDEN_FRAMES',output.parent/'Gardens'/'field'))
    roots['dn']=output.parent/'Canteens'/'field'
    roots['zy']=output.parent/'Zhuoyue'/'field'
    roots['hd']=output.parent/'Houde'/'field'
    roots['local']=library/'全景图'
    roots['association']=output.parent/'Yingcai'
    roots['sq']=output.parent/'SquareTrees'/'index'
    roots['field']=output.parent/'WeixueInside'/'field'
    roots['e']=Path(os.environ.get('HHUC_PANORAMA_ROOT', library/'全景图')).resolve()
    roots['flight2']=media/'倾斜摄影/2507 全校倾斜摄影 2'
    roots['oblique']=media/'倾斜摄影/2507 全校倾斜摄影 1'
    keys=[k for _,group in SECTIONS for k in group.split()]
    assert len(keys)==len(set(keys)) and set(keys)==set(VIEWS)==set(REFS)
    shots={k:VIEWS[k]['label'] for k in keys}
    more=['evening--east-gate','evening--library','night--library','night--library-atrium','night--dining','night--hall']
    required=[output/(k+'.png') for k in keys+more]+[output/'Blender'/(k+'.jpg') for k in keys]
    missing=[p for p in required if not p.is_file()]
    if missing:
        raise FileNotFoundError(missing[0])
    more.extend(k for k in ('night--water-gallery','night--student-entrance','night--houde-m112','night--houde-lobby','night--engineering-west','night--engineering-hall','evening--ruoshui-fountain','evening--ruoshui-curtain',
                            'night--ruoshui-fountain','night--ruoshui-curtain','night--library-history','evening--weixue-entrance','night--weixue-entrance','evening--houde-glass','evening--yingcai-frame',
                            'night--weixue-classroom','night--weixue-walk','night--weixue-lobby','night--weixue-hhu','night--houde-glass',
                            'evening--yingcai-west','night--yingcai-west','night--yingcai-corridor','night--yingcai-stairs',
                            'night--yingcai-turn','night--yingcai-south','night--yingcai-kexie')
                if (output/(k+'.png')).is_file())
    more.extend('night--'+k for k in keys if k.startswith('yingcai-') and 'night--'+k not in more
                and (output/('night--'+k+'.png')).is_file())
    if output.name=="Campus":
        engineering_route(output,library)
    thumbs={}
    def figure(link,caption,alt,preview=None):
        return (f'<figure><a href="{escape(link)}" target="_blank" rel="noopener">'
                f'<img loading="lazy" decoding="async" src="{escape(preview or link)}" alt="{escape(alt)}"></a>'
                f'<figcaption>{escape(caption)}</figcaption></figure>')
    html=[(HERE/'campus_gallery.html').read_text('utf8').replace('<!--count-->',str(len(keys))).replace('<!--sections-->',
        ''.join(f'<a href="#s{i}">{name}</a>' for i,(name,_) in enumerate(SECTIONS)))]
    for i,(name,group) in enumerate(SECTIONS):
        html.append(f'<section id="s{i}"><h2>{name}</h2>')
        if name=='校门导览台' and (output.parent/'RoadSigns/Gates/index.html').is_file():
            html.append('<p><a href="../RoadSigns/Gates/index.html">三座校门的导览台、侧板和旧版总平面图 ↗</a></p>')
        if name=='校道路牌' and (output.parent/'RoadSigns/Context/index.html').is_file():
            html.append('<p><a href="../RoadSigns/Context/index.html">07、10、11 号路口全景和民族餐厅 ↗</a></p>')
        if name in ('河苑餐厅','海苑餐厅') and output.name=='Campus':
            html.append('<p><a href="../Canteens/index.html">河苑与海苑 · 各层餐桌、取餐区和两侧楼梯 ↗</a></p>')
        if name=='卓越楼' and output.name=='Campus':
            html.append('<p><a href="../Zhuoyue/index.html">卓越楼 · 首层、天井和各层走廊实拍对照 ↗</a></p>')
        if name=='厚德楼' and output.name=='Campus':
            html.append('<p><a href="../Houde/index.html">厚德楼 · 按视频路线核对室内与外立面 ↗</a></p>')
        if name=='外围与北二门' and (output.parent/'Perimeter/index.html').is_file():
            html.append('<p><a href="../Perimeter/index.html">整圈校界示意图与分段对照 ↗</a></p>')
        if name=='工程训练中心' and (output.parent/'Engineering/index.html').is_file():
            html.append('<p><a href="../Engineering/index.html">工程训练中心 · 放大查看实拍和两版渲染 ↗</a></p>')
        if name=='若水广场' and (output.parent/'Ruoshui/index.html').is_file():
            html.append('<p><a href="../Ruoshui/index.html">国旗动态、喷泉和铺地细节对照 ↗</a>　<a href="../Ruoshui/index.html#stone">题名石实拍与新版对照 ↗</a></p>')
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
                if k=='he-minzu-room':
                    cap='河苑二楼实拍 · 仅参考桌椅'
                elif k=='houde-meeting':
                    cap='一楼 M112 实拍 · 供二楼布局参考'
                elif code=='association' and stem=='二层示意.png':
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
    if output.name=='Campus':
        houde_route(output,thumbs)
        zhuoyue_route(output,thumbs)
        canteen_route(output,thumbs)
    (output/'photo-paths.json').write_text(json.dumps(thumbs,ensure_ascii=False,indent=2),'utf8')
    print(len(keys),'pairs,',len(thumbs),'local reference views,',len(more),'evening/night captures')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--library',type=Path,default=HERE.parents[2])
    args=ap.parse_args()
    build(args.output.resolve(),args.library.resolve())
