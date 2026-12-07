<template>
  <div class="page" v-if="order">
    <h3 class="section-title">订单详情</h3>
    <div class="card">
      <p><b>订单号：</b>{{ order.orderNo }}</p>
      <p><b>状态：</b>{{ ['待付款', '待发货', '待收货', '已完成', '已取消'][order.status] }}</p>
      <p><b>收货信息：</b>{{ order.receiver }} {{ order.phone }}　{{ order.address }}</p>
      <p><b>下单时间：</b>{{ order.createTime }}</p>
      <p v-if="order.payTime"><b>支付时间：</b>{{ order.payTime }}</p>
      <p v-if="order.remark"><b>备注：</b>{{ order.remark }}</p>
    </div>

    <div class="card" style="margin-top:14px">
      <div v-for="it in items" :key="it.id" class="line">
        <span>{{ it.productName }} × {{ it.quantity }}</span>
        <span class="price">￥{{ it.subtotal }}</span>
      </div>
      <div class="sum">
        <span>商品合计 ￥{{ order.totalAmount }}</span>
        <span>运费 ￥{{ order.freight }}</span>
        <span>应付 <span class="price">￥{{ order.payAmount }}</span></span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import request from '../api/request'

const route = useRoute()
const order = ref(null)
const items = ref([])

onMounted(async () => {
  const res = await request.get('/orders/' + route.params.id)
  order.value = res.data.order
  items.value = res.data.items
})
</script>

<style scoped>
.line { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px dashed #eee; }
.sum { display: flex; gap: 24px; justify-content: flex-end; margin-top: 12px; }
</style>
