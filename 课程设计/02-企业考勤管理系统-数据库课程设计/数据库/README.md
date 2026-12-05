# 数据库文件

本目录在 GitHub 仓库中包含两个 SQL Server 文件：

| 文件 | 大小 | 说明 |
|:--|--:|:--|
| `EAS_qt.mdf` | 72 MB | 数据文件，可在 SSMS 中「附加」使用 |
| `EAS_qt_log.ldf` | 72 MB | 事务日志文件，附加时若缺失可由 SQL Server 重建 |

Gitee 对单文件大小限制为 50 MB，本仓库（Gitee 镜像）未包含这两个文件。

获取方式：

1. 从 GitHub 仓库取得：
   <https://github.com/liujitong/ecut-study-archive>
2. 或不使用 `.mdf`，改为在 SQL Server 中新建数据库后执行 `../SQL语句/1.sql` 建表。
   注意该脚本仅包含 `employee`、`department` 两张表与 7 个触发器，`account`、
   `attendance_sheet` 两张表未提供 DDL，需自行补建。
