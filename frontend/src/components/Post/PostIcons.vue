<script setup>
import ShareIcon from '../Icons/ShareIcon.vue'
import ViewIcon from '../Icons/ViewIcon.vue'
defineProps({ post: { type: Object, required: true } })
</script>
<template>
  <div class="post-actions">
    <ViewIcon :views="post.view_count" />
    <ShareIcon :key="post.id" :itemID="post.id" />
  </div>
</template>
