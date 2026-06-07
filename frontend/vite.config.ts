import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
    resolve: {
        alias: {
            '@': path.resolve(__dirname, './src'),
        },
    },
    server: {
        proxy: {
            '/api/v1/auth': {
                target: 'http://localhost:8000',
                changeOrigin: true,
            },
            '/api/v1/users': {
                target: 'http://localhost:8000',
                changeOrigin: true,
            },
            '/api/v1/customers': {
                target: 'http://localhost:8000',
                changeOrigin: true,
            },
            '/api/try-on': {
                target: 'http://localhost:8002',
                changeOrigin: true,
                rewrite: (path) => path.replace(/^\/api\/try-on/, '/api/v1'),
            },
            '/api/media': {
                target: 'http://localhost:8006',
                changeOrigin: true,
                rewrite: (path) => path.replace(/^\/api\/media/, '/api/v1'),
            },
        },
    },
})
