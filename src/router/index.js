import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/home' },
  { path: '/home', name: 'home', component: () => import('../views/HomeView.vue'), meta: { tab: true } },
  { path: '/category', name: 'category', component: () => import('../views/CategoryView.vue'), meta: { tab: true } },
  { path: '/search', name: 'search', component: () => import('../views/SearchView.vue') },
  { path: '/search/result', name: 'searchResult', component: () => import('../views/SearchResultView.vue') },
  { path: '/product/:id', name: 'product', component: () => import('../views/ProductDetailView.vue') },
  { path: '/auth-service', name: 'authService', component: () => import('../views/AuthServiceView.vue') },
  { path: '/cart', name: 'cart', component: () => import('../views/CartView.vue'), meta: { tab: true } },
  { path: '/checkout', name: 'checkout', component: () => import('../views/CheckoutView.vue') },
  { path: '/orders', name: 'orders', component: () => import('../views/OrdersView.vue') },
  { path: '/profile', name: 'profile', component: () => import('../views/ProfileView.vue'), meta: { tab: true } }
]

export default createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  }
})
