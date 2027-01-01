# 校外街区与常州现代传媒中心

[项目首页](../../README.md) · [建模脚本](city.py) · [地图处理脚本](../../tools/prepare_city.py) · [离线输入](inputs/city_plan.json)

## 建模范围

以老校区四个方向的近景街区和西南方向的常州现代传媒中心为主。校内原有对象保持独立，Blender 中可以单独隐藏 `215 | 校外街区与常州现代传媒中心` 集合。路网、街区和行道树共用校园的米制坐标系。UE 全校地图使用同一批网格。

- 先用 2023 年历史地图确定河海东路、惠山路、晋陵北路、大渡河路和太湖路的走向，再用校园已有的校门路面校正连接处。将各段缓冲区合并后，裁去校内和原有车道，最后生成路面和路边铺装。
- 传媒中心以外共使用 896 个建筑轮廓。轮廓包含裙房、塔楼或道路裁切后的部分，同一栋楼可能有多个轮廓。高度优先取地图记录，缺失时参考 2023 年航拍中的楼层和小区轮廓。临街低层和后排高层分开估算。普通建筑只做外观，树列、色彩、窗格、屋顶和亮灯位置为近似表现。未绘出建筑轮廓的地块可能留空。
- 传媒中心使用 [OpenStreetMap 地块](https://www.openstreetmap.org/way/563529049)内的 8 个轮廓。主塔平面来自 1 号楼，外围裙房、金色大厅和北侧两座办公楼分别建模。参考[项目招标公告](https://www.ejy365.com/purchase/101442)给出的结构标高 245 米、含桅杆总高 333 米，以及[设计单位的项目说明](https://www.siadr.com/projectdetails/5d9eed56e4d1cc030e241eff/)。从西园拍摄的塔冠用于估计玻璃弧面、金属收口和桅杆的相对比例。模型的 263 米处为上部装饰外壳末端，天线顶端为 333 米。
- 航拍核对使用校园全景航拍和柏的航拍第五天的 DJI_0153、DJI_0166、DJI_0167 等机位。采集素材不包含在建模数据里。

## 数据来源和重建方法

地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。由地图派生的 [city_plan.json](inputs/city_plan.json) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。使用本仓库的离线输入即可构建模型。

需要重新提取时，可从支持历史数据的 Overpass 服务获取 2023 年 8 月 20 日的 way 几何。保留原始 WGS84 坐标，按 ID 排序，导出 JSON。地图的米制换算和校门局部对齐只用于本模型，不能视作实测坐标。

```overpass
[out:json][date:"2023-08-20T00:00:00Z"][bbox:31.8103,119.9628,31.8285,119.9870];
(
  way[building];
  way[highway];
  way[waterway];
);
out geom;
```

处理脚本会检查道路三角面有无重复、与校门原路面有无重叠，以及 10 段道路能否连续通过。还会检查路中是否出现树干和建筑。

在具备 NumPy 和 Shapely 2.1 以上版本的 Python 环境里执行下列命令。替换正式输入时，同时更新 `area.json` 中对应的 SHA-256。

```powershell
python tools/prepare_city.py map23.json city_plan.json
blender -b build/HHUC.blend --python-exit-code 1 -P tools/verify_city.py
```
