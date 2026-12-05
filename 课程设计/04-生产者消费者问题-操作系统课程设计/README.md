# 生产者消费者问题（操作系统课程设计）

| 项 | 内容 |
|:--|:--|
| 课程 | 操作系统原理课程设计 |
| 时间 | 2024—2025 学年第一学期（2024 年 12 月） |
| 题目 | 用信号量、互斥量与条件变量实现生产者—消费者模型 |
| 语言与库 | C（C99），POSIX 线程 `pthread` |
| 规模 | 2 个源文件，362 行 |
| 构建 | 无构建脚本，`gcc *.c -o pc -pthread` |

---

## 目录

```text
04-生产者消费者问题-操作系统课程设计/
├── Code/
│   ├── Semaphore.c        信号量版本（sem_t + pthread_mutex_t）
│   └── mutex_cond.c       条件变量版本（pthread_cond_t × 2 + pthread_mutex_t）
├── 课程设计报告.doc
└── 任务书.doc
```

两个源文件是同一道题的两种同步方案，各自带 `main`，分别编译。

---

## 数据结构

缓冲区是**带虚拟头结点的单向链表**，靠 `logical_pos` 模拟环形下标：

```c
typedef struct Node {
    int data;
    int logical_pos;      // 仅在 Semaphore.c 中，用于打印逻辑位置
    struct Node *next;
} Node;

typedef struct {
    Node *head, *tail, *current;
    int size;                 // 当前元素数
    sem_t empty, full;        // Semaphore.c：空/满计数信号量
    pthread_mutex_t mutex;    // 保护链表结构
    int logical_pos;          // 下一个写入位置（模 BUFFER_SIZE）
} CircularBuffer;
```

`mutex_cond.c` 以 `pthread_cond_t not_empty, not_full` 取代两个信号量，其余结构相同。

参数：`BUFFER_SIZE 20`、`N_ELEMS 1`（每结点一个元素）。

---

## 实现

| 方案 | 生产者 | 消费者 |
|:--|:--|:--|
| `Semaphore.c` | `sem_wait(&empty)` → 加锁 → 尾插 → `size++` → 解锁 → `sem_post(&full)` | `sem_wait(&full)` → 加锁 → 取 `head->next` → `free` → 解锁 → `sem_post(&empty)` |
| `mutex_cond.c` | 加锁 → `while (size == BUFFER_SIZE) pthread_cond_wait(&not_full)` → 尾插 → `signal(not_empty)` → 解锁 | 加锁 → `while (size == 0) pthread_cond_wait(&not_empty)` → 取头 → `signal(not_full)` → 解锁 |

主函数创建 10 个生产者线程与 10 个消费者线程，各线程每轮插入/取出一个 `rand() % 100` 的随机数后 `sleep(1)`，主线程 `sleep(30)` 后将全局 `stop` 置真，`pthread_join` 回收。

---

## 运行

```bash
gcc Code/Semaphore.c   -o pc_sem  -pthread && ./pc_sem
gcc Code/mutex_cond.c  -o pc_cond -pthread && ./pc_cond
```

- Linux / macOS 直接可用；Windows 需 MinGW-w64 或 WSL，MSVC 不支持 `pthread.h` 与 `sem_t`。
- 输出为逐行打印的插入/取出日志，含逻辑位置。

---

## 已知问题

- `stop` 为普通全局变量，读写未加锁、未用 `volatile` 或原子量，严格说存在数据竞争；实际运行中只作为退出开关，未观察到问题。
- 生产者 `sem_wait` 之后才加锁，消费者同理，顺序正确（不会死锁），但与教科书里「先加锁再判条件」的写法不同。
- `Semaphore.c` 中 `logical_pos` 只在打印时用于还原位置，链表本身不是环形，`BUFFER_SIZE` 仅作为计数上限。
- 打印与 `sleep(1)` 使 20 个线程的并发压力很低，缓冲区大小 20 的情况下几乎不会真正阻塞，不能作为压力测试。
- 报告与任务书为 `.doc`（Word 97-2003）格式。

---

## 关联文件

- 同课程的实验报告（实验一—实验六，`.docx`）与实验指导书未入库，见 [`../../docs/06-2025年之后的材料.md`](../../docs/06-2025年之后的材料.md)。
- 同类的并发与同步内容在本仓库中没有其他实现，`源代码存储/` 下无对应课程目录。
