import { renderToString } from 'vue/server-renderer'
import { createApp as createVueApp } from './main.js'
import { renderToString } from 'vue/server-renderer'
export async function render(url) {
  const { app, router } = createVueApp()

  // Navigate to the requested URL
  await router.push(url)
  await router.isReady()

  // Render app to HTML string
  const html = await renderToString(app)

  return { html }
}