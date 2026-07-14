<template>
  <main class="phone-shell">
    <PageHeader title="我的订单" back />
    <section class="page with-header no-tab">
      <div v-if="store.orders.length" class="grid gap-2.5">
        <OrderCard v-for="order in store.orders" :key="order.id" :order="order" />
      </div>
      <div v-else class="empty-state card">
        <div>
          <strong>还没有订单</strong>
          <p class="muted">完成一次结算后，订单会保存在本地。</p>
          <RouterLink class="primary-btn mt-3.5 inline-grid place-items-center" to="/home">去下单</RouterLink>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import OrderCard from '../components/OrderCard.vue'
import PageHeader from '../components/PageHeader.vue'
import { store } from '../stores/shopStore'
</script>
