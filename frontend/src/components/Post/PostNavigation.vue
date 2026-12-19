<script setup>
import { ArrowLeft, ChevronLeft, ChevronRight } from '@lucide/vue'
defineProps({ prev_id: [Number, String], next_id: [Number, String] })
</script>
<template>
  <nav class="post-nav" aria-label="Навигация по статьям">
    <RouterLink class="all-posts" to="/blog"><ArrowLeft :size="18" /> Все статьи</RouterLink>
    <button :disabled="prev_id == null" aria-label="Предыдущая статья" title="Предыдущая статья"
            @click="$router.push({ name: 'Post', params: { id: prev_id } })">
      <ChevronLeft :size="20" />
    </button>
    <button :disabled="next_id == null" aria-label="Следующая статья" title="Следующая статья"
            @click="$router.push({ name: 'Post', params: { id: next_id } })">
      <ChevronRight :size="20" />
    </button>
  </nav>
</template>
