# LumaWing X80 · 流翼

[English](README.md)

一架 8520 空心杯微型四轴，配一只单摇杆腕式遥控器。飞控采用 GD32F350K8U6 和 LSM6DSV16XTR，腕控采用 PY32F030F28U6TR，机身和腕控外壳都提供拓竹 A1 打印文件。

**当前阶段为工程试装。** 飞控、腕控与外购接收机还没有完成无线联调。仓库里的 Keil 工程仅用于腕控本地台架自检，不发射控制指令。未做实机飞行、断桨恢复或客户验收。

[采购清单与商品链接](procurement/README.zh-CN.md) · [腕控采购 Excel](controller/B9/X80-B9.xlsx) · [飞控电子 BOM](aircraft/B13/B13-BOM.csv) · [整仓下载](https://github.com/Gary-KU/LumaWing-X80/archive/refs/heads/main.zip)

## 无人机 · B13 飞控与 M2 结构

![无人机装配与爆炸图](aircraft/M2/预览.png)

| 资料 | 直接打开 |
|---|---|
| 嘉立创 EDA 专业版 | [B13 工程](aircraft/B13/MicroFC-X80-B13.epro2) · [原理图](aircraft/B13/B13-原理图.pdf) · [PCB 装配图](aircraft/B13/B13-正面装配.png) |
| 物料与接线 | [立创料号和封装](aircraft/B13/B13-料号与封装.csv) · [215 脚核对](aircraft/B13/B13-215脚核对.csv) · [SH 接线图](aircraft/M2/SH-接线图.png) |
| 装配 | [操作手册](aircraft/M2/先读我.md) · [可交互模型](aircraft/M2/B13-M2-3D.html) · [局部配合](aircraft/M2/03-装配细节.png) · [爆炸图](aircraft/M2/02-爆炸图.png) |
| 拓竹 A1 | [配合小样](aircraft/M2/A1-FirstFit.3mf) · [试装一侧](aircraft/M2/A1-M2-OneArm.3mf) · [补打三侧](aircraft/M2/A1-M2-ThreeArms.3mf) · [一次打全套](aircraft/M2/A1-M2.3mf) |

M2 沿用 B13 板框与安装孔。带护圈外宽 143.06 mm，22 个打印件按同参数切片估算净重 14.24 g，尚未实秤。光流板和接收机是尺寸占位。先用实物核对安装、负载与线束，再考虑打整套。B13 的 Gerber 仅供试制复核，板厚 0.8 mm，保留 11 个盘中孔，投板前核对工艺。

## 腕式遥控器 · B9

![腕控整机与爆炸图](controller/B9/preview.png)

| 资料 | 直接打开 |
|---|---|
| 嘉立创 EDA 专业版 | [B9 工程](controller/B9/X80-Wrist-B9.epro2) · [原理图](controller/B9/Wrist-B9.pdf) · [PCB](controller/B9/PCB.png) |
| 采购与接线 | [采购预算及验收 Excel](controller/B9/X80-B9.xlsx) · [逐位号 BOM](controller/B9/BOM.csv) · [接线表](controller/B9/接线表.md) · [SMT 估算](controller/B9/SMT.html) |
| 装配 | [设计说明](controller/B9/README.zh-CN.md) · [装配顺序](controller/B9/装配复核/装配顺序.md) · [可交互模型](controller/B9/Wrist-3D.html) · [STEP](controller/B9/CAD/WristB9.step) · [打印排版](controller/B9/CAD/A1-plate.3mf) |
| 台架 | [验收单](controller/B9/台架验收.md) · [沿用的 B8 自检源码](controller/B9/Keil) |

## 使用方式

下载并解压仓库后，用嘉立创 EDA 专业版导入对应的 .epro2。用桌面浏览器打开本地 HTML 可旋转、分解模型，GitHub 页面只显示源码。打印请用 STL 或 3MF，按各自说明重新切片。GLB 仅供展示。试装时断电拆桨，四个同型 2P 插头先验线再上电。

参考项目为 [Excitablecell / GEARdrones](https://github.com/Excitablecell/GEARdrones)。[参考来源与许可说明](references/README.zh-CN.md)。
