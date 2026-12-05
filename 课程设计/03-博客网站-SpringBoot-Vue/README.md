# 博客网站

| 项 | 值 |
|:--|:--|
| 课程 | Web 程序设计期末作业 |
| 提交区间 | 2024-06-12 — 2024-06-22（33 次提交） |
| 形态 | 前后端分离，两个独立服务 |
| 后端 | JDK 8，Spring Boot 2.7.6，MyBatis-Plus 3.5.7，MySQL 8 |
| 前端 | Vue 2.6，vue-router 3.5，vuex 3.6，Element UI 2.15，Vue CLI 5 |
| 端口 | 后端 8089，前端默认 8080 |
| 代码规模 | 40 个代码文件，2,455 行 |
| 许可 | 原仓库声明允许任意形式复用 |

---

## 1. 功能范围

| 功能 | 说明 |
|:--|:--|
| 注册 / 登录 | 注册用户默认 `visitor` 组；管理员 `administrator` 直接在数据库中设置 |
| 文章增删改查 | 新增与编辑合并为同一接口，按 `bid` 是否为空区分 |
| 文章列表 | 分页，按 `created` 倒序 |
| 权限控制 | 仅作者或管理员可删除文章 |
| Markdown | mavon-editor 编辑，markdown-it 渲染 |

| 角色 | 标识 | 权限 |
|:--|:--|:--|
| 未登录 | — | 浏览全部文章 |
| 访客用户 | `visitor` | 发布、编辑本人文章 |
| 管理员 | `administrator` | 编辑、删除任意文章 |

未实现评论功能。

---

## 2. 依赖版本

### 后端 `myblog_server`

| 依赖 | 版本 / 说明 |
|:--|:--|
| JDK | 1.8 |
| Spring Boot | 2.7.6（`starter-web`、`starter-validation`、`starter-freemarker`） |
| MyBatis-Plus | 3.5.7（含 `mybatis-plus-generator`，代码生成器为 `CodeGenerator.java`） |
| MySQL 驱动 | `com.mysql:mysql-connector-j` |
| 其他 | Lombok，HikariCP |

### 前端 `myblog_vue`

| 依赖 | 版本 |
|:--|:--|
| vue | ^2.6.14 |
| vue-router | ^3.5.1 |
| vuex | ^3.6.2 |
| element-ui | ^2.15.14 |
| mavon-editor | ^2.10.4 |
| markdown-it | ^14.1.0 |
| github-markdown-css | ^5.6.0 |
| axios | ^1.7.2 |
| @vue/cli-service | ~5.0.0 |

---

## 3. 目录结构

```text
├── myblog_server/                     后端
│   ├── pom.xml
│   └── src/main/
│       ├── java/xyz/mlxkj/myblog_server/
│       │   ├── MyblogServerApplication.java
│       │   ├── CodeGenerator.java
│       │   ├── controller/            AccountController、BlogsController、UsersController
│       │   ├── service/、service/impl/
│       │   ├── dao/                   Mapper 接口
│       │   ├── mappers/               对应 XML
│       │   ├── model/                 Users、Blogs
│       │   ├── common/                result 响应体、AccountMsg 登录参数
│       │   └── config/                Corsconfig、MybatisPlusConfig
│       └── resources/application.yml
│
├── myblog_vue/                        前端
│   ├── package.json、vue.config.js
│   └── src/
│       ├── main.js、App.vue、permission.js
│       ├── router/index.js
│       ├── store/index.js
│       ├── components/                Header、Footer
│       ├── views/                     Login、Register、Blog、BlogView、BlogEdit、Person、ResetPwd
│       ├── js/Sakura.js
│       └── assets/
│
├── Web程序设计期末作业报告.md
├── Web程序设计期末作业报告.docx
├── image/                             报告中引用的截图
└── README.md
```

---

## 4. 数据库设计

仓库未包含建库脚本。以下结构按实体类字段还原：

### `users`

| 字段 | 类型 | 说明 |
|:--|:--|:--|
| `uid` | bigint，自增主键 | 用户 id |
| `username` | varchar(32) | 登录名 |
| `pwd` | varchar(64) | 密码（明文） |
| `mail` | varchar(150) | 邮箱 |
| `url` | varchar(150) | 主页地址 |
| `screenName` | varchar(32) | 显示名 |
| `group` | varchar(16) | `visitor` / `administrator` |

### `blogs`

| 字段 | 类型 | 说明 |
|:--|:--|:--|
| `bid` | bigint，自增主键 | 文章 id |
| `uid` | bigint | 作者 id |
| `title` | varchar | 标题 |
| `descp` | varchar | 摘要 |
| `content` | longtext | 正文（Markdown 源码） |
| `created` | datetime | 创建 / 最后修改时间，列表排序依据 |

建表语句：

```sql
CREATE TABLE users (
  uid        BIGINT       NOT NULL AUTO_INCREMENT PRIMARY KEY,
  username   VARCHAR(32)  NOT NULL,
  pwd        VARCHAR(64)  NOT NULL,
  mail       VARCHAR(150),
  url        VARCHAR(150),
  screenName VARCHAR(32),
  `group`    VARCHAR(16)  DEFAULT 'visitor'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE blogs (
  bid     BIGINT       NOT NULL AUTO_INCREMENT PRIMARY KEY,
  uid     BIGINT       NOT NULL,
  title   VARCHAR(200) NOT NULL,
  descp   VARCHAR(500),
  content LONGTEXT,
  created DATETIME     DEFAULT CURRENT_TIMESTAMP,
  KEY idx_uid (uid)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

---

## 5. 接口

响应体统一为 `common/result`（`code`、`msg`、`data`）。

| 方法 | 路径 | 说明 |
|:--|:--|:--|
| POST | `/login` | 登录，返回用户信息与 `group` |
| POST | `/register` | 注册，`group` 固定为 `visitor` |
| POST | `/changePwd` | 修改密码，仅校验用户名 |
| POST | `/blogs/edit` | `bid` 为空则新增，非空则更新 |
| GET | `/blogs/{bid}` | 文章详情 |
| GET | `/blogs/list?currentPage=` | 分页列表，按 `created` 倒序 |
| GET | `/blogs/delete/{bid}?uid=` | 删除文章，校验 `uid` 是否为作者或管理员 |
| GET | `/users/{uid}` | 用户详情 |
| POST | `/users/edit` | 修改用户资料 |

---

## 6. 前端路由

| 路径 | 视图 | 说明 |
|:--|:--|:--|
| `/` | — | 重定向至 `/blog` |
| `/blog` | `Blog.vue` | 列表页 |
| `/blog/:bid` | `BlogView.vue` | 详情页 |
| `/blog/add` | `BlogEdit.vue` | 新建 |
| `/blog/:bid/edit` | `BlogEdit.vue` | 编辑 |
| `/login` | `Login.vue` | 登录 |
| `/register` | `Register.vue` | 注册 |
| `/Person/:uid` | `Person.vue` | 个人资料 |
| `/resetpwd` | `ResetPwd.vue` | 修改密码 |

`permission.js` 实现路由守卫，`store/index.js` 保存登录态，`components/Header.vue` 按登录状态切换入口。

---

## 7. 运行

```bash
# 后端
cd myblog_server
mvn spring-boot:run          # 8089

# 前端
cd myblog_vue
npm install
npm run serve                # 8080
```

`application.yml` 需修改：

```yaml
spring:
  datasource:
    url: jdbc:mysql://127.0.0.1:3306/myblog?useUnicode=true&useSSL=false&characterEncoding=UTF-8&serverTimezone=GMT%2b8
    username: yourusername
    password: databasepassword
server:
  port: 8089
```

仓库内 `url` 为占位值 `jdbc:mysql:/ip:3306/myblog`，`ip` 需替换，且 `//` 不可省略。

---

## 8. 已知问题

| 问题 | 说明 | 处理方向 |
|:--|:--|:--|
| 修改密码仅需用户名 | 无旧密码或邮箱验证 | 增加旧密码校验或邮箱验证码 |
| 密码明文存储 | `users.pwd` 为明文 | 改用 BCrypt 加盐哈希 |
| 删除接口用 GET，`uid` 由前端传入 | 不符合 REST 语义，可伪造越权 | 改为 `DELETE /blogs/{bid}`，用户身份从会话或 Token 获取 |
| 无统一鉴权 | 权限判断分散在各接口内部 | 增加拦截器或过滤器 |
| 缺建库脚本 | 需手工建表 | 将 DDL 纳入仓库 |
| 前端依赖已停止维护 | Vue 2、Element UI 2 | 继续迭代时迁移至 Vue 3 + Element Plus |

---

## 9. 关联文件

| 内容 | 路径 |
|:--|:--|
| 课程作业 1—12（HTML / CSS / JavaScript） | `../../源代码存储/Web程序设计/` |
| 设计报告 | `Web程序设计期末作业报告.md` / `.docx` |

---

## 10. 原始文件

原仓库根目录的 `README.md` 于整合时被本文件覆盖（仅大小写不同的同名文件无法共存），原文见合并提交 `f75a7e3`：

```bash
git show f75a7e3:课程设计/03-博客网站-SpringBoot-Vue/README.md
```
