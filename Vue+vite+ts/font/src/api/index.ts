// api/index.ts
import axios from "axios"

const service = axios.create({
    baseURL: "/api", // 基础路径，可在 vite.config.js 里配代理
    timeout: 5000
})

// 请求拦截器
service.interceptors.request.use(
    config => {
        // 比如统一加 token
        const token = localStorage.getItem("token")
        if (token) {
            config.headers.Authorization = `Bearer ${token}`
        }
        return config
    },
    error => Promise.reject(error)
)

// 响应拦截器
service.interceptors.response.use(
    response => response.data,
    error => Promise.reject(error)
)

export default service
