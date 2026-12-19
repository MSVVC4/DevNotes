<script setup>
import Search from '@/components/Search.vue'
const query = defineModel({ type: String, default: '' })
</script>
<template>
  <div class="feed-heading">
    <h1>Статьи</h1>
    <Search v-model="query" />
  </div>
</template>
