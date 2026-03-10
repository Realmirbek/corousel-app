<template>
  <div class="create-page">
    <h1>Новая карусель</h1>

    <div class="card" style="max-width: 600px; margin-top: 24px;">
      <div class="form-group">
        <label>Название карусели</label>
        <input v-model="form.title" placeholder="Например: 5 советов по продуктивности" />
      </div>

      <div class="form-group">
        <label>Способ создания</label>
        <div class="source-tabs">
          <button
            v-for="t in sourceTypes" :key="t.value"
            :class="['tab', form.source_type === t.value && 'active']"
            @click="form.source_type = t.value"
          >{{ t.label }}</button>
        </div>
      </div>

      <div class="form-group">
        <label>{{ sourceLabel }}</label>
        <textarea v-model="form.source_payload" :placeholder="sourcePlaceholder" rows="5" />
      </div>

      <div class="row">
        <div class="form-group">
          <label>Кол-во слайдов</label>
          <select v-model="form.slides_count">
            <option v-for="n in [6,7,8,9,10]" :key="n" :value="n">{{ n }}</option>
          </select>
        </div>
        <div class="form-group">
          <label>Язык</label>
          <select v-model="form.language">
            <option value="RU">Русский</option>
            <option value="EN">English</option>
            <option value="FR">Français</option>
          </select>
        </div>
      </div>

      <div class="form-group">
        <label>Стиль текста (пример поста)</label>
        <textarea v-model="form.style_hint" placeholder="Вставь пример своего поста — ИИ подстроится под твой стиль" rows="3" />
      </div>

      <button class="btn btn-primary" style="width:100%" :disabled="loading" @click="submit">
        {{ loading ? 'Создаём...' : '🚀 Создать и сгенерировать' }}
      </button>
    </div>
  </div>
</template>

<script setup>
const api = useApi()
const router = useRouter()
const loading = ref(false)

const form = ref({
  title: '',
  source_type: 'text',
  source_payload: '',
  slides_count: 8,
  language: 'RU',
  style_hint: ''
})

const sourceTypes = [
  { value: 'text', label: '📝 Из текста' },
  { value: 'video', label: '🎥 Из видео' },
  { value: 'links', label: '🔗 Из ссылок' }
]

const sourceLabel = computed(() => ({
  text: 'Текст или черновик поста',
  video: 'Ссылка на видео или описание',
  links: 'Ссылки и заметки'
}[form.value.source_type]))

const sourcePlaceholder = computed(() => ({
  text: 'Вставь текст из которого нужно сделать карусель...',
  video: 'https://youtube.com/watch?v=... или описание видео',
  links: 'https://example.com\nhttps://example2.com\n- заметка 1\n- заметка 2'
}[form.value.source_type]))

const submit = async () => {
  if (!form.value.title || !form.value.source_payload) {
    alert('Заполни название и содержимое!')
    return
  }
  loading.value = true
  try {
    const carousel = await api.createCarousel(form.value)
    await api.createGeneration(carousel.id)
    router.push(`/editor/${carousel.id}`)
  } catch (e) {
    alert('Ошибка: ' + e.message)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.create-page h1 { font-size: 28px; }
.source-tabs { display: flex; gap: 8px; }
.tab { padding: 8px 16px; border: 2px solid #ddd; border-radius: 8px; background: white; cursor: pointer; font-size: 14px; font-weight: 600; }
.tab.active { border-color: #6c47ff; color: #6c47ff; background: #f0ebff; }
.row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
</style>