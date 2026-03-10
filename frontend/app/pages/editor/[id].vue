<template>
  <div class="editor">
    <div v-if="loading" class="loading">Загрузка...</div>

    <template v-else>
      <div class="editor-header">
        <div>
          <NuxtLink to="/" class="back">← Назад</NuxtLink>
          <h2>{{ carousel.title }}</h2>
        </div>
        <div class="header-actions">
          <span :class="`badge badge-${carousel.status}`">{{ statusLabel(carousel.status) }}</span>
          <button class="btn btn-secondary" :disabled="generating" @click="regenerate">
            {{ generating ? '⏳ Генерация...' : '🔄 Перегенерировать' }}
          </button>
          <button class="btn btn-success" :disabled="exporting" @click="doExport">
            {{ exporting ? '⏳ Экспорт...' : '📦 Экспорт ZIP' }}
          </button>
        </div>
      </div>

      <div v-if="carousel.status === 'generating'" class="generating-banner">
        ⏳ Идёт генерация слайдов... Обновится автоматически.
      </div>

      <div v-else-if="slides.length === 0" class="empty">
        Слайды ещё не сгенерированы
      </div>

      <div v-else class="editor-body">
        <div class="slides-panel">
          <div
            v-for="slide in slides" :key="slide.id"
            :class="['slide-thumb', activeSlide?.id === slide.id && 'active']"
            @click="activeSlide = {...slide}"
          >
            <div class="thumb-preview" :style="thumbStyle">
              <p class="thumb-title">{{ slide.title }}</p>
              <p class="thumb-body">{{ slide.body }}</p>
            </div>
            <span class="thumb-num">{{ slide.order }}</span>
          </div>
        </div>

        <div class="slide-editor">
          <div class="slide-preview" :style="previewStyle">
            <p v-if="carousel.show_header" class="slide-header-text">{{ carousel.header_text }}</p>
            <div class="slide-content">
              <h2 class="slide-title" :style="titleStyle">{{ activeSlide?.title }}</h2>
              <p class="slide-body-text" :style="bodyStyle">{{ activeSlide?.body }}</p>
              <p v-if="activeSlide?.footer_cta" class="slide-cta">{{ activeSlide.footer_cta }}</p>
            </div>
            <p v-if="carousel.show_footer" class="slide-footer-text">{{ carousel.footer_text }}</p>
          </div>

          <div class="edit-fields card">
            <div class="form-group">
              <label>Заголовок</label>
              <input v-model="activeSlide.title" @blur="saveSlide" />
            </div>
            <div class="form-group">
              <label>Текст</label>
              <textarea v-model="activeSlide.body" rows="4" @blur="saveSlide" />
            </div>
            <div class="form-group">
              <label>CTA / подпись</label>
              <input v-model="activeSlide.footer_cta" @blur="saveSlide" />
            </div>
          </div>
        </div>

        <div class="design-panel card">
          <h3>🎨 Дизайн</h3>

          <div class="form-group" style="margin-top:16px">
            <label>Шаблон</label>
            <div class="template-grid">
              <button
                v-for="t in templates" :key="t.value"
                :class="['template-btn', design.template === t.value && 'active']"
                @click="design.template = t.value; saveDesign()"
              >{{ t.label }}</button>
            </div>
          </div>

          <div class="form-group">
            <label>Цвет фона</label>
            <input type="color" v-model="design.bg_color" style="height:40px;padding:4px" @change="saveDesign" />
          </div>
          <div class="form-group">
            <label>Фото фона</label>
            <input 
              type="file" 
              accept="image/*" 
              style="padding:6px"
              @change="uploadBg" 
            />
            <div v-if="design.bg_image_url" style="margin-top:8px">
              <img :src="design.bg_image_url" style="width:100%;height:80px;object-fit:cover;border-radius:8px" />
              <button class="btn btn-danger" style="width:100%;margin-top:6px;padding:6px" @click="removeBg">Удалить фото</button>
            </div>
          </div>

          <div class="form-group" v-if="design.bg_image_url">
            <label>Затемнение: {{ Math.round((parseFloat(design.bg_dim) || 0) * 100) }}%</label>
            <input type="range" :value="design.bg_dim" min="0" max="0.9" step="0.1" @input="design.bg_dim = parseFloat($event.target.value)" @change="saveDesign" />
          </div>

          <div class="form-group">
            <label>Отступы: {{ design.padding }}px</label>
            <input type="range" v-model="design.padding" min="20" max="120" @change="saveDesign" />
          </div>

          <div class="form-group">
            <label>Выравнивание</label>
            <select v-model="design.alignment" @change="saveDesign">
              <option value="left">Левое</option>
              <option value="center">По центру</option>
              <option value="right">Правое</option>
            </select>
          </div>

          <div class="form-group">
            <label class="toggle-label">
              <input type="checkbox" v-model="design.show_header" @change="saveDesign" />
              Показывать шапку
            </label>
            <input v-if="design.show_header" v-model="design.header_text" placeholder="Текст шапки" @blur="saveDesign" style="margin-top:8px" />
          </div>

          <div class="form-group">
            <label class="toggle-label">
              <input type="checkbox" v-model="design.show_footer" @change="saveDesign" />
              Показывать подвал
            </label>
            <input v-if="design.show_footer" v-model="design.footer_text" placeholder="Текст подвала" @blur="saveDesign" style="margin-top:8px" />
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
const route = useRoute()
const api = useApi()

const loading = ref(true)
const generating = ref(false)
const exporting = ref(false)
const carousel = ref({})
const slides = ref([])
const activeSlide = ref(null)

const design = ref({
  template: 'classic',
  bg_color: '#ffffff',
  padding: 60,
  alignment: 'left',
  show_header: false,
  header_text: '',
  show_footer: true,
  footer_text: ''
})

const templates = [
  { value: 'classic', label: '📄 Classic' },
  { value: 'bold', label: '⚡ Bold' },
  { value: 'minimal', label: '🤍 Minimal' }
]

const templateColors = {
  classic: { bg: '#ffffff', title: '#000000', body: '#333333' },
  bold: { bg: '#000000', title: '#ffffff', body: '#cccccc' },
  minimal: { bg: '#f5f5f5', title: '#222222', body: '#555555' }
}

const currentTemplate = computed(() => templateColors[design.value.template] || templateColors.classic)
const previewStyle = computed(() => {
  const style = {
    padding: `${design.value.padding}px`,
    textAlign: design.value.alignment,
    position: 'relative'
  }
  if (design.value.bg_image_url) {
    style.backgroundImage = `url(${design.value.bg_image_url})`
    style.backgroundSize = 'cover'
    style.backgroundPosition = 'center'
  } else {
    style.background = design.value.bg_color || currentTemplate.value.bg
  }
  return style
})
const thumbStyle = computed(() => ({ background: design.value.bg_color || currentTemplate.value.bg }))
const titleStyle = computed(() => ({ color: currentTemplate.value.title }))
const bodyStyle = computed(() => ({ color: currentTemplate.value.body }))
const statusLabel = (s) => ({ draft: 'Черновик', generating: '⏳ Генерация', ready: '✅ Готово', failed: '❌ Ошибка' }[s] || s)

const load = async () => {
  const [c, s] = await Promise.all([
    api.getCarousel(route.params.id),
    api.getSlides(route.params.id)
  ])
  carousel.value = c
  slides.value = s
  if (s.length > 0) activeSlide.value = { ...s[0] }
  Object.assign(design.value, {
    template: c.template,
    bg_color: c.bg_color,
    padding: c.padding,
    alignment: c.alignment,
    show_header: c.show_header,
    header_text: c.header_text || '',
    show_footer: c.show_footer,
    footer_text: c.footer_text || ''
  })
  loading.value = false
  if (c.status === 'generating') setTimeout(load, 3000)
}

const saveSlide = async () => {
  if (!activeSlide.value) return
  await api.updateSlide(carousel.value.id, activeSlide.value.id, {
    title: activeSlide.value.title,
    body: activeSlide.value.body,
    footer_cta: activeSlide.value.footer_cta
  })
  const idx = slides.value.findIndex(s => s.id === activeSlide.value.id)
  if (idx !== -1) slides.value[idx] = { ...activeSlide.value }
}

const uploadBg = async (e) => {
  const file = e.target.files[0]
  if (!file) return
  const result = await api.uploadAsset(file)
  design.value.bg_image_url = result.url
  await saveDesign()
}

const removeBg = async () => {
  design.value.bg_image_url = null
  await saveDesign()
}


const saveDesign = async () => {
  await api.updateDesign(carousel.value.id, design.value)
}

const regenerate = async () => {
  generating.value = true
  try {
    await api.createGeneration(carousel.value.id)
    carousel.value.status = 'generating'
    setTimeout(load, 3000)
  } finally {
    generating.value = false
  }
}

const doExport = async () => {
  exporting.value = true
  try {
    const exp = await api.createExport(carousel.value.id)
    let result = exp
    while (result.status === 'queued' || result.status === 'running') {
      await new Promise(r => setTimeout(r, 2000))
      result = await api.getExport(result.id)
    }
    if (result.zip_url) {
      // Принудительное скачивание
      const a = document.createElement('a')
      a.href = result.zip_url
      a.download = `carousel-${carousel.value.title}.zip`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
    } else {
      alert('Ошибка экспорта')
    }
  } finally {
    exporting.value = false
  }
}

onMounted(load)
</script>

<style scoped>
.editor-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; flex-wrap: wrap; gap: 12px; }
.editor-header h2 { font-size: 22px; margin-top: 4px; }
.back { color: #6c47ff; text-decoration: none; font-size: 14px; }
.header-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
.generating-banner { background: #fff3cd; border: 1px solid #ffc107; border-radius: 8px; padding: 16px; text-align: center; margin-bottom: 20px; }
.empty { text-align: center; padding: 60px; color: #888; }
.editor-body { display: grid; grid-template-columns: 160px 1fr 280px; gap: 20px; }
.slides-panel { display: flex; flex-direction: column; gap: 10px; }
.slide-thumb { border: 2px solid #eee; border-radius: 8px; overflow: hidden; cursor: pointer; position: relative; }
.slide-thumb.active { border-color: #6c47ff; }
.thumb-preview { height: 90px; padding: 8px; overflow: hidden; }
.thumb-title { font-size: 9px; font-weight: 700; margin-bottom: 4px; }
.thumb-body { font-size: 8px; opacity: 0.7; }
.thumb-num { position: absolute; top: 4px; right: 6px; font-size: 10px; color: #888; }
.slide-editor { display: flex; flex-direction: column; gap: 16px; }
.slide-preview { aspect-ratio: 4/5; border-radius: 12px; display: flex; flex-direction: column; box-shadow: 0 4px 20px rgba(0,0,0,0.12); overflow: hidden; min-height: 300px; }
.slide-header-text, .slide-footer-text { padding: 8px 16px; font-size: 12px; color: #888; }
.slide-content { flex: 1; padding: 16px; display: flex; flex-direction: column; justify-content: center; gap: 12px; }
.slide-title { font-size: 22px; font-weight: 700; line-height: 1.3; }
.slide-body-text { font-size: 14px; line-height: 1.6; }
.slide-cta { font-size: 13px; font-weight: 600; color: #6c47ff; margin-top: 8px; }
.design-panel h3 { font-size: 16px; font-weight: 700; }
.template-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6px; }
.template-btn { padding: 8px 4px; border: 2px solid #eee; border-radius: 8px; background: white; cursor: pointer; font-size: 11px; font-weight: 600; }
.template-btn.active { border-color: #6c47ff; color: #6c47ff; background: #f0ebff; }
.toggle-label { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; cursor: pointer; }
.toggle-label input[type=checkbox] { width: auto; }
@media (max-width: 768px) {
  .editor-body { grid-template-columns: 1fr; }
  .slides-panel { flex-direction: row; overflow-x: auto; }
  .slide-thumb { min-width: 100px; }
}
</style>