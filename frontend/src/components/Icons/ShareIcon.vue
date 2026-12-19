<script setup>
import { ref, onUnmounted } from 'vue'
import { Link2, Check } from '@lucide/vue'
import { createShareLink } from '@/helpers/createShareLink'

const props = defineProps({ itemID: [Number, String] })
const copied = ref(false)
let timer

async function copyLink() {
  const link = createShareLink(props.itemID)
  try {
    await navigator.clipboard.writeText(link)
    copied.value = true
    clearTimeout(timer)
    timer = setTimeout(() => { copied.value = false }, 2000)
  } catch {
    window.prompt('Скопируйте ссылку на статью', link)
  }
}
onUnmounted(() => clearTimeout(timer))
</script>
<template>
  <button class="share" type="button" @click="copyLink">
    <Check v-if="copied" :size="17" /><Link2 v-else :size="18" />
    <span aria-live="polite">{{ copied ? 'Скопировано' : 'Копировать ссылку' }}</span>
  </button>
</template>
