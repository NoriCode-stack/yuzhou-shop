<template>
  <div class="service">
    <transition name="fade">
      <div v-show="open" class="panel">
        <div class="head">
          <div class="head-left">
            <div class="avatar">钧</div>
            <div>
              <p class="name">在线客服</p>
              <p class="sub">值班时间 9:00 - 21:00</p>
            </div>
          </div>
          <span class="close" @click="open = false">×</span>
        </div>

        <div ref="listEl" class="body">
          <div class="tip">您好，这里是钧都优品客服。关于发货、运费、退换或药材溯源的问题，都可以直接问。</div>

          <div v-for="m in messages" :key="m.id" :class="['row', m.sender === 1 ? 'left' : 'right']">
            <div class="bubble">{{ m.content }}</div>
            <p class="time">{{ fmt(m.createTime) }}</p>
          </div>

          <div v-if="!store.isLogin" class="login-hint">
            <el-button size="small" type="primary" @click="goLogin">登录后咨询</el-button>
          </div>

          <div v-if="store.isLogin && !messages.length" class="quick">
            <p class="quick-title">常见问题</p>
            <span v-for="q in quicks" :key="q" class="chip" @click="ask(q)">{{ q }}</span>
          </div>
        </div>

        <div class="foot">
          <el-input v-model="draft" type="textarea" :rows="2" resize="none" maxlength="500"
                    placeholder="请输入您的问题，回车发送" @keydown.enter.prevent="send" />
          <el-button type="primary" size="small" :loading="sending" @click="send">发送</el-button>
        </div>
      </div>
    </transition>

    <div class="entry" @click="toggle">
      <span class="dot" v-if="unread"></span>
      <span class="entry-text">客服</span>
    </div>
  </div>
</template>

<script setup>
import { nextTick, onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '../api/request'
import { useUserStore } from '../store/user'

const store = useUserStore()
const router = useRouter()
const open = ref(false)
const messages = ref([])
const draft = ref('')
const sending = ref(false)
const unread = ref(false)
const listEl = ref(null)
let timer = null

const quicks = ['运费怎么算？', '下单后多久发货？', '收到货不满意能退吗？', '药材批次号在哪里查？']

const fmt = (t) => (t ? String(t).replace('T', ' ').slice(5, 16) : '')

async function load(silent) {
  if (!store.isLogin) return
  try {
    const res = await request.get('/service/messages', { silent: true })
    if (!silent && messages.value.length && res.data.length > messages.value.length) unread.value = true
    messages.value = res.data
    await nextTick()
    if (listEl.value) listEl.value.scrollTop = listEl.value.scrollHeight
  } catch (e) {
    /* 静默失败，不打扰用户 */
  }
}

async function send() {
  if (!store.isLogin) return goLogin()
  const text = draft.value.trim()
  if (!text) return
  sending.value = true
  try {
    await request.post('/service/messages', { content: text })
    draft.value = ''
    await load(true)
  } finally {
    sending.value = false
  }
}

function ask(q) {
  draft.value = q
  send()
}

function toggle() {
  open.value = !open.value
  unread.value = false
  if (open.value) load(true)
}

function goLogin() {
  open.value = false
  router.push('/login')
}

onMounted(() => {
  load(true)
  timer = setInterval(() => {
    if (open.value) load(true)
  }, 5000)
})

watch(() => store.isLogin, () => {
  messages.value = []
  load(true)
})
</script>

<style scoped>
.service { position: fixed; right: 22px; bottom: 96px; z-index: 60; }
.entry { width: 52px; height: 52px; border-radius: 50%; background: #b8860b; color: #fff; display: grid; place-items: center; cursor: pointer; box-shadow: 0 6px 18px rgba(0, 0, 0, .18); position: relative; }
.entry-text { font-size: 14px; letter-spacing: 1px; }
.dot { position: absolute; top: 6px; right: 6px; width: 9px; height: 9px; border-radius: 50%; background: #e74c3c; border: 2px solid #fff; }
.panel { position: absolute; right: 0; bottom: 66px; width: 336px; height: 452px; background: #fff; border-radius: 12px; box-shadow: 0 12px 34px rgba(0, 0, 0, .18); display: flex; flex-direction: column; overflow: hidden; }
.head { background: #2b2620; color: #fff; padding: 12px 14px; display: flex; align-items: center; justify-content: space-between; }
.head-left { display: flex; align-items: center; gap: 10px; }
.avatar { width: 32px; height: 32px; border-radius: 50%; background: #b8860b; display: grid; place-items: center; font-size: 15px; }
.name { margin: 0; font-size: 14px; font-weight: 700; }
.sub { margin: 2px 0 0; font-size: 11px; color: #cfc6b8; }
.close { cursor: pointer; font-size: 20px; line-height: 1; color: #d9d2c7; }
.body { flex: 1; overflow-y: auto; padding: 12px; background: #faf8f4; }
.tip { background: #fff6e5; color: #8a6a1f; font-size: 12px; line-height: 1.6; padding: 8px 10px; border-radius: 8px; margin-bottom: 12px; }
.row { margin-bottom: 12px; display: flex; flex-direction: column; }
.row.left { align-items: flex-start; }
.row.right { align-items: flex-end; }
.bubble { max-width: 78%; padding: 8px 11px; border-radius: 10px; font-size: 13px; line-height: 1.6; background: #fff; border: 1px solid #eee; color: #333; white-space: pre-wrap; word-break: break-word; }
.row.right .bubble { background: #b8860b; border-color: #b8860b; color: #fff; }
.time { margin: 4px 2px 0; font-size: 11px; color: #b3aca2; }
.quick { margin-top: 6px; }
.quick-title { margin: 0 0 6px; font-size: 12px; color: #999; }
.chip { display: inline-block; margin: 0 6px 6px 0; padding: 5px 10px; background: #fff; border: 1px solid #e6ddcc; color: #8a6a1f; border-radius: 14px; font-size: 12px; cursor: pointer; }
.chip:hover { background: #fff6e5; }
.login-hint { text-align: center; margin-top: 18px; }
.foot { padding: 8px 10px; border-top: 1px solid #f0ece4; display: flex; gap: 8px; align-items: flex-end; background: #fff; }
.foot :deep(.el-textarea__inner) { font-size: 13px; }
.fade-enter-active, .fade-leave-active { transition: all .18s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; transform: translateY(6px); }
</style>
