<template>
  <main class="phone-shell">
    <section class="page home-page pt-4">
      <div class="mb-3 flex items-center justify-between">
        <div>
          <span class="text-[11px] font-black tracking-normal text-teal-700">CHAOYAN MALL</span>
          <h1 class="mt-0.5 text-[27px] font-extrabold leading-tight">潮验商城</h1>
        </div>
        <RouterLink
          to="/auth-service"
          class="inline-flex h-11 min-w-[104px] shrink-0 items-center justify-center whitespace-nowrap rounded-lg border border-slate-300 bg-white px-3 text-sm font-extrabold leading-none text-slate-950 shadow-sm"
        >
          查验服务
        </RouterLink>
      </div>

      <SearchBar />

      <div class="hero card relative mt-3 h-[178px] overflow-hidden">
        <img class="h-full w-full object-cover" :src="banners[0].image" :alt="banners[0].title" />
        <div class="absolute left-[18px] top-[22px] z-[1] w-[68%] text-white">
          <span class="text-[11px] font-black">NEW DROP</span>
          <h2 class="my-2 text-2xl font-extrabold leading-tight">{{ banners[0].title }}</h2>
          <p class="m-0 text-[13px] text-white/80">{{ banners[0].subtitle }}</p>
        </div>
      </div>

      <section class="section">
        <SectionTitle title="热门频道" subtitle="按穿搭场景快速进入" />
        <div class="grid grid-cols-4 gap-2">
          <RouterLink
            v-for="item in categories.slice(0, 4)"
            :key="item.id"
            :to="`/search/result?category=${item.id}`"
            class="card grid min-h-[78px] place-items-center px-1 py-2.5 text-center"
          >
            <b class="grid h-[42px] w-[42px] place-items-center overflow-hidden rounded-full bg-slate-50 ring-1 ring-inset ring-slate-200">
              <img class="h-full w-full object-cover" :src="channelImages[item.id]" :alt="item.name" />
            </b>
            <span class="text-[13px] font-extrabold">{{ item.name }}</span>
          </RouterLink>
        </div>
      </section>

      <section class="section">
        <SectionTitle title="今日推荐" subtitle="平台查验后发货" />
        <div class="grid-two">
          <ProductCard v-for="product in products" :key="product.id" :product="product" />
        </div>
      </section>
    </section>
    <BottomNav />
  </main>
</template>

<script setup>
import BottomNav from '../components/BottomNav.vue'
import ProductCard from '../components/ProductCard.vue'
import SearchBar from '../components/SearchBar.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { banners, categories, products } from '../data/mock'

const channelImages = {
  sneakers: '/images/channel-sneakers.jpg',
  fashion: '/images/channel-fashion.jpg',
  bags: '/images/channel-bags.jpg',
  digital: '/images/channel-digital.jpg'
}
</script>

<style scoped>
.hero::after {
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(6, 12, 20, 0.78), rgba(6, 12, 20, 0.14));
  content: "";
}
</style>
