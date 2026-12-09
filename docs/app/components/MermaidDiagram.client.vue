<script setup lang="ts">
const props = defineProps<{ code: string }>()
const colorMode = useColorMode()
const id = `mermaid-${useId().replace(/:/g, '')}`
const svg = ref('')
const error = shallowRef<Error>()
let renderCount = 0

watch([() => props.code, () => colorMode.value], async ([code, mode], _, onCleanup) => {
  let cancelled = false
  onCleanup(() => {
    cancelled = true
  })
  svg.value = ''
  error.value = undefined

  try {
    const { default: mermaid } = await import('mermaid')
    if (cancelled) return

    mermaid.initialize({
      startOnLoad: false,
      securityLevel: 'strict',
      suppressErrorRendering: true,
      theme: mode === 'dark' ? 'dark' : 'default'
    })
    const result = await mermaid.render(`${id}-${++renderCount}`, code)
    if (!cancelled) svg.value = result.svg
  } catch (cause) {
    if (cancelled) return

    error.value = cause instanceof Error ? cause : new Error(String(cause))
    console.error('Mermaid rendering failed:', cause)
  }
}, {
  immediate: true
})
</script>

<template>
  <UAlert
    v-if="error"
    color="error"
    title="No se pudo mostrar el diagrama"
    :description="error.message"
  />
  <!-- eslint-disable vue/no-v-html -- Mermaid sanitizes SVG in strict security mode. -->
  <div
    v-else-if="svg"
    role="img"
    aria-label="Diagrama Mermaid"
    class="overflow-x-auto"
    v-html="svg"
  />
  <!-- eslint-enable vue/no-v-html -->
  <pre v-else>{{ code }}</pre>
</template>
