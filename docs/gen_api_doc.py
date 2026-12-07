# -*- coding: utf-8 -*-
"""由 OpenAPI 描述文件生成 Markdown 接口文档。"""
import json

SRC = 'D:/JAVA/yuzhou-shop/docs/swagger.json'
OUT = 'D:/JAVA/yuzhou-shop/docs/接口文档.md'

GROUP = [
    ('认证', '/api/auth'),
    ('商品', '/api/products'),
    ('类目', '/api/categories'),
    ('匠人', '/api/artisans'),
    ('溯源', '/api/herb'),
    ('轮播', '/api/banners'),
    ('购物车', '/api/cart'),
    ('订单', '/api/orders'),
    ('地址', '/api/addresses'),
    ('互动', '/api/favorites'),
    ('互动', '/api/reviews'),
]


def group_of(path):
    best = '其他'
    best_len = 0
    for name, prefix in GROUP:
        if path.startswith(prefix) and len(prefix) > best_len:
            best, best_len = name, len(prefix)
    return best


def main():
    with open(SRC, encoding='utf-8') as f:
        spec = json.load(f)

    lines = ['# 钧都优品·禹州特色产品交易平台 接口文档', '',
             '后端服务地址：`http://localhost:9090`，在线调试入口：`/swagger-ui.html`。',
             '所有接口返回统一结构：`{code, msg, data, timestamp}`，`code=200` 表示业务成功。',
             '需要登录的接口在请求头携带 `Authorization: Bearer {token}`。', '',
             '共 %d 个接口路径。' % len(spec['paths']), '']

    order = ['认证', '商品', '类目', '匠人', '溯源', '轮播', '购物车', '订单', '地址', '互动', '其他']
    buckets = {k: [] for k in order}
    for path, item in spec['paths'].items():
        buckets[group_of(path)].append((path, item))

    for name in order:
        if not buckets[name]:
            continue
        lines.append('## ' + name)
        lines.append('')
        lines.append('| 方法 | 路径 | 说明 |')
        lines.append('| --- | --- | --- |')
        for path, item in sorted(buckets[name]):
            for method, op in item.items():
                if method not in ('get', 'post', 'put', 'delete', 'patch'):
                    continue
                summary = op.get('summary') or op.get('description') or ''
                lines.append('| %s | `%s` | %s |' % (method.upper(), path, summary))
        lines.append('')

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print('saved', OUT, len(spec['paths']))


if __name__ == '__main__':
    main()
