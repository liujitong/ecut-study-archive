# 企业考勤管理系统

| 项 | 值 |
|:--|:--|
| 课程 | 数据库课程设计 |
| 提交区间 | 2023-12-18 — 2024-02-01（11 次提交） |
| 语言 | C++ |
| 框架 | Qt 6（core、gui、widgets、sql） |
| 数据访问 | `QSqlDatabase::addDatabase("QODBC")`，ODBC |
| 数据库 | Microsoft SQL Server，库名 `EAS_qt`，默认端口 1433 |
| 代码规模 | 30 个代码文件，2,025 行 |
| 许可 | AGPL-3.0 |

---

## 1. 功能范围

考勤系统的客户端实现，按账号角色区分权限：

| `account.type` | 角色 | 主界面 | 权限范围 |
|:-:|:--|:--|:--|
| `0` | 超级管理员 | `superadmin` | 全部员工、部门、账号注册 |
| `1` | 部门管理员 | `dep_admin` | 仅本部门（由 `this_eno`、`this_dno` 限定） |
| `2` | 普通员工 | `common_em` | 本人打卡、请假、修改密码 |

业务一致性主要由数据库侧的约束与触发器承担，客户端负责界面与 SQL 调用。

---

## 2. 数据库设计

### 2.1 表

| 表 | 主键 | 字段 | 说明 |
|:--|:--|:--|:--|
| `employee` | `eno` char(5) | `ename` varchar(10)、`dno` char(3)、`gendar` char(2)、`telephone` char(12) | `dno` 为空表示待分配 |
| `department` | `dno` char(3) | `dname` varchar(10)、`dmano` char(5)、`Other` | `dmano` 指向部门管理员的 `eno` |
| `account` | `eno` char(5) | `code`、`type` | `type`：0 超管 / 1 部门管理员 / 2 普通员工 |
| `attendance_sheet` | — | `eno`、`type`、`time`、`reason` | `type`：1 上班 / 2 下班 / 3 请假，`time` 取 `GETDATE()` |

`account` 与 `attendance_sheet` 的 `CREATE TABLE` 未写入 `SQL语句/1.sql`，仅存在于 `数据库/EAS_qt.mdf` 中。

### 2.2 CHECK 约束

| 对象 | 约束名 | 条件 |
|:--|:--|:--|
| `employee.eno` | `enocheck1` | `LIKE '[0-9][0-9][0-9][0-9][0-9]'`（5 位数字） |
| `employee.ename` | `enamecheck` | 仅中文或英文 |
| `employee.gendar` | `sexcheck` | `IN ('男','女')` |
| `employee.telephone` | `telcheck` | `len(telephone) IN (11,12)` |
| `department.dno` | `dnocheck` | `len(dno) = 3` |
| `department.dname` | `dnamecheck` | 仅中文 |
| `department.dmano` | `enocheck123` | 5 位数字 |
| `account.code` | `psscheck` | `len(code) >= 8` |

### 2.3 触发器

`SQL语句/1.sql` 中定义 7 个触发器：

| 触发器 | 表 / 事件 | 动作 |
|:--|:--|:--|
| `insert_employee` | `employee` FOR INSERT | 为新员工插入 `account` 记录，密码 `12345678`，`type='2'` |
| `delete_employee` | `employee` FOR DELETE | 删除对应 `account` 记录 |
| `delete_department` | `department` FOR DELETE | 该部门员工的 `dno` 置空；原部门管理员的 `account.type` 置 `'2'` |
| `update_department` | `department` FOR UPDATE | 将新管理员的 `employee.dno` 更新为当前部门 |
| `delete_employee_admin_set_null` | `employee` FOR DELETE | 若被删员工为某部门管理员，则 `department.dmano` 置空；同时删除其 `account` |
| `delete_employee_delete_department` | `employee` FOR DELETE | 若该员工所在部门已无其他员工，则删除该部门 |
| `insert_department` | `department` FOR INSERT | 将指定管理员的 `employee.dno` 更新为新部门 |

`delete_employee` 与 `delete_employee_admin_set_null` 均删除 `account` 记录；删除一名部门管理员时会触发两条路径。

### 2.4 统计查询

脚本内含部门统计查询：

```sql
SELECT d.dno, d.dname,
       (SELECT COUNT(*) FROM employee WHERE dno = d.dno) AS '员工数量',
       e.ename AS '管理员姓名', d.Other AS '备注'
FROM department d
LEFT JOIN employee e ON d.dmano = e.eno
GROUP BY d.dno, d.dname, e.ename, d.Other;
```

---

## 3. 目录与窗口

```text
├── enterprise-attendance-mannagement-system_byQt6.pro
├── main.cpp / publicdb.*            程序入口、全局 QSqlDatabase db
├── login.*                          登录，按 type 分流
├── resi.* / resi_superadmin.*       普通员工注册 / 超级管理员注册
├── common_em.*                      普通员工打卡与请假
├── dep_admin.*                      部门管理员：本部门考勤记录
├── superadmin.*                     超级管理员：组织架构、员工一览、部门管理
├── depm.* / department_set.*        部门信息维护 / 新建部门
├── empl.* / employee_set.*          员工信息维护 / 新员工注册
├── dep_fenpei.* / dep_change.*      员工部门分配 / 部门调换
├── pss_change.*                     修改密码
├── SQL语句/1.sql                    建表、约束、触发器、统计查询（170 行）
├── 数据库/EAS_qt.mdf、EAS_qt_log.ldf 可直接附加的数据库文件
├── css/、icons/、logo.qrc           样式与图标资源
└── LICENSE                          AGPL-3.0
```

| 窗口 | 界面文本 | 职责 |
|:--|:--|:--|
| `login` | 企业考勤管理系统 | 账号密码校验，读取 `account.type` |
| `resi` | 普通员工账号注册系统 | 员工自助注册，密码至少 8 位 |
| `resi_superadmin` | 超级管理员用户注册系统 | 以 5 位员工号注册 `type=0` 账号 |
| `common_em` | 普通员工系统 | 打卡窗格：上班状态、上班 / 下班 / 请假 |
| `dep_admin` | 部门管理员窗口 | 本部门考勤记录，按员工筛选 |
| `superadmin` | 更新界面数据 | 组织架构、员工数据一览表、部门管理 |
| `depm` | 部门管理 | 部门信息与修改 |
| `empl` | 员工管理 | 员工信息修改（电话、性别等） |
| `department_set` | 部门设置 | 新建部门，编号为 3 位数字 |
| `employee_set` | 新员工注册 | 录入编号、姓名、部门、性别、电话 |
| `dep_fenpei` | 员工部门分配 | 待分配员工列表 → 指派部门 |
| `dep_change` | 员工部门调换 | 部门间调岗 |
| `pss_change` | 密码修改 | 旧密码、新密码 |

---

## 4. 实现要点

### 4.1 数据库连接

```cpp
QSqlDatabase db = QSqlDatabase::addDatabase("QODBC", "DB");   // publicdb.cpp

db.setDatabaseName(QString("DRIVER={SQL SERVER};"
                           "SERVER=%1;DATABASE=%2;UID=%3;PWD=%4;")
                   .arg("127.0.0.1,1433").arg("EAS_qt")
                   .arg("EAS_ADMIN").arg("<password>"));
```

`main.cpp` 中 `OpenDatabase()` 打开连接，失败时弹出 `QMessageBox` 并返回 `false`。账号与密码以明文写在源码内。

### 4.2 部门数据隔离

部门管理员登录时将本人 `eno`、`dno` 存入 `this_eno`、`this_dno`，后续查询附加 `dno = this_dno` 条件。

### 4.3 考勤写入

```sql
INSERT INTO attendance_sheet (eno,type,time) VALUES('<eno>',1,GETDATE());  -- 上班
INSERT INTO attendance_sheet (eno,type,time) VALUES('<eno>',2,GETDATE());  -- 下班
INSERT INTO attendance_sheet VALUES('<eno>','3',GETDATE(),'<reason>');     -- 请假
```

时间由数据库生成。语句通过 `QString::arg()` 拼接，未使用参数绑定。

---

## 5. 运行步骤

1. 附加 `数据库/EAS_qt.mdf`（会一并附加 `.ldf`）。日志文件缺失时可删除 `.ldf` 后重试，SQL Server 会重建。
2. 创建 SQL Server 登录名并映射到 `EAS_qt`，或修改 `main.cpp` 中的 `UID` / `PWD`。
3. 确认 ODBC 驱动可用。连接串使用 `{SQL SERVER}`；未安装该驱动时改为 `{ODBC Driver 17 for SQL Server}` 或 `{ODBC Driver 18 for SQL Server}`（18 版需追加 `TrustServerCertificate=yes`）。
4. 确认 Qt 的 QODBC 插件存在：`Qt/6.5.3/mingw_64/plugins/sqldrivers/qsqlodbc.dll`。
5. Qt Creator 选择 Qt 6 + MinGW 64-bit 套件，构建运行。
6. 首次使用需通过「超级管理员注册」创建 `type=0` 账号；员工账号由 `insert_employee` 触发器自动创建，初始密码 `12345678`。

---

## 6. 已知问题

| 问题 | 说明 | 处理方向 |
|:--|:--|:--|
| 密码明文 | `account.code` 存明文；`main.cpp` 硬编码数据库账号密码 | 密码改用 `HASHBYTES` 加盐哈希；连接信息移入配置文件或环境变量 |
| SQL 注入风险 | 语句由 `QString::arg()` 拼接 | 改用 `QSqlQuery::prepare()` + `bindValue()` |
| `1.sql` 不完整 | 缺 `account`、`attendance_sheet` 的 `CREATE TABLE`，单独执行脚本建库会缺表 | 补全 DDL，并在脚本首行加 `USE EAS_qt;` |
| 触发器重复删除账号 | `delete_employee` 与 `delete_employee_admin_set_null` 均删除 `account` | 合并为一个触发器，或显式规定执行顺序 |
| 注册流程缺校验 | 普通员工自助注册只校验账号密码；超级管理员注册依赖手输员工号 | 增加工号与身份校验 |
| 仅支持单部门管理 | `this_dno` 为单值 | 改为集合或多条记录 |

---

## 7. 关联文件

| 内容 | 路径 |
|:--|:--|
| 课程实验 1—8（建表、查询、视图、触发器基础） | `../../源代码存储/数据库实验/` |
| 实验原始要求文档 | `../../源代码存储/数据库实验/数据库实验要求/` |

---

## 8. 原始文件

原仓库根目录的 `LICENSE`、`.gitignore` 已随子树并入本目录。`readme.md` 于整合时删除（与新 `README.md` 仅大小写不同，Windows 文件系统冲突），原文见合并提交 `21d9ac3`：

```bash
git show 21d9ac3:课程设计/02-企业考勤管理系统-数据库课程设计/readme.md
```
