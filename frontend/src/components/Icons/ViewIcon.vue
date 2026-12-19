<script setup>
import { Eye } from '@lucide/vue'
defineProps({ views: [Number, String] })
</script>
<template>
  <span class="view-count" :aria-label="'Просмотры: ' + (views ?? 0)">
    <Eye :size="17" aria-hidden="true" /> {{ views ?? 0 }}
  </span>
</template>
