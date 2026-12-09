<script setup lang="ts">
import type { Mounted } from 'pele'

const props = defineProps<{ code: string }>()
const container = ref<HTMLElement>()
const ready = ref(false)
const error = shallowRef<Error>()

onMounted(() => {
  watch(() => props.code, async (code, _, onCleanup) => {
    let cancelled = false
    let diagram: Mounted | undefined
    onCleanup(() => {
      cancelled = true
      diagram?.destroy()
    })
    ready.value = false
    error.value = undefined

    const reportError = (cause: unknown) => {
      if (cancelled) return

      error.value = cause instanceof Error ? cause : new Error(String(cause))
      console.error('Mermaid rendering failed:', cause)
    }

    try {
      await nextTick()
      const { mount } = await import('pele')
      if (cancelled) return
      if (!container.value) throw new Error('Mermaid diagram container is unavailable')

      container.value.replaceChildren()
      diagram = mount(container.value, code, {
        zoom: false,
        onRender: () => {
          if (!cancelled) ready.value = true
        },
        onError: reportError
      })
    } catch (cause) {
      reportError(cause)
    }
  }, { immediate: true })
})
</script>

<template>
  <UAlert
    v-if="error"
    color="error"
    title="No se pudo mostrar el diagrama"
    :description="error.message"
  />
  <div
    v-show="!error"
    ref="container"
    role="img"
    aria-label="Diagrama Mermaid"
    data-mermaid-diagram
    class="overflow-x-auto"
  />
  <pre v-if="!ready && !error">{{ code }}</pre>
</template>

<style scoped>
[data-mermaid-diagram] {
  --pele-bg: var(--ui-bg);
  --pele-fg: var(--ui-text);
  --pele-muted: var(--ui-text-muted);
  --pele-line: var(--ui-text);
  --pele-surface: var(--ui-bg-elevated);
  --pele-surface-alt: var(--ui-bg-accented);
  --pele-border: var(--ui-border-accented);
  --pele-accent: var(--ui-primary);
}
</style>
