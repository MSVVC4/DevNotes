<script setup>
import { Search, X } from '@lucide/vue'
import { ref } from 'vue'

const query = defineModel({ type: String, default: '' })
const input = ref(null)
function clear() {
  query.value = ''
  input.value.focus()
}
</script>
<template>
  <div class="search" role="search">
    <Search :size="19" aria-hidden="true" />
    <input ref="input" v-model="query" type="text" inputmode="search" aria-label="Поиск по статьям"
           placeholder="Найти статью или тему" @keydown.esc="clear">
    <button v-if="query" type="button" aria-label="Очистить поиск" @click="clear">
      <X :size="18" />
    </button>
  </div>
</template>
