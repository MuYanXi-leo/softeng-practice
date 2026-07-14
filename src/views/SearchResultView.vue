<template>
  <main class="phone-shell">
    <PageHeader title="搜索结果" back />
    <section class="page with-header no-tab">
      <SearchBar v-model="keyword" />
      <div class="my-3 flex items-center justify-between text-[13px] text-slate-500">
        <span>{{ resultText }}</span>
        <button
          class="min-h-[30px] rounded-lg bg-slate-100 px-2.5 font-extrabold text-slate-700"
          type="button"
          @click="keyword = ''"
        >
          重置
        </button>
      </div>

      <div v-if="results.length" class="grid-two">
        <ProductCard v-for="product in results" :key="product.id" :product="product" />
      </div>
      <div v-else class="empty-state card">
        <div>
          <strong>没有找到相关商品</strong>
          <p class="muted">换一个关键词试试看。</p>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import PageHeader from '../components/PageHeader.vue'
import ProductCard from '../components/ProductCard.vue'
import SearchBar from '../components/SearchBar.vue'
import { categories } from '../data/mock'
import { searchProducts } from '../stores/shopStore'

const route = useRoute()
const router = useRouter()
const keyword = ref(String(route.query.q || ''))

watch(keyword, (value) => {
  router.replace({ path: '/search/result', query: { ...route.query, q: value || undefined } })
})

const categoryId = computed(() => String(route.query.category || ''))
const categoryName = computed(() => categories.find((item) => item.id === categoryId.value)?.name || '')
const results = computed(() => searchProducts(keyword.value, categoryId.value))
const resultText = computed(() => {
  const base = keyword.value ? `“${keyword.value}”` : categoryName.value || '全部商品'
  return `${base} 共 ${results.value.length} 件`
})
</script>
