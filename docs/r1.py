# -*- coding: utf-8 -*-
"""报告第一部分：封面、摘要、目录、第1—3章。"""
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from helpers import (title, center_text, h1, h2, h3, p, abstract_block,
                     table, add_toc, page_number_footer, new_section, set_font, SONG, HEI, KAI)


def cover(doc):
    p0 = doc.add_paragraph()
    p0.paragraph_format.first_line_indent = Pt(0)
    p0.paragraph_format.space_before = Pt(24)
    center_text(doc, '《JAVA+WEB应用开发》课程设计Ⅲ（实习）报告', 14, HEI, after=36, bold=True)
    title(doc, '钧都优品·禹州特色产品', 22, HEI, space_before=12, space_after=6)
    title(doc, '交易平台的设计与实现', 22, HEI, space_before=0, space_after=24)
    center_text(doc, '——基于 Spring Boot 3 + Vue 3 的前后端分离实践', 12, KAI, after=60)

    info = [
        ('学　　院', '信息工程学院'),
        ('专　　业', '计算机科学与技术'),
        ('班　　级', '计科241-11班'),
        ('姓　　名', '姜苗苗'),
        ('学　　号', '【学号待填】'),
        ('指导教师', '刘尚旺'),
        ('完成日期', '2026 年 12 月 11 日'),
    ]
    for k, v in info:
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.first_line_indent = Pt(0)
        par.paragraph_format.space_after = Pt(10)
        r1 = par.add_run(k + '：')
        set_font(r1, HEI, 12)
        r2 = par.add_run(v)
        set_font(r2, SONG, 12)


def abstract(doc):
    title(doc, '摘　要', 14, HEI, space_before=0, space_after=12)
    abstract_block(doc, '摘　要：',
                   '针对县域特色产品线上销售渠道分散、产地信息难以追溯的问题，本设计以河南省许昌市禹州市的钧瓷、'
                   '农特产与道地药材三类特色产品为对象，设计并实现了一个前后端分离的特色产品交易平台“钧都优品”。'
                   '系统采用 Spring Boot 3.3.5 搭建四模块 Maven 工程（common、domain、service、web），以 MyBatis-Plus '
                   '完成数据访问、Druid 管理连接池、JWT 实现无状态登录鉴权、springdoc 生成在线接口文档；前端采用 '
                   'Vue 3 + Vite + Element Plus + Pinia + Axios，通过代理与后端联调。数据库共设计 15 张表，覆盖用户、'
                   '匠人、类目、商品、SKU、批次溯源、购物车、订单、支付、评价与收藏等实体；后端对外提供 27 个 RESTful '
                   '接口，前端实现 15 个页面，形成“浏览—加购—下单—支付—查询”的完整交易闭环。系统在本机完成部署与'
                   '实测：订单 YZ202612071116046862 成功入库，支付金额 47.80 元，商品库存与销量同步变更，接口文档'
                   '共采集到 27 个路径。结果表明，该方案能够以较低成本满足县域特色产品的展示、交易与溯源需求，'
                   '并为同类课程设计提供可复用的工程结构与部署流程。')

    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Pt(0)
    par.paragraph_format.space_before = Pt(6)
    r1 = par.add_run('关键词：')
    set_font(r1, HEI, 9, True)
    r2 = par.add_run('Spring Boot；Vue 3；前后端分离；特色产品交易平台；MyBatis-Plus')
    set_font(r2, '仿宋', 9)

    words = ('A Trading Platform for Yuzhou Characteristic Products Based on Spring Boot 3 and Vue 3')
    center_text(doc, words, 12, HEI, after=6, bold=True)
    abstract_block(doc, 'Abstract: ',
                   'To address the scattered online sales channels and the difficulty of tracing production origins for '
                   'county-level characteristic products, this project designs and implements a decoupled front-end and '
                   'back-end trading platform named Jundu Youpin, taking Jun porcelain, agricultural specialties and '
                   'geo-authentic medicinal herbs of Yuzhou City, Xuchang, Henan Province as its business objects. The '
                   'back end is built on Spring Boot 3.3.5 with a four-module Maven structure, MyBatis-Plus for data '
                   'access, Druid for connection pooling, JWT for stateless authentication and springdoc for online API '
                   'documentation. The front end uses Vue 3, Vite, Element Plus, Pinia and Axios. Fifteen tables and '
                   'twenty-seven RESTful interfaces support a complete trading loop from browsing and cart to ordering, '
                   'payment and enquiry. Local deployment and functional tests show that orders are persisted correctly, '
                   'stock and sales volume change synchronously, and the platform meets the requirements of display, '
                   'transaction and traceability for county-level specialty products.')
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Pt(0)
    r1 = par.add_run('Key words: ')
    set_font(r1, HEI, 9, True)
    r2 = par.add_run('Spring Boot; Vue 3; front-end and back-end separation; specialty product platform; MyBatis-Plus')
    set_font(r2, SONG, 9)


def toc(doc):
    doc.add_page_break()
    title(doc, '目　录', 14, HEI, space_before=0, space_after=12)
    add_toc(doc)


def chapter1(doc):
    h1(doc, '1　引言')
    h2(doc, '1.1　项目背景')
    p(doc, '禹州市位于河南省中部，是钧瓷的原产地，也是禹白芷、禹州粉条等农特产品与道地药材的传统产区。'
           '当地大量生产者仍以家庭作坊、合作社为主体，销售依赖线下批发与熟人渠道，产品缺少统一的线上展示窗口，'
           '产地、批次与质检信息也难以在交易环节同步给消费者。与此同时，县域电商平台多采用通用模板，'
           '难以承载“匠人—作品—批次”这类带有产地属性的业务关系。')
    p(doc, '本次《JAVA+WEB应用开发》课程设计Ⅲ以“家乡特色产品交易平台”为题，要求在 5 天、40 学时的集中实习中，'
           '完成从需求调研、原型设计、数据库设计、后端接口开发、前端页面开发到部署测试与答辩的完整流程。'
           '选择禹州作为业务对象，既能让系统设计贴合真实的产业场景，也便于在答辩中说明每一项功能背后的业务理由。')

    h2(doc, '1.2　建设目标')
    p(doc, '平台定位为“县域特色产品的线上展销与溯源工具”，服务三类角色：普通消费者、入驻匠人与平台管理员。'
           '围绕这一定位，确定四项建设目标：一是建立以类目为骨架的商品体系，把钧瓷、农特产、道地药材分频道呈现；'
           '二是打通购物车、订单、支付与库存扣减的交易链路，保证数据一致性；三是为药材类商品提供批次溯源查询，'
           '把产地信息转化为可验证的查询结果；四是形成规范的多模块工程结构与接口文档，使系统具备继续扩展的基础。')

    h2(doc, '1.3　报告组织')
    p(doc, '全文共七章。第 1 章说明项目背景与目标；第 2 章给出角色、功能与非功能需求；第 3 章阐述总体架构、'
           '模块划分、关键流程、数据库与接口设计；第 4 章说明开发环境与前后端实现要点，并记录实习过程中遇到的'
           '技术问题及解决办法；第 5 章给出功能、接口与性能测试结果；第 6 章给出部署与运行步骤；第 7 章总结'
           '完成情况与不足。附录列出全部接口与数据表清单。')


def chapter2(doc):
    h1(doc, '2　需求分析')
    h2(doc, '2.1　用户角色与权限')
    p(doc, '平台的角色划分依据“谁产生内容、谁完成交易、谁维护秩序”来确定。消费者是交易主体，关注浏览、比价、'
           '下单与售后；匠人是内容与商品的生产者，关注作品展示与溯源信息维护；管理员负责类目、商品与订单的日常'
           '维护。考虑到课程设计的规模，系统采用一张 sys_user 表存储账号，用 role 字段区分 ADMIN 与 USER，'
           '匠人信息独立建表并由管理员维护，避免权限模型过度复杂。各角色的功能边界如表 2-1 所示。')
    table(doc,
          ['角色', '核心诉求', '主要功能'],
          [['消费者（USER）', '买到放心的产地好物', '注册登录、浏览与搜索、加购、下单、支付、查看订单、地址管理、评价与收藏、药材溯源查询'],
           ['匠人（数据维护）', '展示作品与产地信息', '匠人档案展示（名称、称号、产区、简介）、其名下商品的聚合展示'],
           ['管理员（ADMIN）', '维护平台内容与秩序', '类目与商品维护、匠人与批次信息维护、订单查看、轮播与推荐位维护']],
          cap='表 2-1　角色与功能边界', widths=[3.2, 4.4, 8.4],
          align=['c', 'l', 'l'])

    h2(doc, '2.2　用户调研')
    p(doc, '为避免“按想象做功能”，在需求阶段设计了面向本地消费者与生产者的调研方案：以线上问卷与线下访谈相结合的'
           '方式，覆盖 18—45 岁的本地居民、在外务工的禹州籍人群以及钧瓷与药材经营户，计划回收有效样本不少于 15 份。'
           '问卷围绕购买渠道、决策依据、价格敏感度、溯源信任度与页面偏好五个维度设计，共 15 道题目，'
           '调研维度与题目设计如表 2-2 所示。')
    table(doc,
          ['维度', '调研问题示例', '对设计的指导'],
          [['购买渠道', '近一年是否在网上购买过家乡特产？常用平台是什么？', '确定以移动端优先的响应式页面为主'],
           ['决策依据', '购买钧瓷时最看重工艺、作者、价格还是证书？', '商品详情页突出匠人档案与工艺描述'],
           ['价格敏感', '单笔可接受的特产客单价区间是多少？', '设置满 99 元免运费，降低凑单门槛'],
           ['溯源信任', '是否愿意通过批次号查询药材产地与质检报告？', '独立设计药材溯源查询页'],
           ['页面偏好', '更习惯列表浏览还是频道分区浏览？', '首页按钧瓷、农特产、道地药材分频道']],
          cap='表 2-2　调研维度与题目设计', widths=[2.6, 8.0, 5.4],
          align=['c', 'l', 'l'],
          note='注：样本回收与统计结果在答辩前补入本节，问卷题目与统计口径以本表为准。')
    p(doc, '调研方案确定后，功能取舍遵循两条原则：被多数受访者反复提到的需求优先实现，例如“能不能查到是不是真的禹州货”；'
           '实现成本高于课程设计边界的需求暂缓，例如在线客服与真实支付渠道，改以模拟支付通道代替，'
           '既保证链路完整，又不引入第三方资质问题。')

    h2(doc, '2.3　功能需求')
    p(doc, '按业务发生的先后顺序，功能可归为展示、交易、账户与内容维护四组。展示组负责把商品“讲清楚”，'
           '包括首页频道、类目树、商品列表与详情、匠人馆与药材溯源；交易组负责把交易“走通”，'
           '包括购物车、确认订单、下单、支付与取消；账户组负责身份与个人数据，包括注册登录、个人中心、'
           '收货地址与收藏；内容维护组面向管理员，负责类目、商品、匠人与批次数据。功能清单见表 2-3。')
    table(doc,
          ['功能组', '功能点', '说明'],
          [['展示', '首页与频道', '轮播、推荐商品、三大频道入口'],
           ['展示', '商品列表与筛选', '按类目、关键词、价格区间分页查询'],
           ['展示', '商品详情', '主图、SKU、匠人档案、批次信息、评价列表'],
           ['展示', '匠人馆', '按 CRAFT/FOOD/HERB 分类展示匠人及其商品'],
           ['展示', '药材溯源', '按批次号查询种植基地、采收日期、质检报告'],
           ['交易', '购物车', '加购、改数量、删除、勾选结算'],
           ['交易', '确认订单', '选择地址、填写备注、计算运费与应付金额'],
           ['交易', '下单与支付', '生成订单号、扣减库存、写入支付记录、支持取消回滚'],
           ['账户', '注册登录', '账号密码注册，MD5 存储，登录签发 JWT'],
           ['账户', '个人中心', '资料查看、订单/地址/收藏入口'],
           ['账户', '地址与收藏', '地址增删改与默认地址切换，商品收藏'],
           ['维护', '后台数据维护', '类目、商品、匠人、批次、轮播数据维护']],
          cap='表 2-3　功能需求清单', widths=[2.2, 4.6, 9.2],
          align=['c', 'l', 'l'])

    h2(doc, '2.4　非功能需求')
    p(doc, '非功能需求决定系统“能不能用得住”。结合实习计划的量化指标，确定性能、安全、可维护性与兼容性四类要求，'
           '见表 2-4。其中响应时间与并发指标在测试章节以实测数据核对，代码规范以阿里巴巴 Java 开发手册为基准。')
    table(doc,
          ['类别', '指标要求', '落实方式'],
          [['性能', '常规接口响应 90% 低于 800 ms', '分页查询、必要字段索引、连接池复用'],
           ['并发', '支持 200 并发、错误率低于 1%', '无状态 JWT、连接池上限与超时配置'],
           ['安全', '密码不可明文存储，接口需鉴权', 'MD5 加盐存储、Bearer Token 拦截、参数校验'],
           ['可维护', '分层清晰、模块之间依赖单向', 'common→domain→service→web 四模块'],
           ['兼容', '主流浏览器可正常访问', 'Vite 构建、Element Plus 组件、响应式布局']],
          cap='表 2-4　非功能需求', widths=[2.2, 7.0, 6.8],
          align=['c', 'l', 'l'])

    h2(doc, '2.5　用例分析')
    p(doc, '以“消费者完成一次购买”为主用例，参与者为消费者，前置条件是已注册并登录、购物车中有商品，'
           '基本流程为：进入购物车→确认商品与数量→进入确认订单页→选择收货地址→提交订单→完成支付→查看订单状态。'
           '异常流程包括未登录访问受保护页面（跳转登录）、库存不足（提示并阻止下单）、重复支付（校验订单状态）。'
           '主用例的规约见表 2-5。')
    table(doc,
          ['项目', '内容'],
          [['用例名称', '购买特色产品'],
           ['参与者', '消费者（USER）'],
           ['前置条件', '账号已登录，购物车存在已勾选商品，账号下至少一条收货地址'],
           ['基本流程', '购物车确认→确认订单→选择地址→提交订单（扣库存）→支付（写支付记录）→订单状态变为待发货'],
           ['异常流程', '未登录跳转登录页；库存不足返回业务异常；非待付款订单不允许支付或取消'],
           ['后置条件', 'orders、order_item、payment 三表数据一致，商品库存减少、销量增加']],
          cap='表 2-5　“购买特色产品”用例规约', widths=[3.0, 13.0],
          align=['c', 'l'])


def chapter3(doc):
    h1(doc, '3　系统设计')
    h2(doc, '3.1　总体架构')
    p(doc, '系统采用前后端分离架构。前端为 Vue 3 单页应用，开发期由 Vite 提供 5173 端口服务，'
           '通过代理把 /api 前缀请求转发到后端 9090 端口，从而规避浏览器跨域限制；生产环境可将构建产物交由 '
           'Nginx 托管。后端为 Spring Boot 应用，按职责拆分为四个 Maven 模块，依赖方向单向向下，'
           '上层可依赖下层，下层不感知上层，避免循环依赖。分层职责见表 3-1。')
    table(doc,
          ['模块', '职责', '关键内容'],
          [['yuzhou-common', '通用能力', '统一返回体 R、返回码枚举、业务异常与全局异常处理、JWT 工具类'],
           ['yuzhou-domain', '数据模型', '15 个实体类与 15 个 Mapper 接口，仅依赖 MyBatis-Plus'],
           ['yuzhou-service', '业务逻辑', '6 个服务接口及实现、7 个请求 DTO、事务与业务校验'],
           ['yuzhou-web', '接口层', '启动类、跨域与文档配置、11 个控制器、统一鉴权基类']],
          cap='表 3-1　模块划分与职责', widths=[3.4, 3.0, 9.6],
          align=['c', 'c', 'l'])
    p(doc, '一次请求的流转路径为：浏览器发起 /api/products?pageSize=3 → Vite 代理转发至 9090 → '
           'ProductController 接收并调用 ProductService → Service 通过 Mapper 访问 MySQL → 结果封装为 R 对象 → '
           '全局异常处理器兜底异常 → 前端 Axios 拦截器判断 code 是否为 200。这条路径把“参数校验、业务规则、'
           '数据访问、统一返回”四种关注点分隔在不同层，后续增加功能时只需在对应层扩展。')

    h2(doc, '3.2　功能模块设计')
    p(doc, '按第 2 章的功能清单，将系统划分为六个业务模块：认证模块、商品模块、交易模块、账户模块、内容模块与'
           '溯源模块。模块之间通过服务接口调用，不直接访问对方的 Mapper。模块与接口的对应关系见表 3-2。')
    table(doc,
          ['模块', '核心类', '对外接口前缀'],
          [['认证', 'AuthController / UserServiceImpl / JwtUtil', '/api/auth'],
           ['商品', 'ProductController / ProductServiceImpl', '/api/products、/api/categories'],
           ['交易', 'CartController、OrderController', '/api/cart、/api/orders'],
           ['账户', 'AddressController、InteractionController', '/api/addresses、/api/favorites、/api/reviews'],
           ['内容', 'ArtisanController、BannerController', '/api/artisans、/api/banners'],
           ['溯源', 'HerbController', '/api/herb']],
          cap='表 3-2　业务模块与接口对应关系', widths=[2.4, 8.6, 5.0],
          align=['c', 'l', 'l'])

    h2(doc, '3.3　关键业务流程')
    p(doc, '下单是系统中状态变化最多的流程，涉及购物车、订单、订单明细、商品与支付五张表。设计时将整个流程放在'
           '一个事务中执行，任一步骤失败即整体回滚，避免出现“订单已建、库存未扣”的脏数据。具体步骤如下。')
    p(doc, '第一步，校验登录状态并从 Token 中解析用户编号；第二步，读取该用户购物车中处于勾选状态的商品，'
           '若为空则抛出业务异常；第三步，按商品编号查询实时价格与库存，逐项校验库存是否充足；'
           '第四步，计算商品总额，满 99 元免运费，否则计 8 元运费，得出应付金额；第五步，生成订单号'
           '（YZ + 年月日时分秒 + 4 位随机数），写入 orders 与 order_item；第六步，扣减商品库存并增加销量；'
           '第七步，清空已结算的购物车项。支付环节单独处理：校验订单处于待付款状态后写入 payment 记录'
           '（通道记为 MOCK），并把订单状态更新为待发货；取消环节则反向回补库存。')
    p(doc, '药材溯源流程相对简单，但对数据准确性要求更高：用户在溯源页输入包装上的批次号，前端调用 '
           '/api/herb/batch/{batchNo}，后端按批次号精确匹配 herb_batch 表，返回种植基地、采收日期、质检报告号、'
           '质量等级与溯源说明五个字段。由于批次号是业务主键而非自增主键，查询时对该列建立唯一索引，'
           '既能加速匹配，也能防止重复录入。')

    h2(doc, '3.4　数据库设计')
    p(doc, '数据库采用 MySQL 8.0，字符集 utf8mb4，共设计 15 张表。表结构遵循三条约定：主键统一为自增 bigint；'
           '金额统一使用 decimal(10,2)，避免浮点误差；所有表包含 create_time，需要软删除的表增加 deleted 标记。'
           '表清单见表 3-3。')
    table(doc,
          ['序号', '表名', '说明', '关键字段'],
          [['1', 'sys_user', '用户表', 'username、password、role、phone'],
           ['2', 'sys_address', '收货地址', 'user_id、receiver、is_default'],
           ['3', 'artisan', '匠人档案', 'name、type、title、region'],
           ['4', 'category', '商品类目', 'parent_id、name、sort'],
           ['5', 'product', '商品主表', 'category_id、artisan_id、price、stock、sales'],
           ['6', 'product_sku', '商品规格', 'product_id、spec、price、stock'],
           ['7', 'product_image', '商品图片', 'product_id、url、sort'],
           ['8', 'herb_batch', '药材批次', 'batch_no、plant_base、harvest_date、test_report'],
           ['9', 'cart_item', '购物车', 'user_id、product_id、quantity、checked'],
           ['10', 'orders', '订单主表', 'order_no、user_id、pay_amount、status'],
           ['11', 'order_item', '订单明细', 'order_id、product_id、quantity、subtotal'],
           ['12', 'payment', '支付记录', 'order_id、channel、amount、pay_time'],
           ['13', 'review', '商品评价', 'product_id、user_id、rating、content'],
           ['14', 'favorite', '收藏', 'user_id、product_id'],
           ['15', 'banner', '轮播位', 'title、image_url、link、sort']],
          cap='表 3-3　数据表清单', widths=[1.4, 3.6, 2.6, 8.4],
          align=['c', 'l', 'l', 'l'],
          note='注：完整建表语句见项目 sql/yuzhou_shop.sql，共 292 行，含建库、建表与初始化数据。')
    p(doc, '订单主表是交易链路的核心，其字段设计直接决定后续统计与状态流转的可行性。订单号单独建唯一索引，'
           '既作为对外展示的业务编号，也作为支付与物流环节的关联键；status 采用整型枚举（0 待付款、1 待发货、'
           '2 待收货、3 已完成、4 已取消），避免中文状态在多处硬编码；金额字段拆分为商品总额、运费与应付金额三项，'
           '便于对账时定位差异来源。订单主表的主要字段见表 3-4。')
    table(doc,
          ['字段', '类型', '说明'],
          [['id', 'bigint', '主键，自增'],
           ['order_no', 'varchar(32)', '订单号，唯一索引'],
           ['user_id', 'bigint', '下单用户'],
           ['total_amount', 'decimal(10,2)', '商品总额'],
           ['freight', 'decimal(10,2)', '运费，满 99 元为 0'],
           ['pay_amount', 'decimal(10,2)', '应付金额'],
           ['status', 'tinyint', '0 待付款 / 1 待发货 / 2 待收货 / 3 已完成 / 4 已取消'],
           ['receiver、phone、address', 'varchar', '下单时快照的收货信息'],
           ['pay_time', 'datetime', '支付时间'],
           ['create_time', 'datetime', '创建时间']],
          cap='表 3-4　orders 表主要字段', widths=[4.6, 3.4, 8.0],
          align=['c', 'c', 'l'])
    p(doc, '收货信息采用“快照”方式冗余存储在订单表中，而不是仅保留地址编号。这样即使用户后续修改或删除地址，'
           '历史订单展示的仍是下单当时的收货信息，符合交易凭证应保持不变的业务要求。')

    h2(doc, '3.5　接口设计')
    p(doc, '接口遵循 RESTful 风格，以资源为中心组织 URL，用 HTTP 方法表达动作：GET 查询、POST 新增、'
           'PUT 修改、DELETE 删除。所有接口统一返回 R 对象，包含 code、msg、data、timestamp 四个字段，'
           '前端只需判断 code 是否为 200。需要登录的接口在请求头携带 Authorization: Bearer {token}，'
           '由控制器基类统一解析用户编号，解析失败直接返回 401。')
    p(doc, '系统共设计 27 个接口，分为认证、商品、类目、匠人、溯源、轮播、购物车、订单、地址、互动十组，'
           '分组统计见表 3-5，完整清单见附录 A。接口文档由 springdoc 依据注解自动生成，'
           '可通过 /swagger-ui.html 在线调试，也可通过 /v3/api-docs 获取 OpenAPI 描述文件。')
    table(doc,
          ['接口分组', '数量', '典型接口'],
          [['认证', '4', 'POST /api/auth/login、GET /api/auth/me'],
           ['商品', '4', 'GET /api/products、GET /api/products/{id}'],
           ['类目', '2', 'GET /api/categories、GET /api/categories/{parentId}/children'],
           ['匠人', '2', 'GET /api/artisans、GET /api/artisans/{id}'],
           ['溯源', '2', 'GET /api/herb/batch/{batchNo}'],
           ['轮播', '1', 'GET /api/banners'],
           ['购物车', '2', 'POST /api/cart、PUT /api/cart/{id}'],
           ['订单', '4', 'POST /api/orders、POST /api/orders/{id}/pay'],
           ['地址', '3', 'GET /api/addresses、PUT /api/addresses/{id}/default'],
           ['互动', '3', 'POST /api/reviews、POST /api/favorites']],
          cap='表 3-5　接口分组统计（合计 27 个）', widths=[3.0, 2.6, 10.4],
          align=['c', 'c', 'l'])
