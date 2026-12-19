<script setup>
import { RotateCw } from '@lucide/vue'
defineProps({ missing: Boolean })
defineEmits(['retry'])
</script>
<template>
  <div class="notice" role="alert">
    <template v-if="missing">
      <h2>Статья не найдена</h2>
      <p>Проверьте ссылку или выберите другой материал в ленте.</p>
      <RouterLink class="btn" to="/blog">К статьям</RouterLink>
    </template>
    <template v-else>
      <h2>Не удалось загрузить данные</h2>
      <p>Проверьте подключение к серверу и повторите попытку.</p>
      <button class="btn" @click="$emit('retry')"><RotateCw :size="17" /> Попробовать снова</button>
    </template>
  </div>
</template>
