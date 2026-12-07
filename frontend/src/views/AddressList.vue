<template>
  <div class="page">
    <h3 class="section-title">收货地址管理</h3>
    <div class="card" v-for="a in list" :key="a.id" style="margin-bottom:10px">
      <div class="row">
        <div>
          <b>{{ a.receiver }}</b>　{{ a.phone }}
          <el-tag v-if="a.isDefault === 1" type="success" size="small" style="margin-left:8px">默认</el-tag>
          <p class="muted">{{ a.province }}{{ a.city }}{{ a.district }}{{ a.detail }}</p>
        </div>
        <div>
          <el-button v-if="a.isDefault !== 1" size="small" @click="setDefault(a)">设为默认</el-button>
          <el-button size="small" type="danger" text @click="remove(a)">删除</el-button>
        </div>
      </div>
    </div>

    <div class="card">
      <b>新增地址</b>
      <el-form :model="form" label-width="80px" style="margin-top:12px;max-width:560px">
        <el-form-item label="收货人"><el-input v-model="form.receiver" /></el-form-item>
        <el-form-item label="手机号"><el-input v-model="form.phone" /></el-form-item>
        <el-form-item label="详细地址"><el-input v-model="form.detail" placeholder="如：钧台街道书院路1号" /></el-form-item>
        <el-button type="primary" @click="save">保存地址</el-button>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'

const list = ref([])
const form = reactive({ receiver: '', phone: '', province: '河南省', city: '许昌市', district: '禹州市', detail: '', isDefault: 0 })

async function load() {
  const res = await request.get('/addresses')
  list.value = res.data
}

async function save() {
  await request.post('/addresses', { ...form })
  ElMessage.success('地址已保存')
  load()
}

async function setDefault(a) {
  await request.put('/addresses/' + a.id + '/default')
  load()
}

async function remove(a) {
  await request.delete('/addresses/' + a.id)
  load()
}

onMounted(load)
</script>

<style scoped>
.row { display: flex; justify-content: space-between; align-items: center; }
</style>
