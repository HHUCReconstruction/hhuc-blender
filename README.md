# 河海大学常州校区（新北） · Blender 重建

从空场景生成一份可编辑的校园模型。源码按 **23 个区域** 组织，随仓库提供构建所需的网格、字形、纹理和环境资源。纯模型基准为 **17,064 个对象**，其中有 16,753 个网格对象。模型不需要相机或演示时间轴。

[快速构建](#在-windows-上构建) · [按地点找代码](areas/README.md) · [结构地图与标注](references/README.md) · [独立演示](demo/README.md) · [协作指南](CONTRIBUTING.md) · [素材与字体](THIRD_PARTY.md)

[UE 5.9 全校漫游](demo/unreal/README.md) · [全校日景](启动全校漫游.cmd) · [全校暮景](demo/unreal/全校暮景.cmd) · [全校夜景](demo/unreal/全校夜景.cmd)

全校地图生成后，按 F8 可在 54 个地点间定位，按 Tab 可自由飞行。建模工程保持独立。

## 校园渲染

[![若水路梧桐树下望向若水广场](docs/renders/ruoshui-road.jpg)](docs/renders/ruoshui-road.jpg)

从[若水路](areas/avenues/)望向若水广场。这里收录了独立漫游的 36 个场景和[图书馆专题](areas/library/README.md)。点击图片查看大图，点击地名进入对应的建模目录。

### 图书馆内外

- [UE 5.9 实时漫游](demo/unreal/README.md)提供日景、暮景和夜景。首次使用需从 Blender 成品导出并生成关卡。进入后按 Tab 切换鼠标和自由漫游，按 F9 截图，按 F10 打开截图目录。
- 按[网页漫游说明](demo/explore/README.md)生成网页后，双击[启动图书馆漫游.cmd](启动图书馆漫游.cmd)，即可在建筑内外行走、飞行、隐藏植被和测距。还可从当前视角调用本机 Blender，拖动分隔线对照实时画面与精细渲染。

在本地打开 [图书馆图集](docs/library.html)，可查看 43 个视角和 4 张同机位对照图，涵盖基站塔、建筑立面、中庭楼梯、阅览区、[球场侧路口](docs/renders/library-junction.jpg)、后院、[入口转角](docs/renders/library-curb.jpg)、[柏油路近景](docs/renders/library-asphalt.jpg)、[前场井盖](docs/renders/library-cover.jpg)、[展廊步道](docs/renders/library-hatch.jpg)、夜间展廊和[宿舍方向](docs/renders/library-housing.jpg)。

[![从若水广场看图书馆入口与基站塔](docs/renders/library-street.jpg)](docs/renders/library-street.jpg)

| [中庭与玻璃顶](docs/renders/library-atrium.jpg) | [阅览区](docs/renders/library-shelves.jpg) | [东侧展廊](docs/renders/library-gallery.jpg) |
| --- | --- | --- |
| ![中庭与玻璃顶](docs/renders/library-atrium.jpg) | ![书架、阅览桌与吊扇](docs/renders/library-shelves.jpg) | ![沿街橱窗](docs/renders/library-gallery.jpg) |
| ![楼梯的直墙与弧形平台](docs/renders/library-stair.jpg) | ![从梯间看门厅](docs/renders/library-landing.jpg) | ![夜间中庭](docs/renders/library-evening.jpg) |
| ![门厅和门禁](docs/renders/library-entrance.jpg) | ![图书馆夜景](docs/renders/library-night.jpg) | ![雨后灯光](docs/renders/library-wet.jpg) |
| ![题词墙圆角三层窄窗](docs/renders/library-slits.jpg) | ![展廊信箱与灰色金属柜](docs/renders/library-mailbox.jpg) | ![西门树岛与主路](docs/renders/library-island.jpg) |
| ![七层后翼与敞廊](docs/renders/library-rear.jpg) | ![阅览室窗帘与书架](docs/renders/library-desks.jpg) | ![西门台阶](docs/renders/library-corner.jpg) |

在 Blender 里选中 `HHUC · 环境控制`，打开「对象属性 → 自定义属性」，即可调时间、季节、云量、直射光、天空散射光、湿度和图书馆各组灯光。[查看参数与复原范围](areas/library/README.md) · [重新渲染这些视角](demo/README.md)

[校门与林荫道](#校门与林荫道) · [广场与教学区](#广场与教学区) · [文体与活动区](#文体与活动区) · [生活区](#生活区) · [园林与水岸](#园林与水岸) · [全校俯瞰](#全校俯瞰)

### 校门与林荫道

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/east-gate.jpg"><img src="docs/renders/east-gate.jpg" alt="东门的 Blender 渲染图"></a><br><a href="areas/east_gate/">东门</a></td>
    <td align="center" width="33%"><a href="docs/renders/west-gate.jpg"><img src="docs/renders/west-gate.jpg" alt="西门的 Blender 渲染图"></a><br><a href="areas/west_gate/">西门</a></td>
    <td align="center" width="33%"><a href="docs/renders/north-gate.jpg"><img src="docs/renders/north-gate.jpg" alt="北门的 Blender 渲染图"></a><br><a href="areas/north_gate/">北门</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/west-inscription.jpg"><img src="docs/renders/west-inscription.jpg" alt="西门校名石的 Blender 渲染图"></a><br><a href="areas/west_gate/">西门校名石</a></td>
    <td align="center" width="33%"><a href="docs/renders/west-avenue.jpg"><img src="docs/renders/west-avenue.jpg" alt="西门林荫道的 Blender 渲染图"></a><br><a href="areas/avenues/">西门林荫道</a></td>
    <td align="center" width="33%"><a href="docs/renders/zhizheng.jpg"><img src="docs/renders/zhizheng.jpg" alt="北门内的至正楼的 Blender 渲染图"></a><br><a href="areas/north_gate/">北门内的至正楼</a></td>
  </tr>
</table>

### 广场与教学区

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/ruoshui-square.jpg"><img src="docs/renders/ruoshui-square.jpg" alt="图书馆与若水广场的 Blender 渲染图"></a><br><a href="areas/ruoshui/">图书馆与若水广场</a></td>
    <td align="center" width="33%"><a href="docs/renders/ruoshui-plaza.jpg"><img src="docs/renders/ruoshui-plaza.jpg" alt="若水广场的 Blender 渲染图"></a><br><a href="areas/ruoshui/">若水广场</a></td>
    <td align="center" width="33%"><a href="docs/renders/ruoshui-stone.jpg"><img src="docs/renders/ruoshui-stone.jpg" alt="若水广场题名石的 Blender 渲染图"></a><br><a href="areas/ruoshui/">若水广场题名石</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/library.jpg"><img src="docs/renders/library.jpg" alt="图书馆的 Blender 渲染图"></a><br><a href="areas/library/">图书馆</a></td>
    <td align="center" width="33%"><a href="docs/renders/houde.jpg"><img src="docs/renders/houde.jpg" alt="厚德楼的 Blender 渲染图"></a><br><a href="areas/houde/">厚德楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/zhuoyue.jpg"><img src="docs/renders/zhuoyue.jpg" alt="卓越楼的 Blender 渲染图"></a><br><a href="areas/zhuoyue/">卓越楼</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/yingcai.jpg"><img src="docs/renders/yingcai.jpg" alt="英才楼与实验楼的 Blender 渲染图"></a><br><a href="areas/yingcai/">英才楼与实验楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/weixue.jpg"><img src="docs/renders/weixue.jpg" alt="为学楼全景的 Blender 渲染图"></a><br><a href="areas/weixue/">为学楼全景</a></td>
    <td align="center" width="33%"><a href="docs/renders/weixue-entrance.jpg"><img src="docs/renders/weixue-entrance.jpg" alt="为学楼正门的 Blender 渲染图"></a><br><a href="areas/weixue/">为学楼正门</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/weixue-south.jpg"><img src="docs/renders/weixue-south.jpg" alt="为学楼南侧与连廊的 Blender 渲染图"></a><br><a href="areas/annex/">为学楼南侧与连廊</a></td>
    <td align="center" width="33%"><a href="docs/renders/engineering.jpg"><img src="docs/renders/engineering.jpg" alt="工程训练中心与实训场的 Blender 渲染图"></a><br><a href="areas/engineering/">工程训练中心与实训场</a></td>
    <td align="center" width="33%"><a href="docs/renders/sakura.jpg"><img src="docs/renders/sakura.jpg" alt="醉花樱的 Blender 渲染图"></a><br><a href="areas/sakura/">醉花樱</a></td>
  </tr>
</table>

### 文体与活动区

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/gym.jpg"><img src="docs/renders/gym.jpg" alt="文体馆的 Blender 渲染图"></a><br><a href="areas/gym/">文体馆</a></td>
    <td align="center" width="33%"><a href="docs/renders/gym-south.jpg"><img src="docs/renders/gym-south.jpg" alt="文体馆与南侧附楼的 Blender 渲染图"></a><br><a href="areas/gym/">文体馆与南侧附楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/track.jpg"><img src="docs/renders/track.jpg" alt="田径场与球场的 Blender 渲染图"></a><br><a href="areas/sports/">田径场与球场</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/student-center.jpg"><img src="docs/renders/student-center.jpg" alt="大学生活动中心的 Blender 渲染图"></a><br><a href="areas/student_center/">大学生活动中心</a></td>
    <td align="center" width="33%"><a href="docs/renders/student-entrance.jpg"><img src="docs/renders/student-entrance.jpg" alt="学生活动中心东门的 Blender 渲染图"></a><br><a href="areas/student_center/">学生活动中心东门</a></td>
    <td align="center" width="33%"><a href="docs/renders/water-gallery.jpg"><img src="docs/renders/water-gallery.jpg" alt="水文化长廊的 Blender 渲染图"></a><br><a href="areas/water_gallery/">水文化长廊</a></td>
  </tr>
</table>

### 生活区

<table>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/heyuan.jpg"><img src="docs/renders/heyuan.jpg" alt="河苑餐厅的 Blender 渲染图"></a><br><a href="areas/canteens/">河苑餐厅</a></td>
    <td align="center" width="33%"><a href="docs/renders/haiyuan.jpg"><img src="docs/renders/haiyuan.jpg" alt="海苑餐厅与西侧高楼的 Blender 渲染图"></a><br><a href="areas/canteens/">海苑餐厅与西侧高楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/housing.jpg"><img src="docs/renders/housing.jpg" alt="宿舍区全景的 Blender 渲染图"></a><br><a href="areas/housing/">宿舍区全景</a></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="docs/renders/dorm-three.jpg"><img src="docs/renders/dorm-three.jpg" alt="宿舍三号楼的 Blender 渲染图"></a><br><a href="areas/housing/">宿舍三号楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/pool.jpg"><img src="docs/renders/pool.jpg" alt="露天泳池与北排长楼的 Blender 渲染图"></a><br><a href="areas/sports/">露天泳池与北排长楼</a></td>
    <td align="center" width="33%"><a href="docs/renders/water-tower.jpg"><img src="docs/renders/water-tower.jpg" alt="水塔的 Blender 渲染图"></a><br><a href="areas/water_tower/">水塔</a></td>
  </tr>
</table>

### 园林与水岸

<table>
  <tr>
    <td align="center" width="50%"><a href="docs/renders/shize-pavilion.jpg"><img src="docs/renders/shize-pavilion.jpg" alt="西园与师泽亭的 Blender 渲染图"></a><br><a href="areas/west_garden/">西园与师泽亭</a></td>
    <td align="center" width="50%"><a href="docs/renders/leshui.jpg"><img src="docs/renders/leshui.jpg" alt="乐水园的 Blender 渲染图"></a><br><a href="areas/leshui/">乐水园</a></td>
  </tr>
  <tr>
    <td align="center" width="50%"><a href="docs/renders/leshui-gallery.jpg"><img src="docs/renders/leshui-gallery.jpg" alt="乐水园长廊的 Blender 渲染图"></a><br><a href="areas/leshui/">乐水园长廊</a></td>
    <td align="center" width="50%"><a href="docs/renders/haiyuan-flowers.jpg"><img src="docs/renders/haiyuan-flowers.jpg" alt="海苑花田的 Blender 渲染图"></a><br><a href="areas/leshui/">海苑花田</a></td>
  </tr>
</table>

### 全校俯瞰

[![河海大学常州校区新北校址全景](docs/renders/campus.jpg)](docs/renders/campus.jpg)

[校园边界与周边道路](areas/boundary/) · [全部区域索引](areas/README.md)

## 在 Windows 上构建

已用 **Blender 5.3.1** 验证。需要 Git、Blender 和两款字体，建议为输出与中间文件预留 8 GB 空间。控制脚本使用 Python 3.11 或更高版本，可以直接用 Blender 随附的 Python，无需安装额外的 Python 包。

在有仓库读取权限的终端里运行以下 PowerShell 命令。将第一行改为自己的 Blender 安装目录。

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

构建会查找系统字体目录中的黑体 `simhei.ttf` 和 Times New Roman Bold `timesbd.ttf`。如字体装在其他位置，请先将环境变量 `HHUC_FONT_ZH`、`HHUC_FONT_EN` 分别指向相应字体文件。仓库不分发字体。其他系统尚未做完整构建验证。

运行结束后，打开 `build/HHUC.blend` 即可编辑校园。演示工程与纯模型分别生成，改镜头不需要重新建模。

## 构建与检查

- `build.py --list-areas` 列出分区标识和源码目录。`build.py --check --area yingcai` 只检查英才楼及公共依赖，不启动 Blender。
- `build.py --output H:\HHUC-output` 可将成品、日志和临时文件都放到指定磁盘。默认不会覆盖已有成品，确需替换可加 `--replace`。
- 每个步骤在独立的 Blender 进程内运行，生成下一步要读取的临时场景。成功后清理中间工程，保留 `HHUC.blend`、`verification.json` 与 `logs/`。若中断，请先看对应日志，再用同一输出目录和 `--resume` 继续。改动已经完成的步骤时需重新构建。
- `tools/verify.py` 将 Blender 重新打开成品后写出的报告与原工程基准对比。若用了自定义目录，执行 `& $py .\tools\verify.py 'H:\HHUC-output\verification.json'`。它检查对象名称、类型、数据块名称、网格顶点数、局部变换、父对象和外部依赖。此检查不比较每个顶点坐标、材质节点或渲染像素。

## 项目范围

复现现有校园模型。校外住宅体量已去除，保留相邻道路。建筑以外景为主，部分门厅、食堂、礼堂和走道建有室内细节。尺寸、遮挡面和植被来自影像估计，不能作为测绘成果使用。

仓库只保留最终校园的源码、必要输入和独立演示脚本。`assets/vegetation/` 中的 Blender 文件是植物和石块资源。历次校园工程、相机比对底片、漫游片和原始相册不随仓库分发。
