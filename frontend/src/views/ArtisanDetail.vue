<template>
  <div class="page" v-if="data">
    <h3 class="section-title">{{ data.artisan.name }}</h3>
    <div class="card">
      <p><b>身份：</b>{{ data.artisan.title }}</p>
      <p><b>所在地：</b>{{ data.artisan.region }}</p>
      <p><b>简介：</b>{{ data.artisan.intro }}</p>
    </div>

    <h3 class="section-title">在售商品（{{ data.products.length }}）</h3>
    <el-empty v-if="!data.products.length" description="暂未上架商品" />
    <el-row :gutter="16">
      <el-col :span="6" v-for="p in data.products" :key="p.id">
        <div class="card product" @click="$router.push('/product/' + p.id)">
          <img class="cover" :src="'/images/' + p.id + '.jpg'" alt="" />
          <h4>{{ p.name }}</h4>
          <span class="price">￥{{ p.price }}</span>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import request from '../api/request'

const route = useRoute()
const data = ref(null)

onMounted(async () => {
  const res = await request.get('/artisans/' + route.params.id)
  data.value = res.data
})
</script>

<style scoped>
.product { margin-bottom: 16px; cursor: pointer; }
.product h4 { font-size: 14px; margin: 10px 0 6px; }
</style>
