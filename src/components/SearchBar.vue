<template>
  <form
    class="grid min-h-[42px] grid-cols-[24px_1fr_52px] items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2"
    @submit.prevent="submit"
  >
    <span class="text-center text-lg text-slate-500">⌕</span>
    <input
      v-model.trim="keyword"
      class="min-w-0 border-0 bg-transparent text-slate-950 outline-none"
      :placeholder="placeholder"
      type="search"
    />
    <button class="h-[30px] rounded-md bg-slate-950 text-[13px] font-extrabold text-white" type="submit">
      搜索
    </button>
  </form>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'

const props = defineProps({
  modelValue: {
    type: String,
    default: ''
  },
  placeholder: {
    type: String,
    default: '搜索潮鞋、服饰、数码'
  }
})

const emit = defineEmits(['update:modelValue', 'search'])
const router = useRouter()
const keyword = ref(props.modelValue)

watch(
  () => props.modelValue,
  (value) => {
    keyword.value = value
  }
)

watch(keyword, (value) => emit('update:modelValue', value))

function submit() {
  emit('search', keyword.value)
  router.push({ path: '/search/result', query: { q: keyword.value } })
}
</script>
