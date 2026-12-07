<template>
  <div class="page">
    <h3 class="section-title">匠人馆 · 禹州手艺人</h3>
    <el-radio-group v-model="type" style="margin-bottom:16px" @change="load">
      <el-radio-button value="">全部</el-radio-button>
      <el-radio-button value="CRAFT">钧瓷</el-radio-button>
      <el-radio-button value="FOOD">农特产</el-radio-button>
      <el-radio-button value="HERB">药材</el-radio-button>
    </el-radio-group>

    <div class="card item" v-for="a in list" :key="a.id" @click="$router.push('/artisan/' + a.id)">
      <div class="avatar">{{ a.name.slice(0, 1) }}</div>
      <div class="info">
        <h4>{{ a.name }} <el-tag size="small" effect="plain">{{ typeLabel(a.type) }}</el-tag></h4>
        <p class="muted">{{ a.title }}　{{ a.region }}</p>
        <p>{{ a.intro }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import request from '../api/request'

const list = ref([])
const type = ref('')

const typeLabel = (t) => (t === 'CRAFT' ? '钧瓷' : t === 'FOOD' ? '农特产' : t === 'HERB' ? '药材' : '其他')

async function load() {
  const params = type.value ? { type: type.value } : {}
  const res = await request.get('/artisans', { params })
  list.value = res.data
}

onMounted(load)
</script>

<style scoped>
.item { display: flex; gap: 16px; margin-bottom: 14px; cursor: pointer; }
.avatar { width: 64px; height: 64px; border-radius: 50%; background: #b8860b; color: #fff; display: grid; place-items: center; font-size: 22px; font-weight: 700; flex-shrink: 0; }
.info h4 { margin: 0 0 6px; }
.info p { margin: 4px 0; font-size: 14px; }
</style>
