# 独立校园漫游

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
