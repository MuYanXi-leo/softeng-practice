<template>
  <main class="phone-shell">
    <section class="page profile-page pt-4">
      <div class="profile-card card flex items-center gap-3 p-4">
        <img class="h-[62px] w-[62px] rounded-full object-cover" src="/images/profile-avatar.png" alt="用户头像" />
        <div>
          <h1 class="mb-1 text-[22px] font-extrabold">木同学</h1>
          <p class="m-0 text-[13px] text-slate-500">云南大学软件学院 · 潮流电商前端项目</p>
        </div>
      </div>

      <section class="card mt-3 grid grid-cols-3 p-3">
        <RouterLink class="grid min-h-[58px] place-items-center border-r border-slate-100 last:border-r-0" to="/orders">
          <strong class="text-xl">{{ store.orders.length }}</strong>
          <span class="text-xs text-slate-500">订单</span>
        </RouterLink>
        <RouterLink class="grid min-h-[58px] place-items-center border-r border-slate-100 last:border-r-0" to="/cart">
          <strong class="text-xl">{{ cartCount }}</strong>
          <span class="text-xs text-slate-500">购物车</span>
        </RouterLink>
        <RouterLink class="grid min-h-[58px] place-items-center border-r border-slate-100 last:border-r-0" to="/auth-service">
          <strong class="text-xl">4</strong>
          <span class="text-xs text-slate-500">保障服务</span>
        </RouterLink>
      </section>

      <section class="section">
        <SectionTitle title="我的服务" />
        <div class="card overflow-hidden">
          <RouterLink class="flex min-h-12 items-center justify-between border-b border-slate-100 px-3.5 font-extrabold last:border-b-0" to="/orders">
            我的订单 <span class="text-[22px] text-slate-400">›</span>
          </RouterLink>
          <RouterLink class="flex min-h-12 items-center justify-between border-b border-slate-100 px-3.5 font-extrabold last:border-b-0" to="/cart">
            购物车管理 <span class="text-[22px] text-slate-400">›</span>
          </RouterLink>
          <RouterLink class="flex min-h-12 items-center justify-between border-b border-slate-100 px-3.5 font-extrabold last:border-b-0" to="/auth-service">
            查验与保障 <span class="text-[22px] text-slate-400">›</span>
          </RouterLink>
          <RouterLink class="flex min-h-12 items-center justify-between border-b border-slate-100 px-3.5 font-extrabold last:border-b-0" to="/search">
            搜索商品 <span class="text-[22px] text-slate-400">›</span>
          </RouterLink>
        </div>
      </section>
    </section>
    <BottomNav />
  </main>
</template>

<script setup>
import BottomNav from '../components/BottomNav.vue'
import SectionTitle from '../components/SectionTitle.vue'
import { cartCount, store } from '../stores/shopStore'
</script>

<style scoped>
.profile-card {
  background:
    linear-gradient(135deg, rgba(19, 194, 179, 0.16), rgba(255, 255, 255, 0.9)),
    #ffffff;
}
</style>
