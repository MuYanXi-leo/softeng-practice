<template>
  <nav
    class="bottom-nav fixed bottom-0 left-1/2 z-30 grid w-full max-w-[430px] -translate-x-1/2 grid-cols-4 border-t border-slate-200 bg-white/95 px-3 pt-2"
  >
    <RouterLink
      v-for="item in items"
      :key="item.path"
      class="tab relative grid min-h-12 place-items-center gap-0.5 rounded-lg text-xs font-bold text-slate-500 transition-colors"
      :to="item.path"
    >
      <span v-if="item.path === '/cart'" class="tab-icon cart-outline-icon" aria-hidden="true" />
      <span v-else-if="item.path === '/profile'" class="tab-icon user-icon" aria-hidden="true" />
      <img v-else-if="item.image" class="h-[22px] w-[22px] object-contain" :src="item.image" :alt="item.label" />
      <span v-else class="tab-icon text-[19px] leading-none">{{ item.icon }}</span>
      <span>{{ item.label }}</span>
      <em
        v-if="item.path === '/cart' && cartCount"
        class="absolute right-[18px] top-1 h-[18px] min-w-[18px] rounded-full bg-red-500 px-[5px] text-center text-[11px] not-italic leading-[18px] text-white"
      >
        {{ cartCount }}
      </em>
    </RouterLink>
  </nav>
</template>

<script setup>
import { cartCount } from '../stores/shopStore'

const items = [
  { path: '/home', label: '首页', icon: '⌂' },
  { path: '/category', label: '分类', icon: '☰' },
  { path: '/cart', label: '购物车', icon: 'cart' },
  { path: '/profile', label: '我的', icon: 'user' }
]
</script>

<style scoped>
.bottom-nav {
  padding-bottom: calc(8px + env(safe-area-inset-bottom));
  backdrop-filter: blur(16px);
}

.tab.router-link-active {
  background: #ecfbf9;
  color: #079083;
}

.cart-outline-icon {
  position: relative;
  width: 26px;
  height: 22px;
}

.cart-outline-icon::before {
  position: absolute;
  top: 6px;
  left: 5px;
  width: 17px;
  height: 10px;
  border: 2px solid currentColor;
  border-radius: 2px 2px 4px 4px;
  content: "";
}

.cart-outline-icon::after {
  position: absolute;
  inset: 0;
  background:
    linear-gradient(currentColor, currentColor) 1px 4px / 7px 2px no-repeat,
    linear-gradient(currentColor, currentColor) 6px 4px / 4px 2px no-repeat,
    radial-gradient(circle at 10px 19px, currentColor 0 2px, transparent 2.2px),
    radial-gradient(circle at 20px 19px, currentColor 0 2px, transparent 2.2px);
  content: "";
}

.user-icon {
  position: relative;
  width: 22px;
  height: 22px;
}

.user-icon::before {
  position: absolute;
  top: 2px;
  left: 7px;
  width: 10px;
  height: 10px;
  background: currentColor;
  border-radius: 50%;
  content: "";
}

.user-icon::after {
  position: absolute;
  right: 3px;
  bottom: 1px;
  left: 3px;
  height: 8px;
  background: currentColor;
  border-radius: 11px 11px 4px 4px;
  content: "";
}
</style>
