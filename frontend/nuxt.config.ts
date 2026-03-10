export default defineNuxtConfig({
  devtools: { enabled: false },
  compatibilityDate: '2026-03-06',
  runtimeConfig: {
    public: {
      apiBase: 'http://localhost:8000'
    }
  }
})

