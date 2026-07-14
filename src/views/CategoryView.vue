<template>
  <main class="phone-shell">
    <PageHeader title="分类品牌" />
    <section class="page with-header category-page">
      <RouterLink
        to="/search"
        class="flex h-[42px] items-center rounded-lg border border-slate-200 bg-white px-3 font-bold text-slate-500"
      >
        ⌕ 搜索商品、品牌或货号
      </RouterLink>

      <div class="mt-3 grid grid-cols-[82px_1fr] gap-2.5">
        <aside class="grid content-start gap-2">
          <button
            v-for="item in categories"
            :key="item.id"
            type="button"
            class="min-h-[42px] rounded-lg font-extrabold"
            :class="activeId === item.id ? 'bg-slate-950 text-white' : 'bg-slate-100 text-slate-600'"
            @click="activeId = item.id"
          >
            {{ item.name }}
          </button>
        </aside>

        <section class="card min-w-0 p-3">
          <div class="mb-3 flex items-center gap-2.5">
            <span class="grid h-11 w-11 place-items-center overflow-hidden rounded-lg bg-slate-50 ring-1 ring-inset ring-slate-200">
              <img class="h-full w-full object-cover" :src="categoryImages[activeCategory.id]" :alt="activeCategory.name" />
            </span>
            <div>
              <h2 class="m-0 text-lg font-extrabold">{{ activeCategory.name }}专区</h2>
              <p class="mt-0.5 text-xs text-slate-500">热门品牌与细分品类</p>
            </div>
          </div>

          <div class="grid grid-cols-2 gap-2">
            <RouterLink
              v-for="child in activeCategory.children"
              :key="child"
              :to="`/search/result?category=${activeCategory.id}&q=${child}`"
              class="min-h-[38px] rounded-lg bg-slate-100 text-center text-[13px] font-extrabold leading-[38px] text-slate-700"
            >
              {{ child }}
            </RouterLink>
          </div>

          <SectionTitle class="mt-4" title="精选商品" />
          <div class="grid-two">
            <ProductCard v-for="product in filteredProducts" :key="product.id" :product="product" />
          </div>
        </section>
      </div>
    </section>
    <BottomNav />
  </main>
</template>

<script setup>
import { computed, ref } from 'vue'
import BottomNav from '../components/BottomNav.vue'
import PageHeader from '../components/PageHeader.vue'
import ProductCard from '../components/ProductCard.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { categories, products } from '../data/mock'

const activeId = ref(categories[0].id)
const activeCategory = computed(() => categories.find((item) => item.id === activeId.value) || categories[0])
const filteredProducts = computed(() => products.filter((product) => product.category === activeId.value))

const categoryImages = {
  sneakers: '/images/channel-sneakers.jpg',
  fashion: '/images/channel-fashion.jpg',
  bags: '/images/channel-bags.jpg',
  digital: '/images/channel-digital.jpg',
  outdoor: '/images/channel-outdoor.jpg'
}
</script>
