<script setup>
import { computed } from 'vue'
import { useStore } from '@/store/store'
import { LoadState } from '@/helpers/enums'
import PostItem from '@/components/Post/PostItem.vue'
import PostItemSkeleton from '@/components/Helpers/PostItemSkeleton.vue'
import LoadError from '@/components/Helpers/LoadError.vue'

const store = useStore()
const props = defineProps({ query: String })
defineEmits(['clear'])
const filtered = computed(() => {
  const term = props.query.trim().toLowerCase().replace(/^#/, '')
  if (!term) return store.posts
  return store.posts.filter(post => [post.title, post.category?.title, post.content]
    .some(field => field?.toLowerCase().includes(term)))
})
</script>
<template>
  <div v-if="store.state === LoadState.ERROR">
    <LoadError @retry="store.fetchPosts()" />
  </div>
  <div v-else-if="store.state !== LoadState.LOADED" class="cards" role="status" aria-label="Загружаем статьи">
    <PostItemSkeleton v-for="i in 3" :key="i" />
  </div>
  <div v-else-if="!store.posts.length" class="notice"><h2>Публикаций пока нет</h2></div>
  <div v-else-if="!filtered.length" class="notice" role="status">
    <h2>Статей по этому запросу нет</h2>
    <button class="btn" @click="$emit('clear')">Показать все статьи</button>
  </div>
  <div v-else class="cards">
    <PostItem v-for="item in filtered" :key="item.id" :item="item" />
  </div>
</template>
