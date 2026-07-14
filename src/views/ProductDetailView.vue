<template>
  <main class="phone-shell">
    <PageHeader title="商品详情" back />
    <section v-if="product" class="page with-header no-tab detail-page pb-[92px]">
      <div class="card aspect-square overflow-hidden">
        <img class="h-full w-full object-cover" :src="product.detailImages[0]" :alt="product.name" />
      </div>

      <section class="card mt-3 p-3.5">
        <div class="flex items-center justify-between text-xs font-extrabold text-slate-500">
          <span>{{ product.brand }}</span>
          <RouterLink class="text-teal-700" to="/auth-service">平台查验保障</RouterLink>
        </div>
        <h1 class="my-2 text-[22px] font-extrabold leading-tight">{{ product.name }}</h1>
        <p class="m-0 text-sm text-slate-500">{{ product.description }}</p>
        <div class="mt-3 flex items-center gap-2">
          <strong class="price text-2xl">{{ currency(product.price) }}</strong>
          <del class="text-xs text-slate-400">{{ currency(product.originPrice) }}</del>
          <span class="text-xs text-slate-400">{{ compactNumber(product.sales) }}人想要</span>
        </div>
        <div class="mt-3 flex flex-wrap gap-[7px]">
          <span v-for="tag in product.tags" :key="tag" class="pill">{{ tag }}</span>
        </div>
      </section>

      <section class="card mt-3 p-3.5">
        <h2 class="mb-2.5 text-[17px] font-extrabold">选择规格</h2>
        <div class="grid grid-cols-4 gap-2">
          <button
            v-for="spec in product.specs"
            :key="spec"
            type="button"
            class="min-h-[38px] rounded-lg font-extrabold"
            :class="selectedSpec === spec ? 'bg-slate-950 text-white' : 'bg-slate-100 text-slate-700'"
            @click="selectedSpec = spec"
          >
            {{ spec }}
          </button>
        </div>
      </section>

      <section class="card mt-3 p-3.5">
        <h2 class="mb-2.5 text-[17px] font-extrabold">查验流程</h2>
        <div class="flex items-center justify-between gap-1.5">
          <span class="min-h-[38px] flex-1 rounded-lg bg-teal-50 text-center text-xs font-extrabold leading-[38px] text-teal-700">卖家发货</span>
          <span class="min-h-[38px] flex-1 rounded-lg bg-teal-50 text-center text-xs font-extrabold leading-[38px] text-teal-700">平台查验</span>
          <span class="min-h-[38px] flex-1 rounded-lg bg-teal-50 text-center text-xs font-extrabold leading-[38px] text-teal-700">防伪包装</span>
          <span class="min-h-[38px] flex-1 rounded-lg bg-teal-50 text-center text-xs font-extrabold leading-[38px] text-teal-700">买家签收</span>
        </div>
      </section>

      <section class="mt-4">
        <SectionTitle title="细节展示" />
        <img
          v-for="image in product.detailImages"
          :key="image"
          :src="image"
          :alt="product.name"
          class="card mb-2.5 h-full w-full object-cover"
        />
      </section>
    </section>

    <section v-else class="page with-header no-tab">
      <div class="empty-state card">
        <strong>商品不存在</strong>
      </div>
    </section>

    <footer
      v-if="product"
      class="action-bar fixed bottom-0 left-1/2 z-30 flex w-full max-w-[430px] -translate-x-1/2 items-center gap-2 border-t border-slate-200 bg-white px-3.5 pt-2.5"
    >
      <RouterLink to="/cart" class="ghost-btn grid flex-1 place-items-center">购物车</RouterLink>
      <button class="primary-btn grid flex-1 place-items-center" type="button" @click="handleAdd">加入购物车</button>
      <RouterLink class="dark-btn grid flex-1 place-items-center" to="/checkout" @click="handleAdd">立即购买</RouterLink>
    </footer>
  </main>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import PageHeader from '../components/PageHeader.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { addToCart, findProduct } from '../stores/shopStore'
import { compactNumber, currency } from '../utils/format'

const route = useRoute()
const product = computed(() => findProduct(route.params.id))
const selectedSpec = ref(product.value?.specs?.[0] || '默认')

function handleAdd() {
  if (!product.value) return
  addToCart(product.value.id, selectedSpec.value, 1)
}
</script>

<style scoped>
.action-bar {
  padding-bottom: calc(10px + env(safe-area-inset-bottom));
}
</style>
