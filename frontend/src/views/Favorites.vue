<template>
  <div class="page">
    <h3 class="section-title">我的收藏</h3>
    <el-empty v-if="!list.length" description="还没有收藏商品" />
    <el-row :gutter="16">
      <el-col :span="6" v-for="f in list" :key="f.productId">
        <div class="card product">
          <img class="cover" :src="'/images/' + f.productId + '.jpg'" @click="$router.push('/product/' + f.productId)" alt="" />
          <h4>{{ f.name }}</h4>
          <div class="row">
            <span class="price">￥{{ f.price }}</span>
            <el-button size="small" type="danger" text @click="remove(f)">取消收藏</el-button>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const list = ref([])

async function load() {
  const res = await request.get('/favorites')
  list.value = res.data
}

async function remove(f) {
  await request.delete('/favorites/' + f.productId)
  ElMessage.success('已取消收藏')
  load()
}

onMounted(load)
</script>

<style scoped>
.product { margin-bottom: 16px; }
.product h4 { font-size: 14px; margin: 10px 0 6px; }
.row { display: flex; justify-content: space-between; align-items: center; }
</style>
