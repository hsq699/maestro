import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src'),
    },
  },
  server: {
    host: '127.0.0.1',
    port: 3101,
    strictPort: true,
    // 编辑器/工具原子写会产生 .xxx.tmpdir 临时文件，Windows 上易触发 EBUSY 杀掉 watcher
    watch: {
      ignored: ['**/.*.tmpdir/**', '**/*.tmpdir/**', '**/.*.tmp', '**/.git/**'],
    },
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
