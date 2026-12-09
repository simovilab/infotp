<script setup lang="ts">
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
      <ContentRenderer :value="page" />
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
