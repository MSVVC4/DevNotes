<script setup>
import { Clock } from '@lucide/vue'
import formatDate from '@/helpers/formateDate'
import PostIcons from './PostIcons.vue'
import Cover from './Cover.vue'
defineProps({ post: { type: Object, required: true } })
</script>
<template>
  <article class="story">
    <div class="meta">
      <span class="tag" v-if="post.category?.title">#{{ post.category.title }}</span>
      <span>{{ formatDate(post.created_at) }}</span>
      <span v-if="post.read_time" class="read-time"><Clock :size="16" /> {{ post.read_time }} мин чтения</span>
    </div>
    <h1>{{ post.title }}</h1>
    <Cover v-if="post.image" :image="post.image" eager />
    <p class="story-text">{{ post.content }}</p>
    <PostIcons :post="post" />
  </article>
</template>
