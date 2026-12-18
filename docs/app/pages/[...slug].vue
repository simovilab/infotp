<script setup lang="ts">
import { UMarquee, UPageCard, UPageGrid } from '#components'
import ProsePre from '~/components/content/ProsePre.vue'
import { contentToComark } from '~/utils/content-to-comark'

definePageMeta({
  layout: 'docs'
})

const route = useRoute()
const path = computed(() => route.path.replace(/\/$/, '') || '/')
const { data: page } = await useAsyncData(() => `page-${path.value}`, () => queryCollection('docs').path(path.value).first())

if (!page.value) {
  throw createError({ statusCode: 404, statusMessage: 'Página no encontrada', fatal: true })
}

const { data: surround } = await useAsyncData(() => `surround-${path.value}`, () => queryCollectionItemSurroundings('docs', path.value))
const document = computed(() => page.value?.body ? contentToComark(page.value.body) : undefined)
const components = {
  ProsePre,
  UMarquee,
  'u-page-card': UPageCard,
  'u-page-grid': UPageGrid
}

useSeoMeta({
  title: () => page.value?.title,
  description: () => page.value?.description,
  ogTitle: () => page.value?.title,
  ogDescription: () => page.value?.description
})

defineOgImage('Docs', {
  title: page.value.title,
  description: page.value.description
})
</script>

<template>
  <UPage v-if="page">
    <UPageHeader
      v-if="!page.body?.value?.length"
      :title="page.title"
    />
    <UPageBody>
      <MarkdownDocument
        v-if="document"
        :value="document"
        :data="{ ...page }"
        :components="components"
        :data-content-id="page.id"
      />
      <USeparator v-if="surround?.some(Boolean)" />
      <UContentSurround :surround="surround" />
    </UPageBody>
    <template
      v-if="page.body?.toc?.links?.length"
      #right
    >
      <UContentToc
        title="En esta página"
        :links="page.body.toc.links"
      />
    </template>
  </UPage>
</template>
