<template>
  <div class="page">
    <h3 class="section-title">确认订单</h3>
    <div class="card">
      <b>收货地址</b>
      <el-radio-group v-model="addressId" style="display:block;margin-top:12px">
        <el-radio v-for="a in addresses" :key="a.id" :value="a.id" style="display:block;margin-bottom:8px">
          {{ a.receiver }} {{ a.phone }}　{{ a.province }}{{ a.city }}{{ a.district }}{{ a.detail }}
        </el-radio>
      </el-radio-group>
      <el-link type="primary" @click="$router.push('/address')">管理收货地址</el-link>
    </div>

    <div class="card" style="margin-top:16px">
      <b>商品清单</b>
      <div v-for="it in items" :key="it.id" class="line">
        <img class="line-img" :src="'/images/' + it.productId + '.jpg'" alt="" />
        <span>{{ it.name }} × {{ it.quantity }}</span>
        <span class="price">￥{{ (it.price * it.quantity).toFixed(2) }}</span>
      </div>
      <el-input v-model="remark" placeholder="订单备注（选填）" style="margin-top:12px" />
      <div class="submit">
        <span>商品合计 <span class="price">￥{{ total }}</span>　运费 {{ freight }}　应付 <span class="price big">￥{{ payAmount }}</span></span>
        <el-button type="primary" :loading="loading" @click="submit">提交订单</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const router = useRouter()
const addresses = ref([])
const items = ref([])
const addressId = ref(null)
const remark = ref('')
const loading = ref(false)

const total = computed(() => items.value.reduce((s, it) => s + it.price * it.quantity, 0))
const freight = computed(() => (total.value >= 99 ? 0 : 8))
const payAmount = computed(() => (total.value + freight.value).toFixed(2))

async function submit() {
  if (!addressId.value) return ElMessage.warning('请选择收货地址')
  loading.value = true
  try {
    const res = await request.post('/orders', { addressId: addressId.value, remark: remark.value })
    ElMessage.success('下单成功，订单号 ' + res.data.order.orderNo)
    router.push('/orders')
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  const [a, c] = await Promise.all([request.get('/addresses'), request.get('/cart')])
  addresses.value = a.data
  items.value = c.data
  const def = a.data.find((x) => x.isDefault === 1) || a.data[0]
  if (def) addressId.value = def.id
})
</script>

<style scoped>
.line { display: flex; align-items: center; gap: 12px; padding: 8px 0; border-bottom: 1px dashed #eee; }
.line span:first-of-type { flex: 1; }
.line-img { width: 46px; height: 46px; border-radius: 6px; object-fit: cover; background: #f2eee7; }
.submit { display: flex; justify-content: space-between; align-items: center; margin-top: 16px; }
.big { font-size: 22px; }
</style>
