import { createRouter, createWebHistory, createWebHashHistory } from 'vue-router'

const router = createRouter({
  history: import.meta.env.MODE === 'demo' ? createWebHashHistory() : createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'Home', component: () => import('../views/Home.vue') },
    { path: '/blog', name: 'Blog', component: () => import('../views/Blog.vue') },
    { path: '/about', name: 'About', component: () => import('../views/About.vue') },
    { path: '/blog/post/:id', name: 'Post', component: () => import('../views/Post.vue') }
  ],
  scrollBehavior(to, from, position) {
    return position || { top: 0 }
  }
})

const titles = { Home: 'Блог для разработчиков', About: 'О проекте', Blog: 'Статьи', Post: 'Статья' }
router.afterEach(to => { document.title = (titles[to.name] || 'Блог') + ' — DevNotes' })

export default router
