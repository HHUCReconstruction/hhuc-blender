# 厚德楼

[校园效果图](../../docs/campus.md#厚德楼) · [UE 漫游和对照页](../../demo/unreal/README.md)

| 前排看讲桌和双扇木门 | 从侧面看地台和第一排 |
| --- | --- |
| [![多媒体讲桌](../../docs/thumbs/houde-lectern.jpg)](../../docs/renders/houde-lectern.jpg) | [![地台侧面](../../docs/thumbs/houde-platform.jpg)](../../docs/renders/houde-platform.jpg) |

| 北翼双向台阶与窗下基座 | 梯前石坪与三条斜路 |
| --- | --- |
| [![北翼双向台阶](../../docs/thumbs/houde-north-steps.jpg)](../../docs/renders/houde-north-steps.jpg) | [![石坪与园路](../../docs/thumbs/houde-forecourt.jpg)](../../docs/renders/houde-forecourt.jpg) |

| 一层门厅与时钟屏 | 从右侧门洞上楼 |
| --- | --- |
| [![门厅](../../docs/thumbs/houde-lobby.jpg)](../../docs/renders/houde-lobby.jpg) | [![右梯](../../docs/thumbs/houde-lobby-stair.jpg)](../../docs/renders/houde-lobby-stair.jpg) |

| 一楼 M112 | 二楼报告厅 · 布局推定 |
| --- | --- |
| [![一楼报告厅](../../docs/thumbs/houde-m112.jpg)](../../docs/renders/houde-m112.jpg) | [![二楼报告厅](../../docs/thumbs/houde-meeting.jpg)](../../docs/renders/houde-meeting.jpg) |

| 落地窗和校名椅套 | 舞台回望 |
| --- | --- |
| [![落地窗和校名椅套](../../docs/thumbs/houde-window-m112.jpg)](../../docs/renders/houde-window-m112.jpg) | [![舞台回望](../../docs/thumbs/houde-stage.jpg)](../../docs/renders/houde-stage.jpg) |

## 照片能确认的细节

[前排视角的 4∶3 渲染](../../docs/renders/houde-front-row.jpg)按柜门、气窗、墙钟和幕布的位置估算机位。2023 年 5 月 18 日的近照里，老师站在白板和讲桌之间。灰白讲桌是独立的双门金属柜，门上有锁孔和上下两组散热孔，台面有圆边和斜置控制台。投影幕落在白板左侧，右侧留出书写面。旁边两扇木门各带一条竖窗，门楣上方共用一整块气窗。地台铺浅色方砖，门洞仍在教室地面标高。

2022 年秋季校园视频里，另一间教室的门和走廊高窗在左侧，两块白板错高。模型分别保留了这两种布置。窗边、座区和讲桌的照片未必拍自同一间教室，拼合时以门窗朝向和座区关系为准。原始照片与视频只保存在本机。

| 部位 | 影像及回忆依据 | 仍待核实 |
| --- | --- | --- |
| 二楼桥廊 | 视频中的通行宽度、玻璃栏板、三幅校园照和校徽墙，航拍中的弧形采光顶 | 采光井分段、柱位、桥面宽度和画框间距按窗轴推定，画芯用校园模型渲染图替代 |
| 阶梯教室 | 室内照片可见三块座区、两条纵向过道、走廊高窗和窗边后门 | 暂设于二楼，按十排布置。讲桌宽约 1.54 米，地台高约 13 厘米、进深约 1.77 米，台沿距第一排约 65 厘米，均为估算 |
| 普通教室 | 根据外墙窗距和长窗方向分间，沿用照片里的浅色桌面、木门和灯盘 | 楼层用途、隔墙、排数与设备位置为推定，未另设机房 |
| 西侧椭圆附楼 | 校友确认四张活动照均拍自一楼 M112。两侧可见落地窗和褶帘，木饰面上有竖灯。白色椅套印有校徽和校名，连排木桌在中间留出过道 | 二楼按校友回忆复用一楼报告厅布局，未标房号。两层各估排 12 排、162 席，舞台尺寸、窗幅和入口位置待核实 |
| 一楼门厅 | 时钟屏左侧门套内为石材实墙，右侧进去上楼。保留左右两个通向各翼的侧门 | 楼梯半层折返、踏步数和二楼出口按层高与桥廊位置推定 |
| 北翼平台 | 倾斜航拍 DJI_0376、0398、0399 可见双向台阶、窗下基座、梯前石坪与三条园路 | 栏杆形式、踏步尺寸、平台进深和具体铺装为推定。2025 年影像只用于建筑与硬质场地 |
| 东端及外部 | 全景中的弧形玻璃、楼梯平台、栏杆和南侧下行梯 | 隐藏梯段及地面以下部分按可见高差推定 |

## 修改和检查

- [楼层与采光井](photo/hd_plan.py)、[桥廊和栏板](photo/hd_atrium.py)、[交通空间](photo/hd_circulation.py) 定义主楼轴线、标高和开口。
- [阶梯教室](photo/hd_lecture.py)、[普通教室](photo/hd_rooms.py)、[门窗与白板](photo/hd_teaching.py)、[讲桌与地台](photo/hd_podium.py) 分开控制房间和设备。
- [椭圆附楼](photo/hd_oval.py) 定义外层玻璃、连廊和层间楼板。[报告厅](photo/hd_auditorium.py) 统一控制两层的座区、吊顶、木饰面、褶帘和舞台。
- [外墙](photo/hd_envelope.py) 和 [室外场地](photo/hd_site.py) 分别处理立面和场地衔接。
- [门厅右梯](photo/hd_lobby_stair.py) 与 [北翼平台](photo/hd_forecourt.py) 处理两处入口和园路。
- [厚德楼材质](photo/hd_finishes.py) 以米为单位生成颜色、法线和粗糙度贴图，在石灰岩、瓷砖、水磨石、吸声板和布绒上分别控制反射和纹理尺度。贴图随 Blender 文件打包，UE 使用同一批纹理。

在仓库根目录运行以下只读检查。脚本在已构建的场景中检查桥廊、三处通高开口、教室过道和门洞，并核对讲桌后方净空、地台标高、门窗材质与白板高差。逐点检查两层报告厅的座区和舞台是否仅相差一层标高。另检查八条视线是否直达侧窗玻璃、右梯逐级净高、北翼台阶和贴图打包。

```powershell
& "D:\Blender\blender.exe" --factory-startup -b .\build\HHUC.blend --python-exit-code 1 -P .\tools\verify_houde.py
```

在全校漫游中按 F8 选择厚德楼。生成本机图集后，打开 `Previews/Houde/index.html#houde-lectern` 可比较实拍和两版渲染，另有地台侧面、教师视角、控制台和墙钟近景。

渲染 `houde-meeting` 时会把相机下移一层，生成一楼同角度对照。在图集的 `#houde-floors` 处可以并排查看两层。

渲染 `houde-forecourt` 时会额外生成北翼航拍视角。在本机图集的 `#houde-flight-0398` 处可并排查看 DJI_0398 局部和 Blender 渲染。机位根据屋面、窗带、平台及石坪的 22 个点估算，原片中的树木与车辆未参与定位。窗带高度、台阶投影与石坪边界仍有偏差，不能用作测绘底图。

屋面防水卷材按主楼与椭圆附楼各自的轴线展开，短边接缝错开。北翼石坪的纹理横向覆盖 12.41 米，分块跟随铺装缝。上面的检查同时核对屋面贴图方向和 22 段楼梯斜底板的朝向。
