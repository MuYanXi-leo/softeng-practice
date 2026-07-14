<template>
  <main class="phone-shell">
    <PageHeader title="订单结算" back />
    <section class="page with-header no-tab checkout-page pb-24">
      <section class="card p-3.5">
        <span class="text-xs font-black text-teal-700">默认收货地址</span>
        <h2 class="my-2 text-[17px] font-extrabold">{{ store.address.name }} {{ store.address.phone }}</h2>
        <p class="m-0 text-[13px] text-slate-500">{{ store.address.detail }}</p>
      </section>

      <section class="section">
        <SectionTitle title="商品清单" />
        <div v-if="items.length" class="card px-3 py-1">
          <div
            v-for="item in items"
            :key="`${item.productId}-${item.spec}`"
            class="grid grid-cols-[66px_1fr_auto] items-center gap-2.5 border-b border-slate-100 py-2.5 last:border-b-0"
          >
            <img class="h-[66px] w-[66px] rounded-lg object-cover" :src="item.product.image" :alt="item.product.name" />
            <div>
              <h3 class="product-title mb-1 text-sm leading-5">{{ item.product.name }}</h3>
              <p class="m-0 text-[13px] text-slate-500">{{ item.spec }} · x{{ item.quantity }}</p>
            </div>
            <strong>{{ currency(item.product.price * item.quantity) }}</strong>
          </div>
        </div>
        <div v-else class="empty-state card small-empty">
          <div>
            <strong>暂无待结算商品</strong>
            <RouterLink class="primary-btn mt-3 inline-grid place-items-center" to="/home">返回首页</RouterLink>
          </div>
        </div>
      </section>

      <section class="section card grid gap-2.5 p-3.5">
        <div class="flex items-center justify-between gap-2.5"><span class="text-slate-500">商品金额</span><strong>{{ currency(selectedTotal) }}</strong></div>
        <div class="flex items-center justify-between gap-2.5"><span class="text-slate-500">运费</span><strong>¥0</strong></div>
        <div class="flex items-center justify-between gap-2.5"><span class="text-slate-500">查验服务</span><strong>已包含</strong></div>
      </section>
    </section>

    <footer
      class="submit-bar fixed bottom-0 left-1/2 z-30 flex w-full max-w-[430px] -translate-x-1/2 items-center justify-between gap-2.5 border-t border-slate-200 bg-white px-3.5 pt-2.5"
    >
      <div>
        <span class="block text-xs text-slate-500">应付</span>
        <strong class="price text-[22px]">{{ currency(selectedTotal) }}</strong>
      </div>
      <button class="dark-btn min-w-[138px] disabled:cursor-not-allowed disabled:bg-slate-300" type="button" :disabled="!items.length" @click="submit">提交订单</button>
    </footer>
  </main>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import PageHeader from '../components/PageHeader.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { createOrder, selectedCartItems, selectedTotal, store } from '../stores/shopStore'
import { currency } from '../utils/format'

const router = useRouter()
const items = computed(() => selectedCartItems())

function submit() {
  const order = createOrder()
  if (order) router.push('/orders')
}
</script>

<style scoped>
.product-title {
  display: -webkit-box;
  overflow: hidden;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

.small-empty {
  min-height: 180px;
}

.submit-bar {
  padding-bottom: calc(10px + env(safe-area-inset-bottom));
}
</style>
