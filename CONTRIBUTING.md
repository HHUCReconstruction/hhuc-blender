# 参与建模

从 [区域索引](areas/README.md) 找到地点，在独立分支里改动。建议一次合并请求只处理一个区域，说明改了什么、参照依据、哪些地方是估算，并附同一视角的前后截图。

## 修改一个区域

以英才楼为例。主体在 `areas/yingcai/structure`，外立面在 `facades`，雕塑和题名石在 `monuments`。现有组件直接修改对应文件。新增文件时在本区 `area.json` 对应阶段的 `modules` 中登记文件名，并在本区已有入口用 `run_part("文件名")` 调用，无需写扩展名。

```powershell
git switch -c area/yingcai-roof
& $py -X utf8 .\build.py --check --area yingcai
& $py -X utf8 .\build.py --check
& $py -X utf8 -m unittest discover -s tests
```

`$py` 的设置见[构建说明](README.md)。更换纹理时先检查来源、取景范围和个人信息，再执行 `& $py .\tools\index_inputs.py --area yingcai` 更新本区的资源摘要。共享资源使用 `--shared`。普通脚本修改不需要刷新摘要。

## 模块边界

- `areas/` 保存本区建模代码、几何输入和贴图。区域内多处使用的部件可放到本区 `components/`，登记后用 `component("区域名/部件名")` 调用。禁止读取、截取或执行其他区域的源码。
- `shared/core/` 存放跨区复用的几何、材质、种植、字形和校验方法。用 `component("名称")` 引入。公共文件清单在 `assembly/modules.json`。只供一个地点使用的逻辑留在区域内。
- `assembly/` 决定装配顺序与位置衔接。`tools/layout.py` 把清单映射到临时工作区。同一阶段的脚本共享 Blender 场景、材质表 `M`、坐标变换 `T` 和网格缓冲区，跨阶段通过临时场景传递数据。请在模块结束前提交几何缓冲，避免意外更改相邻区对象名或集合名。
- 尺寸以米计。原点、坐标轴和朝向转换见 [survey.py](shared/core/survey.py)。多个区域共用地面与树木，所以区域级命令只做快速检查，整校构建负责验证接缝、对象替换和资源打包。
- 演示独立读取成品。不要让建模模块导入演示代码、创建相机或插入动画关键帧。

## 提交前检查

用新的输出目录执行完整构建。每阶段会核对 `assembly/order.json` 里该步的净增对象数 `object_delta`。如果确实增加或删除了对象，请只调整受影响步骤并解释变化。`tools/verify.py` 比对的是原校园模型，改动对象位置或拓扑后出现差异是需要复核的信号。经评审确认新基准后，再更新 `assembly/baseline.json` 中相应的计数与摘要。

不要提交生成的校园工程、缓存、视频、私人原片、字体文件或个人绝对路径。新增素材请在 [THIRD_PARTY.md](THIRD_PARTY.md) 中说明来源与用途。
