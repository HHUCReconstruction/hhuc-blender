# 河海大学常州校区（新北）

用 Blender 重建搬迁前的新北校区。校园模型按 [23 个区域](areas/README.md)组织，支持 UE 5.9 全校自由漫游。

[分区效果图](#分区效果图) · [全校俯瞰](#全校俯瞰) · [启动漫游](#漫游与演示) · [构建模型](#在-windows-上构建) · [结构地图与标注](references/README.md) · [参与协作](#参与协作)

[![从东门沿若水路望向若水广场](docs/renders/ruoshui-road.jpg)](docs/renders/ruoshui-road.jpg)

## 分区效果图

[东门与教学区](#东门与教学区) · [若水广场与英才楼](#若水广场与英才楼) · [图书馆](#图书馆) · [为学楼与商学院](#为学楼与商学院) · [西门与西园](#西门与西园)<br>
[文体馆与运动场](#文体馆与运动场) · [学生活动中心与水文化长廊](#学生活动中心与水文化长廊) · [北门与宿舍区](#北门与宿舍区) · [食堂与乐水园](#食堂与乐水园)

点击图片查看原图，点击区域标题进入详细图集。未标注引擎的效果图由 Blender 渲染。

### [东门与教学区](docs/campus.md#东门与教学区)

| 东门入口 | 晋陵北路 200 号 | 东门暮景 · UE 5.9 |
| --- | --- | --- |
| [![东门入口](docs/thumbs/east-gate-day.jpg)](docs/renders/east-gate-day.jpg) | [![晋陵北路 200 号](docs/thumbs/address.jpg)](docs/renders/address.jpg) | [![东门暮景 · UE 5.9](docs/thumbs/east-gate-dusk-ue.jpg)](docs/renders/east-gate-dusk-ue.png) |

| 厚德楼正门 | 东侧弧窗 | 楼梯平台 |
| --- | --- | --- |
| [![厚德楼正门](docs/thumbs/houde-day.jpg)](docs/renders/houde-day.jpg) | [![东侧弧窗](docs/thumbs/houde-glass.jpg)](docs/renders/houde-glass.jpg) | [![楼梯平台](docs/thumbs/houde-stair.jpg)](docs/renders/houde-stair.jpg) |

| 卓越楼 | 工程训练中心与实训场 | 醉花樱 |
| --- | --- | --- |
| [![卓越楼](docs/thumbs/zhuoyue.jpg)](docs/renders/zhuoyue.jpg) | [![工程训练中心与实训场](docs/thumbs/engineering.jpg)](docs/renders/engineering.jpg) | [![醉花樱](docs/thumbs/sakura.jpg)](docs/renders/sakura.jpg) |

### [若水广场与英才楼](docs/campus.md#若水广场与英才楼)

| 广场与周边楼群 | 旗台与草坪 | 若水题名石 |
| --- | --- | --- |
| [![广场与周边楼群](docs/thumbs/ruoshui-square.jpg)](docs/renders/ruoshui-square.jpg) | [![旗台与草坪](docs/thumbs/ruoshui-plaza.jpg)](docs/renders/ruoshui-plaza.jpg) | [![若水题名石](docs/thumbs/ruoshui-stone.jpg)](docs/renders/ruoshui-stone.jpg) |

| 英才楼与实验楼 | 西立面楼名 | 塔楼窗框与茶色玻璃 |
| --- | --- | --- |
| [![英才楼与实验楼](docs/thumbs/yingcai-day.jpg)](docs/renders/yingcai-day.jpg) | [![西立面楼名](docs/thumbs/yingcai-sign.jpg)](docs/renders/yingcai-sign.jpg) | [![塔楼窗框与茶色玻璃](docs/thumbs/yingcai-frame.jpg)](docs/renders/yingcai-frame.jpg) |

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

| 西门入口 | 西门校名石 | 西门林荫道 |
| --- | --- | --- |
| [![西门入口](docs/thumbs/west-gate.jpg)](docs/renders/west-gate.jpg) | [![西门校名石](docs/thumbs/west-inscription.jpg)](docs/renders/west-inscription.jpg) | [![西门林荫道](docs/thumbs/west-avenue.jpg)](docs/renders/west-avenue.jpg) |

| 西园石桥 | 水边的师泽亭 | 师生与飞鸟 |
| --- | --- | --- |
| [![西园石桥](docs/thumbs/west-bridge.jpg)](docs/renders/west-bridge.jpg) | [![水边的师泽亭](docs/thumbs/shize-pavilion-day.jpg)](docs/renders/shize-pavilion-day.jpg) | [![师生与飞鸟](docs/thumbs/sculpture.jpg)](docs/renders/sculpture.jpg) |

### [文体馆与运动场](docs/campus.md#文体馆与运动场)

| 文体馆入口 | 文体馆与南侧附楼 |
| --- | --- |
| [![文体馆入口](docs/thumbs/gym.jpg)](docs/renders/gym.jpg) | [![文体馆与南侧附楼](docs/thumbs/gym-south.jpg)](docs/renders/gym-south.jpg) |

| 田径场与球场 | 露天泳池与北排长楼 |
| --- | --- |
| [![田径场与球场](docs/thumbs/track.jpg)](docs/renders/track.jpg) | [![露天泳池与北排长楼](docs/thumbs/pool.jpg)](docs/renders/pool.jpg) |

### [学生活动中心与水文化长廊](docs/campus.md#学生活动中心与水文化长廊)

| 活动中心俯瞰 | 东门与台阶 | 水文化长廊 |
| --- | --- | --- |
| [![活动中心俯瞰](docs/thumbs/student-center.jpg)](docs/renders/student-center.jpg) | [![东门与台阶](docs/thumbs/student-entrance.jpg)](docs/renders/student-entrance.jpg) | [![水文化长廊](docs/thumbs/water-gallery.jpg)](docs/renders/water-gallery.jpg) |

| 礼堂与舞台 · Blender | 礼堂夜景 · UE 5.9 |
| --- | --- |
| [![礼堂与舞台 · Blender](docs/thumbs/hall.jpg)](docs/renders/hall.jpg) | [![礼堂夜景 · UE 5.9](docs/thumbs/hall-night-ue.jpg)](docs/renders/hall-night-ue.png) |

### [北门与宿舍区](docs/campus.md#北门与宿舍区)

| 北门过街楼 | 至正楼 | 水塔与校名 |
| --- | --- | --- |
| [![北门过街楼](docs/thumbs/north-gate.jpg)](docs/renders/north-gate.jpg) | [![至正楼](docs/thumbs/zhizheng.jpg)](docs/renders/zhizheng.jpg) | [![水塔与校名](docs/thumbs/water-tower.jpg)](docs/renders/water-tower.jpg) |

| 宿舍区全景 | 宿舍 3 号楼 |
| --- | --- |
| [![宿舍区全景](docs/thumbs/housing-day.jpg)](docs/renders/housing-day.jpg) | [![宿舍 3 号楼](docs/thumbs/dorm-three.jpg)](docs/renders/dorm-three.jpg) |

| 四人寝室样板 | 走道样板 |
| --- | --- |
| [![四人寝室样板](docs/thumbs/dorm-room.jpg)](docs/renders/dorm-room.jpg) | [![走道样板](docs/thumbs/corridor.jpg)](docs/renders/corridor.jpg) |

### [食堂与乐水园](docs/campus.md#食堂与乐水园)

| 河苑餐厅 | 海苑餐厅 | 海苑一层餐区 |
| --- | --- | --- |
| [![河苑餐厅](docs/thumbs/heyuan-day.jpg)](docs/renders/heyuan-day.jpg) | [![海苑餐厅](docs/thumbs/haiyuan-day.jpg)](docs/renders/haiyuan-day.jpg) | [![海苑一层餐区](docs/thumbs/dining.jpg)](docs/renders/dining.jpg) |

| 海苑花田 | 乐水园水岸 | 乐水园长廊 |
| --- | --- | --- |
| [![海苑花田](docs/thumbs/haiyuan-flowers.jpg)](docs/renders/haiyuan-flowers.jpg) | [![乐水园水岸](docs/thumbs/leshui.jpg)](docs/renders/leshui.jpg) | [![乐水园长廊](docs/thumbs/leshui-gallery.jpg)](docs/renders/leshui-gallery.jpg) |

### 全校俯瞰

[![河海大学常州校区新北校址全景](docs/renders/campus.jpg)](docs/renders/campus.jpg)

[回到分区目录](#分区效果图) · [校园各区图集](docs/campus.md) · [按地点找建模代码](areas/README.md)

## 漫游与演示

首次使用先[构建校园模型](#在-windows-上构建)，再按需生成地图、网页或镜头工程。三种演示各自读取 `build/HHUC.blend`，可以单独更新。

| 方式 | 首次生成 | 生成后如何查看 |
| --- | --- | --- |
| UE 5.9 全校漫游 | [生成全校地图](demo/unreal/README.md#生成全校地图) | 在本地双击 [日景](启动全校漫游.cmd)、[暮景](demo/unreal/全校暮景.cmd) 或 [夜景](demo/unreal/全校夜景.cmd) |
| 图书馆网页漫游 | [生成网页](demo/explore/README.md#从本地模型重新生成) | 双击 [启动图书馆漫游.cmd](启动图书馆漫游.cmd)，可在当前视角调用 Blender [精细渲染](demo/explore/README.md#精细渲染) |
| Blender 漫游动画 | [生成独立镜头工程](demo/README.md#从已建好的校园生成演示) | 打开 `build/demo/HHUC-Tour.blend`，共 36 个镜头，约 1 分 55 秒 |

**全校漫游**中按 `F8` 选择 82 个地点之一，`Tab` 切换鼠标与自由飞行，`F9` 截图，`F10` 打开截图目录。日景、暮景和夜景是三张独立地图，暂不支持实时切换季节和天气。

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

完成后用 Blender 打开 `build/HHUC.blend`。纯模型不含演示相机和时间轴，当前[校验基准](assembly/baseline.json)为 17,707 个对象，其中 17,073 个为网格。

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

更新效果图时，将原图放在 `docs/renders/`，按所属区域添加图片链接。在仓库根目录运行 `& .\tools\readme_thumbnails.ps1` 即可根据首页表格重新生成 [缩略图](docs/thumbs/)。

## 复原范围

建筑以外观为主。图书馆和为学楼有部分可进入的室内空间，普通宿舍等建筑主要补齐临窗陈设。尺寸、遮挡处和部分房间布局依据影像推定，不能作为测绘成果。2025 年搬迁后的照片只用于核对建筑，绿化参考搬迁前的影像。

仓库提供建模代码、必要的网格和纹理、演示脚本及效果图。校园模型、UE 工程和动画在本地生成。原始相册、字体和成片不随仓库分发，构建无需原始相册。
