# 河海大学常州校区（新北） · Blender 重建

从空场景生成一份可编辑的校园模型。源码按 **23 个区域** 组织，随仓库提供构建所需的网格、字形、纹理和环境资源。纯模型基准为 **15,860 个对象**，其中有 15,685 个网格对象。模型不需要相机或演示时间轴。

[按地点找代码](areas/README.md) · [独立演示](demo/README.md) · [协作指南](CONTRIBUTING.md) · [素材与字体](THIRD_PARTY.md)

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
