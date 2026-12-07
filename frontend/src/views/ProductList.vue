<template>
  <div class="page">
    <div class="card toolbar">
      <span>筛选：</span>
      <el-select v-model="query.categoryId" placeholder="全部类目" clearable size="small" style="width: 150px" @change="load(1)">
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
      </el-select>
      <el-input v-model="query.keyword" size="small" placeholder="商品关键词" style="width: 200px" @keyup.enter="load(1)" />
      <el-select v-model="query.sortBy" size="small" style="width: 130px" @change="load(1)">
        <el-option label="按销量" value="sales" />
        <el-option label="价格从低到高" value="priceAsc" />
        <el-option label="价格从高到低" value="priceDesc" />
        <el-option label="最新上架" value="new" />
      </el-select>
      <el-button size="small" type="primary" @click="load(1)">查询</el-button>
      <span class="muted">共 {{ total }} 件商品</span>
    </div>

    <el-empty v-if="!records.length" description="没有找到符合条件的商品" />
    <el-row :gutter="16" style="margin-top:16px">
      <el-col :span="6" v-for="p in records" :key="p.id">
        <div class="card product" @click="$router.push('/product/' + p.id)">
          <img class="cover" :src="'/images/' + p.id + '.jpg'" alt="" />
          <h4>{{ p.name }}</h4>
          <p class="muted">{{ p.subtitle }}</p>
          <div class="row">
            <span class="price">￥{{ p.price }}</span>
            <span class="muted">已售 {{ p.sales }} {{ p.unit }}</span>
          </div>
        </div>
      </el-col>
    </el-row>

    <el-pagination v-if="total > 0" background layout="prev, pager, next" :total="total"
                   :page-size="query.pageSize" :current-page="query.pageNum"
                   @current-change="load" style="justify-content:center;margin-top:24px" />
  </div>
</template>

<script setup>
import { onMounted, reactive, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import request from '../api/request'

const route = useRoute()
const categories = ref([])
const records = ref([])
const total = ref(0)
const query = reactive({ categoryId: null, keyword: '', sortBy: 'sales', pageNum: 1, pageSize: 12 })

async function load(page = 1) {
  query.pageNum = page
  const res = await request.get('/products', { params: query })
  records.value = res.data.records
  total.value = res.data.total
}

watch(() => route.query, (q) => {
  query.categoryId = q.categoryId ? Number(q.categoryId) : null
  query.keyword = q.keyword || ''
  load(1)
})

onMounted(async () => {
  const c = await request.get('/categories')
  categories.value = c.data
  query.categoryId = route.query.categoryId ? Number(route.query.categoryId) : null
  query.keyword = route.query.keyword || ''
  load(1)
})
</script>

<style scoped>
.toolbar { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
.product { margin-bottom: 16px; cursor: pointer; }
.product h4 { margin: 10px 0 4px; font-size: 14px; }
.row { display: flex; justify-content: space-between; align-items: center; }
</style>
