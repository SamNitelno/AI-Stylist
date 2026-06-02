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
        },
    },
})
