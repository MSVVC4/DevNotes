<script setup>
import formatDate from '@/helpers/formateDate'
import Cover from './Cover.vue'
import PostIcons from './PostIcons.vue'
defineProps({ item: { type: Object, required: true } })
</script>

<template>
  <article class="card">
    <Cover :image="item.image" />
    <div class="card-body">
      <div class="meta">
        <span v-if="item.category?.title" class="tag">#{{ item.category.title }}</span>
        <span>{{ formatDate(item.created_at) }}</span>
      </div>
      <h2>
        <RouterLink :to="{ name: 'Post', params: { id: item.id } }">{{ item.title }}</RouterLink>
      </h2>
      <p>{{ item.content }}</p>
      <PostIcons :post="item" />
    </div>
  </article>
</template>
