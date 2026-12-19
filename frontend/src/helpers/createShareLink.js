import router from '@/router'

export const createShareLink = id => new URL(
  router.resolve({ name: 'Post', params: { id } }).href,
  window.location.href
).href
