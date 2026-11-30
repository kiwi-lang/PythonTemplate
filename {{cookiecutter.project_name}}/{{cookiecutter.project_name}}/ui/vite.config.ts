import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// `dev --port` sets it, `npm run dev` alone keeps the default API port
const api = process.env.DEV_API_URL || 'http://localhost:5001'

export default defineConfig({
  plugins: [react()],
  base: process.env.VITE_BASE_PATH || '/',
  server: {
    port: 3000,
    host: true,
    proxy: {
      '/api': {
        target: api,
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
      '/api/ws': {
        target: api.replace(/^http/, 'ws'),
        ws: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
  build: {
    outDir: '../server/static',
    emptyOutDir: true,
    sourcemap: true,
    assetsDir: 'assets',
  },
  resolve: {
    alias: {
      '@': '/src',
    },
  },
})
