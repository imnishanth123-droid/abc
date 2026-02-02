import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    middlewareMode: true
  },
  appType: 'custom',
  build: {
    manifest: true,
    ssrManifest: true
  }
})