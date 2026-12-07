<template>
  <div class="page" v-if="data">
    <el-breadcrumb separator="/" style="margin-bottom:14px">
      <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item :to="{ path: '/products', query: { categoryId: data.product.categoryId } }">商品列表</el-breadcrumb-item>
      <el-breadcrumb-item>{{ data.product.name }}</el-breadcrumb-item>
    </el-breadcrumb>

    <div class="card detail">
      <div class="gallery">
        <img class="main-cover" :src="'/images/' + data.product.id + '.jpg'" alt="" />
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

    <h3 class="section-title">商品参数</h3>
    <el-descriptions :column="3" border>
      <el-descriptions-item label="商品编号">{{ productNo }}</el-descriptions-item>
      <el-descriptions-item label="品类">{{ categoryName }}</el-descriptions-item>
      <el-descriptions-item label="产地">{{ data.product.origin }}</el-descriptions-item>
      <el-descriptions-item label="计价单位">{{ data.product.unit }}</el-descriptions-item>
      <el-descriptions-item label="当前库存">{{ data.product.stock }}</el-descriptions-item>
      <el-descriptions-item label="上架时间">{{ (data.product.createTime || '').slice(0, 10) }}</el-descriptions-item>
      <el-descriptions-item label="匠人 / 合作社">{{ data.artisan ? data.artisan.name : '平台自营' }}</el-descriptions-item>
      <el-descriptions-item label="是否可溯源">{{ data.product.isHerb === 1 ? '可溯源，见批次信息' : '不涉及' }}</el-descriptions-item>
      <el-descriptions-item label="发货地">河南省许昌市禹州市</el-descriptions-item>
    </el-descriptions>

    <h3 class="section-title">购买须知</h3>
    <el-row :gutter="16">
      <el-col :span="8"><div class="card note"><b>产地直发</b><p class="muted">神垕镇、朱阁镇、方山镇三地仓库就近发出，下单后 48 小时内出库。</p></div></el-col>
      <el-col :span="8"><div class="card note"><b>陶瓷包装</b><p class="muted">钧瓷类商品使用气泡膜加蜂窝纸箱，运输破损可凭开箱视频补发。</p></div></el-col>
      <el-col :span="8"><div class="card note"><b>批次可查</b><p class="muted">药材类商品附批次号，可在“药材溯源”页核对基地与质检报告。</p></div></el-col>
    </el-row>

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
import { computed, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const route = useRoute()
const router = useRouter()
const data = ref(null)
const quantity = ref(1)

const categoryNames = {
  11: '钧瓷茶器', 12: '钧瓷摆件', 13: '钧瓷餐具',
  21: '禹州粉条', 22: '禹州焖子', 23: '银梅口乐', 24: '禹州杂炣',
  31: '禹白芷', 32: '禹州漏芦', 33: '禹白附子'
}
const categoryName = computed(() => categoryNames[data.value?.product?.categoryId] || '禹州特产')
const productNo = computed(() => 'YZ-' + String(data.value?.product?.id || '').padStart(3, '0'))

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
.main-cover { height: 300px; width: 100%; display: block; border-radius: 10px; object-fit: cover; background: #f2eee7; }
.thumbs { display: flex; gap: 8px; margin-top: 10px; }
.thumb { width: 66px; height: 66px; border-radius: 6px; background: linear-gradient(135deg, #ddd, #aaa); }
.info h2 { margin: 0 0 6px; }
.price-box { display: flex; align-items: baseline; gap: 14px; background: #fdf6e9; padding: 12px; border-radius: 8px; margin: 14px 0; }
.big { font-size: 26px; }
.artisan, .skus { margin: 10px 0; font-size: 14px; }
.buy { display: flex; gap: 10px; margin-top: 22px; }
.review { margin-bottom: 12px; }
.note b { color: #b8860b; }
.note p { margin: 6px 0 0; font-size: 13px; line-height: 1.8; }
</style>

