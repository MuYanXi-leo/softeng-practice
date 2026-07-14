import { defineConfig } from 'vite'
import tailwindcss from '@tailwindcss/vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [tailwindcss(), vue()],
  appType: 'spa',
  build: {
    rollupOptions: {
      input: 'index.html'
    }
  },
  server: {
    port: 5173
  }
})
