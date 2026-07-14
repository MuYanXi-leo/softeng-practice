<template>
  <main class="phone-shell">
    <PageHeader title="购物车" />
    <section class="page with-header cart-page pb-[142px]">
      <div v-if="items.length" class="grid gap-2.5">
        <article
          v-for="item in items"
          :key="`${item.productId}-${item.spec}`"
          class="card relative grid grid-cols-[28px_82px_1fr] gap-2.5 p-3"
        >
          <button
            class="h-6 w-6 self-center rounded-full font-black"
            :class="item.selected ? 'bg-teal-500 text-white' : 'bg-slate-200 text-transparent'"
            type="button"
            @click="toggleCartItem(item.productId, item.spec)"
          >
            ✓
          </button>
          <img class="h-[82px] w-[82px] rounded-lg object-cover" :src="item.product.image" :alt="item.product.name" />
          <div class="min-w-0 pr-[18px]">
            <h2 class="product-title mb-1 text-sm leading-5">{{ item.product.name }}</h2>
            <p class="mb-2 text-xs text-slate-500">{{ item.spec }}</p>
            <div class="flex items-center justify-between gap-2">
              <strong class="price">{{ currency(item.product.price) }}</strong>
              <div class="grid grid-cols-[28px_30px_28px] items-center overflow-hidden rounded-lg bg-slate-100 text-center">
                <button class="h-7 bg-transparent font-black text-slate-700" type="button" @click="change(item, -1)">−</button>
                <span class="text-[13px] font-extrabold">{{ item.quantity }}</span>
                <button class="h-7 bg-transparent font-black text-slate-700" type="button" @click="change(item, 1)">＋</button>
              </div>
            </div>
          </div>
          <button
            class="absolute right-2 top-1.5 bg-transparent text-[22px] text-slate-400"
            type="button"
            @click="removeFromCart(item.productId, item.spec)"
          >
            ×
          </button>
        </article>
      </div>

      <div v-else class="empty-state card">
        <div>
          <strong>购物车还是空的</strong>
          <p class="muted">去首页挑选几件潮流好物吧。</p>
          <RouterLink class="primary-btn mt-3.5 inline-grid place-items-center" to="/home">去逛逛</RouterLink>
        </div>
      </div>
    </section>

    <footer
      class="checkout-bar fixed left-1/2 z-[31] flex w-full max-w-[430px] -translate-x-1/2 items-center justify-between gap-2 border-t border-slate-200 bg-white px-3.5 py-2.5"
    >
      <div>
        <span class="block text-xs text-slate-500">合计</span>
        <strong class="price text-[22px]">{{ currency(selectedTotal) }}</strong>
      </div>
      <RouterLink class="dark-btn grid min-w-[130px] place-items-center" to="/checkout">去结算</RouterLink>
    </footer>
    <BottomNav />
  </main>
</template>

<script setup>
import { computed } from 'vue'
import BottomNav from '../components/BottomNav.vue'
import PageHeader from '../components/PageHeader.vue'
import { cartItems, removeFromCart, selectedTotal, toggleCartItem, updateCartQuantity } from '../stores/shopStore'
import { currency } from '../utils/format'

const items = computed(() => cartItems())

function change(item, delta) {
  updateCartQuantity(item.productId, item.spec, item.quantity + delta)
}
</script>

<style scoped>
.product-title {
  display: -webkit-box;
  overflow: hidden;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

.checkout-bar {
  bottom: calc(64px + env(safe-area-inset-bottom));
}
</style>
