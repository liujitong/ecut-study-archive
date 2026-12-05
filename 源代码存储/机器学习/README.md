# 机器学习

2024—2025 学年第二学期（2025 年 3 月—5 月）的课程实验与结课作业。

此前未进入 `Study-Program` 仓库：2025 年 3 月起课程代码不再提交，这批文件只存在于本地目录，2026-12-06 整理后入库。

---

## 目录

| 路径 | 内容 | 文件数 |
|:--|:--|--:|
| `实验1/` | KNN。`code.py` 用 `KNeighborsRegressor` 对 `boston_housing.csv` 做回归；`iris_knn.ipynb`、`lab1.ipynb` 为 Iris 数据集上的分类与调参练习 | 6 |
| `实验2/` | 优化算法。`1.py` 岭回归 + 动量法，`2.py` 岭回归 + 自适应学习率，`3.py` 逻辑回归的一阶梯度更新，`lab2.py` 用 `StandardScaler` + sklearn 的对照实现 | 6 |
| `实验3/` | PCA 与 LDA 降维后在 MNIST 上训练 SVC；notebook 单文件 | 2 |
| `实验4/` | 决策树、高斯朴素贝叶斯、LDA、QDA、SVM 在 `water images` 图像特征上的对比；`SY4-1.py` 加 `GridSearchCV`，`demo.py` 画决策树 | 4 |
| `结课作业-奥运奖牌预测/` | 随机森林预测奥运奖牌数。`代码/1.py`—`8.py` 为数据清洗与建模，`classficiation*.py`、`predicted*.py` 为分类与预测，`drawPredicted.py`、`Test_sandian.py` 为绘图；`原始数据集/` 4 张小表；另有结课报告 | 19 |

合计 37 个文件，其中代码 25 个（含 3 个 `.ipynb`），约 4,350 行。

---

## 未收录

| 对象 | 体积 | 原因 |
|:--|--:|:--|
| `实验3/data/MNIST_train.csv`、`MNIST_test.csv` | 122 MB | 公开数据集，`keras.datasets.mnist` 可直接下载 |
| `实验4/water images/`（210 张 jpg） | 156 MB | 数据集 |
| 结课作业 `原始数据集/summerOly_athletes.csv` | 23 MB | 数据集，来源为 Kaggle *120 Years of Olympic History* |
| 结课作业 `处理后/`（各国分类结果图） | 37 MB | 中间产物 |
| `.ipynb_checkpoints/`、`EXP1/` | — | 编辑器临时文件；`EXP1/` 为空的 PyCharm 工程 |

已保留的小数据集：`实验1/boston_housing.csv`（34 KB）、`实验1|2/iris.csv`（4 KB）、结课作业的 4 张小表（合计 49 KB）。

---

## 运行

- Python 3，依赖 `numpy`、`pandas`、`scikit-learn`、`matplotlib`、`seaborn`、`Pillow`。
- 绘图统一设置 `SimHei` 显示中文，Windows 下直接可用；其他系统需换字体。
- `实验1/code.py`、`实验2/lab2.py`、`实验4/*.py` 中留有硬编码绝对路径（形如 `F:\正在学习的课程\机器学习\...`），运行前需改为本机路径。
- `实验3` 的 notebook 走 Keras 内置 MNIST，不依赖 `data/` 目录。

---

## 说明

- 各实验的原始文件修改时间：实验 1 `2025-03-10/11`，实验 2 `2025-03-24`，实验 3 `2025-04-01`，实验 4 `2025-04-23`，结课报告 `2025-05-18`。入库时未保留这些时间戳，仅在此记录。
- 实验 2 的三个脚本是对同一目标函数分别换优化器的对照实验，梯度与更新式均为手写，不调用 `sklearn` 的优化器。
- 4 份实验报告与结课报告已由 `.docx` 转为 Markdown（`实验N报告.md`、`结课报告.md`），报告内截图存于各自 `media/` 目录。原文中的学号已移除。
