import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({
    plugins: [react()],
    server: {
        port: 5173,
        proxy: {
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
});
