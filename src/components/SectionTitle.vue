<template>
  <div class="mb-2.5 flex items-end justify-between">
    <div>
      <strong class="block text-lg leading-tight">{{ title }}</strong>
      <span v-if="subtitle" class="mt-0.5 block text-xs text-slate-500">{{ subtitle }}</span>
    </div>
    <slot />
  </div>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    required: true
  },
  subtitle: {
    type: String,
    default: ''
  }
})
</script>
