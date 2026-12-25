# 按地点找代码

点击地点进入区域目录。`area.json` 记录该区域的组成、装配阶段与素材摘要。[按区域看效果图](../README.md#分区效果图)

## 教学区与若水广场

| 区域 | 常用入口 |
| --- | --- |
| [图书馆](library/) | [门额与校训](library/entrance/characters.py) · [屋顶](library/building/roofwork.py) · [后翼](library/building/rear.py) · [中庭](library/rooms/atrium.py) · [阅览区](library/rooms/reading.py) · [展廊](library/rooms/exhibition.py) · [灯光](library/rooms/lighting.py) |
| [若水广场与人文河海](ruoshui/) | [广场铺地](ruoshui/square/landscape.py) · [题名石](ruoshui/rocks/stones.py) · [水景](ruoshui/renwen/bank.py) |
| [为学楼与商学院](weixue/) | [入口](weixue/entry.py) · [连廊](weixue/arcade.py) · [通道](weixue/photo/inside_plan.py) · [教室](weixue/photo/classroom_detail.py) · [造型树](weixue/topiary.py) · [中庭](weixue/photo/court_garden.py) · [正门照明](weixue/photo/evening.py) |
| [英才楼与实验楼](yingcai/) | [主体](yingcai/structure/) · [立面与塔楼](yingcai/facades/) · [雕塑与题名石](yingcai/monuments/) · [北翼与室内](yingcai/photo/) · [图集](../docs/yingcai.md) |
| [厚德楼](houde/) | [主体](houde/houde.py) · [门厅](houde/lobby.py) |
| [卓越楼](zhuoyue/) | [楼体和入口](zhuoyue/tower.py) |
| [工程训练中心](engineering/) | [主楼](engineering/main.py) · [工场](engineering/works.py) · [南侧场地](engineering/lot.py) |

## 生活与文体区

| 区域 | 常用入口 |
| --- | --- |
| [宿舍区](housing/) | [宿舍楼](housing/residence.py) · [北排](housing/north.py) · [室内](housing/interior.py) |
| [两座食堂](canteens/) | [河苑](canteens/river.py) · [海苑](canteens/sea.py) · [餐厅内部](canteens/canteen.py) |
| [学生活动中心](student_center/) | [楼体](student_center/center.py) · [礼堂](student_center/hall.py) |
| [水文化长廊](water_gallery/) | [廊道](water_gallery/walkway/water.py) · [膜顶](water_gallery/canopy/canopy.py) |
| [体育馆](gym/) | [文体馆](gym/gym.py) |
| [运动场地](sports/) | [操场看台](sports/track/stand.py) · [泳池](sports/pool/pool.py) |
| [水塔](water_tower/) | [水塔和校名](water_tower/tower.py) |
| [附房与南侧矮房](annex/) | [后勤用房](annex/service.py) · [南侧房屋](annex/south.py) |

## 校门、园林与道路

| 区域 | 常用入口 |
| --- | --- |
| [东门](east_gate/) | [入口](east_gate/entrance/east.py) · [叠水墙](east_gate/wall_and_booth/east.py) · [岗亭](east_gate/wall_and_booth/booth.py) |
| [西门](west_gate/) | [入口](west_gate/entrance/west.py) · [斜置题名石](west_gate/inscribed_stone/west.py) |
| [北门](north_gate/) | [过街楼与校名](north_gate/north.py) |
| [若水路和西门林荫](avenues/) | [枝干](avenues/wood.py) · [树冠](avenues/crowns.py) · [路缘与树池](avenues/verge.py) · [沿街立面](avenues/architecture.py) |
| [醉花樱](sakura/) | [花簇](sakura/flower.py) · [树形](sakura/trees.py) · [题名石](sakura/stone.py) |
| [乐水园、海苑水岸](leshui/) | [池岸](leshui/pond.py) · [花田](leshui/fields.py) · [园路](leshui/paths.py) |
| [西园、师泽亭与师生雕塑](west_garden/) | [亭子](west_garden/pavilion_and_sculpture/pav.py) · [雕塑](west_garden/pavilion_and_sculpture/bronze.py) · [池塘](west_garden/pavilion_and_sculpture/pond.py) |
| [校园边界](boundary/) | [校外体量筛选和道路保留检查](boundary/campus20.py) |

校门和水塔复用[官方字形](../shared/core/official_letters.py)。跨区域共用的几何、材质、园路和种植方法见 [shared/core](../shared/core/)。全校装配顺序和每步涉及的区域见 [order.json](../assembly/order.json)。
