<script setup>
import { watch } from 'vue'
import { useRoute } from 'vue-router'
import { useStore } from '@/store/store'
import { LoadState } from '@/helpers/enums'
import PostNavigation from '@/components/Post/PostNavigation.vue'
import PostContent from '@/components/Post/PostContent.vue'
import PostContentSkeleton from '@/components/Helpers/PostContentSkeleton.vue'
import LoadError from '@/components/Helpers/LoadError.vue'

const store = useStore()
const route = useRoute()
function load() {
  if (route.name === 'Post') store.fetchCurrentPost(route.params.id)
}
watch(() => route.params.id, load, { immediate: true })
watch(() => store.currentPost?.title, title => {
  if (title && route.name === 'Post') document.title = title + ' — DevNotes'
})
</script>

<template>
  <main class="wrap narrow reader">
    <LoadError v-if="store.state === LoadState.ERROR || store.state === LoadState.NOT_FOUND"
               :missing="store.state === LoadState.NOT_FOUND" @retry="load" />
    <template v-else-if="store.currentPost">
      <PostNavigation :prev_id="store.currentPost.prev_id" :next_id="store.currentPost.next_id" />
      <PostContent :post="store.currentPost" />
    </template>
    <PostContentSkeleton v-else />
  </main>
</template>
