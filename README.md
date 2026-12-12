# Web 开发模板集

这里放了 Flask、Spring Boot 和 Vue 三组练习材料。想先看到页面，可以单独启动 Vue。想了解后端如何组织接口，先读 Flask 示例。

## 从哪里看起

| 想做什么 | 入口 | 看什么 |
| --- | --- | --- |
| 调试前端 | [package.json](./Vue+vite+ts/font/package.json) | Vite 开发、类型检查与构建命令 |
| 查看用户请求 | [user.ts](./Vue+vite+ts/font/src/api/user.ts) | 前端提交的参数和请求路径 |
| 跟踪 Flask 接口 | [views](./Flask/back_end/APP/views/) | 登录和示例路由 |
| 准备 Python 环境 | [requirements.txt](./Flask/back_end/requirements.txt) | 后端依赖，启动文件在同级的 `app.py` |
| 了解 Java 示例的数据结构 | [springboot_sql.sql](./Springboot/springboot_sql.sql) | 先阅读建表语句，再决定是否导入测试库 |

## 先在本机打开前端

安装 Node.js 和 npm 后，在仓库根目录执行以下命令。目录名确实是 `font`。

```bash
cd "Vue+vite+ts/font"
npm ci
npm run dev
```

打开终端显示的本地地址。首页能显示后，再核对 [请求封装](./Vue+vite+ts/font/src/api/index.ts) 与后端路由。三个目录中的样例未必能直接联调。

## Java 源码在哪里

当前提交中的 `Springboot/back` 是一个 Git 子模块指针，根目录缺少对应的 `.gitmodules` 映射。仅克隆本仓库无法取得这部分源码。要运行 Java 服务，需先找回对应的子仓库地址与提交。
