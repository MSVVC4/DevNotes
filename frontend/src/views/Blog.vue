<script setup>
import { ref, onMounted } from 'vue'
import { useStore } from '@/store/store'
import BlogHeader from '@/components/Blog/BlogHeader.vue'
import BlogPosts from '@/components/Blog/BlogPosts.vue'

const store = useStore()
const query = ref('')
onMounted(store.fetchPosts)
</script>

<template>
  <main class="wrap feed">
    <BlogHeader v-model="query" />
    <BlogPosts :query="query" @clear="query = ''" />
  </main>
</template>
