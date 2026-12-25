# 独立校园漫游

[UE 5.9 全校漫游](unreal/README.md#生成全校地图)和[图书馆专题漫游](unreal/README.md#图书馆专题漫游)均提供日景、暮景和夜景。[图书馆网页漫游](explore/README.md)可以从当前位置调用 Blender 精细出图。下面的[静帧渲染](#单独查看图书馆)与[动画工程](#从已建好的校园生成演示)可独立生成。

## 英才楼二层剖视

[查看剖视图](../docs/yingcai.md#二层平面与环廊) · [镜头与补光](yingcai_sections.py) · [UE 检查路线](unreal/README.md#英才楼北翼通道)

在仓库根目录运行，先按[构建说明](../README.md#在-windows-上构建)生成校园模型。剖视相机从二层内部向下看，临时补光让隔墙和工位更清楚。图片默认写入 `build/yingcai/`，不会保存对模型的改动。

```powershell
& 'D:\Blender\blender.exe' --factory-startup -b .\build\HHUC.blend --python-exit-code 80 -P .\demo\yingcai_sections.py -- --views court-plan north-plan lab-plan studio-rings ec-plan
```

五个视角依次展示天井环廊、北翼、科协与 215、科协四排八回工位和 EC 的三排工位。可在 `--views` 后只保留所需视角。默认使用 CPU 和 32 个采样，支持 `--optix`、`--samples 64` 和 `--output`。

## 单独查看图书馆

在仓库根目录运行以下命令。默认使用 CPU，使用支持 OptiX 的显卡时可在命令末尾加 `--optix`。程序仅在内存中设置时间、湿度和相机，保存 JPEG 到 `build/library/`，不会写回校园模型。

```powershell
& 'D:\Blender\blender.exe' --factory-startup -b --python-exit-code 80 -P .\demo\library.py -- --views atrium entrance shelves gallery night wet
```

所有透视视角都保留全校建筑、植被和道路。旧命令中的 `--local` 已停用。用 `--views street housing` 从同一位置看图书馆正门和右侧通向宿舍区的道路。去掉 `--views` 和后面的视角名可渲染全部视角。可用 `--width 2560 --samples 64` 调高分辨率和采样数。详见 [library.py](library.py)。

使用 `--views cover hatch northdrain` 检查正门、东展廊和活动中心北侧的井口。使用 `--views upper inside westglass eastglass tower` 从房间内外查看窗框、楼板和临窗陈设。

使用 `--views aerial mast west` 查看图书馆上空、搬迁前的基站塔和西翼。仅在使用 `--views elevation` 时，程序暂时隐藏树木和周边建筑，单独渲染图书馆的正投影。正门 `street`、宿舍方向 `housing`、西翼 `west` 和侧门 `corner` 使用水平相机移轴取景。

用 `--views atrium stair landing evening` 查看日间中庭、双跑楼梯、二层平台和夜间中庭。日夜两张中庭图使用相同机位。用 `--clouds 1` 覆盖各视角的云量，范围为 0 到 1。

用 `--views aerial curb pavement asphalt` 依次查看校园、正门台阶、人行道转角与柏油路近景。用 `--views side corner junction island` 检查球场侧的树岛、转角台阶与校道的连接。

用 `--views slits mailbox` 查看题词墙的三段窄窗和展柜南端的黄色信箱。用 `--views north rear court` 从空中和院内检查后翼与敞廊，用 `--views desks shelves` 从两个方向看西阅览室。

使用 `--views atrium street gallery night --comparisons` 时，程序会在输出目录下的 `library-comparison` 中另存四张对照图。中庭切到全阴天，正门和展廊关闭使用痕迹，入夜后的正门轮廓灯从蓝白改为暖白。每组对照固定时间、曝光和机位。也可以用 `--wear 0` 单独关闭使用痕迹，省略时沿用模型中的设置。

## 校园漫游镜头

这里包含最终漫游的 36 个镜头，共 2,754 帧，约 1 分 55 秒。输出为 2560 × 1440、24 帧/秒的可编辑 Blender 动画工程。六段移动运镜覆盖东门、若水路、西门、文体馆、北门和结尾航拍，其余镜头在固定位置摇摄与变焦。

## 从已建好的校园生成演示

在仓库根目录运行。只读取 `build/HHUC.blend`，结果写入 `build/demo/HHUC-Tour.blend`。不会改写模型或调用建模程序。

```powershell
$blender = 'D:\Blender\blender.exe'
& $blender --factory-startup -b --python-exit-code 80 --python .\demo\create.py -- --verify
```

用 Blender 打开新文件，从第 1 帧播放。按 `Ctrl+F12` 可逐帧渲染到演示工程旁的 `frames/`。逐帧渲染耗时较长，生成工程时不会启动渲染。镜头工程不含成片上的地名字幕与转场。

- 模型在其他位置时，在最后的 `--` 后增加 `--model 'H:\HHUC-output\HHUC.blend' --output 'H:\HHUC-output\demo\HHUC-Tour.blend'`。
- 重新生成时可选择新文件名，或使用 `--replace` 替换旧演示。输入模型与输出路径不得相同。
- 单独验证运镜时，将 `--verify` 替换为 `--test-motion`。它在空场景内检查每个镜头的首、中、尾三个采样点，无需模型或字体。

## 单独改镜头

[sequence.json](sequence.json) 按剪辑顺序保存时长、构图和曝光。[motion.py](motion.py) 负责移动镜头，[optics.py](optics.py) 负责摇摄与变焦，[cameras.py](cameras.py) 负责在场景里创建相机、逐帧关键帧和切换标记。

[reference.json](reference.json) 保存原动画的 108 个对照样本。演示从第 1 帧开始，保留原片的镜头顺序与时长。修改路线后可省略 `--verify` 生成自己的版本，避免将有意调整的轨迹误判为构建错误。
