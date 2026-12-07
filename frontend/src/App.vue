<template>
  <div>
    <header class="topbar">
      <div class="inner">
        <div class="logo" @click="$router.push('/')">
          <span class="logo-mark">钧</span>
          <span>钧都优品 · 禹州特产</span>
        </div>
        <nav class="nav">
          <router-link to="/">首页</router-link>
          <router-link to="/products?categoryId=1">钧瓷</router-link>
          <router-link to="/products?categoryId=2">农特产</router-link>
          <router-link to="/products?categoryId=3">道地药材</router-link>
          <router-link to="/artisans">匠人馆</router-link>
          <router-link to="/herb">药材溯源</router-link>
        </nav>
        <div class="actions">
          <el-input v-model="keyword" size="small" placeholder="搜粉条、钧瓷、白芷" style="width: 170px"
                    @keyup.enter="search" />
          <el-button size="small" @click="search">搜索</el-button>
          <el-button size="small" @click="$router.push('/cart')">购物车</el-button>
          <template v-if="store.isLogin">
            <el-button size="small" type="primary" @click="$router.push('/user')">{{ store.user?.nickname || '我的' }}</el-button>
            <el-button size="small" @click="logout">退出</el-button>
          </template>
          <template v-else>
            <el-button size="small" type="primary" @click="$router.push('/login')">登录</el-button>
            <el-button size="small" @click="$router.push('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </header>

    <router-view />

    <ServiceChat v-if="showService" />

    <footer class="footer">
      <p>钧都优品 · 禹州特色产品交易平台　|　《JAVA+WEB应用开发》课程设计Ⅲ</p>
      <p class="muted">© 2026 钧都优品　禹州特色产品交易平台</p>
    </footer>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from './store/user'
import ServiceChat from './components/ServiceChat.vue'

const store = useUserStore()
const router = useRouter()
const route = useRoute()
const keyword = ref('')

const showService = computed(() => !['/login', '/register'].includes(route.path))

function search() {
  router.push({ path: '/products', query: { keyword: keyword.value } })
}

function logout() {
  store.logout()
  ElMessage.success('已退出登录')
  router.push('/')
}
</script>

<style scoped>
.topbar { background: #fff; border-bottom: 1px solid #eee; position: sticky; top: 0; z-index: 10; }
.inner { max-width: 1180px; margin: 0 auto; display: flex; align-items: center; gap: 18px; padding: 12px 16px; }
.logo { display: flex; align-items: center; gap: 8px; font-weight: 700; font-size: 17px; cursor: pointer; white-space: nowrap; }
.logo-mark { width: 30px; height: 30px; border-radius: 8px; background: #b8860b; color: #fff; display: grid; place-items: center; font-size: 16px; }
.nav { display: flex; gap: 14px; font-size: 14px; color: #555; flex: 1; }
.nav a.router-link-active { color: #b8860b; font-weight: 700; }
.actions { display: flex; align-items: center; gap: 6px; }
.footer { text-align: center; padding: 26px 10px 34px; background: #fff; border-top: 1px solid #eee; font-size: 13px; color: #666; }
.footer p { margin: 4px 0; }
</style>
