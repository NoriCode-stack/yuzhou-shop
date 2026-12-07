<template>
  <div class="page auth">
    <div class="card box">
      <h2>注册新账号</h2>
      <el-form :model="form" label-position="top" @submit.prevent>
        <el-form-item label="账号（4-20位）">
          <el-input v-model="form.username" placeholder="用于登录，建议英文或数字" />
        </el-form-item>
        <el-form-item label="密码（6-20位）">
          <el-input v-model="form.password" type="password" show-password placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="昵称">
          <el-input v-model="form.nickname" placeholder="选填" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" placeholder="选填，11位手机号" />
        </el-form-item>
        <el-button type="primary" style="width:100%" :loading="loading" @click="submit">注册并登录</el-button>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../store/user'

const store = useUserStore()
const router = useRouter()
const loading = ref(false)
const form = reactive({ username: '', password: '', nickname: '', phone: '' })

async function submit() {
  if (!form.username || !form.password) return ElMessage.warning('账号和密码不能为空')
  loading.value = true
  try {
    await store.register({ ...form })
    ElMessage.success('注册成功，已自动登录')
    router.push('/')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth { display: grid; place-items: center; min-height: 62vh; }
.box { width: 420px; }
</style>
