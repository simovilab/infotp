<script setup lang="ts">
import { es } from '@nuxt/ui/locale'

const { data: navigation } = await useAsyncData('navigation', () => queryCollectionNavigation('docs'))
const { data: files } = useLazyAsyncData('search', () => queryCollectionSearchSections('docs'), {
  server: false
})

useHead({
  htmlAttrs: { lang: 'es' },
  titleTemplate: '%s - InfoTP'
})

provide('navigation', navigation)
</script>

<template>
  <UApp :locale="es">
    <NuxtLoadingIndicator />
    <UHeader to="/">
      <template #title>
        InfoTP
      </template>
      <UContentSearchButton
        :collapsed="false"
        class="w-full"
      />
      <template #right>
        <UContentSearchButton class="lg:hidden" />
        <UColorModeButton />
      </template>
      <template #body>
        <UContentNavigation
          highlight
          :navigation="navigation"
        />
      </template>
    </UHeader>

    <UMain>
      <NuxtLayout>
        <NuxtPage />
      </NuxtLayout>
    </UMain>

    <UFooter>
      <template #left>
        Derechos reservados &copy; 2026 SIMOVI
      </template>
    </UFooter>

    <ClientOnly>
      <LazyUContentSearch
        :files="files"
        :navigation="navigation"
      />
    </ClientOnly>
  </UApp>
</template>
