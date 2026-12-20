import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  base: './', // <-- Добавили вот эту строчку
  plugins: [react(), tailwindcss()],
})