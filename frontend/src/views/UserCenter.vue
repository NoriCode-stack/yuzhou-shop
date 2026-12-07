<template>
  <div class="page">
    <h3 class="section-title">个人中心</h3>
    <div class="card">
      <p><b>账号：</b>{{ user?.username }}</p>
      <p><b>昵称：</b>{{ user?.nickname }}</p>
      <p><b>手机号：</b>{{ user?.phone || '未填写' }}</p>
      <p><b>角色：</b>{{ user?.role === 'ADMIN' ? '管理员' : '普通用户' }}</p>
      <p><b>注册时间：</b>{{ user?.createTime }}</p>
    </div>

    <div class="grid">
      <div class="card entry" @click="$router.push('/orders')"><b>我的订单</b><p class="muted">查看订单与支付状态</p></div>
      <div class="card entry" @click="$router.push('/address')"><b>收货地址</b><p class="muted">新增、修改、设默认</p></div>
      <div class="card entry" @click="$router.push('/favorites')"><b>我的收藏</b><p class="muted">收藏的禹州好物</p></div>
      <div class="card entry" @click="$router.push('/herb')"><b>药材溯源</b><p class="muted">按批次号查检测报告</p></div>
      <div class="card entry admin-entry" v-if="user?.role === 'ADMIN'" @click="$router.push('/admin')">
        <b>平台管理</b><p class="muted">商品维护、订单发货</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import request from '../api/request'

const user = ref(null)
onMounted(async () => {
  const res = await request.get('/auth/me')
  user.value = res.data
})
</script>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-top: 16px; }
.entry { cursor: pointer; transition: .2s; }
.entry:hover { transform: translateY(-3px); }
.admin-entry b { color: #b8860b; }
</style>
