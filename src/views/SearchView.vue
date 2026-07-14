<template>
  <main class="phone-shell">
    <PageHeader title="搜索" back />
    <section class="page with-header no-tab">
      <SearchBar v-model="keyword" />

      <section class="section">
        <SectionTitle title="热门搜索" subtitle="根据潮流平台常见入口整理" />
        <div class="flex flex-wrap gap-2">
          <button
            v-for="word in trendKeywords"
            :key="word"
            class="min-h-[34px] rounded-full bg-white px-[13px] text-[13px] font-extrabold text-slate-700"
            type="button"
            @click="go(word)"
          >
            {{ word }}
          </button>
        </div>
      </section>

      <section class="section card p-4">
        <h2 class="mb-2 text-[17px] font-extrabold">搜索建议</h2>
        <p class="m-0 text-sm text-slate-500">可以输入商品名、品牌、标签或分类关键词，结果页会按照本地 mock 数据进行过滤。</p>
      </section>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import PageHeader from '../components/PageHeader.vue'
import SearchBar from '../components/SearchBar.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { trendKeywords } from '../data/mock'

const router = useRouter()
const keyword = ref('')

function go(word) {
  router.push({ path: '/search/result', query: { q: word } })
}
</script>
