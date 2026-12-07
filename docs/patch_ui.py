# -*- coding: utf-8 -*-
"""把商品封面从渐变色块换成实拍图，并清掉页面上的演示型小字。"""
import io
import os

ROOT = 'D:/JAVA/yuzhou-shop/frontend/src'

EDITS = [
    ('style.css',
     '.cover {\n  height: 170px; border-radius: 8px;\n  background: linear-gradient(135deg, #d9c7a3, #7c9aa8);\n}',
     '.cover {\n  height: 170px; width: 100%; display: block; border-radius: 8px;\n  object-fit: cover; background: #f2eee7;\n}'),
    ('views/Home.vue',
     '<div class="cover"></div>',
     '<img class="cover" :src="\'/images/\' + p.id + \'.jpg\'" alt="" />'),
    ('views/ProductList.vue',
     '<div class="cover"></div>',
     '<img class="cover" :src="\'/images/\' + p.id + \'.jpg\'" alt="" />'),
    ('views/ArtisanDetail.vue',
     '<div class="cover"></div>',
     '<img class="cover" :src="\'/images/\' + p.id + \'.jpg\'" alt="" />'),
    ('views/Favorites.vue',
     '<div class="cover" @click="$router.push(\'/product/\' + f.productId)"></div>',
     '<img class="cover" :src="\'/images/\' + f.productId + \'.jpg\'" @click="$router.push(\'/product/\' + f.productId)" alt="" />'),
    ('views/ProductDetail.vue',
     '<div class="main-cover"></div>',
     '<img class="main-cover" :src="\'/images/\' + data.product.id + \'.jpg\'" alt="" />'),
    ('views/ProductDetail.vue',
     '        <div class="thumbs">\n          <div v-for="i in data.images" :key="i.id" class="thumb"></div>\n        </div>\n',
     ''),
    ('views/ProductDetail.vue',
     '.main-cover { height: 300px; border-radius: 10px; background: linear-gradient(135deg, #cfd9df, #b8860b); }',
     '.main-cover { height: 300px; width: 100%; display: block; border-radius: 10px; object-fit: cover; background: #f2eee7; }'),
    ('views/Login.vue',
     '      <p class="muted">测试账号：admin / admin123　或　yuzhou_user / 123456</p>\n',
     ''),
    ('views/HerbTrace.vue',
     '      <p class="muted">输入包装上的批次号即可查询种植基地、采收日期与质检报告。示例：YZ-BZ-20251001</p>',
     '      <p class="muted">输入包装上的批次号，可查询种植基地、采收日期与质检报告</p>'),
    ('App.vue',
     '        <p class="muted">技术栈：Spring Boot 3.3.5 + MyBatis-Plus + MySQL 8.0 + Vue3 + ElementPlus</p>',
     '        <p>© 2026 钧都优品　禹州市特色产品展销平台</p>'),
    ('views/Home.vue',
     '      <el-col :span="8"><div class="card feature"><b>产地直连</b><p class="muted">神垕镇窑口、朱阁镇粉条合作社、方山镇药材基地直供</p></div></el-col>\n      <el-col :span="8"><div class="card feature"><b>批批可溯</b><p class="muted">中药材附批次号与质检报告，可查询种植与检测信息</p></div></el-col>\n      <el-col :span="8"><div class="card feature"><b>家乡味道</b><p class="muted">禹州本地发货，粉条、焖子、银梅口乐一站买齐</p></div></el-col>',
     '      <el-col :span="12"><div class="card feature"><b>产地直连</b><p class="muted">神垕镇窑口、朱阁镇粉条合作社、方山镇药材基地直供</p></div></el-col>\n      <el-col :span="12"><div class="card feature"><b>批批可溯</b><p class="muted">中药材附批次号与质检报告，可查询种植与检测信息</p></div></el-col>'),
]


def main():
    for rel, old, new in EDITS:
        path = os.path.join(ROOT, rel)
        with io.open(path, encoding='utf-8') as f:
            text = f.read()
        if old not in text:
            print('MISS', rel, old[:32].replace('\n', ' '))
            continue
        text = text.replace(old, new, 1)
        with io.open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
        print('ok', rel)


if __name__ == '__main__':
    main()
