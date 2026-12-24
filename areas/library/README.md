# 图书馆与东侧展廊

[返回校园](../../README.md#分区效果图) · [图书馆完整图集](../../docs/library.md) · [本地 HTML 图集](../../docs/library.html) · [建模文件](rooms/) · [重新渲染](../../demo/README.md#单独查看图书馆)

[![二层回廊望向中庭、采光顶和弧形楼梯](../../docs/renders/library-atrium.jpg)](../../docs/renders/library-atrium.jpg)

上图为夏季晴天的中庭。[同机位阴天](../../docs/renders/library-comparison/library-atrium.jpg)保持时间、镜头和曝光不变，只将云量从 0.18 调到 1。对照地面的光斑、弧墙投影和楼梯下方的阴影，可观察直射光与天光各自的作用。

| 从门厅望向梯间 | 从二层平台望向门厅 |
| --- | --- |
| [![楼梯右侧起步和白色斜板底](../../docs/renders/library-stair.jpg)](../../docs/renders/library-stair.jpg) | [![弧形半墙和玻璃回廊](../../docs/renders/library-landing.jpg)](../../docs/renders/library-landing.jpg) |

按 `96.jpg` 和走访视频约 51 至 70 秒的画面，梯间首层是两道直墙，右侧起步，后方平台折返，左侧能看到梯段底面。二层出口连接南侧回廊，临中庭的一面有弧形半墙和横向开口。首层到二层按两跑各 8 级布置，级数和尺寸为估算。二层以上仅补了从开口可见的梯段和平台，未贯通塔楼上层。

## 屋顶、基站塔和楼层比例

[![图书馆、采光顶、光伏板和楼顶天线](../../docs/renders/library-aerial.jpg)](../../docs/renders/library-aerial.jpg)

| 西翼与后院高差 | 基站塔、拉索及防水座 |
| --- | --- |
| [![五层阅览楼](../../docs/renders/library-west.jpg)](../../docs/renders/library-west.jpg) | [![屋顶天线](../../docs/renders/library-mast.jpg)](../../docs/renders/library-mast.jpg) |

以西侧五层阅览楼的屋面为 1，读取 3DGS 中各屋面点相对于周围路面的高度，再对照无人机斜拍中的窗排。图中为去掉前景遮挡的正投影，保留入口的真实转角。表中米数是模型标高，实际尺寸尚缺测绘图确认。

| 屋面 | 3DGS 相对高度约值 | 模型相对高度 | 模型标高 |
| --- | ---: | ---: | ---: |
| 西侧五层阅览楼 | 1.00 | 1.00 | 17.92 m |
| 东侧退台上部 | 1.02 | 1.01 | 18.08 m |
| 后翼七层 | 1.40 | 1.39 | 24.97 m |
| 中部塔楼 | 1.60 | 1.59 | 28.53 m |

[![图书馆沿西翼长边的正投影](../../docs/renders/library-elevation.jpg)](../../docs/renders/library-elevation.jpg)

定位参考为全校倾斜摄影第一组 `DJI_0329.JPG`、`DJI_0856.JPG`，第二组 `DJI_0280.JPG`、`DJI_0006.JPG` 以及 `hhuc-original.sog`。在局部坐标内分别选取各翼屋面和周边道路，以道路拟合平面为基准，取各屋面主高度附近点的相对高度中位数。玻璃、细杆和边缘处的高斯中心较稀疏，未用于定高。

搬迁前的西侧夜景、航拍和球场方向照片里都能看到基站塔。按窗排间距和露出高度估算，塔尖距塔楼屋面约 17.8 m。塔位、天线数量、抱箍和拉索做法仍属推定。在大纲视图搜索「基站塔」可分别选取五组构件。

## 从广场到馆内

[校史陈列馆](../../docs/library.md#校史陈列馆)位于馆内楼梯旁，入口外沿东墙布置的是[沿街展廊](../../docs/library.md#东侧展廊)。两处展板均使用重新排版的校园照片。

| 正门、校训与入口竹丛 | 门厅与闸机 |
| --- | --- |
| [![正门](../../docs/renders/library-street.jpg)](../../docs/renders/library-street.jpg) | [![门厅](../../docs/renders/library-entrance.jpg)](../../docs/renders/library-entrance.jpg) |
| **西侧书架和阅览长桌** | **东翼阅览室** |
| [![西侧阅览区](../../docs/renders/library-shelves.jpg)](../../docs/renders/library-shelves.jpg) | [![东翼阅览区](../../docs/renders/library-room.jpg)](../../docs/renders/library-room.jpg) |
| **采光顶与塔楼的关系** | **双层网架和悬挂方灯** |
| [![俯看采光顶](../../docs/renders/library-roof.jpg)](../../docs/renders/library-roof.jpg) | [![钢网架](../../docs/renders/library-ceiling.jpg)](../../docs/renders/library-ceiling.jpg) |

门厅保留斜入口。玻璃门后是通高中庭，楼上是沿中庭一圈的回廊。靠弧形梯间布置蓝色存包柜，两翼各自安排阅览桌、书架、风扇和格栅灯。模型包含 156 组双面书架和 137 张六席长桌，使用共享网格，陈设数量及逐层位置根据可见开间推定。

[阅览室反向视角](../../docs/renders/library-desks.jpg)可见尽头的灰米色褶帘、立式空调、柱上的蓝白提示牌和书架端板。中庭的蓝柜上方补了两扇小高窗，旁边有装框照片。展墙和画框采用校园影像，书架分类卡与提示牌仅还原版面，字句没有可靠近照。

[西北侧航拍视角](../../docs/renders/library-rear.jpg)可核对七层后翼圆角窗、四层敞廊和西侧阅览楼。圆窗横档、后院落水管接头与抱箍由影像估算。

[东翼北立面](../../docs/renders/library-north.jpg)靠七层后翼的一列为退廊。第二组航拍 `DJI_0279`、`DJI_0280`、`DJI_0292` 显示其余三列为窗排。二至五层均检查了朝北开口，首层遮挡较多，廊内玻璃门和退深是推定布置。塔楼竖向管束移到窗间墙，避开两层窗。

## 两侧校道与夜间展廊

| 球场侧的转角台阶 | 从树岛上方看通往侧门的路口 |
| --- | --- |
| [![转角台阶与雨篷](../../docs/renders/library-corner.jpg)](../../docs/renders/library-corner.jpg) | [![球场侧岔路](../../docs/renders/library-junction.jpg)](../../docs/renders/library-junction.jpg) |

图书馆西门台阶对面的树岛北端留有通路。根据俯拍和西南方向的斜拍，树岛上不设置监控杆或路灯。从商学院门口回望图书馆时，照片中成对的白色监控杆和路灯位于画面右边、靠主路的另一处转角。两处的相对位置由照片判断，主路杆位为估算。

西门台阶下的沥青与前场齐平，向西缓升接入球场旁的校道。按倾斜摄影中可见的台阶轮廓，踏步向左延伸至窗下，向右在圆柱旁折转。长度、折角和路口坡度为估算。建模时在西门前取 433 个点，在通往球场的路口取 560 个点，向南接入主路处再取 54 个点，树岛南边的横坡另取 20 个点，检查铺装和高差。另检查树岛上方是否有多余的杆件、发光面或灯光。

[![柏油路与方砖步道近景](../../docs/renders/library-asphalt.jpg)](../../docs/renders/library-asphalt.jpg)

第 59、60 号全景可见深灰沥青、浅色骨料和局部裂纹。[柏油路材质](../../shared/core/asphalt.py)用同一套扫描图控制颜色、起伏和粗糙度，在道路交接处保持颗粒连续。碎石分布和裂纹是材质模拟，未逐条描摹。地表湿度控制吸水变暗和水膜反射，台阶、方砖和路缘石各自保留独立材质。

同一材质也用于为学楼门前等区域的既有沥青面。第 20 号全景中，厚德楼至旗杆一段可以看到规则的纵横分缝，该段保留原有分板做法。图书馆西门路口使用与前场连续的沥青材质，往校门方向的老路仍有独立的材质。

[树岛俯拍](../../docs/renders/library-island.jpg)中，靠主路的乔木、低矮弧形绿篱与北端草坪参考搬迁前航拍和商学院门前的反向视角。树冠重叠处难以分辨树根，树位和冠幅均为估算。馆前两排行道树之间保留通路，后院横穿通道的绿篱退回绿带边。树池位置与边框宽度也由照片估算。

| 台阶与东侧道路 | 从展廊往回看 |
| --- | --- |
| [![广场东侧转角俯瞰](../../docs/renders/library-curb.jpg)](../../docs/renders/library-curb.jpg) | [![人行道与路缘石](../../docs/renders/library-pavement.jpg)](../../docs/renders/library-pavement.jpg) |

从广场到台阶前沿是连续沥青。方砖步道从校训墙边起步，在圆角转向展廊。按搬迁前航拍、第 59 号「图书馆」和第 60 号「图书馆东边大路」全景校对，模型转角外半径约 1.74 米，属于影像估算。组装时清理旧直线侧石和过期铺装，保留井盖和邻近路口。在广场采样 1,326 个地面点，并检查弯道的 13 个断面及展廊沿线的 40 个断面。

[正门前场](../../docs/renders/library-cover.jpg)、[展廊步道](../../docs/renders/library-hatch.jpg)、[活动中心北侧](../../docs/renders/library-northdrain.jpg)和两段校道共 14 处井盖、检修口嵌入铺装。在模型上检查 1,120 个样点，最高处与路面齐平，接缝最深 3.8 毫米。井面防滑纹和提盖孔为估算。UE 图书馆场景范围内有其中 10 处，导出后另查三角面和接缝。

[![从正门同一机位向右看宿舍楼和树荫](../../docs/renders/library-housing.jpg)](../../docs/renders/library-housing.jpg)

从正门照片的位置向右看，校训墙外是通往宿舍区的道路。两张图使用同一时间和曝光，焦距分别为 21.4 mm 和 70 mm。透视图保留全校建筑和植被，只有单独核对立面的正交视图会隐藏周边物体。

[![图书馆东侧的展廊、花盆和铺装](../../docs/renders/library-gallery.jpg)](../../docs/renders/library-gallery.jpg)

| 柜门、展板和檐下灯 | 湿路面与展柜反射 |
| --- | --- |
| [![展柜细节](../../docs/renders/library-cases.jpg)](../../docs/renders/library-cases.jpg) | [![夜间展廊](../../docs/renders/library-wet.jpg)](../../docs/renders/library-wet.jpg) |
| **夜间中庭** | **门禁与防盗门** |
| [![夜间中庭](../../docs/renders/library-evening.jpg)](../../docs/renders/library-evening.jpg) | [![门禁](../../docs/renders/library-checkin.jpg)](../../docs/renders/library-checkin.jpg) |

[![馆名与建筑轮廓灯](../../docs/renders/library-night.jpg)](../../docs/renders/library-night.jpg)

| 题词墙圆角窄窗 | 展柜南端的信箱 |
| --- | --- |
| [![东翼三层窄窗](../../docs/renders/library-slits.jpg)](../../docs/renders/library-slits.jpg) | [![灰色展柜和旧黄漆信箱](../../docs/renders/library-mailbox.jpg)](../../docs/renders/library-mailbox.jpg) |

第二组航拍 `DJI_0005`、`DJI_0006`、`DJI_0036` 与全景 60 可见题词墙圆角有三段窄窗。按影像推算，窗宽约 18 厘米，窗洞向内退约 14 厘米。构建时分别检查洞口、玻璃和上下墙带。

按 2023 年 8 月 24 日展廊近照，采用灰色金属柜、浅灰弧形檐底和带投信口的黄色信箱。单柱底板落在瓷砖台座上。尺寸和漆色为估计值，卡片上看不清的文字留空。

## 切换时间、光照和湿度

在 Blender 大纲视图中搜索 **HHUC · 环境控制**，选中后打开「对象属性 → 自定义属性」。在 Cycles 渲染预览下观察效果。纯模型不含演示相机和动画，无须启用自动运行脚本。

| 参数 | 调整效果 |
| --- | --- |
| 当地时间 | 0 到 24 小时。默认 13.5，改到 21 可看夜景。太阳、环境光、补光及图书馆灯组随时间联动。 |
| 季节 | 春、夏、秋、冬依次对应 0、1、2、3，4 回到春季。影响模拟日照和展廊盆栽颜色。 |
| 云量、地表湿度 | 0 到 1，分别控制直射光衰减、光影软硬，以及部分铺地、沥青和檐板的湿润反射。可单独设置雨后的晴天。 |
| 晴天直射光、天空散射光 | 两项默认均为 1。前者独立调节太阳强度，后者调整天光和环境补光，保留镜头所见天空的亮度。 |
| 中庭、阅览、展廊、轮廓、路灯、门禁、展墙 | 各组可在 0 到 1 之间单独调节。白天补光控制室内基础亮度。 |
| 灯带暖色 | 0 为[蓝白](../../docs/renders/library-night.jpg)，1 为[暖白](../../docs/renders/library-comparison/library-night.jpg)。夜景照片中可见这两种配色。 |
| 图书馆 · 岁月痕迹 | 0 关闭新增的使用痕迹，1 为默认，1.5 加重。控制窗下和檐下的雨痕、墙脚积灰、屋面色差、旧铜字、展柜金属与桌面、水磨石的光泽。 |

太阳高度和方向按常州纬度、季节和当地太阳时近似计算，正午设为 12 时。云量增大时，直射减弱，阴影边缘变软。采光顶的夹胶玻璃会散射一部分透射光。灯具功率及色温按影像估算。当前没有模拟降水粒子、积雪、全校树木物候和所有建筑的独立夜景。

查看 [正门关闭使用痕迹](../../docs/renders/library-comparison/library-street.jpg) 和 [东廊关闭使用痕迹](../../docs/renders/library-comparison/library-gallery.jpg)，可对比默认材质中的雨痕、积灰和金属光泽。

## 实景依据与推定范围

- 2023 年的图书馆、东边大路全景，以及同年 8 月的实拍用于登记入口、展廊、花池、树木和轮廓灯。2025 年倾斜摄影仅用于建筑和屋面轮廓。
- 普通照片 `96.jpg` 可见玻璃顶、白色钢管、红色球节点和回廊。阅览室照片与[图书馆闭馆前的走访视频](https://www.bilibili.com/video/BV1Y64y1D789/)用于核对长桌、书架、时钟、吊扇、浅绿门、楼梯与闸机。视频中的阅览室约在 4 至 15 秒，回廊约在 44 至 56 秒，门禁约在 1 分 12 秒至 1 分 28 秒。
- 展廊按 12 跨布置。24 幅校园摄影展板为重新设计的内容，跨数和内部展陈位置为估计。原照片、视频均不参与运行时加载。
- 退台、塔楼和七层后翼的 134 组窗已移除背板，补齐了楼板、顶棚和临窗陈设。夜间按搬迁前照片保留塔楼上方连续三排暗窗。西翼另有 40 组窗，修正了出挑处过深的窗洞。构建时选取 8 处检查玻璃与实体遮挡。
- 西侧阅览区的褶帘、立柜空调、吊扇和书架端板有室内照片依据。缺少历史平面图，退台、塔楼和后翼的家具位置、房间用途与灯具分布按窗排推定，通往上层的楼梯和后勤房间未全部贯通。

## 协作与检查

| 入口 | 修改范围 |
| --- | --- |
| [建筑](building/) · [门面](entrance/) | 体量、开口、屋顶、题字与台阶 |
| [基站塔](building/mast.py) · [侧门与立管](rooms/returns.py) · [平直度检查](rooms/alignment.py) | 塔身、天线、支座、收边和墙板方向 |
| [使用痕迹](rooms/wear.py) | 单独调节墙面、屋顶、石材、木饰面和金属的老化程度 |
| [中庭](rooms/atrium.py) · [楼梯](rooms/stairwell.py) · [采光顶](rooms/skylight.py) | 回廊、梯间、玻璃栏板和钢架 |
| [家具](rooms/furniture.py) · [阅览区](rooms/reading.py) | 共享网格及其楼层布置、门禁设备 |
| [临窗空间](rooms/window_rooms.py) | 清除封窗构件，补楼板、书架、长桌、窗帘、灯组，检查窗外视线 |
| [北立面退廊](rooms/north_loggia.py) | 三列窗旁的敞廊、层间矮墙和内侧门 |
| [圆端窄窗](rooms/corner_windows.py) · [信箱](rooms/mailbox.py) | 圆墙开洞、窗框和玻璃、信箱与单柱支座 |
| [嵌入式井盖](../../shared/core/access_covers.py) | 在道路标高确定后分割面层，按局部坡度铺设井框、检修盖和防滑肋 |
| [东侧路口](rooms/approach.py) · [展陈](rooms/exhibition.py) · [展板](rooms/inputs/prints/) | 前场道路、弧形路缘、步道、排水口、东侧橱窗、室内展架和二层展墙 |
| [校史陈列馆](photo/history.py) | 中庭楼梯旁的蓝色波纹题墙、校徽、立体字与展板 |
| [环境](../../shared/core/environment.py) · [光照](rooms/lighting.py) · [表面](rooms/surfaces.py) | 环境参数、灯组、玻璃和材质 |
| [花台与盆栽](rooms/planters.py) · [绿带与树干刷白](rooms/verges.py) · [树冠间距](rooms/clearance.py) · [表面相交](rooms/contacts.py) | 校正种植位置，并检查树木、竹丛、灌木和展柜前的花盆 |
| [装配](../../assembly/library_rooms/run.py) · [区域核验](rooms/audit.py) | 按顺序装配，检查通行开口、灯组、展板和植被 |

植被先按主要建筑范围检查顶点，再对选定墙窗、连廊、玻璃、橱窗、灯杆等做三角面相交测试。花盆内部允许根部接触土层。检查使用图书馆周边的基础网格，不覆盖全校或所有修改器的最终渲染面。查看构建日志 `build/logs/library_rooms-save.log` 中的 `LIBRARY SURFACES` 可核对检查对象数和相交结果。

构建时检查首层入口、二层横向开口和回廊出口，逐级核对 16 处踏面及平台的标高和上方净空。构建完成后，在仓库根目录执行以下命令，可重开成品检查早晚光向、晴阴变化、直射和散射的独立调节、材质和各组灯光。结果写入 `build/logs/library-checked.json`，不会改写模型。

```powershell
& 'D:\Blender\blender.exe' --factory-startup -b .\build\HHUC.blend --python-exit-code 80 -P .\tools\verify_library.py
```
