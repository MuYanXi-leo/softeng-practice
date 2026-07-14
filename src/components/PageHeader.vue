<template>
  <header
    class="top-fixed grid h-[52px] grid-cols-[44px_1fr_44px] items-center border-b border-slate-200/80 px-2.5"
  >
    <button
      v-if="back"
      class="h-9 w-9 rounded-full bg-white text-[28px] leading-8 text-slate-950"
      type="button"
      aria-label="返回"
      @click="$router.back()"
    >
      ‹
    </button>
    <span v-else class="block" />
    <div class="overflow-hidden text-ellipsis whitespace-nowrap text-center text-[17px] font-extrabold">
      {{ title }}
    </div>
    <slot name="right">
      <span class="block" />
    </slot>
  </header>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    required: true
  },
  back: {
    type: Boolean,
    default: false
  }
})
</script>
