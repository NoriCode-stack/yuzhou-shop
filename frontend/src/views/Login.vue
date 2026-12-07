<template>
  <div class="page auth">
    <div class="card box">
      <h2>登录钧都优品</h2>
      <p class="muted">测试账号：admin / admin123　或　yuzhou_user / 123456</p>
      <el-form :model="form" label-position="top" @submit.prevent>
        <el-form-item label="账号">
          <el-input v-model="form.username" placeholder="请输入账号" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password @keyup.enter="submit" />
        </el-form-item>
        <el-button type="primary" style="width:100%" :loading="loading" @click="submit">登录</el-button>
        <p class="muted" style="margin-top:12px">
          还没有账号？<el-link type="primary" @click="$router.push('/register')">立即注册</el-link>
        </p>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../store/user'

const store = useUserStore()
const router = useRouter()
const route = useRoute()
const loading = ref(false)
const form = reactive({ username: '', password: '' })

async function submit() {
  if (!form.username || !form.password) return ElMessage.warning('请填写账号和密码')
  loading.value = true
  try {
    await store.login({ ...form })
    ElMessage.success('登录成功')
    router.push(route.query.redirect || '/')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth { display: grid; place-items: center; min-height: 62vh; }
.box { width: 400px; }
.box h2 { margin: 4px 0 6px; }
</style>
