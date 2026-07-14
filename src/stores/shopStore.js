import { reactive, computed } from 'vue'
import { products } from '../data/mock'

const CART_KEY = 'chaoyan_cart'
const ORDER_KEY = 'chaoyan_orders'

function readStorage(key, fallback) {
  try {
    const value = localStorage.getItem(key)
    return value ? JSON.parse(value) : fallback
  } catch {
    return fallback
  }
}

function writeStorage(key, value) {
  localStorage.setItem(key, JSON.stringify(value))
}

export const store = reactive({
  cart: readStorage(CART_KEY, []),
  orders: readStorage(ORDER_KEY, []),
  address: {
    name: '木同学',
    phone: '138****2026',
    detail: '云南大学软件学院学生公寓'
  }
})

export function findProduct(id) {
  return products.find((product) => product.id === id)
}

export function addToCart(productId, spec = '默认', quantity = 1) {
  const item = store.cart.find((cartItem) => cartItem.productId === productId && cartItem.spec === spec)
  if (item) {
    item.quantity += quantity
    item.selected = true
  } else {
    store.cart.push({ productId, spec, quantity, selected: true })
  }
  writeStorage(CART_KEY, store.cart)
}

export function removeFromCart(productId, spec) {
  const index = store.cart.findIndex((item) => item.productId === productId && item.spec === spec)
  if (index >= 0) {
    store.cart.splice(index, 1)
    writeStorage(CART_KEY, store.cart)
  }
}

export function updateCartQuantity(productId, spec, quantity) {
  const item = store.cart.find((cartItem) => cartItem.productId === productId && cartItem.spec === spec)
  if (!item) return
  item.quantity = Math.max(1, quantity)
  writeStorage(CART_KEY, store.cart)
}

export function toggleCartItem(productId, spec) {
  const item = store.cart.find((cartItem) => cartItem.productId === productId && cartItem.spec === spec)
  if (!item) return
  item.selected = !item.selected
  writeStorage(CART_KEY, store.cart)
}

export function cartItems() {
  return store.cart
    .map((item) => ({ ...item, product: findProduct(item.productId) }))
    .filter((item) => item.product)
}

export function selectedCartItems() {
  return cartItems().filter((item) => item.selected)
}

export const cartCount = computed(() => store.cart.reduce((sum, item) => sum + item.quantity, 0))

export const selectedTotal = computed(() =>
  selectedCartItems().reduce((sum, item) => sum + item.product.price * item.quantity, 0)
)

export function createOrder() {
  const selected = selectedCartItems()
  if (!selected.length) return null

  const order = {
    id: `CY${Date.now()}`,
    createdAt: new Date().toLocaleString('zh-CN', { hour12: false }),
    status: '待发货',
    address: { ...store.address },
    items: selected.map((item) => ({
      productId: item.productId,
      name: item.product.name,
      image: item.product.image,
      price: item.product.price,
      spec: item.spec,
      quantity: item.quantity
    })),
    total: selected.reduce((sum, item) => sum + item.product.price * item.quantity, 0)
  }

  store.orders.unshift(order)
  store.cart = store.cart.filter((item) => !item.selected)
  writeStorage(ORDER_KEY, store.orders)
  writeStorage(CART_KEY, store.cart)
  return order
}

export function searchProducts(keyword = '', category = '') {
  const normalized = keyword.trim().toLowerCase()
  return products.filter((product) => {
    const matchKeyword =
      !normalized ||
      product.name.toLowerCase().includes(normalized) ||
      product.brand.toLowerCase().includes(normalized) ||
      product.tags.some((tag) => tag.toLowerCase().includes(normalized))
    const matchCategory = !category || product.category === category
    return matchKeyword && matchCategory
  })
}
