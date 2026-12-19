<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { ArrowRight, PencilLine } from '@lucide/vue'

const topics = ['Frontend', 'Backend', 'Mobile dev', 'Game dev', 'Web']
const index = ref(0)
let timer
const admin = import.meta.env.VITE_ADMIN_URL || 'http://127.0.0.1:8000/admin/'
const isDemo = import.meta.env.MODE === 'demo'
const dialog = ref(null)

onMounted(() => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  timer = setInterval(() => { index.value = (index.value + 1) % topics.length }, 3500)
})
onUnmounted(() => clearInterval(timer))

function openAdmin(event) {
  if (!isDemo) return
  event.preventDefault()
  dialog.value.showModal()
}
</script>

<template>
  <div class="hero-copy">
    <div class="topic" aria-hidden="true">
      <span class="prompt">&gt;_</span> {{ topics[index] }}<span class="caret"></span>
    </div>
    <h1>Блог для<br><span>разработчиков</span></h1>
    <p>Пишем о коде, разбираем ошибки и делимся решениями, которые пригодились нам в работе.</p>
    <div class="actions">
      <RouterLink to="/blog" class="btn primary">Читать блог <ArrowRight :size="20" /></RouterLink>
      <a :href="admin" class="btn" @click="openAdmin"><PencilLine :size="19" /> Создать пост</a>
    </div>
    <dialog v-if="isDemo" ref="dialog" aria-labelledby="admin-title">
      <h2 id="admin-title">Создание статьи</h2>
      <p>В демоверсии можно читать примеры статей. Для публикации запустите сервер Django и войдите в панель администратора.</p>
      <div class="actions">
        <a class="btn primary" :href="admin" target="_blank" rel="noopener">Открыть Django</a>
        <button class="btn" @click="dialog.close()">Закрыть</button>
      </div>
    </dialog>
  </div>
</template>
