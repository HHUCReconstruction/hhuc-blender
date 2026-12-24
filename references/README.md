# 校园结构地图和影像标注

[地图](campus.json) 按 [建模区域](../areas/README.md) 组织。改建筑轮廓、别名或从属关系时只改这份地图。工具独立运行，不参与 Blender 构建。在仓库根目录使用 Python 3.10 或更新版本，日常检索和标注只需标准库。实验性相机配准另需 NumPy 和 SciPy。

## 第一次找素材

从仓库根目录运行以下命令。先确认索引版本，精确查主体，再扩大到相关道路和机位。输出的路径对应共享成品，原片由协作者另行提供。

```sh
python -m tools.references changes --check-upstream
python -m tools.references search --subject 东门
python -m tools.references search --area 东门 --root ../media --json
```

例如，门牌实拍 P1032047 属于东门主体。若水路东段的航拍只作为东门的周边线索返回。查看原图后自行决定是否采用，无须运行相机配准。

## 统一命令

在仓库根目录运行 `python -m tools.references`。入口位于 `tools/references/__main__.py`。macOS 可用 `python3`，Windows 可用 `py -3`。运行 `python -m tools.references --help` 查看所有命令，各子命令支持 `--help`。Python 脚本也可直接导入模块。

```python
from tools.references import query
rows = query.search(query.check(query.PUBLIC), subject="东门")
```

```sh
python -m tools.references locate 为学楼
python -m tools.references map --area 厚德楼 --json
python -m tools.references search --camera 海苑池塘 --subject 宿舍群 --facing 315 --json
python -m tools.references changes --area east_gate --json
python -m tools.references check --against HEAD
```

### 维护地图

唯一地点表仍是 campus.json。地点 ID 用作永久引用，改名调整 name 并在 aliases 保留原名。拆细区域时保留父节点，用新 ID 和 parent 添加子节点。旧标注不自动下放，核对实拍后再改。related 表示关联道路等线索。子节点的 area 仍指建模代码目录。修改路段顶点顺序时也要核对引用它的 vertices 区间。

`python -m tools.references check` 校验当前引用、名称、坐标和层级。加 `--against HEAD` 比较尚未提交的修改，提交后可改用包含旧地图的基准提交。若旧 ID、历史名称或别名丢失，或原本唯一的别名被挪用，则报错。检查不判断现实楼号、轮廓和空间归属是否准确。

## 开始建模时自动发现新证据

若上游状态未知、分叉或落后，先说明索引截止版本，按权限同步后重查。也要留意尚未合入的 PR 和未登记的网盘上传。资料不完整时不要推进复核记录。

支持 [仓库指引](../AGENTS.md) 的助手在查素材或建模时先检查增量。其他客户端可直接运行下面的命令。无需记录上一次的提交号或手写更新日志。

```sh
python -m tools.references changes --check-upstream
python -m tools.references changes --area east_gate --root ../media --json
python -m tools.references changes --since HEAD~1
```

默认读当前 Git 提交。--check-upstream 通过 git ls-remote 只读检查当前分支的跟踪分支，既不自动合并也不监控网盘。current 表示跟踪分支已包含在本地，sync_required 表示需同步，unknown 或 detached 表示未确认。若在功能分支工作，也要核对主分支更新。--since 可显式指定比较起点。工作区未提交变动不计入报告。

- 首次按区沿第一父提交历史回查。未变的库存显示 inventory，其余按素材和区域显示最近一次与当前标注不同的记录及当前值，跨区移出也会提示。recent 标明最近一次地图或索引更新。后续按每区已复核提交计算净差异。文件新增、撤回、替换、改名、引用修正、共用机位调整都会重新比对。一次修改同时影响修改前后的区域。同一文件在不同基准下可出现多行，按 pending_in 处理。同一素材的历史归属可能分多行，after 始终对应当前提交。
- 以建模目录名筛选，例如 housing、east_gate。用 --area _unassigned 查没有人工地点关联的素材。context 只是关联道路，inside 和 axis 都是推测。已复核的区域没有净变化时不再提示。浅克隆或基准提交不可用时须补齐历史，程序会提示并在基准失效时回退到库存检查。
- 完整核对一个区域后，执行 `python -m tools.references review east_gate --at <报告中的完整head>`，将生成的 references/reviews/east_gate.json 随代码提交。它只记录检查到哪里，不代表所有照片都被采用。HEAD 或索引变化时重新检查。分批复核时等整区完成再推进。请先合入素材再复核，避免变基或压缩提交导致基准丢失。

## 导入一批素材

只选要共享的成品目录。先用最终版本标注，网盘上传时保留相同文件内容和名称。每批 --out 选一个新本地目录。

```sh
python -m tools.references import "../本次素材" --out build/round1
```

打开 build/round1/index.html。新文件排在前面。选「地点与主体」分别标拍摄区域、画面主体、候选地点和公开细节。可多选或只标区域，无需猜测坐标。个人信息仅放在私人备注中。导出到 build/review.json 后执行

```sh
python -m tools.references import --finish build/review.json --out build/round1
git diff -- references/annotations.json
python -m unittest discover -s tests
```

脚本只在本地更新公开索引。核对文件名、细节和网盘可用性后，将索引提交到同一分支。私人备注和本地路径留在 build 下。完全未标注的新素材默认跳过。多人修改导致底稿过期时保留本地 next.json，对照最新分支合并，禁止整份覆盖。

支持 JPG、JPEG、PNG、WebP、MOV、MP4。asset_id 由共享文件内容摘要派生。相同字节改名仍去重，同名不同内容跳过并提示 conflict。替换时请用新文件名重新导入，确认旧资料撤回后再移除旧记录和孤立机位。局部下载不触发删除。重新编码会产生新 ID。自动去重不判断画面是否相似。扫描只读取本地文件，视频可能需要时间。

## 查一栋楼

```sh
python -m tools.references locate 厚德楼
python -m tools.references map --area 厚德楼
python -m tools.references map --area d11 --json
python -m unittest discover -s tests -p "test_references.py"
```

`locate` 只解析一个地点并返回标准名、范围、包围盒中心、Blender 近似中心、代码目录和子地点。南翼等重名要指定楼栋。分组取成员范围，路段复用父道路顶点。`map` 省略区域可列出全校。支持地点 ID、名称、别名和区域目录名。地点查询包括下属空间和明确关联的道路。名称冲突时地点优先，例如 ruoshui 是若水路，area:ruoshui 指建模区域。地图中 places 表示无独立轮廓的分组和路段，不参与几何计算。

## 找实拍参考

默认查询仓库的 [标注索引](annotations.json)。每条素材用共享成品的文件名关联机位和地点。只需 Git 即可查出应取哪些文件。个人备注、原片、绝对路径和网盘链接留在仓库外。

```sh
python -m tools.references search --area houde --role subject --json
python -m tools.references search --camera 海苑池塘 --subject 宿舍群 --facing 315 --json
python -m tools.references search --area 若水路东门段 --text 水泥
python -m tools.references search --area 14号楼 --role candidate
python -m tools.references search --area houde --role camera
python -m tools.references search --area houde --role axis
python -m tools.references search --text 6209 --root "../media" --json
```

--camera、--subject 可以组合，分别筛拍摄区域和画面主体。两者只展开自身和下属地点。--area 搭配 --role 同样排除关联道路。单独用 --area 时，额外的关联线索单列为 context。--facing 以手标角度筛选，默认容差 ±22.5°，用 --tolerance 调整。没有朝向的记录不参与方向筛选。direction_unconfirmed 表示口述和手标存在分歧，沿用手标角度。--text 可搜文件名、整理过的建筑细节和本地备注。离线页面用相同的地点别名匹配已下载素材的机位和主体，几何推测只在命令行显示。

按地点查找时优先展示主体和机位。candidate 仅表示待辨认的地点，inside 表示手标点落入轮廓，axis 表示二维视线交点。请核对 matches 里的实际 ID。查一栋楼时也会列出相邻道路，路段命中不能证明楼体出镜。pose_note 可能综合了同机位对照和已有备注，不能用来证明具体楼号。

加 --root 后会递归扫描所选目录，在 local 里返回本机路径。有素材 ID 时会读取文件核验，verified 表示匹配成功，mismatch 表示同名内容不符。旧清单的 name 仅表示文件名唯一。ambiguous 列出重名候选，missing 表示没找到。支持中文、空格、大小写差异和 Unicode 组合形式。跳过符号链接，不跨扩展名推断。重名时可缩小根目录，或用 --catalog 提供带校验值的本地清单。不要将带本机路径的查询结果提交到 Git。

给 AI 选图时，先查 subject（标注主体），再看 camera（拍摄区域），最后用 axis（二维中心线相交）补候选。三者会重叠。返回的 matches 说明命中依据，media.asset.path 在公开索引中只存文件名，在旧目录中为相对路径。结合 basis、precision 和备注检查来源，tentative 表示待核实。没有机位时 pose 为 null。视线计算不考虑遮挡、楼高和镜头视场，不能证明主体可见。

兼容旧版 ruoshui-structure-2。只读取其中的素材、底图标识和原始机位，忽略内嵌几何和旧计算结果。以左上角为原点，横向向右、纵向向下，归一化坐标分别乘 1600 和 1000 得地图坐标。图上方为 0°，顺时针计角。地图单位不等于米。Blender 平面估计基于地图中记录的历史提交及控制点，拟合 RMS 约 3.58 米，未校准高度、俯仰或焦距。手标位置仅供找景。

## 在本地改机位

```sh
# macOS
python3 -m tools.references annotate "/Volumes/T7/校园 素材"
# Windows
py -3 -m tools.references annotate "D:\下载\校园素材"
```

打开 build/references/index.html。页面只列出已下载的素材，自动查找并校验 campus.jpg，找不到匹配底图时直接显示结构图。点击「全部机位」再点绿色机位即可跳转素材。勾选「结构」叠加轮廓，在地图下拉框选地点。先点拍摄位置，再点朝向，可加备注。浏览器允许本地暂存时，刷新可恢复进度。暂存不可用或损坏时，从原始标注开始，本次编辑请在关闭或刷新前导出。换浏览器或换目录版本前请导出更改。

假设将导出的差量保存为 build/review.json，执行以下命令生成新目录文件并复查。

```sh
python -m tools.references apply references/annotations.json build/review.json build/next.json
python -m tools.references search --catalog build/next.json --area 厚德楼
python -m tools.references annotate ../media --catalog build/next.json
```

新文件仅存标注和素材索引，按版本匹配差量，拒绝覆盖已有文件。改动共享机位中的一张会拆出独立机位。清空方向保留位置、所在范围、附近建筑、道路及 Blender 平面估计，停止推算视线。主体和相机区域等文字引用仍需人工复核，不随点位自动变动。生成页面含本机路径，目录和差量可能含个人备注，请保留在本地。工具不会上传或同步网盘。

## 更新公开索引

以当前分支的 annotations.json 为准。在已有素材的编辑流程中，应用差量后可用 `python -m tools.references publish build/next.json --update` 更新工作区，再用 Git 检查差异。省略 --update 只打印候选索引。旧网盘目录仅用于本地查询，不可代替新的协作基准。仅提交已核对的公开索引，不提交本地目录或差量。

## 单张实拍相机试配（可选实验）

在单独的 Python 环境执行 `python -m pip install numpy scipy`。调用 `python -m tools.references align build/input.json`，输出 JSON。该命令不启动 Blender，不改模型，也不替你挑选对应点。

- size 为 [宽, 高]，单位像素。focal_px 为正方形像素下的焦距，主点默认图像中心，要求零滚转并忽略镜头畸变。裁切或缩放后须重新确认内参。
- initial 为 [X, Y, Z, yaw, pitch]。XYZ 使用 Blender 世界坐标，yaw 从 Blender +Y 顺时针计角，pitch 向上为正，单位度。可用影像查询的 blender_xy_est 和 blender_direction_est 初始化，yaw 取 degrees(atan2(dx,dy))。地图朝向不能直接用作 yaw。
- fit 和 holdout 是两组互不重复的点，每项形如 `{"id":"corner-1","xyz":[12,24,8],"uv":[315,254]}`。uv 从照片左上向右、向下计像素。至少 6 个拟合点、4 个留出点，分散选不同深度的固定结构。不要用需验证的部件校准相机。运行 `python -m tools.references align --example` 获取可复现的合成示例。
- 限制 X、Y 各 ±25 个模型单位，yaw ±20°，pitch ±15°。固定 Z 和焦距，使用稳健最小二乘。两组的中位数、最大误差分别以图像对角线的 1.5%、3% 作为初始预览阈值。触碰边界、求解不稳定、点在镜头后方或留出误差明显变差也需要复查。
- 退出码 0 仅表示 preview_only，3 表示 review，2 表示参数或数据错误。再分别扰动焦距 ±10% 和高度 ±0.5，若另一可用解与原解位置差超过 2 个模型单位，返回 ambiguous。此诊断不参与选解。即使不触发，也不能证明解唯一。geometry_verified 始终为 false。管理实测尺寸或自动修模前，必须另有独立测量或跨机位验证。

## 多视角交叉检查（可选实验）

运行 `python -m tools.references multiview --example` 查看合成示例，再用 `python -m tools.references multiview build/views.json` 读取本地输入。顶层 views 数组包含至少两份上述单张输入，各加唯一 source（文件名或帧标识）。同一物理点在各图使用相同 ID、XYZ 和分组，至少 6 个非共面的拟合点须在所有图中可见。遮挡点可以略过。留出点不能在其他图中参与拟合。应预先选定留出点，勿据其成绩反复调整再当成独立验证。

以单图拟合初始化相机，同时优化各机位和共有拟合点的临时三维偏移。偏移有零值先验，各轴限 ±1 模型单位。拟合尺度是经验值，无法区分手标、内参和模型各自造成的误差。所有结果只输出到标准输出。

- independent 为各图单独估计，candidate 为联合候选。holdout_delta_px 为联合减单图，正值表示误差增大。worst_holdout_id 和 residual_xy_px（投影减观测）用于回看原图。anchor_shift_model_units 仅描述优化器尝试的偏移量。
- 视线夹角中位数低于 3°、偏移超过 0.5 单位、单图有歧义或留出中位误差增加超过图像对角线的 0.2% 等会提示复查。共有点不足或共面时仅返回单图结果。退出码同 align。
- advisory_only 始终为 true。即使误差下降，也要排查重复帧、错误对应和共同的模型偏差。可保留单图解或暂不采用任何解。尺寸和形状另寻独立证据。

## 运行回归测试

运行 `python -m unittest discover -s tests`。只检查影像工具可加 `-p "test_reference*.py"`。安装 NumPy、SciPy 后会包含配准测试。浏览器测试另需 `python -m pip install playwright` 与 `python -m playwright install chromium`，运行前设置环境变量 `HHUC_BROWSER_TEST=1`。测试使用临时仓库和本地样例，无需网盘或 Blender。
