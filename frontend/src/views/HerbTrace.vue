<template>
  <div class="page">
    <h3 class="section-title">道地药材溯源查询</h3>
    <div class="card">
      <p class="muted">输入包装上的批次号即可查询种植基地、采收日期与质检报告。示例：YZ-BZ-20251001</p>
      <div class="search">
        <el-input v-model="batchNo" placeholder="请输入批次号" style="max-width:340px" @keyup.enter="query" />
        <el-button type="primary" :loading="loading" @click="query">查询</el-button>
      </div>
    </div>

    <div class="card result" v-if="result">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="批次号">{{ result.batchNo }}</el-descriptions-item>
        <el-descriptions-item label="药材名称">{{ result.herbName }}</el-descriptions-item>
        <el-descriptions-item label="种植基地">{{ result.plantBase }}</el-descriptions-item>
        <el-descriptions-item label="采收日期">{{ result.harvestDate }}</el-descriptions-item>
        <el-descriptions-item label="质检报告号">{{ result.testReport }}</el-descriptions-item>
        <el-descriptions-item label="质量等级">{{ result.qualityGrade }}</el-descriptions-item>
        <el-descriptions-item label="溯源说明" :span="2">{{ result.traceDesc }}</el-descriptions-item>
      </el-descriptions>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const batchNo = ref('')
const result = ref(null)
const loading = ref(false)

async function query() {
  if (!batchNo.value) return ElMessage.warning('请输入批次号')
  loading.value = true
  try {
    const res = await request.get('/herb/batch/' + batchNo.value.trim())
    result.value = res.data
  } catch (e) {
    result.value = null
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.search { display: flex; gap: 10px; margin-top: 12px; }
.result { margin-top: 16px; }
</style>
