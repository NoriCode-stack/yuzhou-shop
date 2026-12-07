# 钧都优品 · 禹州特色产品交易平台

《JAVA+WEB应用开发》课程设计Ⅲ 实习项目（单人完成）。

## 技术栈
- 后端：Spring Boot 3.3.5 + MyBatis-Plus 3.5.7 + Druid + PageHelper + JWT + springdoc(Swagger3)
- 数据库：MySQL 8.0（库名 yuzhou_shop，15 张表）
- 前端：Vue3 + Vite + ElementPlus + Axios（前后端分离）

## 模块
| 模块 | 说明 |
|---|---|
| yuzhou-common | 统一返回体 R、返回码、业务异常、全局异常处理、JWT 工具 |
| yuzhou-domain | 15 个实体 + 15 个 Mapper |
| yuzhou-service | 业务服务与 DTO（用户/商品/购物车/订单/地址/评价收藏） |
| yuzhou-web | 启动类、配置类、11 个控制器 |

## 启动
1. 执行 `sql/yuzhou_shop.sql` 建库建表
2. 修改 `yuzhou-web/src/main/resources/application.yml` 数据库账号密码
3. 根目录执行 `mvn clean package`
4. `java -jar yuzhou-web/target/yuzhou-shop.jar`
5. 接口文档 http://localhost:9090/swagger-ui.html

## 测试账号
- 管理员：admin / admin123
- 普通用户：yuzhou_user / 123456
