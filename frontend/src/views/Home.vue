<template>
  <div class="page">
    <el-carousel height="260px" class="banner">
      <el-carousel-item v-for="b in banners" :key="b.id">
        <div class="banner-item">
          <h2>{{ b.title }}</h2>
          <p class="muted">神垕钧瓷 · 禹州粉条 · 道地药材，一城三味</p>
        </div>
      </el-carousel-item>
    </el-carousel>

    <div class="channels">
      <div v-for="c in categories" :key="c.id" class="channel card" @click="goCategory(c.id)">
        <div class="channel-icon">{{ iconOf(c.type) }}</div>
        <h3>{{ c.name }}</h3>
        <p class="muted">{{ descOf(c.type) }}</p>
      </div>
    </div>

    <h3 class="section-title">热销推荐</h3>
    <el-row :gutter="16">
      <el-col :span="6" v-for="p in products" :key="p.id">
        <div class="card product" @click="$router.push('/product/' + p.id)">
          <div class="cover"></div>
          <h4>{{ p.name }}</h4>
          <p class="muted">{{ p.subtitle }}</p>
          <div class="row">
            <span class="price">￥{{ p.price }}</span>
            <span class="muted">已售 {{ p.sales }}</span>
          </div>
        </div>
      </el-col>
    </el-row>

    <h3 class="section-title">为什么选择钧都优品</h3>
    <el-row :gutter="16">
      <el-col :span="8"><div class="card feature"><b>产地直连</b><p class="muted">神垕镇窑口、朱阁镇粉条合作社、方山镇药材基地直供</p></div></el-col>
      <el-col :span="8"><div class="card feature"><b>批批可溯</b><p class="muted">中药材附批次号与质检报告，可查询种植与检测信息</p></div></el-col>
      <el-col :span="8"><div class="card feature"><b>家乡味道</b><p class="muted">禹州本地发货，粉条、焖子、银梅口乐一站买齐</p></div></el-col>
    </el-row>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import request from '../api/request'

const router = useRouter()
const banners = ref([])
const categories = ref([])
const products = ref([])

const iconOf = (t) => (t === 'CRAFT' ? '瓷' : t === 'FOOD' ? '食' : '药')
const descOf = (t) => (t === 'CRAFT' ? '神垕钧瓷，入窑一色出窑万彩' : t === 'FOOD' ? '粉条、焖子、银梅口乐' : '禹白芷、禹州漏芦，批批送检')

function goCategory(id) {
  router.push({ path: '/products', query: { categoryId: id } })
}

onMounted(async () => {
  const [b, c, p] = await Promise.all([
    request.get('/banners'),
    request.get('/categories'),
    request.get('/products/recommend?limit=8')
  ])
  banners.value = b.data
  categories.value = c.data
  products.value = p.data
})
</script>

<style scoped>
.banner-item { height: 260px; border-radius: 12px; background: linear-gradient(120deg, #3d4a55, #b8860b); color: #fff; display: grid; place-content: center; text-align: center; }
.banner-item h2 { margin: 0 0 8px; font-size: 26px; }
.banner-item .muted { color: rgba(255,255,255,.8); }
.channels { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 18px; }
.channel { cursor: pointer; text-align: center; transition: .2s; }
.channel:hover { transform: translateY(-3px); }
.channel-icon { width: 44px; height: 44px; margin: 0 auto 8px; border-radius: 50%; background: #f3e9d2; color: #b8860b; display: grid; place-items: center; font-weight: 700; }
.channel h3 { margin: 6px 0; font-size: 16px; }
.product { margin-bottom: 16px; cursor: pointer; }
.product h4 { margin: 10px 0 4px; font-size: 14px; }
.row { display: flex; justify-content: space-between; align-items: center; }
.feature b { color: #b8860b; }
</style>
