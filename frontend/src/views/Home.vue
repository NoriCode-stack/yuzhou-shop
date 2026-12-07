<template>
  <div class="page">
    <el-carousel height="300px" class="banner">
      <el-carousel-item v-for="b in banners" :key="b.id">
        <div class="banner-item" @click="goBanner(b)">
          <div class="banner-text">
            <h2>{{ b.title }}</h2>
            <p>{{ subtitleOf(b.title) }}</p>
            <span class="banner-link">进入频道 ›</span>
          </div>
          <div class="banner-pic" :style="{ backgroundImage: 'url(' + b.image + ')' }"></div>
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
          <img class="cover" :src="'/images/' + p.id + '.jpg'" alt="" />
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
      <el-col :span="12"><div class="card feature"><b>产地直连</b><p class="muted">神垕镇窑口、朱阁镇粉条合作社、方山镇药材基地直供</p></div></el-col>
      <el-col :span="12"><div class="card feature"><b>批批可溯</b><p class="muted">中药材附批次号与质检报告，可查询种植与检测信息</p></div></el-col>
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

const subtitleOf = (t) => {
  if (t.includes('钧瓷')) return '神垕镇柴烧窑口，一窑一色，入窑一色出窑万彩'
  if (t.includes('粉条')) return '朱阁镇红薯淀粉，传统酸浆工艺，自然晾晒'
  return '方山镇 GAP 基地，批批送检，扫码可查种植与检测'
}

function goBanner(b) {
  if (b.link) router.push(b.link)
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
.banner { border-radius: 12px; overflow: hidden; }
.banner-item { height: 300px; display: flex; background: #2b2620; cursor: pointer; }
.banner-text { flex: 1; color: #fff; display: flex; flex-direction: column; justify-content: center; padding: 0 48px 0 56px; }
.banner-text h2 { margin: 0 0 10px; font-size: 29px; letter-spacing: 1px; }
.banner-text p { margin: 0; color: rgba(255,255,255,.82); font-size: 14px; line-height: 1.8; }
.banner-link { margin-top: 20px; font-size: 13px; color: #f0c469; }
.banner-pic { width: 44%; background-size: cover; background-position: center; }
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
