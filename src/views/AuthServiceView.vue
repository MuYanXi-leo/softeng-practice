<template>
  <main class="phone-shell">
    <PageHeader title="查验保障" back />
    <section class="page with-header no-tab">
      <div class="service-hero card relative h-[260px] overflow-hidden">
        <img class="h-full w-full object-cover" :src="serviceImage" alt="查验商品" />
        <div class="absolute bottom-[18px] left-[18px] right-[18px] z-[1] text-white">
          <span class="text-[11px] font-black">AUTHENTICATION</span>
          <h1 class="my-2 text-[28px] font-extrabold">先查验，再发货</h1>
          <p class="m-0 text-[13px] text-white/80">平台先行查验商品细节，为每一次下单增加安心感。</p>
        </div>
      </div>

      <section class="section">
        <SectionTitle title="服务流程" subtitle="从卖家发货到买家签收，全程可追踪" />
        <div class="card p-3">
          <div
            v-for="(step, index) in steps"
            :key="step.title"
            class="flex gap-2.5 border-b border-slate-100 py-2.5 last:border-b-0"
          >
            <b class="grid h-[30px] w-[30px] flex-none place-items-center rounded-full bg-slate-950 text-white">
              {{ index + 1 }}
            </b>
            <div>
              <h2 class="mb-1 text-base font-extrabold">{{ step.title }}</h2>
              <p class="m-0 text-[13px] text-slate-500">{{ step.desc }}</p>
            </div>
          </div>
        </div>
      </section>

      <section class="section grid-two">
        <article v-for="item in guarantees" :key="item.title" class="card min-h-[124px] p-3.5">
          <strong class="mb-2 block text-base">{{ item.title }}</strong>
          <p class="m-0 text-[13px] text-slate-500">{{ item.desc }}</p>
        </article>
      </section>
    </section>
  </main>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import SectionTitle from '../components/SectionTitle.vue'

const serviceImage = '/images/黑白低帮板鞋 (2).jpg'

const steps = [
  { title: '卖家寄出', desc: '商品先进入平台查验中心。' },
  { title: '专业查验', desc: '核对品相、配件、尺码与防伪细节。' },
  { title: '包装出库', desc: '通过后添加平台标识并重新发出。' },
  { title: '买家签收', desc: '买家可在订单中查看查验信息。' }
]

const guarantees = [
  { title: '品类标准', desc: '按潮鞋、服饰、数码等品类展示不同检查重点。' },
  { title: '流程可视', desc: '用卡片和步骤条表现平台服务流程。' },
  { title: '售后承诺', desc: '模拟七天无理由、瑕疵复核等承诺。' },
  { title: '平台优势', desc: '通过查验流程、保障说明和订单信息提升购买信任感。' }
]
</script>

<style scoped>
.service-hero::after {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.1), rgba(4, 12, 18, 0.76));
  content: "";
}
</style>
