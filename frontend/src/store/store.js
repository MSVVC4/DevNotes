import { ref } from 'vue'
import { defineStore } from 'pinia'
import { LoadState } from '@/helpers/enums'

const api = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1/posts/'
const images = new URL(import.meta.env.VITE_IMG_PATH || '/', window.location.origin)

function formatPost(data) {
  return {
    ...data,
    image: data.image ? new URL(data.image, images).href : null,
    created_at: data.created_at ? new Date(data.created_at) : null
  }
}

async function request(id, signal) {
  if (import.meta.env.MODE === 'demo') {
    const { examples } = await import('../demo/articles.js')
    return id == null ? examples : examples.find(post => String(post.id) === String(id))
  }
  const response = await fetch(id == null ? api : api + encodeURIComponent(id) + '/', { signal })
  if (response.status === 404 && id != null) return null
  if (!response.ok) throw new Error('HTTP ' + response.status)
  const json = await response.json()
  return json && 'results' in json ? json.results : json
}

export const useStore = defineStore('store', () => {
  const posts = ref([])
  const currentPost = ref(null)
  const state = ref(LoadState.INIT)
  let controller

  async function load(id) {
    controller?.abort()
    controller = new AbortController()
    const active = controller
    const timeout = setTimeout(() => active.abort(), 12000)
    state.value = LoadState.LOADING
    currentPost.value = null
    try {
      const result = await request(id, active.signal)
      if (active !== controller) return
      if (id == null) {
        posts.value = result.map(formatPost)
      } else {
        const post = Array.isArray(result) ? result[0] : result
        if (!post) {
          state.value = LoadState.NOT_FOUND
          return
        }
        currentPost.value = formatPost(post)
      }
      state.value = LoadState.LOADED
    } catch {
      if (active === controller) state.value = LoadState.ERROR
    } finally {
      clearTimeout(timeout)
    }
  }

  return { posts, currentPost, state, fetchPosts: () => load(), fetchCurrentPost: id => load(id) }
})
