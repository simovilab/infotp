<script setup lang="ts">
import { UButton, UMarquee, UPageCTA, UPageFeature, UPageHero, UPageSection } from '#components'
import { contentToComark } from '~/utils/content-to-comark'

const { data: page } = await useAsyncData('landing', () => queryCollection('landing').path('/').first())

if (!page.value) {
  throw createError({ statusCode: 404, statusMessage: 'Página no encontrada', fatal: true })
}

const document = computed(() => page.value?.body ? contentToComark(page.value.body) : undefined)
const components = { UButton, UMarquee, UPageCTA, UPageFeature, UPageHero, UPageSection }

useSeoMeta({
  titleTemplate: '',
  title: () => page.value?.seo?.title || page.value?.title,
  ogTitle: () => page.value?.seo?.title || page.value?.title,
  description: () => page.value?.seo?.description || page.value?.description,
  ogDescription: () => page.value?.seo?.description || page.value?.description
})

defineOgImage('Docs', {
  title: page.value.title,
  description: page.value.description
})
</script>

<template>
  <MarkdownDocument
    v-if="page && document"
    :value="document"
    :data="{ ...page }"
    :components="components"
    :data-content-id="page.id"
  />
</template>
