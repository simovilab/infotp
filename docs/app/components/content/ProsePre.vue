<script setup lang="ts">
import NuxtProsePre from '@nuxt/ui/components/prose/Pre.vue'
import type { ProsePreProps } from '@nuxt/ui/components/prose/Pre.vue'

defineOptions({ inheritAttrs: false })
const props = withDefaults(defineProps<ProsePreProps>(), { copy: true })
</script>

<template>
  <ClientOnly v-if="props.language === 'mermaid'">
    <LazyMermaidDiagram :code="props.code || ''" />
    <template #fallback>
      <NuxtProsePre v-bind="{ ...props, ...$attrs }">
        <slot />
      </NuxtProsePre>
    </template>
  </ClientOnly>
  <NuxtProsePre
    v-else
    v-bind="{ ...props, ...$attrs }"
  >
    <slot />
  </NuxtProsePre>
</template>
