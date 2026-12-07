import axios from 'axios'
import { ElMessage } from 'element-plus'

const request = axios.create({ baseURL: '/api', timeout: 15000 })

request.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = 'Bearer ' + token
  return config
})

request.interceptors.response.use(
  (res) => {
    const body = res.data
    if (body.code !== 200) {
      if (!res.config?.silent) ElMessage.error(body.msg || '请求失败')
      if (body.code === 401) {
        localStorage.removeItem('token')
        localStorage.removeItem('user')
      }
      return Promise.reject(new Error(body.msg))
    }
    return body
  },
  (err) => {
    if (!err.config?.silent) ElMessage.error(err.response?.data?.msg || '网络异常，请确认后端已启动')
    return Promise.reject(err)
  }
)

export default request
