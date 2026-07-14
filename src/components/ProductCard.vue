<template>
  <RouterLink class="product-card card block overflow-hidden" :to="`/product/${product.id}`">
    <div class="relative aspect-square overflow-hidden bg-slate-100">
      <img class="h-full w-full object-cover" :src="product.image" :alt="product.name" />
      <span class="absolute bottom-2 right-2 rounded-full bg-slate-950/80 px-2 py-0.5 text-[11px] font-extrabold text-white">
        已查验
      </span>
    </div>
    <div class="p-[9px]">
      <div class="mb-0.5 text-[11px] font-extrabold text-slate-500">{{ product.brand }}</div>
      <h3 class="product-name mb-2 min-h-10 overflow-hidden text-sm leading-5 text-slate-800">
        {{ product.name }}
      </h3>
      <div class="flex items-center justify-between gap-1.5 text-[11px] text-slate-400">
        <span class="price">{{ currency(product.price) }}</span>
        <span>{{ compactNumber(product.sales) }}人想要</span>
      </div>
    </div>
  </RouterLink>
</template>

<script setup>
import { currency, compactNumber } from '../utils/format'

defineProps({
  product: {
    type: Object,
    required: true
  }
})
</script>

<style scoped>
.product-name {
  display: -webkit-box;
  margin: 0 0 8px;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}
</style>
