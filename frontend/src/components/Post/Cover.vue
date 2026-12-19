<script setup>
import { ref, watch } from 'vue'
import { CodeXml } from '@lucide/vue'
const props = defineProps({ image: String, eager: Boolean })
const failed = ref(false)
watch(() => props.image, () => { failed.value = false })
</script>
<template>
  <div class="cover" aria-hidden="true">
    <img v-if="image && !failed" :src="image" alt="" :loading="eager ? 'eager' : 'lazy'" @error="failed = true">
    <CodeXml v-else :size="68" :stroke-width="1.5" />
  </div>
</template>
