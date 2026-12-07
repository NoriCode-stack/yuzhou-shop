<template>
  <div class="page">
    <h3 class="section-title">平台管理</h3>

    <div class="stats">
      <div class="card stat"><p class="muted">在售商品</p><b>{{ stats.productCount }}</b></div>
      <div class="card stat"><p class="muted">订单总数</p><b>{{ stats.orderCount }}</b></div>
      <div class="card stat"><p class="muted">待发货</p><b>{{ stats.waitShipCount }}</b></div>
      <div class="card stat"><p class="muted">成交金额</p><b>￥{{ stats.salesAmount }}</b></div>
    </div>

    <el-tabs v-model="tab" class="tabs">
      <el-tab-pane label="订单管理" name="orders">
        <div class="toolbar">
          <el-radio-group v-model="orderStatus" size="small" @change="loadOrders">
            <el-radio-button :value="null">全部</el-radio-button>
            <el-radio-button :value="0">待付款</el-radio-button>
            <el-radio-button :value="1">待发货</el-radio-button>
            <el-radio-button :value="2">已发货</el-radio-button>
            <el-radio-button :value="3">已完成</el-radio-button>
          </el-radio-group>
        </div>
        <el-table :data="orders" border size="small">
          <el-table-column prop="orderNo" label="订单号" width="190" />
          <el-table-column prop="createTime" label="下单时间" width="170">
            <template #default="{ row }">{{ fmt(row.createTime) }}</template>
          </el-table-column>
          <el-table-column prop="receiver" label="收货人" width="90" />
          <el-table-column prop="phone" label="电话" width="120" />
          <el-table-column prop="address" label="收货地址" min-width="200" show-overflow-tooltip />
          <el-table-column label="金额" width="100">
            <template #default="{ row }">￥{{ row.payAmount }}</template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="statusType(row.status)" size="small" effect="plain">{{ statusText(row.status) }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="110" fixed="right">
            <template #default="{ row }">
              <el-button v-if="row.status === 1" size="small" type="primary" @click="ship(row)">发货</el-button>
              <span v-else class="muted">—</span>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <el-tab-pane label="商品管理" name="products">
        <div class="toolbar">
          <el-input v-model="keyword" size="small" placeholder="商品名称" style="width: 220px" clearable
                    @keyup.enter="loadProducts" />
          <el-button size="small" @click="loadProducts">查询</el-button>
        </div>
        <el-table :data="products" border size="small">
          <el-table-column prop="id" label="编号" width="70" />
          <el-table-column prop="name" label="商品名称" min-width="200" />
          <el-table-column label="价格" width="100">
            <template #default="{ row }">￥{{ row.price }}</template>
          </el-table-column>
          <el-table-column prop="stock" label="库存" width="80" />
          <el-table-column prop="sales" label="销量" width="80" />
          <el-table-column label="状态" width="90">
            <template #default="{ row }">
              <el-tag :type="row.status === 1 ? 'success' : 'info'" size="small" effect="plain">
                {{ row.status === 1 ? '在售' : '已下架' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="openEdit(row)">编辑</el-button>
              <el-button size="small" :type="row.status === 1 ? 'danger' : 'success'" plain @click="toggle(row)">
                {{ row.status === 1 ? '下架' : '上架' }}
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
    </el-tabs>

    <el-dialog v-model="editing" title="编辑商品" width="420px">
      <el-form label-width="70px" v-if="form.id">
        <el-form-item label="名称"><span>{{ form.name }}</span></el-form-item>
        <el-form-item label="价格"><el-input-number v-model="form.price" :min="0.01" :precision="2" :step="1" /></el-form-item>
        <el-form-item label="库存"><el-input-number v-model="form.stock" :min="0" :step="10" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editing = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const tab = ref('orders')
const stats = ref({ productCount: 0, orderCount: 0, waitShipCount: 0, salesAmount: 0 })
const orders = ref([])
const orderStatus = ref(null)
const products = ref([])
const keyword = ref('')
const editing = ref(false)
const saving = ref(false)
const form = ref({})

const statusText = (s) => ({ 0: '待付款', 1: '待发货', 2: '已发货', 3: '已完成', 4: '已取消' }[s] || '未知')
const statusType = (s) => ({ 0: 'info', 1: 'warning', 2: 'primary', 3: 'success', 4: 'info' }[s] || 'info')
const fmt = (t) => (t ? String(t).replace('T', ' ').slice(0, 16) : '')

async function loadStats() {
  const res = await request.get('/admin/stats')
  stats.value = res.data
}

async function loadOrders() {
  const params = orderStatus.value === null ? {} : { status: orderStatus.value }
  const res = await request.get('/admin/orders', { params })
  orders.value = res.data
}

async function loadProducts() {
  const res = await request.get('/admin/products', { params: { keyword: keyword.value } })
  products.value = res.data
}

async function ship(row) {
  await request.post('/admin/orders/' + row.id + '/ship')
  ElMessage.success('已标记发货')
  await Promise.all([loadOrders(), loadStats()])
}

function openEdit(row) {
  form.value = { id: row.id, name: row.name, price: row.price, stock: row.stock, status: row.status }
  editing.value = true
}

async function save() {
  saving.value = true
  try {
    await request.put('/admin/products/' + form.value.id, null, {
      params: { price: form.value.price, stock: form.value.stock }
    })
    ElMessage.success('已保存')
    editing.value = false
    await loadProducts()
  } finally {
    saving.value = false
  }
}

async function toggle(row) {
  await request.put('/admin/products/' + row.id, null, {
    params: { status: row.status === 1 ? 0 : 1 }
  })
  ElMessage.success(row.status === 1 ? '已下架' : '已上架')
  await Promise.all([loadProducts(), loadStats()])
}

onMounted(() => {
  loadStats()
  loadOrders()
  loadProducts()
})
</script>

<style scoped>
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 18px; }
.stat { text-align: center; }
.stat p { margin: 0 0 6px; font-size: 13px; }
.stat b { font-size: 22px; color: #b8860b; }
.tabs { background: #fff; border-radius: 10px; padding: 6px 16px 16px; }
.toolbar { display: flex; gap: 10px; margin-bottom: 12px; }
</style>
