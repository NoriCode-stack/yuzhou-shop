import { createRouter, createWebHashHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'home', component: () => import('../views/Home.vue') },
  { path: '/products', name: 'products', component: () => import('../views/ProductList.vue') },
  { path: '/product/:id', name: 'productDetail', component: () => import('../views/ProductDetail.vue') },
  { path: '/login', name: 'login', component: () => import('../views/Login.vue') },
  { path: '/register', name: 'register', component: () => import('../views/Register.vue') },
  { path: '/cart', name: 'cart', component: () => import('../views/Cart.vue'), meta: { auth: true } },
  { path: '/order/confirm', name: 'orderConfirm', component: () => import('../views/OrderConfirm.vue'), meta: { auth: true } },
  { path: '/orders', name: 'orders', component: () => import('../views/OrderList.vue'), meta: { auth: true } },
  { path: '/order/:id', name: 'orderDetail', component: () => import('../views/OrderDetail.vue'), meta: { auth: true } },
  { path: '/user', name: 'user', component: () => import('../views/UserCenter.vue'), meta: { auth: true } },
  { path: '/address', name: 'address', component: () => import('../views/AddressList.vue'), meta: { auth: true } },
  { path: '/favorites', name: 'favorites', component: () => import('../views/Favorites.vue'), meta: { auth: true } },
  { path: '/artisans', name: 'artisans', component: () => import('../views/ArtisanList.vue') },
  { path: '/artisan/:id', name: 'artisanDetail', component: () => import('../views/ArtisanDetail.vue') },
  { path: '/herb', name: 'herb', component: () => import('../views/HerbTrace.vue') },
  { path: '/admin', name: 'admin', component: () => import('../views/Admin.vue'), meta: { auth: true, admin: true } }
]

const router = createRouter({ history: createWebHashHistory(), routes })

router.beforeEach((to) => {
  if (to.meta.auth && !localStorage.getItem('token')) {
    return { path: '/login', query: { redirect: to.fullPath } }
  }
  if (to.meta.admin) {
    const cached = JSON.parse(localStorage.getItem('user') || 'null')
    if (!cached || cached.role !== 'ADMIN') {
      return { path: '/' }
    }
  }
  return true
})

export default router
