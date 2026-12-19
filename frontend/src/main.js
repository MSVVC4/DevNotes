import '@fontsource-variable/manrope'
import './assets/index.css'
import './assets/articles.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

createApp(App).use(createPinia()).use(router).mount('#app')
