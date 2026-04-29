import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    allowedHosts: [
      'caliber-amendable-economic.ngrok-free.dev' // Добавляем твой адрес из ошибки
    ]
  }
})