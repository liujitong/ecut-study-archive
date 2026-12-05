# Qt 商品管理系统

| 项 | 值 |
|:--|:--|
| 课程 | 数据结构课程设计 |
| 题目 | 链表的维护与文件形式的保存 |
| 提交区间 | 2023-11-29 — 2023-12-03（10 次提交） |
| 语言 / 标准 | C++17 |
| 框架 | Qt 6.5.3（core、gui、widgets） |
| 构建 | qmake，MinGW 64-bit |
| 代码规模 | 23 个代码文件，834 行 |
| 许可 | AGPL-3.0 |

---

## 1. 题目要求

用有序链表表示商场家电库存：

- 结点含家电名称、品牌、单价、数量；
- 以单价升序体现有序性；
- 进货时插入，提货时更新或删除；
- 营业结束时将链表写入文件，营业开始前从文件恢复为有序链表。

需实现：创建表、营业开始、进货、提货、查询、更新、营业结束。

---

## 2. 目录结构

```text
├── Qt_Goods-management-system.pro   qmake 工程
├── main.cpp / mainwindow.*          主窗口与程序入口
├── global.h / global.cpp            数据结构定义、全局头指针 head1
├── insert.h / insert.cpp            有序插入
├── fileio.h / fileio.cpp            链表与文件互转（create_head / end）
├── insert_windows.*                 「插入商品」窗口
├── all.*                            「所有商品」窗口
├── all_out.*                        「输出窗口」（营业结束写文件）
├── serach_table.*                   「查询」窗口
├── update_goods_data.*              「更新商品信息」窗口
├── change_windows.*                 「更新库存」窗口
├── about_us.*                       「关于」窗口
├── Icon/、qrc/、icon.qrc            图标资源
└── LICENSE                          AGPL-3.0
```

---

## 3. 数据结构

```cpp
typedef struct good {
    string name;
    string brand;
    int    num;
    float  price;
    struct good *next;
} goods;

goods* head1 = new good(nullptr);   // 全局哨兵头结点
```

带头结点的单链表。空表时 `head1->next == nullptr`。

---

## 4. 实现

### 4.1 有序插入

插入时定位，不做整体排序：

```cpp
p = headaq;
while (p->next != NULL) {
    if (p->next->price > price) break;
    p = p->next;
}
q = new goods;
q->next = p->next;
p->next = q;
```

单次插入 `O(n)`；由 n 条记录建表为 `O(n²)`。

### 4.2 文件读写

| 函数 | 方向 | 实现 |
|:--|:--|:--|
| `create_head(goods* head, QString fn)` | 文件 → 链表 | 循环 `fin >> name >> brand >> num >> price`，每条调用 `insert()` |
| `end(goods* head, QString fn)` | 链表 → 文件 | 自 `head->next` 遍历，每行写入 `name brand num price` |

文件格式（空格分隔，一行一条）：

```text
冰箱 海尔 12 3299.5
洗衣机 小天鹅 8 1899
```

文件路径由 `QFileDialog` 选择，过滤器为 `.txt` / `.ml` / 全部文件；打开失败时弹出 `QMessageBox` 并调用 `exit(0)`。

### 4.3 窗口与函数

| 窗口类 | 界面文本 | 调用 |
|:--|:--|:--|
| `MainWindow` | 结束营业、插入商品、所有商品、导入历史数据、查询商品信息、更新库存 | `save()`、`create_head()`、`end()` |
| `insert_windows` | 插入商品（名称、品牌、价格、数量） | `insert()` |
| `All` | 所有商品 | `All::traverse()` |
| `all_out` | 输出窗口（开始、取消） | `end()` |
| `serach_table` | 查找窗格（按名称、按品牌） | `search_name()`、`search_brand()` |
| `update_goods_data` | 更新商品信息（更新品牌、更新价格） | `update_brand()`、`update_price()` |
| `change_windows` | 更新库存系统（更新数量） | 修改结点 `num` |
| `about_us` | 关于 | 无业务逻辑 |

---

## 5. 构建与运行

```text
1. 安装 Qt 6.5.3，勾选 MinGW 64-bit 组件
2. Qt Creator 打开 Qt_Goods-management-system.pro
3. 构建套件选择 Desktop Qt 6.5.3 MinGW 64-bit
4. qmake → 构建 → 运行
```

启动时链表为空。可通过「插入商品」录入，或通过「导入历史数据」选择已有数据文件。

原仓库附带的打包运行目录（`Qt_Goods-management-system_green/`，含 exe 与 Qt 运行库）位于 `源代码存储/数据结构/数据结构课程设计/报告/`，已于提交 `a35740a` 从最新版本移除，需要时从历史取回：

```bash
git checkout a35740a^ -- "源代码存储/数据结构/数据结构课程设计/报告/Qt_Goods-management-system_green/"
```

---

## 6. 已知问题

| 问题 | 原因 | 处理方向 |
|:--|:--|:--|
| 含中文的商品名写入后读回不完整 | 读取使用 `char name[20]` 与 `>>` 逐词截取，中文多字节与空格处理不正确 | 改为 `getline` + 分隔符，或统一使用 `QString` / `QTextStream` 以 UTF-8 读写 |
| release 构建下排序表现与 debug 不一致 | 未定位；可能与 `p->next->price > price` 的浮点比较或未定义行为有关 | 重新构建后复测；价格改用整数（以分或元为单位） |
| 无独立删除接口 | 提货（数量减至 0 时应删除结点）逻辑分散在「更新库存」流程内 | 抽出 `delete_node()`，在更新流程中显式调用 |
| 空链表时未统一保护 | 查询 / 更新流程依赖 `head1->next` 判空，各窗口判断不一致 | 在入口处统一判空并提示 |

---

## 7. 关联文件

| 内容 | 路径 |
|:--|:--|
| 同一题目的控制台实现（单文件 `main.cpp`）、数据文件 `goods.txt` | `../../源代码存储/数据结构/数据结构课程设计/` |
| 设计报告（`.docx`） | `../../源代码存储/数据结构/数据结构课程设计/报告/` |
| 课程实验 1—4 | `../../源代码存储/数据结构/` |

---

## 8. 原始文件

原仓库根目录的 `LICENSE` 已随子树并入本目录。`readme.md` 于整合时删除（与新 `README.md` 仅大小写不同，Windows 文件系统冲突），原文见合并提交 `25a7a4a`：

```bash
git show 25a7a4a:课程设计/01-Qt商品管理系统-数据结构课程设计/readme.md
```
