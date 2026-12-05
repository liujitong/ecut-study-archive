# 编译原理

2024—2025 学年第二学期（2025 年）的课程实验。

只有实验三的词法分析器源码完整保留；实验六的工程文件在，源文件已丢失，见文末说明。

---

## 目录

| 路径 | 内容 | 文件数 |
|:--|:--|--:|
| `BYYLSY3/` | 词法分析器。`sym.l` 为 flex 规则（标识符、常数、分隔符、界符），`Symbol.c`/`Symbol.h` 实现符号表，`Basedata.h` 定义 token 与符号名的映射，`testsym.c` 为主程序与菜单，`lex.yy.c` 为 flex 生成的扫描器（约 1,400 行，非手写） | 9 |
| `实验一 词法分析程序设计.docx` | 实验一要求与说明 | 1 |
| `实验二 词法分析器生成工具FLEX的使用.docx` | 实验二要求与说明 | 1 |

合计 11 个文件，其中代码 6 个，手写部分约 450 行（`lex.yy.c` 为生成代码）。

---

## 实现要点

- 扫描器按行列记录位置：`sym.l` 中每匹配到空白累加 `col`、匹配到换行递增 `row`，报错时输出 `row:col`。
- 符号表为定长数组 + 线性查找，`Getsym()` 返回当前符号类型，`token`、`num`、`sym` 为全局状态。
- 输出为三列表格：`TOKEN`、`SYM`（符号名）、`NUM`（数值或符号表下标），写入 `yyout`。

---

## 未收录

| 对象 | 体积 | 原因 |
|:--|--:|:--|
| `BYYLSY3/BYYLSY3/mydata.dat` | 631 MB | 词法分析器读入的源文件数据，非源码 |
| `BYYLSY3.zip` | 5.5 MB | 与 `BYYLSY3/` 目录内容重复 |
| `flex-2.5.4a-1.rar` | 1.1 MB | 第三方工具安装包 |
| 第二至七章 `.pdf` 与对应习题答案 `.pptx` | 8.7 MB | 课件 |
| `BYYLSY3/x64/`、`BYYLSY6/Debug/`、`ipch/`、`*.sdf`、`*.suo` | 约 20 MB | 编译输出与 Visual Studio 中间文件 |

---

## 运行

- Visual Studio（原工程为 `v10` 工具集，`BYYLSY3.vcxproj` 未迁移到新工具集，高版本 VS 需重定向）。
- 依赖 flex 生成的 `lex.yy.c`；若要重新生成，需自行安装 flex 2.5.4a 并执行 `flex sym.l`。
- `testsym.c` 使用了 `<conio.h>`，仅 Windows 可编译。

---

## 说明

- `Symbol.h`、`testsym.c` 原始编码为 GBK，入库前转为 UTF-8，其余文件未改动。
- **实验六（语法分析器）源码缺失**：原目录 `BYYLSY6/` 中只剩 `.vcxproj`、`BYYLSY6.sln` 与 `Debug/` 下的 `lex.yy.obj`、`parser.tab.obj`、`main.obj` 等编译产物，`main.c`、`parser.y` 等源文件未保存下来。该目录整目录未入库，仅在此记录。
- 实验时间：2025 年春季学期，具体日期随原始文件修改时间，入库时未保留。
