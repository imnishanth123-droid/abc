import { createApp } from './main.js'

const { app, router } = createApp()

// Wait for router to be ready
router.isReady().then(() => {
  // Mount app to DOM
  app.mount('#app')
  
  console.log('✅ Client hydrated')
})