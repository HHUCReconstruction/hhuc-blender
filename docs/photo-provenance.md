# 校园影像公开复核

按 `4195533` 的路径追查模型实际读取的图像。来源线索和公开许可分开记录。拍摄者或公开范围未能确认的旧图标为待核，不根据文件所在的相册判断作者。仅作测量参考的全景编号不代表工程需要或可分发该照片。旧版本还可能包含这些文件。

## 若水路与人文河海

| 基线路径 | 旧用途及依据 | 本次处理 | 剩余问题 |
| --- | --- | --- | --- |
| `areas/ruoshui/renwen/inputs/refs/front.jpg` | 人文河海路口的临时牌面，`junction.py` 明记全景 26，仅取四角间局部 | 移除整图、取样和临时单面牌，直接建最终 10 号求是路牌 | 旧图公开许可待核 |
| `areas/avenues/inputs/refs/p213.jpg` | 厚德楼西侧临时牌面，`street.py` 以四角取样。相册匹配不足以认定摄影者 | 移除整图和临时牌，直接建最终 04 号若水路牌 | 旧图拍摄者与公开范围待核 |
| `areas/avenues/inputs/refs/p170.jpg` | 路灯用整幅林荫道照片中的两小块竖幅 | 移除源图，改用同目录 `lamp_banners.jpg` 和新 UV。程序排版红底校训与水纹，2000 × 1500 | 旧图授权待核，竖幅原文不清，字稿为示意 |

两个路口在各自装配阶段直接调用 `shared/core/road_signs.py` 建最终路牌。`photo_review` 补齐其余十块。十二块双面牌共用 `areas/avenues/photo/inputs/road_names.png` 的独立中英文丝印，杆脚、朝向、尺寸、编号和各阶段对象数均保留。

## 教学区、文体馆与长廊

下表中原照片和裁片的公开依据均待核。新绘图案仅示意形制、色彩和可辨文字，不复刻签名或宣称为原作。模型中的测量点、洞口、框架和独立题字网格不随照片移除。

| 基线路径 | 用途与线索 | 处理与保留项 |
| --- | --- | --- |
| `areas/houde/inputs/refs/art.jpg` | 大厅五联画，与厚德楼大厅全景局部高度相符，不能据此确定原作者 | 同尺寸程序绘制湖面、山影、日光，沿用五块画框的分段 UV |
| `areas/houde/inputs/refs/clockpanel.jpg` | 时钟屏，同一大厅存在相似画面，确切来源待核 | 自绘蓝色屏幕、表盘、刻度和文字，时间为示意 |
| `areas/houde/inputs/refs/poster.jpg` | 旧海报，有码，未发现建模读取 | 删除冗余文件 |
| `areas/houde/inputs/refs/stones.jpg` | 草坪临时题名石投影，后被精细题石替换 | 去掉源图、投影、遮罩材质及事后清理，精细题字、石形和程序岩面不变 |
| `areas/weixue/inputs/proof/mural.jpg` | `entry.py` 原用整张大厅透视视图选四角做陶板画，与大厅全景相符 | 移除视图和透视补洞，改用 `areas/weixue/inputs/lake_tiles.jpg` 的独立湖景与排字，保留 80 × 32 网格及实尺画幅 |
| `areas/gym/inputs/refs/relief.jpg` | 门厅横向浮雕，现场局部来源待核 | 以帆船、赛艇、飞鸟和水浪生成明暗浮雕，保持原比例和 1376 × 220 像素 |

水文化长廊以下各项均在 `areas/water_gallery/walkway/inputs/refs/`，在原位置、原分辨率更新。实拍对照只用于核对位置、配色和字句。

| 基线文件 | 用途 | 替代依据 |
| --- | --- | --- |
| `ink0.jpg` | 竖牌《观书有感》 | 重排四列金字与暗红细框 |
| `ink1.jpg` | 横牌“水到渠成” | 重排单行字 |
| `ink2.jpg` | 横牌“智者乐水，仁者乐山” | 重排双行字 |
| `ink3.jpg` | 竖牌《山下水》 | 依可辨字句重排，疑字待核 |
| `painting0.jpg` | 花格第一幅画 | 程序绘制远山、红叶与舟 |
| `painting1.jpg` | 花格第二幅画 | 程序绘制赭色烟山与亭 |
| `painting2.jpg` | 花格第三幅画 | 程序绘制淡墨山林与水岸 |
| `work0.jpg` | 竖幅花木 | 使用项目蔷薇花架模型渲染 `docs/renders/garden-tour-flower.jpg` |
| `work1.jpg` | 横幅林荫道 | 使用项目林荫道模型渲染 `docs/renders/tour-hill-north.jpg`，先重绘树后的红色小牌 |
| `work2.jpg` | 校训 | 重排两行校训，未描摹手迹和题款 |

## 图书馆摄影展板

`areas/library/rooms/inputs/prints/01.jpg` 至 `24.jpg` 全部待本人确认。按原编号保留基线照片、版式及复用它们的画面，未确认公开授权或行人遮挡完整。认领后仍须逐幅核对全身、背影、远景及衍生画面。当前分支和包含它们的模型不能当作已完成脱敏的发布包。

以下路径都需要随原编号复核。原图确认由本人拍摄后，仍须遮住画面中所有同学，包括边缘、远处和背影。只找到同图的相册记录，不能据此确认拍摄者。模型打包检查通过仅表示引用关系符合清单。

| 入口 | 用途与状态 | 确认后复查 |
| --- | --- | --- |
| `areas/library/rooms/exhibition.py`、`areas/library/photo/history.py` | 橱窗、室内展墙、楼梯和陈列空间，原样待核 | 同一展板的不同裁切和复用位置 |
| `areas/weixue/photo/wayfinding.py`、`areas/weixue/photo/west_gallery.py` | 梯段与展墙共用摄影材质，原样待核 | 近景、玻璃后和画面边缘，包括 B216 和 B217 的复用位置 |
| `docs/renders/library-comparison/` | 四张同机位模型对照图，原样保留 | 与图书馆主图及其缩略图一起核对展廊和玻璃反射 |
| `build/HHUC.blend` | 整校模型内含展板文件，暂缓分发。模型内的阅读说明保留地图署名并提示展板待核 | 更新后重新打包，并复核说明、嵌入字节和相对路径 |
| `demo/explore/prepare.py` | 离线漫游将 24 张 JPG 编入 `build/library-web/images.js`，暂缓分发 | 重新生成离线包。仅替换页面截图不会更新内嵌数据 |
| `demo/unreal/surfaces.py` | 交换目录的 `Textures/T_01_D.jpg` 至 `T_24_D.jpg` 按需复制展板，暂缓分发 | 同步核对贴图、导入缓存、发布包和预览。旧目录可能留有先前版的贴图 |
| `demo/unreal/campus_gallery.py` | 实拍对照页可能使用本机原片、预览及文件地址，仅本地核对 | 对照目录及其附件不作为公开图集 |

## 三座校门与活动场地

以下均相对 `areas/`。旧照片或局部的拍摄者和公开许可待核。新字稿只表达建模场景，不代表实际管理通知、单位标志或商户信息。

| 基线路径 | 用途 | 处理与依据 |
| --- | --- | --- |
| `east_gate/entrance/inputs/refs/badge.jpg` | 人行通道左柱上牌 | 保留独立金属衬板和贴面。按原尺寸自排蓝白导向牌，文字为示意 |
| `east_gate/entrance/inputs/refs/street.jpg` | 人行通道左柱下牌 | 保留金属衬板和原 UV，按原尺寸绘制行人图标和入校提示 |
| `east_gate/entrance/inputs/refs/police.jpg` | 蓝檐文字 | 删除，终版已有双向立体字 |
| `east_gate/entrance/inputs/refs/booth.jpg` | 联动标牌 | 移至 `east_gate/wall_and_booth/inputs/refs/booth.jpg`，在终版警务室加载自制蓝底和盾形装饰。保留“警校联动”等立体字 |
| `east_gate/wall_and_booth/inputs/refs/street18.jpg` | 旧门牌 | 删去闲置加载。现用 `photo/porcelain.py` 搪瓷门牌及实体字 |
| `east_gate/wall_and_booth/inputs/refs/trace18.jpg` | 旧牌墙面残迹 | 删去闲置加载，墙体仍用程序砂浆与水痕 |
| `east_gate/wall_and_booth/inputs/refs/notice18.jpg` | 墙边印刷通知 | 重排无二维码、无联系方式的入校提示 |
| `east_gate/wall_and_booth/inputs/refs/police18.jpg` | 双面灯箱 | 自绘蓝白衬面、示意盾形，保留中英文实体字 |
| `north_gate/inputs/refs/adN.jpg` | 临街彩色广告，有人物 | 改为书本、文具图形和书屋字样，不指认店家 |
| `north_gate/inputs/refs/redN.jpg` | 红底店招 | 重排校园超市字样与购物篮线稿 |
| `north_gate/inputs/refs/westN.jpg` | 西段红色店招 | 重排生活超市字样，保留外框与长宽 |
| `west_gate/inscribed_stone/inputs/refs/wstreet.jpg` | 监控告示 | 重绘蓝底摄像机图标和提示字 |
| `student_center/inputs/refs/door.jpg` | 两侧蓝底门牌 | 重排活动中心入口字样 |
| `student_center/inputs/refs/plaque.jpg` | 金属牌 | 自绘水纹和活动中心中英文字 |
| `sports/track/inputs/refs/red.jpg`、`red2.jpg` | 看台两条红幅 | 原字句待核，分别自排操场、体育锻炼主题示意文案 |

## 工程训练中心

本表路径相对 `areas/engineering/inputs/refs/`。以基线图逐张对照材料调用与既有重制记录。旧片来源未确认的仍记待核。

| 基线文件 | 用途 | 状态与依据 |
| --- | --- | --- |
| `blue12.jpg`、`sticker.jpg` | 旧蓝色牌、旧横条 | 删除两张无现用贴面的冗余图，原许可待核 |
| `blinds12.jpg` | 窗帘条带 | 删除旧片和加载。现用 `teaching.py` 的实体垂褶与浅色布料 |
| `drip12.jpg`、`drip13.jpg` | 上下两道外墙雨痕 | 按各自尺寸程序绘制渗水、露底和剥落，两图独立生成 |
| `medals12.jpg` | 玻璃柜奖牌 | 自绘金属证书、暗色框和反光，省略姓名与具体奖项 |
| `post12.jpg` | 红色海报 | 自排实训安全字稿，原文待核 |
| `left12.jpg`、`right12.jpg` | 两侧竖牌 | 沿用项目此前已重排的独立字稿 |
| `intro12.jpg`、`show12.jpg` | 介绍与展示板 | 沿用项目自排版面与模型渲染配图 |
| `plan12.jpg` | 平面引导 | 沿用按分区重绘的平面示意 |
| `bin12.jpg`、`work12.jpg`、`badge12.jpg` | 分类箱、工区门牌、标志 | 沿用既有生成稿，学校标志来源与权利说明见 [素材记录](../THIRD_PARTY.md) |

后四行共八项有既有变更记录和 `tools/verify_engineering.py` 的打包图检查。材质名前缀“工训实拍”是导出器沿用的识别符，不能用来认定图片来源或许可。

## 西园与醉花樱

| 基线路径 | 用途 | 处理与剩余问题 |
| --- | --- | --- |
| `areas/west_garden/pavilion_and_sculpture/inputs/refs/marble.jpg` | 雕像、石座的旧正面投影与凹凸 | 去掉旧片、投影 UV 和权重，保留实体曲面、刻痕及最终程序石材。旧片授权待核 |
| `areas/west_garden/pavilion_and_sculpture/inputs/refs/gift.jpg` | 石座背面捐赠牌 | 重排不含班号、姓名的示意字稿。原牌文字及旧照授权待核 |
| `areas/sakura/inputs/refs/no050.jpg`、`no063.jpg` | 树牌 | 保留树号，独立绘制底板和数字。原图授权待核 |
| `areas/sakura/inputs/refs/bin13.jpg` | 双口箱标记 | 自绘两色分类图标，旧局部来源待核 |
| `areas/sakura/inputs/proof/inscription.npz` | 题石凹槽与表面灰度 | 疑似影像衍生的 `veins` 来源待核，已移除并在 `stone.py` 合成斜向矿纹。仅留几何距离场 `depth`，与基线逐值一致 |

## 河苑、海苑与公共告示

旧菜单和告示的实拍来源及公开范围待核。原有生成灯箱仍按现有布局与字稿装配。食堂各模块沿用的 `实拍 · notice` 与 `实拍 · board` 是材质查询名，由 `dn_plan.py` 指向重绘稿。

`dn_sea_hall.py` 的旧注释提到保留实拍菜单。实际处理时，`dn_legacy` 匹配旧菜单就返回真，`dn_cut` 据此移除整块贴面。修复后在初次装配时就省去这 14 块临时面，不再加载六张菜单图。海苑一、二层餐区的成品少了六个未使用的菜单材质槽，材质编号和边的存储顺序随之变化。按起点和终点比对，41,601 条有向边均一致。逐面核对的 19,905 个面也保留了原顶点顺序、贴图坐标和材质用途。

| 基线路径 | 旧用途 | 处理与依据 |
| --- | --- | --- |
| `areas/canteens/inputs/refs/menu0.jpg` 至 `menu5.jpg` | 海苑一、二楼售餐窗上方六种临时图样 | 移除六图、临时面和加载逻辑。原先 `dn_sea_hall.py` 就会切掉这些面，保留最终 `dn_counters` 的灯箱、菜品和菜单屏 |
| `areas/canteens/inputs/refs/entryband.jpg` | 海苑入口红幅 | 重排节约用餐主题示意，不更改上方实体店名 |
| `areas/canteens/inputs/refs/board.jpg` | 食堂公告板 | 蓝框与分行用餐提示重新排版 |
| `areas/canteens/inputs/refs/exit.jpg` | 河苑出口 | 重绘红白竖牌、出口与通行提示 |
| `shared/amenities/inputs/refs/notice.jpg` | 食堂、活动中心等公共张贴物 | 自制通用提示板，不沿用纸面影像或个人联系方式 |

## 宿舍与附房

以下均相对 `areas/housing/inputs/refs/`。原航拍、街景、牌面和局部的拍摄者或授权待核。新字稿仅作场景示意。

| 基线文件 | 旧用途 | 处理与依据 |
| --- | --- | --- |
| `plan.jpg` | 整片宿舍俯视图，按楼号取样屋顶 | 删除原片、像素坐标表和投影代码。以同尺寸 `roof_membrane.jpg` 的程序防水纹理按米铺贴，女儿墙、接缝和设备保留 |
| `d672_6.jpg` | 只取附房两块坡顶的整幅航拍 | 换为同尺寸 `folded_roof.jpg`，自绘旧红盖板和褪色面，按实尺对齐原屋脊和 27 等分板肋 |
| `yard.jpg` | 寝室窗外整幅街景 | 改用同尺寸 `courtyard_render.jpg`，取自宿舍区院内模型渲染 `docs/renders/tour-dorm-corner.jpg`。视线为示意 |
| `blueplate.jpg` | 宿舍蓝牌 | 重排入内提示 |
| `metalplate.jpg`、`westplate.jpg` | 管理站金属牌 | 重排两种管理站字样与波纹装饰，非官方印章 |
| `fire.jpg`、`sign11.jpg` | 消防、宿舍区横幅 | 重排可辨消防标语，另一条使用安全用电示意文字 |
| `info2.jpg`、`info3.jpg`、`info4.jpg` | 沿路三种信息板 | 自绘三版公约、用电与环保提示，省略旧照片和名单 |
| `word.jpg` | 栏柱题字 | 依可辨文字重排校训片段 |
| `notice11.jpg` | 走廊宣传页，有二维码 | 自排防骗提示和分栏，不含二维码、账号或联系人 |

个别旧对象名含“实拍”“原迹”或“赠牌原纹”，为保持布局与既有工程标识兼容而保留。新贴面以本表、区域输入摘要和打包字节为准。

## 已有的独立图稿

这些文件经查属于已排版、生成或绘制的图稿。这里记录其工程来源，不授予学校标志、文字或底层艺术作品额外许可。

| 基线目录 | 文件与用途 | 依据与处理 |
| --- | --- | --- |
| `areas/avenues/photo/inputs/` | `road_names.png` 路名丝印，`guide_front.png` 校介，`guide_plan.png` 导览图，`guide_side.png` 云水纹 | [校道说明](../areas/avenues/README.md)与对应图稿核对，独立字面和图形，保留 |
| `areas/canteens/photo/inputs/` | `dn_haiyuan.png` 档口、`dn_heyuan.png` 宣传与货架、`dn_feature.png` 菜品与屏幕、`dn_identity.png` 店招、`dn_minzu.png` 门额、`dn_murals.png` 墙绘 | [六张生成稿的制作说明](../areas/canteens/photo/inputs/README.md)含各区域提示词。食品与屏中湖景均有生成记录，保留 |
| `areas/weixue/photo/inputs/` | `b219-media-center.png` 传媒中心彩带字标 | 依[为学楼记录](../areas/weixue/README.md)由位图引导生成，`b_media.py` 单独装配。标志权利另计，保留 |
| `areas/yingcai/photo/inputs/refs/` | `yingcai-departments.jpg` 桌牌，`yingcai-dream.png`、`yingcai-tree.png` 墙贴，`yingcai-ec-fu.png` 福字，`yingcai-esta.png`、`yingcai-mechanical.png` 标志，`yingcai-globe.png` 地图，`yingcai-welcome.png` 画芯 | 依[英才楼记录](../areas/yingcai/README.md)和图稿复核，保留项目生成与排版版本 |
| `areas/zhuoyue/photo/inputs/` | `zy_bronze.png` 鼎纹、`zy_foyer.png` 木雕与青花瓶、`zy_title.png` 题座 | 对照[卓越楼记录](../areas/zhuoyue/README.md)确认生成图案，保留 |

其中 `yingcai-esta.png`、`yingcai-mechanical.png`、`zy_bronze.png` 和 `zy_title.png` 为建模用的轮廓或起伏输入。[英才楼标志](../areas/yingcai/photo/association_emblems.py)与[卓越楼鼎纹和题字](../areas/zhuoyue/photo/zy_bronze.py)读完像素即移除图像。构建前检查这四份图稿，成品应只保留生成的几何。其余 104 张校园图片应逐张打包，其中包括原样待核的 24 幅摄影展板。

成品另外两类图片按嵌入文件逐份核对。通用环境、材质和植被图像以 [资产清单](../assembly/inputs.json) 中 `assets/` 的内容摘要为准，允许不同数据块复用相同文件。程序贴图按生成代码、文件名和 PNG 格式复核。名称和格式检查无法独立证明像素来源。

| 生成图组 | 生成位置 |
| --- | --- |
| `B219`、`DN`、`ENG`、`HD`、`ZY` | 为学楼 `b_surfaces.py`、食堂 `dn_finishes.py`、工训 `engineering_finish.py`、厚德楼 `hd_finishes.py`、卓越楼 `zy_surfaces.py` |
| `GW`、`RS` | `shared/core/garden_metres.py`、乐水园 `ls_markers.py` 和若水广场 `materials_square.py` 等。与上行均通过 [metric_image](../shared/core/metric_image.py) 编码色彩、法线、粗糙度等通道 |
| `WestCarving`、`西园 · 砖面压纹高度` | [石面处理](../areas/west_garden/photo/stone_finish.py)、[地面压纹](../areas/avenues/land.py) |

## 走廊和展架的模型图集

`shared/photo_review/inputs/campus_renders.jpg` 由项目自己的校园模型画面排成四列六行，供厚德楼桥廊与卓越楼画册、展架使用。它和图书馆摄影展板是两套独立输入。基线的第 7、13、21、22 格可能包含旧工训贴面、时钟屏、告示或宿舍屋面，分别改用同区门廊、连廊、餐厅入口和花带视角。又按机位复核了第 1、5、9、12、22 格的远景和遮挡，先重绘宿舍屋面、园林树隙间的路灯竖旗、工训雨痕和海苑横幅，再使用下列画面排版。第 17、18 格旧来源为卓越楼外景，门后可能带入旧摄影展板。改取同楼方鼎和门厅向外看的机位。保留尺寸 2048 × 1920 和各画框的取景比例。

图集按从左到右、从上到下的次序取自 `docs/renders/` 下列 JPG。各行依次对应一排。

| 第一列 | 第二列 | 第三列 | 第四列 |
| --- | --- | --- | --- |
| `ruoshui-square` | `ruoshui-plaza` | `ruoshui-stone` | `ruoshui-fountain` |
| `ruoshui-garden` | `ruoshui-flag` | `engineering-doors` | `engineering-court` |
| `engineering-road` | `engineering-yard` | `engineering-workshop` | `engineering-roofs` |
| `houde-westlink` | `houde-glass` | `houde-north-steps` | `houde-forecourt` |
| `zhuoyue-ding` | `zhuoyue-return` | `zhuoyue-roof` | `yingcai-north` |
| `he-minzu` | `haiyuan-flowers` | `north-two-road` | `perimeter-stand` |

复核这套图集、长廊两幅小品和宿舍窗景时，以本分支的 27 张场景图为输入。四份成稿均可由这些文件重新生成。下表记录本次逐字节复验所用的参数，便于日后沿相同取景复查。工具为 Pillow 12.3.0，转 RGB 后以 `ImageOps.fit` 和 Lanczos 缩放裁切。表中位置为 `centering` 的横、纵比例。JPEG 均使用 `subsampling=0`、`optimize=True`。不同的编码器版本可能产生不同字节。

| 输出文件 | 输入画面 | 裁切尺寸（像素） | 位置 | JPEG 质量 |
| --- | --- | --- | --- | --- |
| `campus_renders.jpg` | 上表 24 个模型机位 | 每格 512 × 320，先排版再整体保存 | 0.5，0.5 | 95 |
| `work0.jpg` | `garden-tour-flower` | 282 × 460 | 0.16，0.5 | 95 |
| `work1.jpg` | `tour-hill-north` | 344 × 228 | 0.5，0.5 | 95 |
| `courtyard_render.jpg` | `tour-dorm-corner` | 1540 × 990 | 0.52，0.5 | 93 |

另在空目录复做了全部 54 张新贴图。输入为本次绘图脚本、尺寸、字体和上列 27 张模型画面，没有放入旧照片或图书馆展板。50 张程序图由几何图形、排字、渐变或噪声合成，另 4 张只读取列出的模型画面。使用 Pillow 12.3.0 和 NumPy 2.6.0，结果与[输入核对表](photo-inputs.tsv)的 54 个成稿摘要逐一相符。复验记录的是本次出图过程，不能替代对底层标识、文字和画面来源的判断。

## 效果图与缩略图

[逐视角记录](photo-views.tsv)中的大图文件名相对 `docs/renders/`，缩略图相对 `docs/thumbs/`，短横线表示没有配套缩略图。两列旧版摘要用于防止原文件被误放回。未列入的图不因此获得公开许可。

“局部重绘”以项目已有的三维场景画面为底，按画面中牌框、分缝和立面的透视位置，用新图稿不透明覆盖原贴面，再按需要绘制遮挡、边框与光影。引擎标注说明原场景出处，这些图未在 UE 中重新截取。文字、颜色和光照为示意。大图尺寸保留，有配套缩略图的从处理后的大图按原尺寸重新生成。

“模型重渲染”从重建的校园工程载入机位附近的模型、环境和灯光，用 Blender 5.3.1 的 Cycles 按项目机位重新出图。没有载入摄影展板。因按区域载入，远景、玻璃反光与间接光照可能和全校同时渲染时有差异。使用日间光照，最多 56 次采样，室外图用 Lanczos 缩回基线尺寸。

| 机位 | 场景范围 | 出图与复核 |
| --- | --- | --- |
| `dorm-room`、`corridor` | 机位周围 16 米 | 曝光补偿 +2，1120 × 700。核对窗外的模型院景和门上的自排提示页 |
| `sakura` | 机位周围 18 米，另取视野内至 66 米的树木与背景 | 曝光补偿 +0.16，1440 × 810 缩至 960 × 540。核对程序石纹、题字和树篱遮挡 |
| `sculpture` | 机位周围 18 米，另取视野内至 95 米的树木与背景 | 曝光补偿 +0.31，1456 × 910 缩至 1120 × 700。核对师生像、飞鸟和石座的立体凿痕与程序材质 |

图书馆摄影展板以及复用这些照片的为学楼展廊、楼梯和教室画面暂缓处理。卓越楼部分旧效果图的展架仍是摄影展板的图文版式。核对画框位置后，`zhuoyue-entry`、`zhuoyue-schools` 的多个位置与展板相符，`zhuoyue`、`zhuoyue-business` 和 `zhuoyue-plate-edge` 等视角可能也受影响，上述大图和缩略图原样待核。现行展架使用独立的校园模型渲染图集，不能据此推断这些旧展示图也已处理。既有图集、缩略图、旧导出包仍须一起复核。认领前不重新分发展板或据此推定行人已完整遮挡。

## 其他数组和模型文件

- `areas/leshui/photo/inputs/inscribed.npz` 含三组石材色样和题字凹槽。根据既有制作说明、字段与材质调用，色样为生成稿。保留。
- `areas/west_garden/photo/inputs/stone-forms.npz` 的凿痕、切面与石纹和 `areas/annex/photo/inputs/long.npz` 的龙纹高度来自既有生成稿。保留。西园旧雕像照片投影已另行移除。
- `areas/library/` 下的 `cast00.npz` 至 `cast20.npz`、`areas/ruoshui/` 下的 `leaf*.npy`、`distance*.npy`、`ruoshui.npz` 及 `areas/yingcai/` 下的 `brass*.npz`、`relief.npz` 存储顶点、面、轮廓或距离值。保留建模数据。雕塑、题字和标识的权利仍按原有说明。
- `assets/vegetation/*.blend` 为通用植被和景石。检查其图像引用和嵌入数据，未发现校园实拍。其中 `grass_medium_02_1k.blend`、`rock_09_1k.blend` 和 `rock_moss_set_01_1k.blend` 的上游场景或界面数据保有制作目录记录。本次保留通用输入原样，校园成品另查本机路径。旧的全校模型和动画工程需在发布前重新构建并核查。

## 复查方法

基线 `areas/` 和 `shared/` 共 125 张栅格图。除图书馆 24 幅待核实拍外，[核对表](photo-inputs.tsv)列出 101 张图的基线路径、状态、改名和 SHA-256，其中 50 张重绘、4 张采用模型渲染、17 张移除、30 张沿用独立图稿。另列 1 份题石数组。计数不能用来推断全景数量。通用材质和植被见[第三方素材记录](../THIRD_PARTY.md)。

本次重开整校模型后，按对象的材质槽、面和 UV 对照 54 张新图，涉及 81 组对象与材质、2,913 个面。40 个屋面超出单张图的坐标范围，已核对为防水层的重复平铺。另用 25 个局部机位检查路口、门厅、长廊、校门、文体场地与生活区的实际显示，未加载摄影展板。UE 交换流程单独核对了 80 张非展板输入的导出字节。上述检查不代表旧版本、缓存、整套交换目录或展板内容已经适合分发。

在同一 Blender 5.3.1 环境分别重建 `4195533` 和本次修复版。成品重开后，18,670 条对象布局一致。按 2,559 份独立网格比对，52,192,896 个顶点的坐标逐字节相同，边和面的连接关系也一致。16 份网格改变了贴图坐标，39 个对象改变了材质槽。计数针对这次构建，未据此改动仓库的校验基线。

两版均未通过仓库固定的 `layout_digest` 校验。为学楼通行、格栅灯数和西天井敞廊的磨损 UV、图书馆沥青材质连接、活动中心地面采样这五项检查，在两版上返回相同的失败断言。详见[本轮复核记录](https://github.com/HHUCReconstruction/hhuc-blender/pull/9)。

在仓库根目录检查源文件，完整构建后再检查嵌入的字节与路径。

```sh
python -m unittest discover -s tests -p test_photo_provenance.py
blender -b build/HHUC.blend --python-exit-code 1 -P tools/verify_photo_inputs.py
```

源文件检查覆盖清单内的旧图和预览改名回流、题石重新夹带纹理，以及待认领展板的完整文件副本。副本检查覆盖 `areas/`、`shared/`、`assets/`、`docs/` 和 `demo/`。对重绘稿、替换图、更新的场景图和缩略图，另查 JPEG 的 EXIF、XMP、IPTC 与注释标记，以及 PNG 的 EXIF 和文本块。

整校构建末步清理图片、嵌入文件、字体和文件浏览器中的本机目录。追加通用植物或景石时，网格、材质、图像与节点组还会记住原库路径。保存前清掉旧路径的尾部残留，仅保留相对文件名，重开时检查这些来源记录。检查还会拦截未打包的文件图像（包括影片、序列帧与分块贴图）、重复嵌入的校园图、影片剪辑、外部链接库和文件浏览器保留的目录。视频序列编辑器可以直接引用磁盘上的图片或影片，因此还需遍历各场景的片段，包括嵌套片段。

摘要只能比对相同字节，不能判断裁剪、改色、再编码、拍摄者或画面中是否还有行人。更新图稿时仍需复核来源、贴图实际用途和衍生画面。旧版本、缓存与先前导出的成品须单独协调，本次没有修改历史。
