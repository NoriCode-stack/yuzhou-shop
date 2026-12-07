<template>
  <div class="page">
    <h3 class="section-title">道地药材溯源查询</h3>
    <p class="muted intro">
      禹白芷、禹州漏芦、禹白附子等道地药材在产地加工后按批次入库，每批都带有种植基地、采收日期与第三方质检报告编号。
      在下方输入包装标签上的批次号即可核对这一袋药材的来路。
    </p>

    <div class="card search-card">
      <div class="search">
        <el-input v-model="batchNo" placeholder="输入包装上的批次号，如 YZ-BZ-20251001" size="large"
                  style="max-width:420px" clearable @keyup.enter="query" />
        <el-button type="primary" size="large" :loading="loading" @click="query">查询</el-button>
      </div>
      <div class="samples" v-if="samples.length">
        <span class="muted">常用批次：</span>
        <el-tag v-for="s in samples" :key="s.id" class="sample" effect="plain" @click="quickQuery(s.batchNo)">
          {{ s.batchNo }}　{{ s.herbName }}
        </el-tag>
      </div>
    </div>

    <div class="card result" v-if="result">
      <div class="result-head">
        <b>{{ result.herbName }}</b>
        <el-tag type="success" effect="plain">{{ result.qualityGrade }}</el-tag>
      </div>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="批次号">{{ result.batchNo }}</el-descriptions-item>
        <el-descriptions-item label="药材名称">{{ result.herbName }}</el-descriptions-item>
        <el-descriptions-item label="种植基地">{{ result.plantBase }}</el-descriptions-item>
        <el-descriptions-item label="采收日期">{{ result.harvestDate }}</el-descriptions-item>
        <el-descriptions-item label="质检报告号">{{ result.testReport }}</el-descriptions-item>
        <el-descriptions-item label="质量等级">{{ result.qualityGrade }}</el-descriptions-item>
        <el-descriptions-item label="溯源说明" :span="2">{{ result.traceDesc }}</el-descriptions-item>
      </el-descriptions>
      <p class="muted tip">核对时重点看三处：种植基地是否在禹州境内、采收日期与包装日期是否衔接、质检报告号是否与包装一致。</p>
    </div>

    <div class="card empty-tip" v-if="searched && !result">
      <p>没有查到该批次，可能是批次号抄写有误，或者这批货不是本平台发出。</p>
      <p class="muted">可以从上方“常用批次”里选一条试试。</p>
    </div>

    <el-row :gutter="16" class="notes">
      <el-col :span="8">
        <div class="card note"><b>查什么</b><p class="muted">种植基地、采收日期、质检报告号与质量等级，四项缺一不可。</p></div>
      </el-col>
      <el-col :span="8">
        <div class="card note"><b>怎么查</b><p class="muted">输入包装标签上的批次号，核对基地与日期是否与包装一致。</p></div>
      </el-col>
      <el-col :span="8">
        <div class="card note"><b>为什么要查</b><p class="muted">药材看产地也看批次，同一品种不同地块、不同年份的有效成分差别不小。</p></div>
      </el-col>
    </el-row>

    <h3 class="section-title">可溯源的药材</h3>
    <el-row :gutter="16">
      <el-col :span="6" v-for="p in herbProducts" :key="p.id">
        <div class="card product" @click="$router.push('/product/' + p.id)">
          <img class="cover" :src="'/images/' + p.id + '.jpg'" alt="" />
          <h4>{{ p.name }}</h4>
          <p class="muted">{{ p.subtitle }}</p>
          <div class="row">
            <span class="price">￥{{ p.price }}</span>
            <span class="muted">已售 {{ p.sales }}</span>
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

const batchNo = ref('')
const result = ref(null)
const loading = ref(false)
const searched = ref(false)
const samples = ref([])
const herbProducts = ref([])

async function query() {
  const no = batchNo.value.trim()
  if (!no) return ElMessage.warning('请输入批次号')
  loading.value = true
  searched.value = true
  try {
    const res = await request.get('/herb/batch/' + no)
    result.value = res.data
  } catch (e) {
    result.value = null
  } finally {
    loading.value = false
  }
}

function quickQuery(no) {
  batchNo.value = no
  query()
}

onMounted(async () => {
  const [s, p] = await Promise.all([
    request.get('/herb/batches?limit=4'),
    request.get('/products', { params: { isHerb: 1, pageSize: 4 } })
  ])
  samples.value = s.data
  herbProducts.value = p.data.records
})
</script>

<style scoped>
.intro { margin: -6px 0 14px; font-size: 14px; line-height: 1.9; max-width: 900px; }
.search-card { padding-bottom: 16px; }
.search { display: flex; gap: 10px; }
.samples { margin-top: 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.sample { cursor: pointer; }
.result { margin-top: 16px; }
.result-head { display: flex; align-items: center; gap: 10px; margin-bottom: 12px; font-size: 17px; }
.tip { margin: 12px 0 0; font-size: 13px; }
.empty-tip { margin-top: 16px; }
.empty-tip p { margin: 4px 0; }
.notes { margin-top: 16px; }
.note b { color: #b8860b; }
.note p { margin: 6px 0 0; font-size: 13px; line-height: 1.8; }
.product { cursor: pointer; }
.product h4 { margin: 10px 0 4px; font-size: 14px; }
.row { display: flex; justify-content: space-between; align-items: center; }
</style>
