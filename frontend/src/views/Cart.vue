<template>
  <div class="page">
    <h3 class="section-title">我的购物车</h3>
    <el-empty v-if="!items.length" description="购物车还是空的，去挑点禹州好物吧" />
    <template v-else>
      <div class="card" v-for="it in items" :key="it.id">
        <div class="row-item">
          <img class="thumb" :src="'/images/' + it.productId + '.jpg'" alt="" />
          <div class="meta">
            <b>{{ it.name }}</b>
            <p class="muted">单价 ￥{{ it.price }}　库存 {{ it.stock }}</p>
          </div>
          <el-input-number v-model="it.quantity" :min="1" :max="it.stock" size="small" @change="update(it)" />
          <span class="price">￥{{ (it.price * it.quantity).toFixed(2) }}</span>
          <el-button size="small" type="danger" text @click="remove(it)">删除</el-button>
        </div>
      </div>

      <div class="card bar">
        <span>共 {{ items.length }} 种商品，合计：<span class="price big">￥{{ total }}</span></span>
        <el-button type="primary" @click="$router.push('/order/confirm')">去结算</el-button>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const items = ref([])

const total = computed(() => items.value.reduce((s, it) => s + it.price * it.quantity, 0).toFixed(2))

async function load() {
  const res = await request.get('/cart')
  items.value = res.data
}

async function update(it) {
  await request.put('/cart/' + it.id, null, { params: { quantity: it.quantity } })
}

async function remove(it) {
  await request.delete('/cart/' + it.id)
  ElMessage.success('已删除')
  load()
}

onMounted(load)
</script>

<style scoped>
.card { margin-bottom: 12px; }
.row-item { display: flex; align-items: center; gap: 16px; }
.thumb { width: 64px; height: 64px; border-radius: 8px; object-fit: cover; background: #f2eee7; }
.meta { flex: 1; }
.bar { display: flex; justify-content: space-between; align-items: center; margin-top: 18px; }
.big { font-size: 22px; }
</style>
