-- ============================================================
-- 钧都优品 · 禹州特色产品交易平台  数据库脚本
-- DBMS: MySQL 8.0    字符集: utf8mb4
-- 说明: 共 15 张表，覆盖 用户/地址/匠人/类目/商品/SKU/图片/
--       中药材溯源批次/购物车/订单/订单明细/支付/评价/收藏/轮播
-- ============================================================

DROP DATABASE IF EXISTS yuzhou_shop;
CREATE DATABASE yuzhou_shop DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE yuzhou_shop;

-- 1. 用户表
CREATE TABLE sys_user (
    id           BIGINT       NOT NULL AUTO_INCREMENT COMMENT '主键',
    username     VARCHAR(50)  NOT NULL COMMENT '登录账号',
    password     VARCHAR(64)  NOT NULL COMMENT '密码(MD5)',
    nickname     VARCHAR(50)  DEFAULT NULL COMMENT '昵称',
    phone        VARCHAR(20)  DEFAULT NULL COMMENT '手机号',
    email        VARCHAR(100) DEFAULT NULL COMMENT '邮箱',
    avatar       VARCHAR(255) DEFAULT NULL COMMENT '头像',
    role         VARCHAR(20)  NOT NULL DEFAULT 'USER' COMMENT '角色 USER/ADMIN',
    status       TINYINT      NOT NULL DEFAULT 1 COMMENT '1正常 0禁用',
    create_time  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uk_username (username)
) ENGINE=InnoDB COMMENT='用户表';

-- 2. 收货地址表
CREATE TABLE sys_address (
    id          BIGINT       NOT NULL AUTO_INCREMENT,
    user_id     BIGINT       NOT NULL COMMENT '用户ID',
    receiver    VARCHAR(50)  NOT NULL COMMENT '收货人',
    phone       VARCHAR(20)  NOT NULL COMMENT '联系电话',
    province    VARCHAR(30)  NOT NULL DEFAULT '河南省',
    city        VARCHAR(30)  NOT NULL DEFAULT '许昌市',
    district    VARCHAR(30)  NOT NULL DEFAULT '禹州市',
    detail      VARCHAR(200) NOT NULL COMMENT '详细地址',
    is_default  TINYINT      NOT NULL DEFAULT 0 COMMENT '1默认地址',
    create_time DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_user (user_id)
) ENGINE=InnoDB COMMENT='收货地址表';

-- 3. 匠人/合作社表
CREATE TABLE artisan (
    id            BIGINT       NOT NULL AUTO_INCREMENT,
    name          VARCHAR(100) NOT NULL COMMENT '匠人或合作社名称',
    title         VARCHAR(50)  DEFAULT NULL COMMENT '称号/身份',
    region        VARCHAR(100) DEFAULT NULL COMMENT '所在乡镇',
    type          VARCHAR(20)  NOT NULL COMMENT 'CRAFT钧瓷 FOOD农产 HERB药材',
    intro         TEXT COMMENT '简介',
    avatar        VARCHAR(255) DEFAULT NULL,
    create_time   DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='匠人/合作社表';

-- 4. 商品类目表
CREATE TABLE category (
    id         BIGINT      NOT NULL AUTO_INCREMENT,
    parent_id  BIGINT      NOT NULL DEFAULT 0 COMMENT '父类目,0为一级',
    name       VARCHAR(50) NOT NULL COMMENT '类目名称',
    type       VARCHAR(20) NOT NULL COMMENT 'CRAFT/FOOD/HERB',
    icon       VARCHAR(255) DEFAULT NULL,
    sort       INT         NOT NULL DEFAULT 0,
    status     TINYINT     NOT NULL DEFAULT 1,
    PRIMARY KEY (id),
    KEY idx_parent (parent_id)
) ENGINE=InnoDB COMMENT='商品类目表';

-- 5. 商品表
CREATE TABLE product (
    id             BIGINT        NOT NULL AUTO_INCREMENT,
    category_id    BIGINT        NOT NULL COMMENT '类目ID',
    artisan_id     BIGINT        DEFAULT NULL COMMENT '匠人ID',
    name           VARCHAR(120)  NOT NULL COMMENT '商品名称',
    subtitle       VARCHAR(200)  DEFAULT NULL COMMENT '卖点副标题',
    main_image     VARCHAR(255)  DEFAULT NULL COMMENT '主图',
    price          DECIMAL(10,2) NOT NULL DEFAULT 0.00 COMMENT '售价',
    original_price DECIMAL(10,2) DEFAULT NULL COMMENT '原价',
    stock          INT           NOT NULL DEFAULT 0 COMMENT '库存',
    sales          INT           NOT NULL DEFAULT 0 COMMENT '销量',
    unit           VARCHAR(20)   DEFAULT '件' COMMENT '单位',
    origin         VARCHAR(100)  DEFAULT '河南省许昌市禹州市' COMMENT '产地',
    is_herb        TINYINT       NOT NULL DEFAULT 0 COMMENT '1中药材(需溯源)',
    status         TINYINT       NOT NULL DEFAULT 1 COMMENT '1上架 0下架',
    detail         TEXT COMMENT '图文详情',
    create_time    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    update_time    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_category (category_id),
    KEY idx_artisan (artisan_id),
    KEY idx_name (name)
) ENGINE=InnoDB COMMENT='商品表';

-- 6. 商品规格表
CREATE TABLE product_sku (
    id         BIGINT        NOT NULL AUTO_INCREMENT,
    product_id BIGINT        NOT NULL,
    sku_name   VARCHAR(100)  NOT NULL COMMENT '规格名 如 500g袋装',
    spec       VARCHAR(200)  DEFAULT NULL,
    price      DECIMAL(10,2) NOT NULL,
    stock      INT           NOT NULL DEFAULT 0,
    image      VARCHAR(255)  DEFAULT NULL,
    PRIMARY KEY (id),
    KEY idx_product (product_id)
) ENGINE=InnoDB COMMENT='商品规格表';

-- 7. 商品图片表
CREATE TABLE product_image (
    id         BIGINT       NOT NULL AUTO_INCREMENT,
    product_id BIGINT       NOT NULL,
    url        VARCHAR(255) NOT NULL,
    sort       INT          NOT NULL DEFAULT 0,
    PRIMARY KEY (id),
    KEY idx_product (product_id)
) ENGINE=InnoDB COMMENT='商品图片表';

-- 8. 中药材溯源批次表
CREATE TABLE herb_batch (
    id           BIGINT       NOT NULL AUTO_INCREMENT,
    product_id   BIGINT       NOT NULL,
    batch_no     VARCHAR(50)  NOT NULL COMMENT '批次号',
    herb_name    VARCHAR(50)  NOT NULL COMMENT '药材名 如 禹白芷',
    plant_base   VARCHAR(100) DEFAULT NULL COMMENT '种植基地',
    harvest_date DATE         DEFAULT NULL COMMENT '采收日期',
    test_report  VARCHAR(100) DEFAULT NULL COMMENT '质检报告编号',
    quality_grade VARCHAR(20) DEFAULT NULL COMMENT '等级 一级/二级',
    trace_desc   VARCHAR(500) DEFAULT NULL COMMENT '溯源说明',
    PRIMARY KEY (id),
    UNIQUE KEY uk_batch (batch_no),
    KEY idx_product (product_id)
) ENGINE=InnoDB COMMENT='中药材溯源批次表';

-- 9. 购物车表
CREATE TABLE cart_item (
    id          BIGINT   NOT NULL AUTO_INCREMENT,
    user_id     BIGINT   NOT NULL,
    product_id  BIGINT   NOT NULL,
    sku_id      BIGINT   DEFAULT NULL,
    quantity    INT      NOT NULL DEFAULT 1,
    checked     TINYINT  NOT NULL DEFAULT 1,
    create_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_user (user_id)
) ENGINE=InnoDB COMMENT='购物车表';

-- 10. 订单表
CREATE TABLE orders (
    id            BIGINT        NOT NULL AUTO_INCREMENT,
    order_no      VARCHAR(32)   NOT NULL COMMENT '订单号',
    user_id       BIGINT        NOT NULL,
    total_amount  DECIMAL(10,2) NOT NULL DEFAULT 0.00 COMMENT '商品总额',
    freight       DECIMAL(10,2) NOT NULL DEFAULT 0.00 COMMENT '运费',
    pay_amount    DECIMAL(10,2) NOT NULL DEFAULT 0.00 COMMENT '应付金额',
    status        TINYINT       NOT NULL DEFAULT 0 COMMENT '0待付款 1待发货 2待收货 3已完成 4已取消',
    receiver      VARCHAR(50)   NOT NULL,
    phone         VARCHAR(20)   NOT NULL,
    address       VARCHAR(255)  NOT NULL,
    remark        VARCHAR(200)  DEFAULT NULL,
    create_time   DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    pay_time      DATETIME      DEFAULT NULL,
    delivery_time DATETIME      DEFAULT NULL,
    finish_time   DATETIME      DEFAULT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uk_order_no (order_no),
    KEY idx_user (user_id),
    KEY idx_status (status)
) ENGINE=InnoDB COMMENT='订单表';

-- 11. 订单明细表
CREATE TABLE order_item (
    id            BIGINT        NOT NULL AUTO_INCREMENT,
    order_id      BIGINT        NOT NULL,
    product_id    BIGINT        NOT NULL,
    product_name  VARCHAR(120)  NOT NULL,
    product_image VARCHAR(255)  DEFAULT NULL,
    price         DECIMAL(10,2) NOT NULL,
    quantity      INT           NOT NULL,
    subtotal      DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (id),
    KEY idx_order (order_id)
) ENGINE=InnoDB COMMENT='订单明细表';

-- 12. 支付记录表
CREATE TABLE payment (
    id        BIGINT        NOT NULL AUTO_INCREMENT,
    order_id  BIGINT        NOT NULL,
    pay_no    VARCHAR(64)   NOT NULL COMMENT '支付流水号',
    channel   VARCHAR(20)   NOT NULL DEFAULT 'MOCK' COMMENT 'ALIPAY/WECHAT/MOCK',
    amount    DECIMAL(10,2) NOT NULL,
    status    TINYINT       NOT NULL DEFAULT 0 COMMENT '0未支付 1已支付',
    pay_time  DATETIME      DEFAULT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uk_pay_no (pay_no),
    KEY idx_order (order_id)
) ENGINE=InnoDB COMMENT='支付记录表';

-- 13. 评价表
CREATE TABLE review (
    id          BIGINT   NOT NULL AUTO_INCREMENT,
    product_id  BIGINT   NOT NULL,
    order_id    BIGINT   DEFAULT NULL,
    user_id     BIGINT   NOT NULL,
    rating      TINYINT  NOT NULL DEFAULT 5 COMMENT '1-5星',
    content     VARCHAR(500) DEFAULT NULL,
    images      VARCHAR(1000) DEFAULT NULL COMMENT '逗号分隔图片',
    create_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_product (product_id)
) ENGINE=InnoDB COMMENT='商品评价表';

-- 14. 收藏表
CREATE TABLE favorite (
    id          BIGINT   NOT NULL AUTO_INCREMENT,
    user_id     BIGINT   NOT NULL,
    product_id  BIGINT   NOT NULL,
    create_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uk_user_product (user_id, product_id)
) ENGINE=InnoDB COMMENT='收藏表';

-- 15. 轮播图表
CREATE TABLE banner (
    id     BIGINT       NOT NULL AUTO_INCREMENT,
    title  VARCHAR(100) NOT NULL,
    image  VARCHAR(255) NOT NULL,
    link   VARCHAR(255) DEFAULT NULL,
    sort   INT          NOT NULL DEFAULT 0,
    status TINYINT      NOT NULL DEFAULT 1,
    PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='首页轮播图表';

-- ============================================================
-- 初始化数据
-- ============================================================

-- 管理员 admin / admin123 (MD5)
INSERT INTO sys_user (username, password, nickname, phone, role) VALUES
('admin', '0192023a7bbd73250516f069df18b500', '平台管理员', '13800000000', 'ADMIN'),
('yuzhou_user', 'e10adc3949ba59abbe56e057f20f883e', '禹州老乡', '13900000001', 'USER');

-- 匠人 / 合作社
INSERT INTO artisan (name, title, region, type, intro) VALUES
('孔家钧窑', '河南省工艺美术大师工作室', '禹州市神垕镇', 'CRAFT', '神垕镇钧瓷老字号，坚持柴烧窑变，一窑一色、入窑一色出窑万彩。'),
('禹州粉条合作社', '国家地理标志产品', '禹州市朱阁镇', 'FOOD', '采用本地红薯淀粉，传统酸浆工艺，纯手工漏粉、自然晾晒。'),
('禹白芷种植基地', 'GAP标准化种植基地', '禹州市方山镇', 'HERB', '禹白芷道地产区，标准化种植，批批送检，可追溯至地块。');

-- 类目（一级3个 + 二级12个）
INSERT INTO category (id, parent_id, name, type, sort) VALUES
(1, 0, '钧瓷陶瓷', 'CRAFT', 1),
(2, 0, '农特产品', 'FOOD', 2),
(3, 0, '道地药材', 'HERB', 3),
(11, 1, '钧瓷茶器', 'CRAFT', 1),
(12, 1, '钧瓷摆件', 'CRAFT', 2),
(13, 1, '钧瓷餐具', 'CRAFT', 3),
(21, 2, '禹州粉条', 'FOOD', 1),
(22, 2, '禹州焖子', 'FOOD', 2),
(23, 2, '银梅口乐', 'FOOD', 3),
(24, 2, '禹州杂炣', 'FOOD', 4),
(31, 3, '禹白芷', 'HERB', 1),
(32, 3, '禹州漏芦', 'HERB', 2),
(33, 3, '禹白附子', 'HERB', 3);

-- 商品（钧瓷5 + 农产5 + 药材5 = 15）
INSERT INTO product (category_id, artisan_id, name, subtitle, price, original_price, stock, sales, unit, is_herb, detail) VALUES
(11, 1, '钧瓷天青釉茶盏', '入窑一色 出窑万彩 手工拉坯', 680.00, 880.00, 20, 36, '只', 0, '神垕镇柴烧钧瓷，天青釉色温润，每只釉变独一无二。'),
(11, 1, '钧瓷月白釉公道杯', '月白釉 分茶不烫手', 320.00, 420.00, 30, 58, '只', 0, '月白釉面如凝脂，配茶席雅致。'),
(12, 1, '钧瓷窑变红釉花瓶', '铜红釉窑变 收藏级', 2680.00, 3200.00, 5, 8, '件', 0, '铜红釉窑变难得，瓶身蚯蚓走泥纹清晰。'),
(12, 1, '钧瓷手作天青赏瓶', '神垕镇手拉坯 天青釉 高26cm', 980.00, 1280.00, 12, 15, '件', 0, '天青釉色，器型饱满，适合陈列。'),
(13, 1, '钧瓷日用饭碗两件套', '高温釉 可进洗碗机', 168.00, 220.00, 100, 210, '套', 0, '日用级钧瓷，釉面光滑易清洗。'),
(21, 2, '禹州纯红薯粉条 500g', '地标产品 久煮不糊', 19.90, 26.00, 800, 1260, '袋', 0, '酸浆工艺，手工漏粉，凉水泡发后炖菜最佳。'),
(21, 2, '禹州宽粉 1kg 家庭装', '宽粉 炖肉神器', 32.00, 39.90, 500, 860, '袋', 0, '宽粉厚实，适合火锅、炖菜。'),
(22, 2, '禹州焖子 真空装 400g', '红薯淀粉 现做现发', 15.80, 19.90, 300, 420, '袋', 0, '传统焖子，切片煎至两面金黄即可。'),
(23, 2, '银梅口乐 玻璃瓶 330ml×6', '禹州人的童年汽水', 24.00, 30.00, 400, 980, '箱', 0, '乌梅风味碳酸饮料，冰镇更佳。'),
(24, 2, '禹州杂炣 半成品套餐', '牛杂+豆腐+粉条 一锅出', 39.90, 49.90, 200, 260, '份', 0, '配好料包，加水煮20分钟即可。'),
(31, 3, '禹白芷 切片 250g', '道地产区 批批送检', 45.00, 58.00, 300, 180, '袋', 1, '方山镇GAP基地，切片干燥，可查批次检测报告。'),
(31, 3, '禹白芷 整条 500g', '足干 香气浓', 78.00, 96.00, 150, 96, '袋', 1, '整条足干，适合煎煮。'),
(32, 3, '禹州漏芦 250g', '本地采收 无硫', 36.00, 45.00, 200, 88, '袋', 1, '本地采收，自然晾晒，无硫熏。'),
(33, 3, '禹白附子 制 200g', '炮制规范 附检测报告', 58.00, 72.00, 120, 54, '袋', 1, '按药典炮制，附质检报告编号。'),
(32, 3, '道地药材组合装（三味）', '白芷+漏芦+白附子', 128.00, 160.00, 80, 40, '盒', 1, '三味道地药材组合，适合家庭常备。');

-- 规格
INSERT INTO product_sku (product_id, sku_name, spec, price, stock) VALUES
(6, '500g 袋装', '500g/袋', 19.90, 500),
(6, '2.5kg 箱装', '2.5kg/箱', 89.00, 300),
(7, '1kg 袋装', '1kg/袋', 32.00, 300),
(7, '5kg 箱装', '5kg/箱', 148.00, 200),
(11, '250g 袋装', '250g/袋', 45.00, 200),
(11, '500g 礼盒', '500g/盒', 88.00, 100);

-- 商品图片
INSERT INTO product_image (product_id, url, sort) VALUES
(1, '/images/product/junci-1.jpg', 0),
(1, '/images/product/junci-2.jpg', 1),
(6, '/images/product/fentiao-1.jpg', 0),
(9, '/images/product/yinmei-1.jpg', 0),
(11, '/images/product/baizhi-1.jpg', 0);

-- 中药材溯源批次
INSERT INTO herb_batch (product_id, batch_no, herb_name, plant_base, harvest_date, test_report, quality_grade, trace_desc) VALUES
(11, 'YZ-BZ-20251001', '禹白芷', '方山镇白芷种植基地 A3 地块', '2025-10-01', 'HNZY-2025-10237', '一级', '2025年10月1日采收，当日清洗切片，45℃低温烘干，农残与二氧化硫检测合格。'),
(12, 'YZ-BZ-20250920', '禹白芷', '方山镇白芷种植基地 A1 地块', '2025-09-20', 'HNZY-2025-10118', '一级', '整条足干，含水率≤12%，符合《中国药典》2020版一部标准。'),
(13, 'YZ-LL-20250915', '禹州漏芦', '鸠山镇漏芦采收区', '2025-09-15', 'HNZY-2025-10096', '二级', '野生抚育采收，自然晾晒，无硫熏蒸。'),
(14, 'YZ-BFZ-20250908', '禹白附子', '禹州市中药材规范化炮制车间', '2025-09-08', 'HNZY-2025-10052', '一级', '按药典方法炮制，附炮制记录与质检报告。'),
(15, 'YZ-ZH-20251010', '组合装', '方山镇 + 鸠山镇', '2025-10-10', 'HNZY-2025-10288', '一级', '三味药材分别溯源，可凭批次号在平台查询检测报告。');

-- 轮播图
INSERT INTO banner (title, image, link, sort) VALUES
('神垕钧瓷 · 入窑一色出窑万彩', '/images/banner/junci.jpg', '/products?categoryId=1', 1),
('禹州粉条 · 国家地理标志产品', '/images/banner/fentiao.jpg', '/products?categoryId=2', 2),
('道地药材 · 批批送检可溯源', '/images/banner/yaocai.jpg', '/products?categoryId=3', 3);

-- 评价
INSERT INTO review (product_id, user_id, rating, content) VALUES
(1, 2, 5, '釉色比图片还好看，茶汤透亮，包装很稳。'),
(6, 2, 5, '老家味道，炖白菜粉条一次就吃完了。'),
(11, 2, 4, '药材很干爽，扫码能看到检测报告，放心。');


-- 在线客服消息表
CREATE TABLE IF NOT EXISTS service_message ( 
  id bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  user_id bigint NOT NULL COMMENT '提问用户ID',
  sender tinyint NOT NULL DEFAULT 0 COMMENT '0用户 1客服',
  content varchar(500) NOT NULL COMMENT '消息内容',
  is_read tinyint NOT NULL DEFAULT 0 COMMENT '0未读 1已读',
  create_time datetime NOT NULL COMMENT '发送时间',
  PRIMARY KEY (id),
  KEY idx_service_user (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='在线客服消息表';

