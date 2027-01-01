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
| `work1.jpg` | 横幅林荫道 | 使用项目林荫道模型渲染 `docs/renders/tour-hill-north.jpg` |
| `work2.jpg` | 校训 | 重排两行校训，未描摹手迹和题款 |

## 图书馆摄影展板

`areas/library/rooms/inputs/prints/01.jpg` 至 `24.jpg` 全部待本人确认。按原编号保留基线照片、版式及复用它们的画面，未确认公开授权或行人遮挡完整。认领后仍须逐幅核对全身、背影、远景及衍生画面。当前分支和包含它们的模型不能当作已完成脱敏的发布包。

## 三座校门与活动场地

以下均相对 `areas/`。旧照片或局部的拍摄者和公开许可待核。新字稿只表达建模场景，不代表实际管理通知、单位标志或商户信息。

| 基线路径 | 用途 | 处理与依据 |
| --- | --- | --- |
| `east_gate/entrance/inputs/refs/badge.jpg` | 第一版警务室墙牌 | 删除。后续 `wall_and_booth` 整体重建该处，不再建立临时贴面 |
| `east_gate/entrance/inputs/refs/street.jpg` | 第一版警务室宣传板 | 同上，移除临时板及取样 |
| `east_gate/entrance/inputs/refs/police.jpg` | 蓝檐文字 | 删除，终版已有双向立体字 |
| `east_gate/entrance/inputs/refs/booth.jpg` | 联动标牌 | 自制蓝底与盾形装饰，“警校联动”等继续使用现有立体字 |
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
