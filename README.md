# 河海大学常州校区（新北）

用 Blender 重建搬迁前的新北校区。校园模型按 [23 个区域](areas/README.md)组织，支持 UE 5.9 全校自由漫游。

[分区效果图](#分区效果图) · [全校俯瞰](#全校俯瞰) · [启动漫游](#漫游与演示) · [构建模型](#在-windows-上构建) · [结构地图与标注](references/README.md) · [参与协作](#参与协作)

[![若水广场与图书馆 · UE 5.9](docs/renders/tour-ruoshui-square.jpg)](docs/renders/tour-ruoshui-square.jpg)

| [文体馆主场](#文体馆与运动场) | [西园步雲橋](#西门与西园) | [北门过街楼](#北门与宿舍区) |
| --- | --- | --- |
| [![文体馆主场](docs/thumbs/tour-gym-arena.jpg)](docs/renders/tour-gym-arena.jpg) | [![西园步雲橋](docs/thumbs/garden-tour-west-arch.jpg)](docs/renders/garden-tour-west-arch.jpg) | [![北门过街楼](docs/thumbs/tour-north-gate.jpg)](docs/renders/tour-north-gate.jpg) |

## 分区效果图

[校门与四条校道](#校门与四条校道) · [东门与教学区](#东门与教学区) · [厚德楼](#厚德楼) · [卓越楼](#卓越楼) · [工程训练中心](#工程训练中心) · [若水广场](#若水广场) · [英才楼与实验楼](#英才楼与实验楼) · [图书馆](#图书馆) · [为学楼与商学院](#为学楼与商学院) · [西门与西园](#西门与西园)<br>
[文体馆与运动场](#文体馆与运动场) · [学生活动中心与水文化长廊](#学生活动中心与水文化长廊) · [北门与宿舍区](#北门与宿舍区) · [校园围墙与北二门](#校园围墙与北二门) · [食堂与乐水园](#食堂与乐水园)

点击图片查看高清渲染，点击区域标题进入分区图集。封面和上方三图来自 UE 5.9。下方各区的 UE 画面按组标注，其余为 Blender 渲染。

### [校门与四条校道](docs/campus-roads.md)

沿若水路自西向东，途经文体馆、图书馆和若水广场。下方是 UE 5.9 漫游中的校道和三座导览台。

| 西门导览台 | 北门导览台 | 东门导览台 |
| --- | --- | --- |
| [![西门导览台](docs/thumbs/tour-guide-west.jpg)](docs/renders/tour-guide-west.jpg) | [![北门导览台](docs/thumbs/tour-guide-north.jpg)](docs/renders/tour-guide-north.jpg) | [![东门导览台](docs/thumbs/tour-guide-east.jpg)](docs/renders/tour-guide-east.jpg) |

| 若水路深秋 | 书山路旁的园路 | 学海路行道树 |
| --- | --- | --- |
| [![若水路深秋](docs/thumbs/avenue-lane-gold.jpg)](docs/renders/avenue-lane-gold.jpg) | [![书山路旁的园路](docs/thumbs/tour-hill-fork.jpg)](docs/renders/tour-hill-fork.jpg) | [![学海路行道树](docs/thumbs/tour-east-garden.jpg)](docs/renders/tour-east-garden.jpg) |

| 求是路与民族餐厅 | 礼堂东门黄网格 | 若水路与学海路交叉口 |
| --- | --- | --- |
| [![求是路与民族餐厅](docs/thumbs/tour-road-11.jpg)](docs/renders/tour-road-11.jpg) | [![礼堂东门黄网格](docs/thumbs/tour-path-grids.jpg)](docs/renders/tour-path-grids.jpg) | [![若水路与学海路交叉口](docs/thumbs/tour-east-intersection.jpg)](docs/renders/tour-east-intersection.jpg) |

[沿四条校道看路口与 12 块路牌](docs/campus-roads.md) · [位置依据与推定范围](areas/avenues/README.md)

#### 若水路梧桐四季

在 UE 5.9 中按 `F8` 选择「若水路」，按 `Tab` 后点击「植被季相」。同一机位可以看到两排 65 株梧桐从展叶到落叶的变化。深秋的金黄、橙黄和黄绿参考了搬迁前的影像，各株变色和落叶的时间为估计值。

| 春季展叶 | 盛夏浓荫 | 初秋微黄 |
| --- | --- | --- |
| [![若水路 · 春季展叶](docs/thumbs/avenue-eye-spring.jpg)](docs/renders/avenue-eye-spring.jpg) | [![若水路 · 盛夏浓荫](docs/thumbs/tour-ruoshui-road.jpg)](docs/renders/tour-ruoshui-road.jpg) | [![若水路 · 初秋微黄](docs/thumbs/avenue-eye-early.jpg)](docs/renders/avenue-eye-early.jpg) |

| 深秋金黄 | 晚秋疏叶 | 冬季枝干 |
| --- | --- | --- |
| [![若水路 · 深秋金黄](docs/thumbs/avenue-eye-gold.jpg)](docs/renders/avenue-eye-gold.jpg) | [![若水路 · 晚秋疏叶](docs/thumbs/avenue-eye-late.jpg)](docs/renders/avenue-eye-late.jpg) | [![若水路 · 冬季枝干](docs/thumbs/avenue-eye-winter.jpg)](docs/renders/avenue-eye-winter.jpg) |

| 俯瞰夏季树冠 | 俯瞰深秋树冠 | 俯瞰冬季枝干 |
| --- | --- | --- |
| [![若水路 · 俯瞰夏季树冠](docs/thumbs/avenue-high-summer.jpg)](docs/renders/avenue-high-summer.jpg) | [![若水路 · 俯瞰深秋树冠](docs/thumbs/avenue-high-gold.jpg)](docs/renders/avenue-high-gold.jpg) | [![若水路 · 俯瞰冬季枝干](docs/thumbs/avenue-high-winter.jpg)](docs/renders/avenue-high-winter.jpg) |

[梧桐季相与影像依据](areas/avenues/README.md#梧桐的季节变化)

### [东门与教学区](docs/campus.md#东门与教学区)

| 东门入口 | 晋陵北路 200 号 | 东门暮景 · UE 5.9 |
| --- | --- | --- |
| [![东门入口](docs/thumbs/east-gate-day.jpg)](docs/renders/east-gate-day.jpg) | [![晋陵北路 200 号](docs/thumbs/address.jpg)](docs/renders/address.jpg) | [![东门暮景 · UE 5.9](docs/thumbs/east-gate-dusk-ue.jpg)](docs/renders/east-gate-dusk-ue.png) |

### [厚德楼](docs/campus.md#厚德楼)

| 厚德楼正门 | 东侧弧窗 | 楼梯平台 |
| --- | --- | --- |
| [![厚德楼正门](docs/thumbs/houde-day.jpg)](docs/renders/houde-day.jpg) | [![东侧弧窗](docs/thumbs/houde-glass.jpg)](docs/renders/houde-glass.jpg) | [![楼梯平台](docs/thumbs/houde-stair.jpg)](docs/renders/houde-stair.jpg) |

| 二楼桥廊 | 多媒体讲桌与双扇木门 | 升降白板教室 |
| --- | --- | --- |
| [![二楼桥廊](docs/thumbs/houde-bridge.jpg)](docs/renders/houde-bridge.jpg) | [![多媒体讲桌与双扇木门](docs/thumbs/houde-lectern.jpg)](docs/renders/houde-lectern.jpg) | [![升降白板教室](docs/thumbs/houde-whiteboard.jpg)](docs/renders/houde-whiteboard.jpg) |

| 普通教室 | 从讲台看阶梯座区 | M112 报告厅 |
| --- | --- | --- |
| [![普通教室](docs/thumbs/houde-classroom.jpg)](docs/renders/houde-classroom.jpg) | [![从讲台看阶梯座区](docs/thumbs/houde-seating.jpg)](docs/renders/houde-seating.jpg) | [![M112 报告厅](docs/thumbs/houde-m112.jpg)](docs/renders/houde-m112.jpg) |

| 落地窗和校名椅套 | 舞台回望 | 二楼报告厅 · 参照一楼 |
| --- | --- | --- |
| [![落地窗和校名椅套](docs/thumbs/houde-window-m112.jpg)](docs/renders/houde-window-m112.jpg) | [![舞台回望](docs/thumbs/houde-stage.jpg)](docs/renders/houde-stage.jpg) | [![二楼报告厅 · 参照一楼](docs/thumbs/houde-meeting.jpg)](docs/renders/houde-meeting.jpg) |

| 厚德楼正门 · UE | 海纳百川 · UE | 楼西的学海路 · UE |
| --- | --- | --- |
| [![厚德楼正门 · UE](docs/thumbs/tour-houde.jpg)](docs/renders/tour-houde.jpg) | [![海纳百川 · UE](docs/thumbs/tour-stone-houde-inscription.jpg)](docs/renders/tour-stone-houde-inscription.jpg) | [![楼西的学海路 · UE](docs/thumbs/tour-east-houde.jpg)](docs/renders/tour-east-houde.jpg) |

[桥廊、教室与报告厅完整图集](docs/campus.md#厚德楼) · [复原依据与推定范围](areas/houde/README.md)

### [卓越楼](docs/campus.md#卓越楼)

| 北立面与前坪 | 北门近景 |
| --- | --- |
| [![北立面与前坪](docs/thumbs/zhuoyue.jpg)](docs/renders/zhuoyue.jpg) | [![北门近景](docs/thumbs/zhuoyue-entry.jpg)](docs/renders/zhuoyue-entry.jpg) |

| 北门双语院牌 | 商学院 | 河海大学物联网工程学院 |
| --- | --- | --- |
| [![北门双语院牌](docs/thumbs/zhuoyue-schools.jpg)](docs/renders/zhuoyue-schools.jpg) | [![商学院](docs/thumbs/zhuoyue-business.jpg)](docs/renders/zhuoyue-business.jpg) | [![河海大学物联网工程学院](docs/thumbs/zhuoyue-iot.jpg)](docs/renders/zhuoyue-iot.jpg) |

[从侧面看银色院牌的折边与背板](docs/renders/zhuoyue-plate-edge.jpg)

| 一楼门厅 | 中柱与陈列柜 | HHUC 字母座凳 |
| --- | --- | --- |
| [![一楼门厅](docs/thumbs/zhuoyue-lobby.jpg)](docs/renders/zhuoyue-lobby.jpg) | [![中柱与陈列柜](docs/thumbs/zhuoyue-court.jpg)](docs/renders/zhuoyue-court.jpg) | [![HHUC 字母座凳](docs/thumbs/zhuoyue-seats.jpg)](docs/renders/zhuoyue-seats.jpg) |

| 先師孔子题座 | 四足方鼎 | 软包座凳与落地木柜 |
| --- | --- | --- |
| [![先師孔子题座](docs/thumbs/zhuoyue-name.jpg)](docs/renders/zhuoyue-name.jpg) | [![四足方鼎](docs/thumbs/zhuoyue-ding.jpg)](docs/renders/zhuoyue-ding.jpg) | [![软包座凳与落地木柜](docs/thumbs/zhuoyue-close.jpg)](docs/renders/zhuoyue-close.jpg) |

| 从一楼看玻璃顶 | 从十一层俯看天井 |
| --- | --- |
| [![从一楼看玻璃顶](docs/thumbs/zhuoyue-up.jpg)](docs/renders/zhuoyue-up.jpg) | [![从十一层俯看天井](docs/thumbs/zhuoyue-down.jpg)](docs/renders/zhuoyue-down.jpg) |

| 环廊转角 | 西侧横廊 | 折返梯 · 位置推定 |
| --- | --- | --- |
| [![环廊转角](docs/thumbs/zhuoyue-ring.jpg)](docs/renders/zhuoyue-ring.jpg) | [![西侧横廊](docs/thumbs/zhuoyue-wing.jpg)](docs/renders/zhuoyue-wing.jpg) | [![折返梯 · 位置推定](docs/thumbs/zhuoyue-stair.jpg)](docs/renders/zhuoyue-stair.jpg) |

| 停车场东口 · UE | 穿林小径 · UE | 卓越楼前场 · UE |
| --- | --- | --- |
| [![停车场东口 · UE](docs/thumbs/tour-street-lot.jpg)](docs/renders/tour-street-lot.jpg) | [![穿林小径 · UE](docs/thumbs/tour-street-grove.jpg)](docs/renders/tour-street-grove.jpg) | [![卓越楼前场 · UE](docs/thumbs/tour-road-steps.jpg)](docs/renders/tour-road-steps.jpg) |

### [工程训练中心](docs/campus.md#工程训练中心与醉花樱)

| 工程训练中心与南侧场地 | 醉花樱与林间小径 |
| --- | --- |
| [![工程训练中心与南侧场地](docs/thumbs/engineering.jpg)](docs/renders/engineering.jpg) | [![醉花樱与林间小径](docs/thumbs/sakura.jpg)](docs/renders/sakura.jpg) |

| 西门正立面 | 门廊与双竖牌 | 树下看门廊 |
| --- | --- | --- |
| [![西门正立面](docs/thumbs/engineering-west.jpg)](docs/renders/engineering-west.jpg) | [![门廊与双竖牌](docs/thumbs/engineering-plates.jpg)](docs/renders/engineering-plates.jpg) | [![树下看门廊](docs/thumbs/engineering-entrance.jpg)](docs/renders/engineering-entrance.jpg) |

| 门厅与楼层图 | 楼梯后方证书柜 | 一层楼梯入口 |
| --- | --- | --- |
| [![门厅与楼层图](docs/thumbs/engineering-hall.jpg)](docs/renders/engineering-hall.jpg) | [![楼梯后方证书柜](docs/thumbs/engineering-cabinet.jpg)](docs/renders/engineering-cabinet.jpg) | [![一层楼梯入口](docs/thumbs/engineering-stairs.jpg)](docs/renders/engineering-stairs.jpg) |

| 工场内院 · UE | 南通道菱格铁门 · UE | 南侧实训场 · UE |
| --- | --- | --- |
| [![工场内院 · UE](docs/thumbs/tour-engineering-court.jpg)](docs/renders/tour-engineering-court.jpg) | [![南通道菱格铁门 · UE](docs/thumbs/tour-engineering-gate.jpg)](docs/renders/tour-engineering-gate.jpg) | [![南侧实训场 · UE](docs/thumbs/tour-engineering-yard.jpg)](docs/renders/tour-engineering-yard.jpg) |

| 门厅展板与楼层示意图 | 玻璃门与中柱 |
| --- | --- |
| [![门厅展板与楼层示意图](docs/thumbs/engineering-boards.jpg)](docs/renders/engineering-boards.jpg) | [![玻璃门与中柱](docs/thumbs/engineering-clear.jpg)](docs/renders/engineering-clear.jpg) |

| 若水路一侧的工场 · UE | 卷帘门与侧轨 · UE | 疏浚工程中心 · UE |
| --- | --- | --- |
| [![若水路一侧的工场 · UE](docs/thumbs/tour-road-avenue.jpg)](docs/renders/tour-road-avenue.jpg) | [![卷帘门与侧轨 · UE](docs/thumbs/tour-road-shop.jpg)](docs/renders/tour-road-shop.jpg) | [![疏浚工程中心 · UE](docs/thumbs/tour-road-door.jpg)](docs/renders/tour-road-door.jpg) |

[全部视角与复原依据](docs/campus.md#工程训练中心与醉花樱) · [楼层图与推定范围](areas/engineering/README.md)

### [醉花樱、求是路与为学楼的春色](areas/sakura/README.md)

按 `F8` 前往醉花樱，在「植被季相」中选择「樱花与海棠」。32 株白花树和 12 株粉花树分批开花。粉花暂按海棠表现，花量和花期按实拍估算。

| 东弧长凳与 050 号树 | 环坛白花 | 醉花樱俯瞰 |
| --- | --- | --- |
| [![东弧长凳与 050 号树](docs/thumbs/grove-path.jpg)](docs/renders/grove-path.jpg) | [![环坛白花](docs/thumbs/grove-ring.jpg)](docs/renders/grove-ring.jpg) | [![醉花樱俯瞰](docs/thumbs/grove-overview.jpg)](docs/renders/grove-overview.jpg) |

| 求是路行道树 | 为学楼东院紫藤架 | 蓝色连廊旁的紫藤 |
| --- | --- | --- |
| [![求是路行道树](docs/thumbs/qiushi-avenue.jpg)](docs/renders/qiushi-avenue.jpg) | [![为学楼东院紫藤架](docs/thumbs/weixue-trellis.jpg)](docs/renders/weixue-trellis.jpg) | [![蓝色连廊旁的紫藤](docs/thumbs/weixue-violet.jpg)](docs/renders/weixue-violet.jpg) |

<a id="若水广场与英才楼"></a>

### [若水广场](docs/campus.md#若水广场)

UE 5.9 的旱喷在白天和夜间都会运行。水型按影像编排为 42 秒循环，地灯从傍晚开始点亮。

从旗台北侧朝东看，可以用「植被季相」对照夏末黄花和初秋果序。转向题名石，可以看落叶后的分杈。广场的 [128 棵树](areas/ruoshui/photo/square_register.py) 各有独立网格。北侧花果按疑似栾树复原，遮挡处的树形和尺寸按相邻林带估计。

按 `F8` 选择「若水广场 · 十月草花」，再按 `Tab` 点「植被季相」切换到初秋。春季可看三月紫花和矮灯旁的浅色草穗，夏季可看题名石下的零星白花，夏末到初秋可看树池紫穗。花丛按照片中的旗台、步石和石景估位，边界和密度为推定。

| 早春草花 | 夏末黄花 | 树池边的紫穗 |
| --- | --- | --- |
| [![早春草花](docs/thumbs/ruoshui-meadow.jpg)](docs/renders/ruoshui-meadow.jpg) | [![夏末黄花](docs/thumbs/ruoshui-bloom.jpg)](docs/renders/ruoshui-bloom.jpg) | [![树池边的紫穗](docs/thumbs/ruoshui-purple.jpg)](docs/renders/ruoshui-purple.jpg) |

| 图书馆与广场 | 风中的国旗 | 若水题名石 |
| --- | --- | --- |
| [![图书馆与广场](docs/thumbs/tour-ruoshui-plaza.jpg)](docs/renders/tour-ruoshui-plaza.jpg) | [![风中的国旗](docs/thumbs/tour-ruoshui-flag.jpg)](docs/renders/tour-ruoshui-flag.jpg) | [![若水题名石](docs/thumbs/tour-ruoshui-stone.jpg)](docs/renders/tour-ruoshui-stone.jpg) |

| 五束主喷和两侧水帘 | 草坪侧望旱喷 | 椭圆铺地与三道格栅 |
| --- | --- | --- |
| [![五束主喷和两侧水帘](docs/thumbs/tour-ruoshui-curtain.jpg)](docs/renders/tour-ruoshui-curtain.jpg) | [![草坪侧望旱喷](docs/thumbs/tour-ruoshui-look.jpg)](docs/renders/tour-ruoshui-look.jpg) | [![椭圆铺地与三道格栅](docs/thumbs/tour-ruoshui-bird.jpg)](docs/renders/tour-ruoshui-bird.jpg) |

| 红灰编织砖 | 林下卵石步道 | 沿街树池与石缘 |
| --- | --- | --- |
| [![红灰编织砖](docs/thumbs/tour-ruoshui-brick.jpg)](docs/renders/tour-ruoshui-brick.jpg) | [![林下卵石步道](docs/thumbs/tour-ruoshui-garden.jpg)](docs/renders/tour-ruoshui-garden.jpg) | [![沿街树池与石缘](docs/thumbs/tour-road-base.jpg)](docs/renders/tour-road-base.jpg) |

| 12 秒 · 夜间高喷 | 25 秒 · 两侧水帘 | 40 秒 · 主喷回升 |
| --- | --- | --- |
| [![12 秒 · 夜间高喷](docs/thumbs/tour-pond-night--timed12.jpg)](docs/renders/tour-pond-night--timed12.jpg) | [![25 秒 · 两侧水帘](docs/thumbs/tour-pond-night--timed25.jpg)](docs/renders/tour-pond-night--timed25.jpg) | [![40 秒 · 主喷回升](docs/thumbs/tour-pond-night--timed40.jpg)](docs/renders/tour-pond-night--timed40.jpg) |

[国旗动态与喷泉开关](docs/ruoshui.md) · [复原依据与推定范围](docs/ruoshui.md#影像与推定范围)

### [英才楼与实验楼](docs/yingcai.md)

[完整图集 · 143 张](docs/yingcai.md) · [16 组 Blender 与 UE 对照](docs/yingcai.md#双引擎同机位对照) · [二层平面](#二层平面与环廊) · [科协与会议室](#科协工作室与会议室) · [EC 与咖啡屋](#ec-实验室与咖啡屋) · [夜景](#暮色与夜间照明) · [建模依据](areas/yingcai/README.md)

#### 楼群与入口

从若水广场向南看是英才楼北翼。西面塔楼上是蓝色的「英才楼」，西门上方是金色的「实验楼」。

| 英才楼西门 · UE | 西门树池与暖灯 · UE | 门前校道夜景 · UE |
| --- | --- | --- |
| [![英才楼西门 · UE](docs/thumbs/tour-yingcai-west.jpg)](docs/renders/tour-yingcai-west.jpg) | [![西门树池与暖灯 · UE](docs/thumbs/tour-gym-night--yingstreet.jpg)](docs/renders/tour-gym-night--yingstreet.jpg) | [![门前校道夜景 · UE](docs/thumbs/tour-gym-night--ycroad.jpg)](docs/renders/tour-gym-night--ycroad.jpg) |

| 西北角俯瞰 | 屋面与两座内院 |
| --- | --- |
| [![英才楼 · 西北角俯瞰](docs/thumbs/yingcai-northwest.jpg)](docs/renders/yingcai-northwest.jpg) | [![英才楼 · 屋面与两座内院](docs/thumbs/yingcai-roof-plan.jpg)](docs/renders/yingcai-roof-plan.jpg) |

| 从若水广场看北翼 | 南楼与退台 | 东侧楼群与连廊 |
| --- | --- | --- |
| [![英才楼 · 从若水广场看北翼](docs/thumbs/yingcai-north-elevation.jpg)](docs/renders/yingcai-north-elevation.jpg) | [![英才楼 · 南楼与退台](docs/thumbs/yingcai-south-elevation.jpg)](docs/renders/yingcai-south-elevation.jpg) | [![英才楼 · 东侧楼群与连廊](docs/thumbs/yingcai-east-elevation.jpg)](docs/renders/yingcai-east-elevation.jpg) |

| 英才楼竖排楼名 | 塔楼茶色玻璃 | 塔后检修台与天线 |
| --- | --- | --- |
| [![英才楼 · 英才楼竖排楼名](docs/thumbs/yingcai-sign.jpg)](docs/renders/yingcai-sign.jpg) | [![英才楼 · 塔楼茶色玻璃](docs/thumbs/yingcai-frame.jpg)](docs/renders/yingcai-frame.jpg) | [![英才楼 · 塔后检修台与天线](docs/thumbs/yingcai-return.jpg)](docs/renders/yingcai-return.jpg) |

| 西门实验楼金字 | 机电工程学院竖匾 | 花砖步道与行道树 |
| --- | --- | --- |
| [![英才楼 · 西门实验楼金字](docs/thumbs/yingcai-west.jpg)](docs/renders/yingcai-west.jpg) | [![英才楼 · 机电工程学院竖匾](docs/thumbs/yingcai-detail.jpg)](docs/renders/yingcai-detail.jpg) | [![英才楼 · 花砖步道与行道树](docs/thumbs/yingcai-path.jpg)](docs/renders/yingcai-path.jpg) |

| 北翼与树阵 | 屋顶斜梁 | 北门林荫道 |
| --- | --- | --- |
| [![英才楼 · 北翼与树阵](docs/thumbs/yingcai-day.jpg)](docs/renders/yingcai-day.jpg) | [![英才楼 · 屋顶斜梁](docs/thumbs/yingcai-oblique.jpg)](docs/renders/yingcai-oblique.jpg) | [![英才楼 · 北门林荫道](docs/thumbs/yingcai-north.jpg)](docs/renders/yingcai-north.jpg) |

#### 心系河海与东院绞刀

西北角的「心系河海」沿用照片里的笔迹，刻槽随石身起伏。往东穿过天井，能看到绞刀和底座上的研究中心题字。

| 心系河海正面 | 阴刻描金与晶粒 |
| --- | --- |
| [![英才楼 · 心系河海正面](docs/thumbs/yingcai-stone.jpg)](docs/renders/yingcai-stone.jpg) | [![英才楼 · 阴刻描金与晶粒](docs/thumbs/yingcai-stone-lettering.jpg)](docs/renders/yingcai-stone-lettering.jpg) |

| 石脚黄石与麦冬 | 左侧圆肩 | 从右侧花丛看题字 |
| --- | --- | --- |
| [![英才楼 · 石脚黄石与麦冬](docs/thumbs/yingcai-stone-angle.jpg)](docs/renders/yingcai-stone-angle.jpg) | [![英才楼 · 左侧圆肩](docs/thumbs/yingcai-stone-left.jpg)](docs/renders/yingcai-stone-left.jpg) | [![英才楼 · 从右侧花丛看题字](docs/thumbs/yingcai-stone-side.jpg)](docs/renders/yingcai-stone-side.jpg) |

| 绞刀与底座 | 俯看刀臂 | 刀齿与轴毂 |
| --- | --- | --- |
| [![英才楼 · 绞刀与底座](docs/thumbs/yingcai-cutter.jpg)](docs/renders/yingcai-cutter.jpg) | [![英才楼 · 俯看刀臂](docs/thumbs/yingcai-cutter-above.jpg)](docs/renders/yingcai-cutter-above.jpg) | [![英才楼 · 刀齿与轴毂](docs/thumbs/yingcai-teeth.jpg)](docs/renders/yingcai-teeth.jpg) |

#### 西门大厅

入门两侧各有一只山水瓷瓶。左边的蓝色展墙上是白色河海大学校徽，对面是三排银边蓝牌。面朝天井，金色地球仪在左，红帆船在右。《迎客松》落地靠墙，位于地球仪左后方。画芯和地球仪地图参考实拍生成。

| 从西门望向天井 | 靠天井的两根题字柱 |
| --- | --- |
| [![英才楼 · 从西门望向天井](docs/thumbs/yingcai-foyer.jpg)](docs/renders/yingcai-foyer.jpg) | [![英才楼 · 靠天井的两根题字柱](docs/thumbs/yingcai-columns.jpg)](docs/renders/yingcai-columns.jpg) |

| 校徽与机电工程学院院名 | 西门玻璃与院牌 |
| --- | --- |
| [![英才楼 · 校徽与机电工程学院院名](docs/thumbs/yingcai-faculty-panel.jpg)](docs/renders/yingcai-faculty-panel.jpg) | [![英才楼 · 西门玻璃与院牌](docs/thumbs/yingcai-facade-sign.jpg)](docs/renders/yingcai-facade-sign.jpg) |

| 学院展墙 | 金色地球仪 | 三桅红帆船 |
| --- | --- | --- |
| [![英才楼 · 学院展墙](docs/thumbs/yingcai-faculty.jpg)](docs/renders/yingcai-faculty.jpg) | [![英才楼 · 金色地球仪](docs/thumbs/yingcai-globe.jpg)](docs/renders/yingcai-globe.jpg) | [![英才楼 · 三桅红帆船](docs/thumbs/yingcai-junk.jpg)](docs/renders/yingcai-junk.jpg) |

| 迎客松落地画屏 | 画屏与地球仪 | 西门内侧的一对山水瓷瓶 |
| --- | --- | --- |
| [![英才楼 · 迎客松落地画屏](docs/thumbs/yingcai-pine.jpg)](docs/renders/yingcai-pine.jpg) | [![英才楼 · 画屏与地球仪](docs/thumbs/yingcai-pine-context.jpg)](docs/renders/yingcai-pine-context.jpg) | [![英才楼 · 西门内侧的一对山水瓷瓶](docs/thumbs/yingcai-porcelain.jpg)](docs/renders/yingcai-porcelain.jpg) |

#### 天井与连桥

| 俯看天井与庭园 | 天井西端 |
| --- | --- |
| [![英才楼 · 俯看天井与庭园](docs/thumbs/yingcai-court-above.jpg)](docs/renders/yingcai-court-above.jpg) | [![英才楼 · 天井西端](docs/thumbs/yingcai-garden.jpg)](docs/renders/yingcai-garden.jpg) |

| 银杏旁的园路 | 不锈钢雕塑 | 连桥下的通道 |
| --- | --- | --- |
| [![英才楼 · 银杏旁的园路](docs/thumbs/yingcai-court-path.jpg)](docs/renders/yingcai-court-path.jpg) | [![英才楼 · 不锈钢雕塑](docs/thumbs/yingcai-sculpture.jpg)](docs/renders/yingcai-sculpture.jpg) | [![英才楼 · 连桥下的通道](docs/thumbs/yingcai-bridge-below.jpg)](docs/renders/yingcai-bridge-below.jpg) |

#### 北梯与西梯

北梯只在梯井侧设扶手。西梯南面临窗，从二层北门出来正对电梯，向左去科协和 215，向右进 EC。

| 北翼三层内廊 | 北梯入口 | 六层楼梯口 |
| --- | --- | --- |
| [![英才楼 · 北翼三层内廊](docs/thumbs/yingcai-corridor.jpg)](docs/renders/yingcai-corridor.jpg) | [![英才楼 · 北梯入口](docs/thumbs/yingcai-stairs.jpg)](docs/renders/yingcai-stairs.jpg) | [![英才楼 · 六层楼梯口](docs/thumbs/yingcai-upper.jpg)](docs/renders/yingcai-upper.jpg) |

| 北梯半层平台 | 朝北窗上行 | 北门内侧 |
| --- | --- | --- |
| [![英才楼 · 北梯半层平台](docs/thumbs/yingcai-landing.jpg)](docs/renders/yingcai-landing.jpg) | [![英才楼 · 朝北窗上行](docs/thumbs/yingcai-rise.jpg)](docs/renders/yingcai-rise.jpg) | [![英才楼 · 北门内侧](docs/thumbs/yingcai-entry.jpg)](docs/renders/yingcai-entry.jpg) |

| 西梯南窗 | 西梯双跑 | 西梯二层北门 |
| --- | --- | --- |
| [![英才楼 · 西梯南窗](docs/thumbs/yingcai-south.jpg)](docs/renders/yingcai-south.jpg) | [![英才楼 · 西梯双跑](docs/thumbs/yingcai-flight.jpg)](docs/renders/yingcai-flight.jpg) | [![英才楼 · 西梯二层北门](docs/thumbs/yingcai-turn.jpg)](docs/renders/yingcai-turn.jpg) |

| 出西梯正对电梯 | 向左看科协方向 | 电梯右侧的 EC 蓝门 |
| --- | --- | --- |
| [![英才楼 · 出西梯正对电梯](docs/thumbs/yingcai-lift.jpg)](docs/renders/yingcai-lift.jpg) | [![英才楼 · 向左看科协方向](docs/thumbs/yingcai-lift-west.jpg)](docs/renders/yingcai-lift-west.jpg) | [![英才楼 · 电梯右侧的 EC 蓝门](docs/thumbs/yingcai-ec.jpg)](docs/renders/yingcai-ec.jpg) |

[北梯竖幅](docs/renders/yingcai-rise-portrait.jpg) · [北翼通道的实拍依据](areas/yingcai/README.md#北翼通道)

#### 二层平面与环廊

左图上方为北，科协在左上，215 在左下，EC 在右上。右图可沿西侧窗廊、南楼横廊和跨院连桥绕回北梯。剖视图加了补光，尺寸和未拍到的门位为推定。

| 北翼二层房间与工位 | 二层绕天井一圈 |
| --- | --- |
| [![英才楼 · 北翼二层房间与工位](docs/thumbs/yingcai-north-plan.jpg)](docs/renders/yingcai-north-plan.jpg) | [![英才楼 · 二层绕天井一圈](docs/thumbs/yingcai-court-plan.jpg)](docs/renders/yingcai-court-plan.jpg) |

| 电梯厅与广场的直角墙 | 西侧窗廊 | 南楼转角 |
| --- | --- | --- |
| [![英才楼 · 电梯厅与广场的直角墙](docs/thumbs/yingcai-loop-wall.jpg)](docs/renders/yingcai-loop-wall.jpg) | [![英才楼 · 西侧窗廊](docs/thumbs/yingcai-loop-west.jpg)](docs/renders/yingcai-loop-west.jpg) | [![英才楼 · 南楼转角](docs/thumbs/yingcai-loop-turn.jpg)](docs/renders/yingcai-loop-turn.jpg) |

| 南楼横廊 | 跨院连桥 | 回到北梯 |
| --- | --- | --- |
| [![英才楼 · 南楼横廊](docs/thumbs/yingcai-loop-south.jpg)](docs/renders/yingcai-loop-south.jpg) | [![英才楼 · 跨院连桥](docs/thumbs/yingcai-loop-bridge.jpg)](docs/renders/yingcai-loop-bridge.jpg) | [![英才楼 · 回到北梯](docs/thumbs/yingcai-loop-north.jpg)](docs/renders/yingcai-loop-north.jpg) |

#### 215 与科协入口

正对 215，门右是挂着 STC 牌的方柱和 ESTA 题字墙。左边的机电题字墙与它垂直。科协蓝门朝向广场。

| 215 与科协两扇蓝门 | 门边方柱与 ESTA 题字 |
| --- | --- |
| [![英才楼 · 215 与科协两扇蓝门](docs/thumbs/yingcai-plaza.jpg)](docs/renders/yingcai-plaza.jpg) | [![英才楼 · 门边方柱与 ESTA 题字](docs/thumbs/yingcai-plaza-pier.jpg)](docs/renders/yingcai-plaza-pier.jpg) |

| 机电学院题字与 215 | 大创基地蓝色隔板 | N5 与 N6 转角工位 |
| --- | --- | --- |
| [![英才楼 · 机电学院题字与 215](docs/thumbs/yingcai-215-door.jpg)](docs/renders/yingcai-215-door.jpg) | [![英才楼 · 大创基地蓝色隔板](docs/thumbs/yingcai-215.jpg)](docs/renders/yingcai-215.jpg) | [![英才楼 · N5 与 N6 转角工位](docs/thumbs/yingcai-215-n5.jpg)](docs/renders/yingcai-215-n5.jpg) |

| 创新创业实践基地 | ESTA 立体标志 | 机电训练基地标志 |
| --- | --- | --- |
| [![英才楼 · 创新创业实践基地](docs/thumbs/yingcai-esta.jpg)](docs/renders/yingcai-esta.jpg) | [![英才楼 · ESTA 立体标志](docs/thumbs/yingcai-esta-mark.jpg)](docs/renders/yingcai-esta-mark.jpg) | [![英才楼 · 机电训练基地标志](docs/thumbs/yingcai-mechanical-mark.jpg)](docs/renders/yingcai-mechanical-mark.jpg) |

#### 科协工作室与会议室

进 A217-1 后，前厅尽头的木门通向工作室，侧门进入会议室。科协共有四排八个回形工位。七块部门牌只放在前两排，第二排右侧整回归主席团，后两排不挂牌。215 的工位数量为推定。

| A217-1 门牌与门禁 | 科协前厅 | 学术交流中心题字 |
| --- | --- | --- |
| [![英才楼 · A217-1 门牌与门禁](docs/thumbs/yingcai-kexie.jpg)](docs/renders/yingcai-kexie.jpg) | [![英才楼 · 科协前厅](docs/thumbs/yingcai-passage.jpg)](docs/renders/yingcai-passage.jpg) | [![英才楼 · 学术交流中心题字](docs/thumbs/yingcai-center.jpg)](docs/renders/yingcai-center.jpg) |

| 长桌与两侧展柜 | 工作室蓝隔板 |
| --- | --- |
| [![英才楼 · 长桌与两侧展柜](docs/thumbs/yingcai-meeting.jpg)](docs/renders/yingcai-meeting.jpg) | [![英才楼 · 工作室蓝隔板](docs/thumbs/yingcai-studio.jpg)](docs/renders/yingcai-studio.jpg) |

| 七块部门牌的分布 | 四排八回的模型剖视 |
| --- | --- |
| [![英才楼 · 七块部门牌的分布](docs/thumbs/yingcai-studio-plan.jpg)](docs/renders/yingcai-studio-plan.png) | [![英才楼 · 四排八回的模型剖视](docs/thumbs/yingcai-studio-rings.jpg)](docs/renders/yingcai-studio-rings.jpg) |

| 总务部桌牌 | 中央通道与方柱 | 主席团整回 |
| --- | --- | --- |
| [![英才楼 · 总务部桌牌](docs/thumbs/yingcai-departments.jpg)](docs/renders/yingcai-departments.jpg) | [![英才楼 · 中央通道与方柱](docs/thumbs/yingcai-studio-aisle.jpg)](docs/renders/yingcai-studio-aisle.jpg) | [![英才楼 · 主席团整回](docs/thumbs/yingcai-studio-president.jpg)](docs/renders/yingcai-studio-president.jpg) |

| 证书墙下的工作台 | 双目显微镜 | 焊台与烙铁架 |
| --- | --- | --- |
| [![英才楼 · 证书墙下的工作台](docs/thumbs/yingcai-workbench.jpg)](docs/renders/yingcai-workbench.jpg) | [![英才楼 · 双目显微镜](docs/thumbs/yingcai-microscope.jpg)](docs/renders/yingcai-microscope.jpg) | [![英才楼 · 焊台与烙铁架](docs/thumbs/yingcai-soldering.jpg)](docs/renders/yingcai-soldering.jpg) |

#### EC 实验室与咖啡屋

EC 两排双面工位各 12 位，靠窗单排 6 位，共 30 位。沿左侧到窗边木门，左转进入外窗廊。右侧是外窗，左侧依次是咖啡屋和办公室，尽头是会议室后门。

| A217-2 与内木门 | EC 实验室 | 长桌与灰隔板 |
| --- | --- | --- |
| [![英才楼 · A217-2 与内木门](docs/thumbs/yingcai-ec-sign.jpg)](docs/renders/yingcai-ec-sign.jpg) | [![英才楼 · EC 实验室](docs/thumbs/yingcai-ec-lab.jpg)](docs/renders/yingcai-ec-lab.jpg) | [![英才楼 · 长桌与灰隔板](docs/thumbs/yingcai-ec-desk.jpg)](docs/renders/yingcai-ec-desk.jpg) |

| EC 蓝门上的福字 | 两扇蓝门上的斗方 |
| --- | --- |
| [![英才楼 · EC 蓝门上的福字](docs/thumbs/yingcai-ec-fu.jpg)](docs/renders/yingcai-ec-fu.jpg) | [![英才楼 · 两扇蓝门上的斗方](docs/thumbs/yingcai-ec-fu-pair.jpg)](docs/renders/yingcai-ec-fu-pair.jpg) |

| 三排共 30 位 | 从窗边回看入口 |
| --- | --- |
| [![英才楼 · 三排共 30 位](docs/thumbs/yingcai-ec-plan.jpg)](docs/renders/yingcai-ec-plan.jpg) | [![英才楼 · 从窗边回看入口](docs/thumbs/yingcai-ec-return.jpg)](docs/renders/yingcai-ec-return.jpg) |

| 通往窗廊的木门 | 窗廊与咖啡屋内窗 | 内窗下的清漆木桌 |
| --- | --- | --- |
| [![英才楼 · 通往窗廊的木门](docs/thumbs/yingcai-ec-exit.jpg)](docs/renders/yingcai-ec-exit.jpg) | [![英才楼 · 窗廊与咖啡屋内窗](docs/thumbs/yingcai-window-walk.jpg)](docs/renders/yingcai-window-walk.jpg) | [![英才楼 · 内窗下的清漆木桌](docs/thumbs/yingcai-coffee-table.jpg)](docs/renders/yingcai-coffee-table.jpg) |

| 咖啡屋沙发 | 创梦墙贴与空相框 | 黑色矮藤桌与藤椅 |
| --- | --- | --- |
| [![英才楼 · 咖啡屋沙发](docs/thumbs/yingcai-coffee.jpg)](docs/renders/yingcai-coffee.jpg) | [![英才楼 · 创梦墙贴与空相框](docs/thumbs/yingcai-coffee-wall.jpg)](docs/renders/yingcai-coffee-wall.jpg) | [![英才楼 · 黑色矮藤桌与藤椅](docs/thumbs/yingcai-cane.jpg)](docs/renders/yingcai-cane.jpg) |

#### 双引擎同机位对照

[查看全部 16 组日景对照](docs/yingcai.md#双引擎同机位对照) · [在 UE 中定位英才楼](demo/unreal/README.md#英才楼北翼通道)

| 心系河海 · Blender | 心系河海 · UE 5.9 |
| --- | --- |
| [![英才楼 · 心系河海 · Blender](docs/thumbs/yingcai-stone-side.jpg)](docs/renders/yingcai-stone-side.jpg) | [![英才楼 · 心系河海 · UE 5.9](docs/thumbs/yingcai-stone-day-ue.jpg)](docs/renders/yingcai-stone-day-ue.jpg) |

| 西门大厅 · Blender | 西门大厅 · UE 5.9 |
| --- | --- |
| [![英才楼 · 西门大厅 · Blender](docs/thumbs/yingcai-foyer.jpg)](docs/renders/yingcai-foyer.jpg) | [![英才楼 · 西门大厅 · UE 5.9](docs/thumbs/yingcai-foyer-day-ue.jpg)](docs/renders/yingcai-foyer-day-ue.jpg) |

| 科协工作室 · Blender | 科协工作室 · UE 5.9 |
| --- | --- |
| [![英才楼 · 科协工作室 · Blender](docs/thumbs/yingcai-studio.jpg)](docs/renders/yingcai-studio.jpg) | [![英才楼 · 科协工作室 · UE 5.9](docs/thumbs/yingcai-studio-day-ue.jpg)](docs/renders/yingcai-studio-day-ue.jpg) |

#### 暮色与夜间照明

以下为 UE 5.9 实时截图。灯具位置参考影像，亮度为估算。

| 西门暮景 | 西门大厅 | 西梯平台 |
| --- | --- | --- |
| [![英才楼 · 西门暮景](docs/thumbs/yingcai-west-evening-ue.jpg)](docs/renders/yingcai-west-evening-ue.jpg) | [![英才楼 · 西门大厅](docs/thumbs/yingcai-foyer-night-ue.jpg)](docs/renders/yingcai-foyer-night-ue.jpg) | [![英才楼 · 西梯平台](docs/thumbs/yingcai-flight-night-ue.jpg)](docs/renders/yingcai-flight-night-ue.jpg) |

| 二层广场 | 会议室 | 天井连桥 |
| --- | --- | --- |
| [![英才楼 · 二层广场](docs/thumbs/yingcai-plaza-night-ue.jpg)](docs/renders/yingcai-plaza-night-ue.jpg) | [![英才楼 · 会议室](docs/thumbs/yingcai-meeting-night-ue.jpg)](docs/renders/yingcai-meeting-night-ue.jpg) | [![英才楼 · 天井连桥](docs/thumbs/yingcai-loop-bridge-night-ue.jpg)](docs/renders/yingcai-loop-bridge-night-ue.jpg) |

| 科协工作室 | 窗边工位 | 咖啡屋 |
| --- | --- | --- |
| [![英才楼 · 科协工作室](docs/thumbs/yingcai-studio-night-ue.jpg)](docs/renders/yingcai-studio-night-ue.jpg) | [![英才楼 · 窗边工位](docs/thumbs/yingcai-ec-lab-night-ue.jpg)](docs/renders/yingcai-ec-lab-night-ue.jpg) | [![英才楼 · 咖啡屋](docs/thumbs/yingcai-coffee-night-ue.jpg)](docs/renders/yingcai-coffee-night-ue.jpg) |

[查看英才楼完整图集](docs/yingcai.md) · [回到全校分区目录](#分区效果图)

### [图书馆](docs/library.md)

#### 正门与屋顶

| 若水广场一侧的正门 | 屋顶与采光顶 |
| --- | --- |
| [![若水广场一侧的正门](docs/thumbs/library-street.jpg)](docs/renders/library-street.jpg) | [![屋顶与采光顶](docs/thumbs/library-aerial.jpg)](docs/renders/library-aerial.jpg) |

| 西翼阅览楼 | 屋顶基站塔 | 七层后翼与敞廊 |
| --- | --- | --- |
| [![西翼阅览楼](docs/thumbs/library-west.jpg)](docs/renders/library-west.jpg) | [![屋顶基站塔](docs/thumbs/library-mast.jpg)](docs/renders/library-mast.jpg) | [![七层后翼与敞廊](docs/thumbs/library-rear.jpg)](docs/renders/library-rear.jpg) |

#### 门厅与中庭

| 中庭与玻璃顶 | 采光顶下的网架与方灯 |
| --- | --- |
| [![中庭与玻璃顶](docs/thumbs/library-atrium.jpg)](docs/renders/library-atrium.jpg) | [![采光顶下的网架与方灯](docs/thumbs/library-ceiling.jpg)](docs/renders/library-ceiling.jpg) |

| 门厅与闸机 | 楼梯入口 | 二层平台与弧形半墙 |
| --- | --- | --- |
| [![门厅与闸机](docs/thumbs/library-entrance.jpg)](docs/renders/library-entrance.jpg) | [![楼梯入口](docs/thumbs/library-stair.jpg)](docs/renders/library-stair.jpg) | [![二层平台与弧形半墙](docs/thumbs/library-landing.jpg)](docs/renders/library-landing.jpg) |

#### 校史陈列馆与阅览室

| 弧形楼梯旁的展区 | 校史陈列馆题墙 |
| --- | --- |
| [![弧形楼梯旁的展区](docs/thumbs/library-history.jpg)](docs/renders/library-history.jpg) | [![校史陈列馆题墙](docs/thumbs/library-plaque.jpg)](docs/renders/library-plaque.jpg) |

| 西翼长桌与书架 | 窗帘与吊扇 | 东翼阅览室 |
| --- | --- | --- |
| [![西翼长桌与书架](docs/thumbs/library-shelves.jpg)](docs/renders/library-shelves.jpg) | [![窗帘与吊扇](docs/thumbs/library-desks.jpg)](docs/renders/library-desks.jpg) | [![东翼阅览室](docs/thumbs/library-room.jpg)](docs/renders/library-room.jpg) |

#### 东侧展廊与西门

| 圆角窄窗 | 黄色信箱 | 东侧展廊 |
| --- | --- | --- |
| [![圆角窄窗](docs/thumbs/library-slits.jpg)](docs/renders/library-slits.jpg) | [![黄色信箱](docs/thumbs/library-mailbox.jpg)](docs/renders/library-mailbox.jpg) | [![东侧展廊](docs/thumbs/library-gallery.jpg)](docs/renders/library-gallery.jpg) |

| 西门台阶与雨篷 | 西门树岛与校道 | 从校训墙看向宿舍区 |
| --- | --- | --- |
| [![西门台阶与雨篷](docs/thumbs/library-corner.jpg)](docs/renders/library-corner.jpg) | [![西门树岛与校道](docs/thumbs/library-island.jpg)](docs/renders/library-island.jpg) | [![从校训墙看向宿舍区](docs/thumbs/library-housing.jpg)](docs/renders/library-housing.jpg) |

#### 图书馆夜景

| 正门暮景 · UE 5.9 | 正门夜景 · UE 5.9 |
| --- | --- |
| [![正门暮景 · UE 5.9](docs/thumbs/library-dusk-ue.jpg)](docs/renders/library-dusk-ue.png) | [![正门夜景 · UE 5.9](docs/thumbs/library-night-ue.jpg)](docs/renders/library-night-ue.png) |

| 正门轮廓灯 | 中庭与二层展墙 | 雨后展廊 |
| --- | --- | --- |
| [![正门轮廓灯](docs/thumbs/library-night.jpg)](docs/renders/library-night.jpg) | [![中庭与二层展墙](docs/thumbs/library-evening.jpg)](docs/renders/library-evening.jpg) | [![雨后展廊](docs/thumbs/library-wet.jpg)](docs/renders/library-wet.jpg) |

[图书馆完整图集](docs/library.md) · [周边道路](docs/library.md#周边道路) · [灯色对照](docs/library.md#夜景) · [回到分区目录](#分区效果图)

### [为学楼与商学院](docs/weixue.md)

#### 楼群与门厅

| 为学楼入口 · UE | 物联之心 · UE | 物联之心夜景 · UE |
| --- | --- | --- |
| [![为学楼入口 · UE](docs/thumbs/tour-weixue-entrance.jpg)](docs/renders/tour-weixue-entrance.jpg) | [![物联之心 · UE](docs/thumbs/tour-weixue-heart.jpg)](docs/renders/tour-weixue-heart.jpg) | [![物联之心夜景 · UE](docs/thumbs/tour-detail-night--weixue-heart.jpg)](docs/renders/tour-detail-night--weixue-heart.jpg) |

| 为学楼与商学院全景 | 南院屋面与双连廊 |
| --- | --- |
| [![为学楼与商学院全景](docs/thumbs/weixue.jpg)](docs/renders/weixue.jpg) | [![南院屋面与双连廊](docs/thumbs/weixue-roofs.jpg)](docs/renders/weixue-roofs.jpg) |

| 正门与雨篷 | 正厅陶板画 | 商学院过厅 |
| --- | --- | --- |
| [![正门与雨篷](docs/thumbs/weixue-entrance.jpg)](docs/renders/weixue-entrance.jpg) | [![正厅陶板画](docs/thumbs/weixue-lobby.jpg)](docs/renders/weixue-lobby.jpg) | [![商学院过厅](docs/thumbs/weixue-business.jpg)](docs/renders/weixue-business.jpg) |

| 后门与台阶 | 后门厅立体字 | 透明校徽近景 |
| --- | --- | --- |
| [![后门与台阶](docs/thumbs/weixue-rear.jpg)](docs/renders/weixue-rear.jpg) | [![后门厅立体字](docs/thumbs/weixue-hhu.jpg)](docs/renders/weixue-hhu.jpg) | [![透明校徽近景](docs/thumbs/weixue-glassmark-angle.jpg)](docs/renders/weixue-glassmark-angle.jpg) |

| 后门厅玻璃 · Blender | 同机位 · UE |
| --- | --- |
| [![Blender · 为学楼后门厅校徽玻璃与楼层指示](docs/thumbs/weixue-glassmark.jpg)](docs/renders/weixue-glassmark.jpg) | [![UE · 为学楼后门厅校徽玻璃与楼层指示](docs/thumbs/weixue-glassmark-ue.jpg)](docs/renders/weixue-glassmark-ue.png) |

#### 中庭与天井

| 中庭假山与红枫 | 花池西端与卵石路 | 花池东端 |
| --- | --- | --- |
| [![中庭假山与红枫](docs/thumbs/weixue-rocks.jpg)](docs/renders/weixue-rocks.jpg) | [![花池西端与卵石路](docs/thumbs/weixue-bed.jpg)](docs/renders/weixue-bed.jpg) | [![花池东端](docs/thumbs/weixue-flowers.jpg)](docs/renders/weixue-flowers.jpg) |

| 北院双管高窗 | 西天井首层水磨石 | 西天井二层蓝色铺面 |
| --- | --- | --- |
| [![北院双管高窗](docs/thumbs/weixue-vent.jpg)](docs/renders/weixue-vent.jpg) | [![西天井首层水磨石](docs/thumbs/weixue-terrazzo.jpg)](docs/renders/weixue-terrazzo.jpg) | [![西天井二层蓝色铺面](docs/thumbs/weixue-blue.jpg)](docs/renders/weixue-blue.jpg) |

#### [B 区二楼直廊 · UE](docs/weixue.md#b-区二楼直廊)

| B216 前的蓝色外廊 | 楼梯口与物联院牌 | 直通 B218、B219 的内廊 |
| --- | --- | --- |
| [![B216 前的蓝色外廊](docs/thumbs/tour-weixue-b-run.jpg)](docs/renders/tour-weixue-b-run.jpg) | [![楼梯口与物联院牌](docs/thumbs/tour-weixue-b-stair.jpg)](docs/renders/tour-weixue-b-stair.jpg) | [![直通 B218、B219 的内廊](docs/thumbs/tour-weixue-b-hall.jpg)](docs/renders/tour-weixue-b-hall.jpg) |

| 内廊的两处入口 | 窗前回望两扇门 | 灰格桌与公告栏 |
| --- | --- | --- |
| [![内廊的两处入口](docs/thumbs/tour-media-hall.jpg)](docs/renders/tour-media-hall.jpg) | [![窗前回望两扇门](docs/thumbs/tour-media-return.jpg)](docs/renders/tour-media-return.jpg) | [![灰格桌与公告栏](docs/thumbs/tour-media-board.jpg)](docs/renders/tour-media-board.jpg) |

| B219 双窗与工作区 | 窗间文件柜与打印台 | 拼桌与折椅 |
| --- | --- | --- |
| [![B219 双窗与工作区](docs/thumbs/tour-media-main.jpg)](docs/renders/tour-media-main.jpg) | [![窗间文件柜与打印台](docs/thumbs/tour-media-print.jpg)](docs/renders/tour-media-print.jpg) | [![拼桌与折椅](docs/thumbs/tour-media-side.jpg)](docs/renders/tour-media-side.jpg) |

#### 连廊与楼梯

| 首层交叉口 | 北楼走廊 | 南院内廊 |
| --- | --- | --- |
| [![首层交叉口](docs/thumbs/weixue-cross.jpg)](docs/renders/weixue-cross.jpg) | [![北楼走廊](docs/thumbs/weixue-gallery.jpg)](docs/renders/weixue-gallery.jpg) | [![南院内廊](docs/thumbs/weixue-southhall.jpg)](docs/renders/weixue-southhall.jpg) |

| 二层蓝廊 | 挑台与转角 | 三层外廊 |
| --- | --- | --- |
| [![二层蓝廊](docs/thumbs/weixue-bridge.jpg)](docs/renders/weixue-bridge.jpg) | [![挑台与转角](docs/thumbs/weixue-turn.jpg)](docs/renders/weixue-turn.jpg) | [![三层外廊](docs/thumbs/weixue-walk.jpg)](docs/renders/weixue-walk.jpg) |

| 北楼楼梯 | 窗下的校园剪影 | 团委导视 |
| --- | --- | --- |
| [![北楼楼梯](docs/thumbs/weixue-stairs.jpg)](docs/renders/weixue-stairs.jpg) | [![窗下的校园剪影](docs/thumbs/weixue-landing.jpg)](docs/renders/weixue-landing.jpg) | [![团委导视](docs/thumbs/weixue-league.jpg)](docs/renders/weixue-league.jpg) |

#### 物联网工程学院与阶梯教室

| 物联网工程学院院名墙 | 楼梯祥云饰带 |
| --- | --- |
| [![物联网工程学院院名墙](docs/thumbs/weixue-iot.jpg)](docs/renders/weixue-iot.jpg) | [![楼梯祥云饰带](docs/thumbs/weixue-cloud.jpg)](docs/renders/weixue-cloud.jpg) |

| 阶梯教室样间 | 桌椅与金属支架 |
| --- | --- |
| [![阶梯教室样间](docs/thumbs/weixue-classroom.jpg)](docs/renders/weixue-classroom.jpg) | [![桌椅与金属支架](docs/thumbs/weixue-desk.jpg)](docs/renders/weixue-desk.jpg) |

#### 为学楼夜景

| 日景 · UE 5.9 | 暮景 · UE 5.9 | 夜景 · UE 5.9 |
| --- | --- | --- |
| [![日景 · UE 5.9](docs/thumbs/weixue-day-front-ue.jpg)](docs/renders/weixue-day-front-ue.png) | [![暮景 · UE 5.9](docs/thumbs/weixue-dusk-front-ue.jpg)](docs/renders/weixue-dusk-front-ue.png) | [![夜景 · UE 5.9](docs/thumbs/weixue-night-front-ue.jpg)](docs/renders/weixue-night-front-ue.png) |

| 正门投光 · Blender Cycles | 同机位 · UE 5.9 |
| --- | --- |
| [![正门投光 · Blender Cycles](docs/thumbs/weixue-night-blender.jpg)](docs/renders/weixue-night-blender.jpg) | [![同机位 · UE 5.9](docs/thumbs/weixue-night-ue.jpg)](docs/renders/weixue-night-ue.png) |

| 正门厅 · UE 5.9 | 三层外廊 · UE 5.9 | 阶梯教室 · UE 5.9 |
| --- | --- | --- |
| [![正门厅 · UE 5.9](docs/thumbs/weixue-night-lobby-ue.jpg)](docs/renders/weixue-night-lobby-ue.png) | [![三层外廊 · UE 5.9](docs/thumbs/weixue-night-walk-ue.jpg)](docs/renders/weixue-night-walk-ue.png) | [![阶梯教室 · UE 5.9](docs/thumbs/weixue-night-classroom-ue.jpg)](docs/renders/weixue-night-classroom-ue.png) |

[为学楼完整图集](docs/weixue.md) · [分层通道示意](docs/renders/weixue-passages.png) · [楼名投光近景](docs/weixue.md#入口与楼名) · [回到分区目录](#分区效果图)

### [西门与西园](docs/campus.md#西门与西园)

[西园、花廊与为学楼南巷 · 29 张 UE 渲染](docs/west-garden.md) · [浴室与洗衣房](docs/west-garden.md#球场东侧的浴室和洗衣房)

| 西门入口 | 斜置校名石 | 西门林荫道 |
| --- | --- | --- |
| [![西门入口](docs/thumbs/tour-west-gate.jpg)](docs/renders/tour-west-gate.jpg) | [![斜置校名石](docs/thumbs/tour-west-inscription.jpg)](docs/renders/tour-west-inscription.jpg) | [![西门林荫道](docs/thumbs/tour-west-avenue.jpg)](docs/renders/tour-west-avenue.jpg) |

西门菜鸟驿站 · UE

| 从西门右转看文体馆西侧 | 围墙边的菜鸟驿站 | 取件口与货架 |
| --- | --- | --- |
| [![从西门右转看文体馆西侧](docs/thumbs/tour-west-approach.jpg)](docs/renders/tour-west-approach.jpg) | [![围墙边的菜鸟驿站](docs/thumbs/tour-west-cainiao.jpg)](docs/renders/tour-west-cainiao.jpg) | [![取件口与货架](docs/thumbs/tour-west-counter.jpg)](docs/renders/tour-west-counter.jpg) |

| 师泽亭 | 匾额与描金字 | 步雲橋题名 |
| --- | --- | --- |
| [![师泽亭](docs/thumbs/tour-shize-pavilion.jpg)](docs/renders/tour-shize-pavilion.jpg) | [![匾额与描金字](docs/thumbs/tour-shize-script.jpg)](docs/renders/tour-shize-script.jpg) | [![步雲橋题名](docs/thumbs/tour-detail-west-buyun.jpg)](docs/renders/tour-detail-west-buyun.jpg) |

| 师生与飞鸟 | 师生像近景 | 捧书坐像 |
| --- | --- | --- |
| [![师生与飞鸟](docs/thumbs/tour-sculpture.jpg)](docs/renders/tour-sculpture.jpg) | [![师生像近景](docs/thumbs/tour-west-portraits.jpg)](docs/renders/tour-west-portraits.jpg) | [![捧书坐像](docs/thumbs/garden-tour-west-reader.jpg)](docs/renders/garden-tour-west-reader.jpg) |

| 双鹤与睡莲 | 睡莲近景 | 池岸杜鹃 |
| --- | --- | --- |
| [![双鹤与睡莲](docs/thumbs/garden-tour-west-cranes.jpg)](docs/renders/garden-tour-west-cranes.jpg) | [![睡莲近景](docs/thumbs/tour-west-lilies.jpg)](docs/renders/tour-west-lilies.jpg) | [![池岸杜鹃](docs/thumbs/tour-detail-west-azalea.jpg)](docs/renders/tour-detail-west-azalea.jpg) |

| 沿花廊向东 | 围网内的水池 | 为学楼南巷的柱廊 |
| --- | --- | --- |
| [![沿花廊向东](docs/thumbs/garden-tour-rose.jpg)](docs/renders/garden-tour-rose.jpg) | [![围网内的水池](docs/thumbs/garden-tour-water.jpg)](docs/renders/garden-tour-water.jpg) | [![为学楼南巷的柱廊](docs/thumbs/garden-tour-blue.jpg)](docs/renders/garden-tour-blue.jpg) |

### [文体馆与运动场](docs/campus.md#文体馆与运动场)

UE 5.9 日景与夜景。二楼主席台靠室外大台阶一侧，篮架后的屏幕保持黑屏。一楼多功能厅的位置按门厅和柱网推定。

| 文体馆正门 | 「文體館」金字 | 台阶与门厅夜景 |
| --- | --- | --- |
| [![文体馆正门](docs/thumbs/tour-gym.jpg)](docs/renders/tour-gym.jpg) | [![「文體館」金字](docs/thumbs/tour-gym-detail.jpg)](docs/renders/tour-gym-detail.jpg) | [![台阶与门厅夜景](docs/thumbs/tour-gym-night--nightfront.jpg)](docs/renders/tour-gym-night--nightfront.jpg) |

| 二楼篮球场 | 北看台主席台 | 夜间主场 |
| --- | --- | --- |
| [![二楼篮球场](docs/thumbs/tour-gym-game.jpg)](docs/renders/tour-gym-game.jpg) | [![北看台主席台](docs/thumbs/tour-gym-rostrum.jpg)](docs/renders/tour-gym-rostrum.jpg) | [![夜间主场](docs/thumbs/tour-gym-night--arena.jpg)](docs/renders/tour-gym-night--arena.jpg) |

| 一楼多功能厅 | 圆形灯架 | 架空层入口 |
| --- | --- | --- |
| [![一楼多功能厅](docs/thumbs/tour-gym-multipurpose.jpg)](docs/renders/tour-gym-multipurpose.jpg) | [![圆形灯架](docs/thumbs/tour-gym-rig.jpg)](docs/renders/tour-gym-rig.jpg) | [![架空层入口](docs/thumbs/tour-gym-under.jpg)](docs/renders/tour-gym-under.jpg) |

| 文体馆与南侧附楼 | 附楼入口 | 三层附楼转角 |
| --- | --- | --- |
| [![文体馆与南侧附楼](docs/thumbs/tour-gym-south.jpg)](docs/renders/tour-gym-south.jpg) | [![附楼入口](docs/thumbs/tour-dorm-annexe.jpg)](docs/renders/tour-dorm-annexe.jpg) | [![三层附楼转角](docs/thumbs/tour-dorm-corner.jpg)](docs/renders/tour-dorm-corner.jpg) |

| 田径场和球场 | 露天泳池与水塔 | 球场间的围网通道 |
| --- | --- | --- |
| [![田径场和球场](docs/thumbs/tour-track.jpg)](docs/renders/tour-track.jpg) | [![露天泳池与水塔](docs/thumbs/tour-pool.jpg)](docs/renders/tour-pool.jpg) | [![球场间的围网通道](docs/thumbs/tour-path-court.jpg)](docs/renders/tour-path-court.jpg) |

[主场、看台、吊顶与附楼细节](docs/campus.md#文体馆与运动场) · [文体馆复原依据](areas/gym/README.md)

### [学生活动中心与水文化长廊](docs/campus.md#学生活动中心与水文化长廊)

从东门上十级石阶，穿过玻璃门后，向左或向右都能平进观众厅。礼堂北侧的室外台阶通向水文化长廊。

| 活动中心与双排膜顶 · UE | 林荫路看东门 · UE | 十级台阶与玻璃雨篷 |
| --- | --- | --- |
| [![活动中心与双排膜顶 · UE](docs/thumbs/tour-student-center.jpg)](docs/renders/tour-student-center.jpg) | [![林荫路看东门 · UE](docs/thumbs/tour-student-lane.jpg)](docs/renders/tour-student-lane.jpg) | [![十级台阶与玻璃雨篷](docs/thumbs/student-entrance.jpg)](docs/renders/student-entrance.jpg) |

| 门厅与一侧入场口 | 侧通道与疏散门 | 后排看舞台 |
| --- | --- | --- |
| [![门厅与一侧入场口](docs/thumbs/student-foyer.jpg)](docs/renders/student-foyer.jpg) | [![侧通道与疏散门](docs/thumbs/hall-aisle.jpg)](docs/renders/hall-aisle.jpg) | [![后排看舞台](docs/thumbs/hall.jpg)](docs/renders/hall.jpg) |

| 水文化长廊向西 · UE | 镂空水字与诗牌 | 冰裂纹花格与山水画 · UE |
| --- | --- | --- |
| [![水文化长廊向西 · UE](docs/thumbs/tour-water-gallery.jpg)](docs/renders/tour-water-gallery.jpg) | [![镂空水字与诗牌](docs/thumbs/gallery-poems.jpg)](docs/renders/gallery-poems.jpg) | [![冰裂纹花格与山水画 · UE](docs/thumbs/tour-gallery-lattice.jpg)](docs/renders/tour-gallery-lattice.jpg) |

| 礼堂北侧出口 | 张拉膜与桁架吊灯 | 长廊夜景 |
| --- | --- | --- |
| [![礼堂北侧出口](docs/thumbs/hall-exit.jpg)](docs/renders/hall-exit.jpg) | [![张拉膜与桁架吊灯](docs/thumbs/gallery-roof.jpg)](docs/renders/gallery-roof.jpg) | [![长廊夜景](docs/thumbs/gallery-night.jpg)](docs/renders/gallery-night.jpg) |

[看全部角度和复原依据](docs/campus.md#学生活动中心与水文化长廊)

### [北门与宿舍区](docs/campus.md#北门与宿舍区)

[北门两翼与宿舍外立面 · UE 5.9](docs/campus.md#北门与宿舍区) · [各楼复原依据](areas/housing/README.md)

| 北门与两翼 | 至正楼入口 | 东翼 · 推定为至善楼 |
| --- | --- | --- |
| [![北门与两翼](docs/thumbs/tour-gym-street.jpg)](docs/renders/tour-gym-street.jpg) | [![至正楼入口](docs/thumbs/tour-gym-blue.jpg)](docs/renders/tour-gym-blue.jpg) | [![东翼 · 推定为至善楼](docs/thumbs/tour-sport-zheng.jpg)](docs/renders/tour-sport-zheng.jpg) |

| 宿舍区全景 | 研究生宿舍 | 水塔和球场 |
| --- | --- | --- |
| [![宿舍区全景](docs/thumbs/tour-home-overview.jpg)](docs/renders/tour-home-overview.jpg) | [![研究生宿舍](docs/thumbs/tour-home-grad.jpg)](docs/renders/tour-home-grad.jpg) | [![水塔和球场](docs/thumbs/tour-water-tower.jpg)](docs/renders/tour-water-tower.jpg) |

| 2 号楼露天挑台 | 3 号楼三面封窗 | 4 号楼平窗 |
| --- | --- | --- |
| [![2 号楼露天挑台](docs/thumbs/tour-wing-open2.jpg)](docs/renders/tour-wing-open2.jpg) | [![3 号楼三面封窗](docs/thumbs/tour-wing-glass3.jpg)](docs/renders/tour-wing-glass3.jpg) | [![4 号楼平窗](docs/thumbs/tour-wing-end4.jpg)](docs/renders/tour-wing-end4.jpg) |

| 6 号楼弧形阳台 | 9 号楼窗带 | 16 号楼折线阳台 |
| --- | --- | --- |
| [![6 号楼弧形阳台](docs/thumbs/tour-dorm-d06.jpg)](docs/renders/tour-dorm-d06.jpg) | [![9 号楼窗带](docs/thumbs/tour-dorm-d09.jpg)](docs/renders/tour-dorm-d09.jpg) | [![16 号楼折线阳台](docs/thumbs/tour-wing-d16long.jpg)](docs/renders/tour-wing-d16long.jpg) |

#### 宿舍室内样板 · Blender

| 四人寝室样板 | 走道样板 |
| --- | --- |
| [![四人寝室样板](docs/thumbs/dorm-room.jpg)](docs/renders/dorm-room.jpg) | [![走道样板](docs/thumbs/corridor.jpg)](docs/renders/corridor.jpg) |

### [校园围墙与北二门](docs/campus.md#校园围墙与北二门)

| 从校外看北二门 · UE | 从校内看北二门 · UE | 海苑车棚与门柱 |
| --- | --- | --- |
| [![从校外看北二门 · UE 5.9](docs/thumbs/tour-north-two-road.jpg)](docs/renders/tour-north-two-road.jpg) | [![从校内看北二门 · UE 5.9](docs/thumbs/tour-north-two.jpg)](docs/renders/tour-north-two.jpg) | [![海苑车棚与门柱](docs/thumbs/perimeter-haiyuan.jpg)](docs/renders/perimeter-haiyuan.jpg) |

| 西看台下的临街门面 | 花田东侧铁栏 | 驾校弧棚外侧的围墙 |
| --- | --- | --- |
| [![西看台下的临街门面](docs/thumbs/perimeter-stand.jpg)](docs/renders/perimeter-stand.jpg) | [![花田东侧铁栏](docs/thumbs/perimeter-east.jpg)](docs/renders/perimeter-east.jpg) | [![驾校弧棚外侧的围墙](docs/thumbs/perimeter-yard.jpg)](docs/renders/perimeter-yard.jpg) |

[沿校界查看全部十处](docs/campus.md#校园围墙与北二门) · [围墙分段与门区说明](areas/boundary/README.md)

### [食堂与乐水园](docs/campus.md#食堂与乐水园)

[河苑与民族餐厅](#河苑餐厅) · [海苑三个楼层](#海苑餐厅) · [水岸与乐水园](#海苑水岸与乐水园)

[两座食堂的照片依据与推定范围](areas/canteens/README.md) · 档口以搬迁前的本地影像为准。河苑两处店名留空，部分菜名和菜单细节按可辨认的文字推定。

#### 河苑餐厅

| 东南角门厅 · UE | 回望双梯 |
| --- | --- |
| [![东南角门厅 · UE](docs/thumbs/tour-heyuan.jpg)](docs/renders/tour-heyuan.jpg) | [![回望双梯](docs/thumbs/he-entry.jpg)](docs/renders/he-entry.jpg) |

| 一楼就餐区 | 黄色连桌 |
| --- | --- |
| [![一楼就餐区](docs/thumbs/he-one.jpg)](docs/renders/he-one.jpg) | [![黄色连桌](docs/thumbs/he-yellow.jpg)](docs/renders/he-yellow.jpg) |

| 超市与侧梯 | 一楼售餐灯箱与千里香馄饨 |
| --- | --- |
| [![超市与侧梯](docs/thumbs/he-market.jpg)](docs/renders/he-market.jpg) | [![一楼售餐灯箱与千里香馄饨](docs/thumbs/he-window.jpg)](docs/renders/he-window.jpg) |

| 一楼早餐与快餐 | 窗口横档上的小国旗 | 二楼木饰面与窗口号牌 |
| --- | --- | --- |
| [![一楼早餐与快餐](docs/thumbs/he-breakfast.jpg)](docs/renders/he-breakfast.jpg) | [![窗口横档上的小国旗](docs/thumbs/he-flag.jpg)](docs/renders/he-flag.jpg) | [![二楼木饰面与窗口号牌](docs/thumbs/he-upper-signs.jpg)](docs/renders/he-upper-signs.jpg) |

| 北门旁东侧双拱 · 民族餐厅 | 南面双拱雨篷 | 民族餐厅 · 白桌蓝凳（推定布局） |
| --- | --- | --- |
| [![河苑东侧民族餐厅双拱门](docs/thumbs/he-minzu.jpg)](docs/renders/he-minzu.jpg) | [![南面双拱雨篷](docs/thumbs/he-south-arches.jpg)](docs/renders/he-south-arches.jpg) | [![民族餐厅内景](docs/thumbs/he-minzu-room.jpg)](docs/renders/he-minzu-room.jpg) |

| 二楼长窗 | 二楼连凳桌 |
| --- | --- |
| [![二楼长窗](docs/thumbs/he-two.jpg)](docs/renders/he-two.jpg) | [![二楼连凳桌](docs/thumbs/he-bench.jpg)](docs/renders/he-bench.jpg) |

| 称菜区彩绘与红椅 | 画墙后的小餐厅 |
| --- | --- |
| [![称菜区彩绘与红椅](docs/thumbs/he-fish.jpg)](docs/renders/he-fish.jpg) | [![画墙后的小餐厅](docs/thumbs/he-booth.jpg)](docs/renders/he-booth.jpg) |

#### 海苑餐厅

| 楼体与前坪 · UE | 扬子餐厅正门 |
| --- | --- |
| [![楼体与前坪 · UE](docs/thumbs/tour-haiyuan.jpg)](docs/renders/tour-haiyuan.jpg) | [![扬子餐厅正门](docs/thumbs/hai-front.jpg)](docs/renders/hai-front.jpg) |

| 西楼梯入口 | 东侧架空入口 |
| --- | --- |
| [![西楼梯入口](docs/thumbs/hai-west.jpg)](docs/renders/hai-west.jpg) | [![东侧架空入口](docs/thumbs/hai-east.jpg)](docs/renders/hai-east.jpg) |

| 一楼弧窗餐区 | 弯管靠背餐桌 | 一楼窗边 |
| --- | --- | --- |
| [![一楼弧窗餐区](docs/thumbs/dining.jpg)](docs/renders/dining.jpg) | [![弯管靠背餐桌](docs/thumbs/hai-mint.jpg)](docs/renders/hai-mint.jpg) | [![一楼窗边](docs/thumbs/hai-glass.jpg)](docs/renders/hai-glass.jpg) |

| 一楼售餐窗 | 一鸣真鲜奶吧 |
| --- | --- |
| [![一楼售餐窗](docs/thumbs/hai-service.jpg)](docs/renders/hai-service.jpg) | [![一鸣真鲜奶吧](docs/thumbs/hai-milk.jpg)](docs/renders/hai-milk.jpg) |

从二楼 7–9 号窗口向弧窗看，正前方是拼桌，西侧出口旁是「厝内小眷村」。三排方柱和黑色地砖带把排队区与蓝凳餐区隔开。模型布置了 52 组圆凳桌，窗边座位数量和饮品柜进深按影像估算。

| 二楼售餐区 | 二楼圆凳桌 | 弧窗旁的橙椅 |
| --- | --- | --- |
| [![二楼售餐区](docs/thumbs/hai-two.jpg)](docs/renders/hai-two.jpg) | [![二楼圆凳桌](docs/thumbs/hai-round.jpg)](docs/renders/hai-round.jpg) | [![弧窗旁的橙椅](docs/thumbs/hai-arc.jpg)](docs/renders/hai-arc.jpg) |

| 从 7–9 号窗口看拼桌 | 饮品柜与西侧出口 | 从东侧看排队区 |
| --- | --- | --- |
| [![从 7–9 号窗口看拼桌](docs/thumbs/hai-joined.jpg)](docs/renders/hai-joined.jpg) | [![饮品柜与西侧出口](docs/thumbs/hai-kiosk.jpg)](docs/renders/hai-kiosk.jpg) | [![从东侧看排队区](docs/thumbs/hai-queue.jpg)](docs/renders/hai-queue.jpg) |

| 三楼餐区 | 三楼木桌椅 |
| --- | --- |
| [![三楼餐区](docs/thumbs/hai-three.jpg)](docs/renders/hai-three.jpg) | [![三楼木桌椅](docs/thumbs/hai-wood.jpg)](docs/renders/hai-wood.jpg) |

| 三楼售餐台与吊旗 | 三楼临窗座位 |
| --- | --- |
| [![三楼售餐台与吊旗](docs/thumbs/hai-third-service.jpg)](docs/renders/hai-third-service.jpg) | [![三楼临窗座位](docs/thumbs/hai-third-window.jpg)](docs/renders/hai-third-window.jpg) |

东西两侧楼梯均通往二、三楼。墙绘可确认在一至二楼之间，暂放在西梯。踏步数量和平台尺寸按层高推定。

| 西侧梯厅 | 一至二楼楼梯墙绘 | 东侧楼梯 |
| --- | --- | --- |
| [![西侧梯厅](docs/thumbs/hai-stair-west.jpg)](docs/renders/hai-stair-west.jpg) | [![一至二楼楼梯墙绘](docs/thumbs/hai-mural.jpg)](docs/renders/hai-mural.jpg) | [![东侧楼梯](docs/thumbs/hai-stair-east.jpg)](docs/renders/hai-stair-east.jpg) |

#### 海苑水岸与乐水园

[乐水园、题名石和海苑水岸 · UE 5.9](docs/campus.md#海苑水岸与乐水园)

| 海苑前的花田 | 岸芷汀兰 | 乐水园水岸 |
| --- | --- | --- |
| [![海苑前的花田](docs/thumbs/tour-haiyuan-flowers.jpg)](docs/renders/tour-haiyuan-flowers.jpg) | [![岸芷汀兰](docs/thumbs/tour-stone-haiyuan-orchid.jpg)](docs/renders/tour-stone-haiyuan-orchid.jpg) | [![乐水园水岸](docs/thumbs/tour-leshui.jpg)](docs/renders/tour-leshui.jpg) |

| 乐水园题名石 | 跨水木桥 | 藤架下的长廊 |
| --- | --- | --- |
| [![乐水园题名石](docs/thumbs/tour-street-rock.jpg)](docs/renders/tour-street-rock.jpg) | [![跨水木桥](docs/thumbs/tour-leshui-bridge.jpg)](docs/renders/tour-leshui-bridge.jpg) | [![藤架下的长廊](docs/thumbs/tour-leshui-gallery.jpg)](docs/renders/tour-leshui-gallery.jpg) |

### 全校俯瞰

[![新北校区全景 · UE 5.9](docs/renders/tour-campus.jpg)](docs/renders/tour-campus.jpg)

[查看全校俯瞰大图 · UE 5.9](docs/renders/tour-campus.jpg)

#### 校外街区与常州现代传媒中心

从西园石桥向西南望，可以看到文体馆背后的传媒中心塔冠。周边街区按 2023 年地图和航拍概建，楼高、窗格和道路两侧树列为近似表现。地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，采用 ODbL 1.0。[建模说明与数据来源](areas/boundary/city.md)

| 西园远望塔冠 | 常州现代传媒中心 | 南侧住宅与街区 |
| --- | --- | --- |
| [![西园远望塔冠 · UE 5.9](docs/thumbs/city-west.jpg)](docs/renders/city-west.jpg) | [![常州现代传媒中心 · UE 5.9](docs/thumbs/city-media.jpg)](docs/renders/city-media.jpg) | [![南侧住宅与街区 · UE 5.9](docs/thumbs/city-south.jpg)](docs/renders/city-south.jpg) |

[回到分区目录](#分区效果图) · [校园各区图集](docs/campus.md) · [按地点找建模代码](areas/README.md)

## 漫游与演示

首次使用先[构建校园模型](#在-windows-上构建)，再按需生成地图、网页或镜头工程。三种演示各自读取 `build/HHUC.blend`，可以单独更新。

| 方式 | 首次生成 | 生成后如何查看 |
| --- | --- | --- |
| UE 5.9 全校漫游 | [生成全校地图](demo/unreal/README.md#生成全校地图) | 在本地双击 [日景](启动全校漫游.cmd)、[暮景](demo/unreal/全校暮景.cmd) 或 [夜景](demo/unreal/全校夜景.cmd) |
| 图书馆网页漫游 | [生成网页](demo/explore/README.md#从本地模型重新生成) | 双击 [启动图书馆漫游.cmd](启动图书馆漫游.cmd)，可在当前视角调用 Blender [精细渲染](demo/explore/README.md#精细渲染) |
| Blender 漫游动画 | [生成独立镜头工程](demo/README.md#从已建好的校园生成演示) | 打开 `build/demo/HHUC-Tour.blend`，共 36 个镜头，约 1 分 55 秒 |

**全校漫游**中按 `F8` 从 [306 个地点](demo/unreal/roam/CampusViews.json)中选择起点，`Tab` 切换鼠标与自由飞行，`F9` 截图，`F10` 打开截图目录。日景、暮景和夜景是三张独立地图。「植被季相」控制若水路、若水广场、求是路、为学楼、醉花樱和乐水园已登记的树木与花草，天气保持不变。

**Blender** 中选中 `HHUC · 环境控制`，打开「对象属性 → 自定义属性」可调节时间、季节、云量、地表湿度和灯光。[环境参数](areas/library/README.md#切换时间光照和湿度) · [为学楼照明](areas/weixue/README.md#正门夜间照明)

## 在 Windows 上构建

已用 **Blender 5.3.1** 验证，建议预留 8 GB 空间。需要 Git 和 Python 3.11 或更高版本，可直接使用 Blender 随附的 Python，无需额外安装 Python 包。

构建会查找系统字体黑体 `simhei.ttf` 和 Times New Roman Bold `timesbd.ttf`。字体装在其他位置时，先将 `HHUC_FONT_ZH` 和 `HHUC_FONT_EN` 分别指向对应文件。[素材和字体说明](THIRD_PARTY.md)

在 PowerShell 中将第一行改为本机 Blender 安装目录。已有本地仓库时，在仓库根目录运行并跳过克隆和切换目录两行。

```powershell
$BlenderHome = 'D:\Blender'
git clone https://github.com/HHUCReconstruction/hhuc-blender.git
Set-Location .\hhuc-blender
$py = Join-Path $BlenderHome '5.3\python\bin\python.exe'
$blender = Join-Path $BlenderHome 'blender.exe'

& $py -X utf8 .\build.py --check
& $py -X utf8 .\build.py --blender $blender
& $py -X utf8 .\tools\verify.py
```

完成后用 Blender 打开 `build/HHUC.blend`。纯模型不含演示相机和时间轴，当前[校验基准](assembly/baseline.json)为 18,670 个对象，其中 17,491 个为网格。

<details>
<summary>指定输出目录、中断续建与检查范围</summary>

- 在构建命令后添加 `--output H:\HHUC-output` 可指定输出目录。默认保留已有成品，需要覆盖时添加 `--replace`。
- 构建中断后先查看输出目录中的 `logs/`，在同一输出目录加 `--resume` 继续。如果修改了已经完成的步骤，请重新构建。
- 使用自定义目录时，运行 `& $py .\tools\verify.py 'H:\HHUC-output\verification.json'`。校验涵盖对象、网格顶点数、局部变换、父子关系和外部依赖，不逐点比较几何、材质节点或渲染像素。

</details>

## 参与协作

1. 在[区域索引](areas/README.md)找到对应建筑和周边场地。修改建筑时一并核对相邻道路、台阶、树池和通道。
2. 运行 `& $py .\build.py --check --area weixue` 检查为学楼及公共依赖。其他区域的标识可用 `& $py .\build.py --list-areas` 查看。
3. 按[协作指南](CONTRIBUTING.md)完成检查，附同机位前后对照和影像依据。共用几何与材质在 [shared/core](shared/core/)，[装配顺序](assembly/order.json)与[演示脚本](demo/README.md)分别维护。

更新效果图时，只将模型渲染图放在 `docs/renders/`，按所属区域添加图片链接。在仓库根目录运行 `& .\tools\readme_thumbnails.ps1` 即可根据首页表格重新生成 [缩略图](docs/thumbs/)。

## 复原范围

图书馆、为学楼、英才楼北翼、厚德楼、卓越楼、工程训练中心、文体馆、学生活动中心、河苑和海苑均有部分可进入的室内空间。普通宿舍以外立面和临窗陈设为主。尺寸、遮挡处和部分房间布局依据影像推定，不能作为测绘成果。2025 年搬迁后的照片只用于核对建筑，绿化参考搬迁前的影像。

仓库提供建模代码、必要的网格和纹理、演示脚本及效果图。校园模型、UE 工程和动画在本地生成。原始相册、字体和成片不随仓库分发，构建无需原始相册。
