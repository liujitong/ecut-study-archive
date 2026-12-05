# 人工智能

2024—2025 学年第一学期（2024 年 9 月—11 月）的课程实验。

四个实验的源码分散在多个压缩包中，本次解包后按实验号归入子目录。课程课件（`.pptx`）与参考文献（`.pdf`）未收录。

---

## 目录

| 路径 | 内容 | 文件数 |
|:--|:--|--:|
| `实验1-搜索/` | Java 实现的状态空间搜索。`SearchAlgorithm` 抽象基类 + `WidthFirst`、`DepthFirst`、`AStar` 三种实现，`SearchFactory` 按名称创建；被求解对象为 `EightNumbers`（八数码）与 `Hanoi2`（汉诺塔），`Travel` 为旅行问题状态定义；`test/EightNumbersTest` 为运行入口 | 12 |
| `实验2-归结推理/` | Java 实现的一阶谓词归结。`cn.xcx.fopf` 为一阶公式的类层次（原子、合取、析取、蕴含、等价、量词、项、函数），带递归下降解析器与 5 类解析异常；`cn.xcx.reasoning` 为子句化（`Clause`、`Literal`）、替换（`Replacement`）与归结（`Reasoner`）；`problems/` 下两个测试用例 | 28 |
| `实验3-手写数字识别/` | Keras 实现 MNIST 分类：`Conv2D` + `MaxPooling` + 全连接，`batch=128`、`epochs=15`；`mnist-tuner.py` 用 KerasTuner 搜索卷积核数量与学习率 | 3 |
| `实验4-文本情感分类/` | BERT 句向量（768 维）+ LSTM 二分类。`textToTFRecode.py` 把 `sentiment.txt` 转成 TFRecord，`textClassification.py` 训练与评估（`input_length=128`、`lstm=64`、`dropout=0.3`、`lr=1e-4`、`epochs=100`），`11.py` 为同结构的另一版脚本 | 4 |
| `论文阅读报告/` | `AlphaZero.md` 为 AlphaZero 论文的阅读笔记（文字稿），`AlphaZero.docx`、`生成.docx` 为同一批作业的 Word 版 | 3 |

合计 50 个文件，其中代码 41 个，约 3,840 行。

---

## 未收录

| 对象 | 体积 | 原因 |
|:--|--:|:--|
| 课程课件 `一 概述.pptx`—`七 深度学习.pptx` 等 8 个 | 11 MB | 课件 |
| 论文原文 6 篇（*Attention Is All You Need*、BERT、ERNIE 系列、AlphaGo/AlphaZero） | 8 MB | 第三方文献 |
| `EXP/renggongzhineng3.zip` | 16 MB | 实验三的原始提交包，内容与 `实验3-手写数字识别/` 重复 |
| `刘纪彤-2022212080.zip` | 2.4 MB | 四份报告的打包，与各目录下的 `.docx` 重复 |
| `实验4/sentiment.txt`（3.6 MB）与 `sentiment_label.txt` | 3.6 MB | 语料，`textToTFRecode.py` 的输入 |
| `实验4/sentiment_model.h5` | 5.7 MB | 训练产出的模型文件 |
| `lib/fastjson-1.2.9.jar` | 384 KB | 第三方 jar |
| `trans/`、`search.zip`、`src2.zip` | — | 前者为论文 PDF 摘录，后两者解包后已按目录入库 |

---

## 运行

| 实验 | 环境 |
|:--|:--|
| 实验 1、实验 2 | JDK 8+，无构建脚本；`javac` 编译 `src/` 下全部源文件后运行 `test/` 中的入口类。实验 2 的原始工程依赖 `fastjson`，仓库内未附带该 jar |
| 实验 3、实验 4 | Python 3 + `tensorflow`（Keras）。实验 4 需 `transformers` 生成 BERT 句向量，且 `dataPath` 为硬编码路径，需改为本机路径 |

---

## 说明

- 实验 1、实验 2 的包名保留了原始结构（`edu.ecut.cs.ai`、`cn.xcx.*`），未做重命名。
- 实验 1、实验 2 的源码从 `search.zip`、`src2.zip` 解出，未改动内容；原压缩包未入库。
- 实验 3、实验 4 的时间为 2024-11，实验 1、实验 2 为 2024-10（原始文件修改时间）。入库时未保留这些时间戳。
