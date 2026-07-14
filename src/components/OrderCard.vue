<template>
  <article class="order-card card">
    <header>
      <span>{{ order.id }}</span>
      <strong>{{ order.status }}</strong>
    </header>
    <div v-for="item in order.items" :key="`${order.id}-${item.productId}-${item.spec}`" class="item">
      <img :src="item.image" :alt="item.name" />
      <div>
        <h3>{{ item.name }}</h3>
        <p>{{ item.spec }} · x{{ item.quantity }}</p>
      </div>
      <b>{{ currency(item.price) }}</b>
    </div>
    <footer>
      <span>{{ order.createdAt }}</span>
      <strong>合计 {{ currency(order.total) }}</strong>
    </footer>
  </article>
</template>

<script setup>
import { currency } from '../utils/format'

defineProps({
  order: {
    type: Object,
    required: true
  }
})
</script>

<style scoped>
.order-card {
  padding: 12px;
}

header,
footer,
.item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

header {
  margin-bottom: 10px;
  color: #707987;
  font-size: 12px;
}

header strong {
  color: #079083;
}

.item {
  align-items: flex-start;
  padding: 10px 0;
  border-top: 1px solid #eef1f4;
}

img {
  width: 64px;
  height: 64px;
  flex: 0 0 auto;
  border-radius: 8px;
  object-fit: cover;
}

h3 {
  display: -webkit-box;
  margin: 0 0 5px;
  overflow: hidden;
  font-size: 14px;
  line-height: 20px;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

p {
  margin: 0;
  color: #788391;
  font-size: 12px;
}

b {
  flex: 0 0 auto;
  font-size: 13px;
}

footer {
  padding-top: 10px;
  border-top: 1px solid #eef1f4;
  color: #707987;
  font-size: 12px;
}

footer strong {
  color: #171a20;
  font-size: 15px;
}
</style>
