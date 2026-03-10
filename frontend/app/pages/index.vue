<template>
  <div class="home">
    <div class="page-header">
      <div>
        <h1>Мои карусели</h1>
        <p class="subtitle">{{ carousels.length }} карусел{{ carousels.length === 1 ? 'ь' : 'и' }}</p>
      </div>
      <NuxtLink to="/create" class="btn-create">+ Новая карусель</NuxtLink>
    </div>

    <div v-if="loading" class="loading-grid">
      <div v-for="i in 6" :key="i" class="skeleton-card"></div>
    </div>

    <div v-else-if="carousels.length === 0" class="empty-state">
      <div class="empty-icon">⬡</div>
      <h2>Нет каруселей</h2>
      <p>Создай свою первую карусель с помощью ИИ</p>
      <NuxtLink to="/create" class="btn btn-primary" style="margin-top:24px">+ Создать карусель</NuxtLink>
    </div>

    <div v-else class="grid">
      <div v-for="c in carousels" :key="c.id" class="carousel-card" @click="$router.push(`/editor/${c.id}`)">
        <div class="card-preview" :style="previewStyle(c)">
          <div class="preview-overlay">
            <span class="preview-slides">{{ c.slides_count }} слайдов</span>
          </div>
          <div class="preview-content">
            <div class="preview-title-line"></div>
            <div class="preview-body-line"></div>
            <div class="preview-body-line short"></div>
          </div>
        </div>
        <div class="card-info">
          <div class="card-top">
            <h3 class="card-title">{{ c.title }}</h3>
            <span :class="`badge badge-${c.status}`">{{ statusLabel(c.status) }}</span>
          </div>
          <div class="card-meta">
            <span class="meta-tag">{{ c.language }}</span>
            <span class="meta-dot">·</span>
            <span>{{ formatDate(c.created_at) }}</span>
          </div>
          <div class="card-actions" @click.stop>
            <button class="btn btn-primary btn-sm" @click="$router.push(`/editor/${c.id}`)">Открыть</button>
            <button class="btn btn-danger btn-sm" @click="remove(c.id)">Удалить</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const api = useApi()
const loading = ref(true)
const carousels = ref([])

const TEMPLATE_COLORS = {
  classic: '#1a1a2e', bold: '#0f0f0f', minimal: '#f7f5ff',
}

const previewStyle = (c) => ({
  background: c.bg_color && c.bg_color !== '#ffffff' ? c.bg_color : (TEMPLATE_COLORS[c.template] || '#1a1a2e')
})

const load = async () => {
  try { carousels.value = await api.getCarousels() }
  finally { loading.value = false }
}

const remove = async (id) => {
  if (!confirm('Удалить карусель?')) return
  await api.deleteCarousel(id)
  await load()
}

const statusLabel = (s) => ({ draft: 'Черновик', generating: '⏳', ready: '✓ Готово', failed: '✗ Ошибка' }[s] || s)
const formatDate = (d) => new Date(d).toLocaleDateString('ru-RU', { day: 'numeric', month: 'short' })

onMounted(load)
</script>

<style scoped>
.page-header { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 32px; }
h1 { font-size: 36px; letter-spacing: -1px; }
.subtitle { color: var(--text3); margin-top: 4px; font-size: 14px; }

.loading-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }
.skeleton-card {
  height: 320px;
  background: linear-gradient(90deg, var(--bg2) 25%, var(--bg3) 50%, var(--bg2) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
  border-radius: var(--radius);
  border: 1px solid var(--border);
}
@keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }

.empty-state { text-align: center; padding: 80px 20px; display: flex; flex-direction: column; align-items: center; }
.empty-icon { font-size: 64px; color: var(--accent); opacity: 0.3; margin-bottom: 24px; }
.empty-state h2 { font-size: 28px; margin-bottom: 8px; }
.empty-state p { color: var(--text2); }

.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }

.carousel-card {
  background: var(--bg2); border: 1px solid var(--border); border-radius: var(--radius);
  overflow: hidden; cursor: pointer; transition: all 0.2s;
}
.carousel-card:hover { border-color: var(--accent); transform: translateY(-2px); box-shadow: 0 8px 32px #7c5cfc20; }

.card-preview { height: 180px; position: relative; }
.preview-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(to bottom, transparent 40%, #00000060);
  display: flex; align-items: flex-end; padding: 16px;
}
.preview-slides { font-size: 12px; font-weight: 600; color: white; opacity: 0.8; }
.preview-content { position: absolute; top: 24px; left: 20px; right: 20px; }
.preview-title-line { height: 14px; background: #ffffff20; border-radius: 4px; margin-bottom: 10px; width: 70%; }
.preview-body-line { height: 8px; background: #ffffff15; border-radius: 4px; margin-bottom: 6px; }
.preview-body-line.short { width: 50%; }

.card-info { padding: 16px 20px 20px; }
.card-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 8px; }
.card-title { font-size: 15px; font-weight: 700; flex: 1; line-height: 1.3; }
.card-meta { display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--text3); margin-bottom: 16px; }
.meta-tag { background: var(--bg3); padding: 2px 8px; border-radius: 20px; font-size: 11px; font-weight: 600; color: var(--text2); }
.meta-dot { color: var(--border2); }
.card-actions { display: flex; gap: 8px; }
.btn-sm { padding: 7px 14px; font-size: 13px; }

@media (max-width: 640px) {
  .page-header { flex-direction: column; align-items: flex-start; gap: 16px; }
  .grid { grid-template-columns: 1fr; }
}
</style>