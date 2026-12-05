# 教学管理系统后端（计算机专业方向实训）

| 项 | 内容 |
|:--|:--|
| 课程 | 计算机专业方向实训（第九组） |
| 时间 | 2024—2025 学年第二学期（2025 年 6 月） |
| 题目 | 教学管理系统（tlias）后端接口 |
| 技术栈 | JDK 17 · Spring Boot 3.2.12 · MyBatis 3.0.3 · MySQL 8 · JWT 0.12.6 · 阿里云 OSS 3.17.4 |
| 规模 | 41 个 Java 文件，3,431 行（含 Mapper XML） |
| 构建 | Maven（`pom.xml`） |

实训为小组作业，仓库内只保留本人实现的部分（`2022212080-刘纪彤`）。同组其余成员的源码与报告未入库。

---

## 目录

```text
05-教学管理系统后端-计算机专业方向实训/
├── pom.xml
├── HELP.md
├── src/
│   ├── main/java/xyz/mlxkj/tlias/
│   │   ├── TliasApplication.java
│   │   ├── controller/     7 个控制器，共 20 个接口
│   │   ├── service/        5 个接口与实现
│   │   ├── mapper/         5 个 MyBatis 接口
│   │   ├── pojo/           13 个实体与查询参数
│   │   ├── fliter/         TokenFilter（JWT 校验，包名原文拼写）
│   │   └── utils/          JwtUtils、AliyunOSSOperator
│   ├── main/resources/     application.yml、5 个 Mapper XML
│   └── test/java/          TliasApplicationTests
├── xyz/                    实训期间遗留的旧目录（dao/entity/mapper 结构），与 src 下的实现重复
└── 实训报告.docx
```

---

## 接口

| 控制器 | 前缀 | 接口数 | 内容 |
|:--|:--|--:|:--|
| `DeptController` | `/depts` | 2 | 部门列表、按 ID 查询 |
| `EmpController` | `/emps` | 3 | 员工分页查询、按 ID 查询、批量删除 |
| `ClazzController` | `/clazzs` | 4 | 班级分页查询、按 ID 查询、删除、新增 |
| `StudentController` | `/students` | 4 | 学员分页查询、按 ID 查询、批量删除、违纪扣分 |
| `LoginController` | `/login` | 1 | 登录，签发 JWT |
| `ReportController` | `/report` | 5 | 员工职位分布、员工性别分布、学员学历分布、班级人数统计 |
| `UploadController` | `/upload` | 1 | 文件上传至阿里云 OSS |

统一返回 `Result<T>`（`code` / `msg` / `data`），分页返回 `PageResult<T>`（`total` / `rows`）。`TokenFilter` 拦截除登录外的请求，校验 `token` 请求头并放行。

---

## 数据表

| 表 | 对应实体 | 主要字段 |
|:--|:--|:--|
| `dept` | `Dept` | `id`、`name` |
| `emp` | `Emp` | `username`、`password`、`name`、`gender`、`phone`、`job`、`salary`、`image`、`entry_date`、`dept_id` |
| `emp_expr` | `EmpExpr` | 工作经历，按 `emp_id` 关联 |
| `clazz` | `Clazz` | `name`、`room`、`begin_date`、`end_date`、`master_id`、`subject` |
| `student` | `Student` | `name`、`no`、`gender`、`phone`、`id_card`、`is_college`、`address`、`degree`、`graduation_date`、`clazz_id`、`violation_count`、`violation_score` |

建表 SQL 未随工程提供（原实训环境的数据库由课程方初始化）。

---

## 运行

1. 建库 `tlias`，按上表准备数据。
2. 设置环境变量：
   ```bash
   set OSS_ACCESS_KEY_ID=...
   set OSS_ACCESS_KEY_SECRET=...
   set JWT_SIGN_KEY=...
   ```
3. `application.yml` 中的数据库账号、口令与 JWT 签名密钥均已改为占位符或环境变量读取，运行前需按本机环境填写。
4. `mvn spring-boot:run`，默认端口 8080。

---

## 已知问题

- `application.yml` 的注释在原始文件中已丢失（保存时按非 UTF-8 编码写入导致中文注释变成 `?`），本次未补写。
- `xyz/` 目录是实训早期的分层写法的遗留（`dao` / `entity` 与 `mapper` / `pojo` 并存），与 `src` 下的实现重复，保留原样未删。
- `fliter/` 为原始包名拼写，未改为 `filter`。
- 员工密码为明文存储与比对（`EmpMapper` 中 `password = #{password}`），未做哈希。
- 上传使用阿里云 OSS，bucket 为硬编码；未配置环境变量时上传接口不可用。
- 前端未在本仓库内（实训前端由课程方提供）。

---

## 关联文件

- 同课程的实训报告、小组答辩材料等见 [`../../docs/06-2025年之后的材料.md`](../../docs/06-2025年之后的材料.md)。
- 毕业设计 `QSO_Management_System_BG2GBQ` 为独立仓库，未并入，见 [README](../../README.md)。
- 本仓库另一个 Spring Boot 项目为 [`../03-博客网站-SpringBoot-Vue/`](../03-博客网站-SpringBoot-Vue/)（Spring Boot 2.7 + Vue 2）。
