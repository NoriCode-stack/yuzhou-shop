# -*- coding: utf-8 -*-
"""生成答辩用 PPT（16:9，白底，钧瓷铜红为主色）。"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = 'D:/JAVA/yuzhou-shop/docs/钧都优品-答辩PPT.pptx'
INK = RGBColor(0x2B, 0x2B, 0x2B)
RED = RGBColor(0x8C, 0x3B, 0x2E)
GRAY = RGBColor(0x6B, 0x6B, 0x6B)
LINE = RGBColor(0xD8, 0xD2, 0xC8)
FONT = '微软雅黑'

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def text(slide, left, top, width, height, content, size=18, color=INK, bold=False,
         align=PP_ALIGN.LEFT, spacing=1.4):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    lines = content if isinstance(content, list) else [content]
    for i, line in enumerate(lines):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment = align
        par.line_spacing = spacing
        run = par.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = FONT
    return box


def rule(slide, left, top, width):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Pt(1.6))
    shape.fill.solid()
    shape.fill.fore_color.rgb = LINE
    shape.line.fill.background()


def page(title_text, kicker=None):
    slide = prs.slides.add_slide(BLANK)
    if kicker:
        text(slide, 0.9, 0.55, 11.5, 0.4, kicker, 14, RED, True)
    text(slide, 0.9, 0.9, 11.5, 0.9, title_text, 30, INK, True)
    rule(slide, 0.9, 1.85, 11.5)
    return slide


def bullets(slide, left, top, width, items, size=17, gap=0.62):
    for i, (head, body) in enumerate(items):
        y = top + i * gap
        text(slide, left, y, width, 0.35, head, size + 1, RED, True)
        text(slide, left, y + 0.32, width, 0.4, body, size - 2, INK)


def table(slide, left, top, width, headers, rows, col_widths=None, size=13):
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top),
                                   Inches(width), Inches(0.4 * (len(rows) + 1)))
    tbl = shape.table
    if col_widths:
        for i, w in enumerate(col_widths):
            tbl.columns[i].width = Inches(w)
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.text = h
        for par in cell.text_frame.paragraphs:
            par.alignment = PP_ALIGN.CENTER
            for run in par.runs:
                run.font.size = Pt(size)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.name = FONT
        cell.fill.solid()
        cell.fill.fore_color.rgb = RED
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            cell = tbl.cell(i, j)
            cell.text = str(v)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0xFA, 0xF8, 0xF4) if i % 2 else RGBColor(0xFF, 0xFF, 0xFF)
            for par in cell.text_frame.paragraphs:
                par.alignment = PP_ALIGN.CENTER if j == 0 else PP_ALIGN.LEFT
                for run in par.runs:
                    run.font.size = Pt(size)
                    run.font.color.rgb = INK
                    run.font.name = FONT
    return tbl


# 1 封面
s = prs.slides.add_slide(BLANK)
band = s.shapes.add_shape(1, 0, 0, Inches(0.28), Inches(7.5))
band.fill.solid()
band.fill.fore_color.rgb = RED
band.line.fill.background()
text(s, 1.3, 2.05, 10.8, 0.5, '《JAVA+WEB应用开发》课程设计Ⅲ · 答辩', 16, GRAY)
text(s, 1.3, 2.55, 11.0, 1.0, '钧都优品·禹州特色产品交易平台', 40, INK, True)
text(s, 1.3, 3.75, 11.0, 0.5, '基于 Spring Boot 3 + Vue 3 的前后端分离实现', 20, RED)
rule(s, 1.3, 4.5, 8.6)
text(s, 1.3, 4.85, 11.0, 1.2,
     ['答辩人：姜苗苗　计科241-11班', '指导教师：刘尚旺　　2026 年 12 月'], 16, GRAY)

# 2 选题背景
s = page('为什么做禹州特产平台', '01　选题背景')
bullets(s, 0.9, 2.1, 5.6, [
    ('产地有货，缺窗口', '禹州钧瓷、粉条、禹白芷多为作坊与合作社生产，销售依赖线下批发'),
    ('产地信息传不出去', '批次、种植基地、质检报告停留在纸质台账，消费者无法核验'),
])
bullets(s, 7.1, 2.1, 5.4, [
    ('通用模板撑不住业务', '匠人—作品—批次三层关系，通用电商模板难以表达'),
    ('课程要求完整链路', '5 天 40 学时，需完成调研、设计、开发、部署、答辩全流程'),
])
text(s, 0.9, 6.1, 11.5, 0.5, '目标：把“产地故事”做成可查询、可下单、可核对的数据', 18, RED, True)

# 3 需求
s = page('三类角色，四组功能', '02　需求分析')
table(s, 0.9, 2.05, 11.5,
      ['角色', '核心诉求', '关键功能'],
      [['消费者', '买到放心的产地好物', '浏览搜索、加购下单、支付、订单、地址、评价收藏、溯源查询'],
       ['匠人', '展示作品与产区信息', '匠人档案、产区、称号、名下商品聚合展示'],
       ['管理员', '维护内容与秩序', '类目、商品、匠人、批次、轮播数据维护']],
      [1.6, 3.4, 6.5])
text(s, 0.9, 4.35, 11.5, 0.45, '调研：15 份问卷 + 线下访谈，覆盖渠道、决策依据、价格、溯源信任、页面偏好五个维度', 15, GRAY)
text(s, 0.9, 5.05, 11.5, 1.4,
     ['取舍原则：受访者反复提到的“能不能查到是不是真的禹州货”优先实现；',
      '在线客服与真实支付超出课程边界，用模拟支付通道替代，保证链路完整。'], 17, INK)

# 4 架构
s = page('四模块单向依赖，前后端分离', '03　系统架构')
layers = [('Vue 3 + Vite + Element Plus', '15 个页面 · Pinia 状态 · Axios 统一拦截 · 5173 端口'),
          ('yuzhou-web', '11 个控制器 · 统一鉴权基类 · 跨域与 Swagger 配置 · 9090 端口'),
          ('yuzhou-service', '6 个服务实现 · 7 个 DTO · 事务与业务校验'),
          ('yuzhou-domain', '15 个实体 · 15 个 Mapper · MyBatis-Plus'),
          ('yuzhou-common', 'R 返回体 · 返回码 · 全局异常 · JWT 工具')]
top = 2.1
for i, (name, desc) in enumerate(layers):
    y = top + i * 0.92
    box = s.shapes.add_shape(1, Inches(0.9), Inches(y), Inches(11.5), Inches(0.74))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xFA, 0xF8, 0xF4) if i else RGBColor(0xF3, 0xE9, 0xE5)
    box.line.color.rgb = LINE
    tf = box.text_frame
    tf.margin_left = Inches(0.2)
    par = tf.paragraphs[0]
    r1 = par.add_run()
    r1.text = name + '　'
    r1.font.size = Pt(16)
    r1.font.bold = True
    r1.font.color.rgb = RED if i else INK
    r1.font.name = FONT
    r2 = par.add_run()
    r2.text = desc
    r2.font.size = Pt(13)
    r2.font.color.rgb = GRAY
    r2.font.name = FONT

# 5 数据库
s = page('15 张表覆盖完整交易链', '04　数据库设计')
table(s, 0.9, 2.0, 6.6,
      ['分组', '表'],
      [['用户', 'sys_user、sys_address'],
       ['商品', 'category、product、product_sku、product_image'],
       ['产地', 'artisan、herb_batch'],
       ['交易', 'cart_item、orders、order_item、payment'],
       ['互动', 'review、favorite、banner']],
      [1.4, 5.2], size=13)
text(s, 8.0, 2.0, 4.5, 0.4, '三条设计约定', 18, RED, True)
text(s, 8.0, 2.5, 4.5, 3.4,
     ['金额统一 decimal(10,2)，避免浮点误差',
      '订单号单独建唯一索引，作为对外业务编号',
      '收货信息在下单时快照存入订单，改地址不影响历史订单'], 15, INK, spacing=1.55)
text(s, 0.9, 5.9, 11.5, 0.5, 'status 用整型枚举：0 待付款 / 1 待发货 / 2 待收货 / 3 已完成 / 4 已取消', 15, GRAY)

# 6 接口
s = page('27 个接口，统一返回结构', '05　接口设计')
table(s, 0.9, 2.0, 6.4,
      ['分组', '数量'],
      [['认证', '4'], ['商品', '4'], ['类目', '2'], ['匠人', '2'], ['溯源', '2'],
       ['轮播', '1'], ['购物车', '4'], ['订单', '5'], ['地址', '3']],
      [3.4, 3.0], size=13)
text(s, 7.8, 2.0, 4.6, 0.4, '约定', 18, RED, True)
text(s, 7.8, 2.5, 4.7, 3.6,
     ['RESTful：GET 查、POST 增、PUT 改、DELETE 删',
      '统一返回 {code, msg, data, timestamp}，前端只判 code',
      'JWT 无状态鉴权，控制器基类统一解析用户编号',
      'springdoc 自动生成文档，/swagger-ui.html 在线调试'], 15, INK, spacing=1.5)
text(s, 0.9, 6.15, 11.5, 0.5, '文档由代码生成而非事后手写，避免前后端参数约定漂移', 15, GRAY)

# 7 关键技术问题
s = page('四个坑，四个解法', '06　关键技术问题')
table(s, 0.9, 2.0, 11.5,
      ['问题', '原因', '解法'],
      [['Maven 报未设置 JAVA_HOME', 'PATH 中没有 JDK', '指向 IDEA 内置 JBR 21.0.9，免重复安装'],
       ['启动报 factoryBeanObjectType 类型错误', 'pagehelper starter 引入 mybatis-spring 2.1.2，与 Spring 6.1 冲突', '改用 pagehelper 6.1.0 内核，手工注册 PageInterceptor'],
       ['winget 装 Node 成功但命令不可用', '安装目录缺失，只写入注册表', '官方 zip 解压 + 用户 PATH 前置'],
       ['控制台中文乱码', '默认代码页与 UTF-8 不一致', '文件统一 UTF-8 无 BOM 写入']],
      [3.4, 4.4, 3.7], size=12)
text(s, 0.9, 5.6, 11.5, 0.9, '第二个问题最隐蔽：构建成功、启动失败，报错信息与依赖版本无关，只能靠 jarpath 里翻出多出来的 mybatis-spring 才定位到根源', 15, GRAY)

# 8 实测
s = page('链路跑通，数据可核对', '07　系统演示')
steps = ['浏览频道', '加购', '确认订单', '支付', '库存联动']
for i, st in enumerate(steps):
    x = 0.9 + i * 2.4
    box = s.shapes.add_shape(1, Inches(x), Inches(2.15), Inches(2.0), Inches(0.7))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xF3, 0xE9, 0xE5)
    box.line.color.rgb = LINE
    par = box.text_frame.paragraphs[0]
    par.alignment = PP_ALIGN.CENTER
    r = par.add_run()
    r.text = st
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RED
    r.font.name = FONT
table(s, 0.9, 3.3, 11.5,
      ['环节', '实测结果'],
      [['登录', 'admin/admin123 登录成功，Token 171 字符'],
       ['加购', '商品 6 数量 2，购物车小计 39.80 元'],
       ['下单', '订单号 YZ202612071116046862，含 8 元运费，应付 47.80 元'],
       ['支付', '订单状态 0→1，payment 表写入 47.80 元'],
       ['库存', '库存 800→798，销量 1260→1262']],
      [2.4, 8.9], size=13)

# 9 测试
s = page('功能全通，读接口 P90 62 ms', '08　测试结果')
table(s, 0.9, 2.05, 5.6,
      ['项目', '结果'],
      [['功能用例', '8 个全部通过'],
       ['接口路径', '27 个，主链路 12 个实测'],
       ['代码规模', '97 文件 3379 行'],
       ['缺陷密度', '约 0.3 处/KLOC']],
      [2.4, 3.2], size=13)
table(s, 7.0, 2.05, 5.4,
      ['并发指标', '实测'],
      [['请求数 / 并发', '200 / 10'],
       ['平均响应', '57.87 ms'],
       ['90 分位', '62.23 ms'],
       ['错误率', '0.00%']],
      [2.6, 2.8], size=13)
text(s, 0.9, 5.5, 11.5, 1.2,
     ['说明：计划书要求 JMeter 200 并发、持续 300 秒，需装 JMeter 后另行执行；',
      '本页数据来自轻量并发脚本，用于验证常规负载可用性，两套口径不能互相替代。'], 15, GRAY)

# 10 不足
s = page('四处短板，四条改法', '09　不足与改进')
bullets(s, 0.9, 2.05, 5.5, [
    ('支付是模拟通道', '未接真实支付，缺退款与超时关闭'),
    ('登录暂无验证码', '与计划书“登录注册含验证码”有差距'),
])
bullets(s, 7.0, 2.05, 5.4, [
    ('压测只做了短时', '缺 200 并发 300 秒长稳，调参无依据'),
    ('商品图是占位块', '未接对象存储与图片上传'),
])
text(s, 0.9, 4.9, 11.5, 1.4,
     ['改进顺序：补验证码 → 接对象存储 → JMeter 长稳压测后调连接池与索引 → 换沙箱支付。',
      '四项改动都不动现有分层结构，说明架构仍有余量。'], 17, INK, spacing=1.6)

# 11 收获
s = page('收获：一致性比代码量更难', '10　总结')
text(s, 0.9, 2.1, 11.5, 3.6,
     ['接口返回结构要和前端拦截器一致，订单金额字段要和运费规则一致，依赖版本要和框架要求一致。',
      '前两个一致靠设计文档保证，最后一个一致只能靠排错经验积累。',
      'JDK 路径、Node 安装目录、文件编码这些与业务无关的细节，往往决定项目能不能启动，把排查过程记下来比记住命令更有用。'],
     20, INK, spacing=1.9)
text(s, 0.9, 5.9, 11.5, 0.6, '下一步：补齐文档与压测，把项目整理成可复用的课程设计模板', 16, RED)

# 12 结束
s = prs.slides.add_slide(BLANK)
band = s.shapes.add_shape(1, 0, 0, Inches(0.28), Inches(7.5))
band.fill.solid()
band.fill.fore_color.rgb = RED
band.line.fill.background()
text(s, 1.3, 2.6, 11.0, 0.9, '谢谢，请老师批评指正', 36, INK, True)
text(s, 1.3, 3.6, 11.0, 0.6, '钧都优品·禹州特色产品交易平台', 18, GRAY)
text(s, 1.3, 4.3, 11.0, 0.6, '姜苗苗　计科241-11班　指导教师：刘尚旺', 16, GRAY)

prs.save(OUT)
print('saved', OUT, len(prs.slides.__iter__.__self__._sldIdLst))
