import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],

  server: {
    port: 3000,
    open: true,

    proxy: {
      // 遇到 /api 前缀的请求，就转发到后端
      '/api': {
        target: 'http://localhost:8088', // 后端服务地址
        changeOrigin: true,              // 开启跨域
        rewrite: (path) => path.replace(/^\/api/, '') // 去掉 /api 前缀
      }
    }
  }
})
