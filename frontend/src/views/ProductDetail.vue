<template>
  <div class="page" v-if="data">
    <el-breadcrumb separator="/" style="margin-bottom:14px">
      <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item :to="{ path: '/products', query: { categoryId: data.product.categoryId } }">商品列表</el-breadcrumb-item>
      <el-breadcrumb-item>{{ data.product.name }}</el-breadcrumb-item>
    </el-breadcrumb>

    <div class="card detail">
      <div class="gallery">
        <div class="main-cover"></div>
        <div class="thumbs">
          <div v-for="i in data.images" :key="i.id" class="thumb"></div>
        </div>
      </div>
      <div class="info">
        <h2>{{ data.product.name }}</h2>
        <p class="muted">{{ data.product.subtitle }}</p>
        <div class="price-box">
          <span class="price big">￥{{ data.product.price }}</span>
          <span class="muted" v-if="data.product.originalPrice">原价 ￥{{ data.product.originalPrice }}</span>
          <span class="muted">库存 {{ data.product.stock }} {{ data.product.unit }}　销量 {{ data.product.sales }}</span>
        </div>
        <p class="muted">产地：{{ data.product.origin }}</p>
        <div v-if="data.artisan" class="artisan">
          <b>匠人 / 合作社：</b>{{ data.artisan.name }}（{{ data.artisan.title }} · {{ data.artisan.region }}）
        </div>
        <div v-if="data.skus.length" class="skus">
          <b>规格：</b>
          <el-tag v-for="s in data.skus" :key="s.id" style="margin-right:8px">{{ s.skuName }} ￥{{ s.price }}</el-tag>
        </div>
        <div class="buy">
          <el-input-number v-model="quantity" :min="1" :max="Math.max(1, data.product.stock)" size="default" />
          <el-button type="warning" @click="addCart">加入购物车</el-button>
          <el-button type="primary" @click="buyNow">立即购买</el-button>
          <el-button @click="favorite">收藏</el-button>
        </div>
      </div>
    </div>

    <h3 class="section-title" v-if="data.herbBatches.length">药材溯源信息</h3>
    <el-table v-if="data.herbBatches.length" :data="data.herbBatches" border size="small">
      <el-table-column prop="batchNo" label="批次号" width="170" />
      <el-table-column prop="herbName" label="药材" width="110" />
      <el-table-column prop="plantBase" label="种植基地" />
      <el-table-column prop="harvestDate" label="采收日期" width="120" />
      <el-table-column prop="testReport" label="质检报告号" width="170" />
      <el-table-column prop="qualityGrade" label="等级" width="80" />
    </el-table>

    <h3 class="section-title">商品详情</h3>
    <div class="card"><p>{{ data.product.detail }}</p></div>

    <h3 class="section-title">用户评价（{{ data.reviews.length }}）</h3>
    <div v-if="!data.reviews.length" class="muted">暂无评价，期待你的第一条晒单。</div>
    <div v-for="r in data.reviews" :key="r.id" class="card review">
      <el-rate :model-value="r.rating" disabled />
      <p>{{ r.content }}</p>
      <span class="muted">{{ r.createTime }}</span>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const route = useRoute()
const router = useRouter()
const data = ref(null)
const quantity = ref(1)

async function load() {
  const res = await request.get('/products/' + route.params.id)
  data.value = res.data
}

async function addCart() {
  if (!localStorage.getItem('token')) return router.push('/login')
  await request.post('/cart', { productId: Number(route.params.id), quantity: quantity.value })
  ElMessage.success('已加入购物车')
}

async function buyNow() {
  if (!localStorage.getItem('token')) return router.push('/login')
  await request.post('/cart', { productId: Number(route.params.id), quantity: quantity.value })
  router.push('/cart')
}

async function favorite() {
  if (!localStorage.getItem('token')) return router.push('/login')
  await request.post('/favorites/' + route.params.id)
  ElMessage.success('已收藏')
}

onMounted(load)
</script>

<style scoped>
.detail { display: grid; grid-template-columns: 380px 1fr; gap: 24px; }
.main-cover { height: 300px; border-radius: 10px; background: linear-gradient(135deg, #cfd9df, #b8860b); }
.thumbs { display: flex; gap: 8px; margin-top: 10px; }
.thumb { width: 66px; height: 66px; border-radius: 6px; background: linear-gradient(135deg, #ddd, #aaa); }
.info h2 { margin: 0 0 6px; }
.price-box { display: flex; align-items: baseline; gap: 14px; background: #fdf6e9; padding: 12px; border-radius: 8px; margin: 14px 0; }
.big { font-size: 26px; }
.artisan, .skus { margin: 10px 0; font-size: 14px; }
.buy { display: flex; gap: 10px; margin-top: 22px; }
.review { margin-bottom: 12px; }
</style>
