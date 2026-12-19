<script setup>
import { ref } from 'vue'
import { Moon, Sun } from '@lucide/vue'

const dark = ref(document.documentElement.dataset.theme === 'dark')
function toggleTheme() {
  dark.value = !dark.value
  const theme = dark.value ? 'dark' : 'light'
  document.documentElement.dataset.theme = theme
  try { localStorage.setItem('devnotes-theme', theme) } catch { /* Частный режим */ }
}
</script>

<template>
  <header class="site-header">
    <div class="wrap header-inner">
      <RouterLink class="brand" to="/" aria-label="DevNotes, на главную">
        <img src="/mark.svg" width="40" height="40" alt="">
        DevNotes
      </RouterLink>
      <nav aria-label="Основное меню">
        <RouterLink to="/">Главная</RouterLink>
        <RouterLink to="/blog" :class="{ 'is-section': $route.name === 'Post' }">Статьи</RouterLink>
        <RouterLink to="/about">О проекте</RouterLink>
      </nav>
      <button class="theme-switch" type="button" aria-label="Тёмная тема" :aria-pressed="dark"
        :title="dark ? 'Включить светлую тему' : 'Включить тёмную тему'" @click="toggleTheme">
        <Sun v-if="dark" :size="21" />
        <Moon v-else :size="21" />
      </button>
    </div>
  </header>
</template>
