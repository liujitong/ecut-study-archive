# 计算机图形学

2024—2025 学年第二学期（2025 年）的课程实验。

五个 MFC 工程对应实验二至实验六，实验六为空模板（见说明）。课件 `复习/` 目录未收录。

---

## 目录

| 路径 | 实验内容 | 关键函数 | 文件数 |
|:--|:--|:--|--:|
| `CIExp2/` | 多边形填充。种子填充（改进的扫描线种子算法）与扫描线填充（活性边表）两套实现，鼠标左键加点、右键闭合 | `ImprovedSeedFill`、`ScanLineFill` | 15 |
| `CIExperiment3/` | 三维投影。长方体的正轴测投影与斜平行投影，按钮切换两种投影 | `Polyhedral`、`Polyhedra2` | 15 |
| `CIExp4/` | 多边形裁剪。Sutherland–Hodgman 逐边裁剪，两个按钮切换裁剪窗口 | `SutherlandHodgmanClip`、`ClipAgainstEdge` | 15 |
| `CIExp5/` | 曲线与曲面。Bezier 曲线、B 样条曲线、参数曲面、Bezier 曲面，五个按钮切换 | `BezierN`、`BSpline2`、`DrawParametricCurve`、`DrawBezierSurface` | 15 |
| `CIExp6/` | 空 MFC 对话框工程，未实现绘图逻辑 | — | 15 |
| `实验报告/` | 实验一至实验四的报告（`.md`，由 `.docx` 转换，截图在 `media/`） | — | 4 |

合计 79 个文件，其中代码 50 个，约 3,990 行。

---

## 工程结构

每个实验为标准 MFC 对话框程序：

```text
CIExpN/
├── CIExpN.sln
└── CIExpN/
    ├── CIExpN.cpp / CIExpN.h          应用类
    ├── CIExpNDlg.cpp / .h             对话框与绘图逻辑
    ├── CIExpN.rc / resource.h         资源
    ├── framework.h / pch.* / targetver.h
    └── res/                           图标与资源脚本
```

绘图在 `OnPaint` 或按钮响应中完成，输出到对话框上的静态控件区域，使用 `CDC` 的 `MoveTo`/`LineTo`、`SetPixel` 等 GDI 接口，未使用 OpenGL。

---

## 未收录

| 对象 | 体积 | 原因 |
|:--|--:|:--|
| `复习/`（27 个课件 `.ppt`） | 111 MB | 课件 |
| 各工程 `x64/`、`Debug/`、`ipch/` | 约 2 GB | 编译输出、预编译头缓存（`.ipch` 单个 1 GB） |
| `*.aps`、`*.pch`、`*.db`、`*.db-wal`、`*.pdb`、`*.ilk` | 约 900 MB | 中间文件与调试符号 |
| `.vs/` | — | Visual Studio 本地配置 |

---

## 运行

- Visual Studio（MFC 组件需勾选「适用于最新 v143 生成工具的 C++ MFC」），工程按 `x64` 平台、Debug/Release 配置生成。
- `.rc`、`.rc2` 为 UTF-16 LE 编码（MFC 资源脚本的默认编码），保持原样；其余源文件为 UTF-8 或 ASCII。
- 中文注释在源文件中可直接查看，界面文字在 `.rc` 中。

---

## 说明

- 实验一有报告无工程，实验六有工程无实现，两者都只保留现有文件，未做补写。
- 工程目录内的 `pch.cpp` 为 MFC 预编译头占位文件，非业务代码，计入代码行数时未剔除。
