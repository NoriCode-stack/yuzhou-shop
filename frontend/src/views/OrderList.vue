<template>
  <div class="page">
    <h3 class="section-title">我的订单</h3>
    <el-radio-group v-model="status" style="margin-bottom:14px" @change="load">
      <el-radio-button :value="-1">全部</el-radio-button>
      <el-radio-button :value="0">待付款</el-radio-button>
      <el-radio-button :value="1">待发货</el-radio-button>
      <el-radio-button :value="2">已发货</el-radio-button>
      <el-radio-button :value="3">已完成</el-radio-button>
      <el-radio-button :value="4">已取消</el-radio-button>
    </el-radio-group>

    <el-empty v-if="!orders.length" description="暂无订单" />
    <div class="card" v-for="o in orders" :key="o.id" style="margin-bottom:12px">
      <div class="head">
        <span class="muted">订单号 {{ o.orderNo }}　{{ fmt(o.createTime) }}</span>
        <el-tag :type="tagType(o.status)" size="small" effect="plain">{{ statusText(o.status) }}</el-tag>
      </div>
      <div class="body">
        <div class="goods">
          <img v-for="it in (o.items || []).slice(0, 4)" :key="it.id" class="thumb"
               :src="'/images/' + it.productId + '.jpg'" :title="it.productName" alt="" />
        </div>
        <span class="muted">收货人：{{ o.receiver }} {{ o.phone }}</span>
        <span>应付：<span class="price">￥{{ o.payAmount }}</span></span>
        <div>
          <el-button size="small" @click="$router.push('/order/' + o.id)">详情</el-button>
          <el-button v-if="o.status === 0" size="small" type="primary" @click="pay(o)">去支付</el-button>
          <el-button v-if="o.status === 0" size="small" type="danger" text @click="cancel(o)">取消</el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const orders = ref([])
const status = ref(-1)

const statusText = (s) => ['待付款', '待发货', '待收货', '已完成', '已取消'][s] || '未知'
const tagType = (s) => (s === 0 ? 'warning' : s === 4 ? 'info' : 'success')
const fmt = (t) => (t ? String(t).replace('T', ' ').slice(0, 16) : '')

async function load() {
  const params = status.value === -1 ? {} : { status: status.value }
  const res = await request.get('/orders', { params })
  orders.value = res.data
}

async function pay(o) {
  await request.post('/orders/' + o.id + '/pay')
  ElMessage.success('支付成功')
  load()
}

async function cancel(o) {
  await request.post('/orders/' + o.id + '/cancel')
  ElMessage.success('订单已取消')
  load()
}

onMounted(load)
</script>

<style scoped>
.head { display: flex; justify-content: space-between; align-items: center; }
.body { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-top: 12px; }
.goods { display: flex; gap: 8px; }
.thumb { width: 54px; height: 54px; border-radius: 6px; object-fit: cover; background: #f2eee7; }
</style>
