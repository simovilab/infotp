// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  modules: [
    '@nuxt/eslint',
    '@nuxt/image',
    '@nuxt/ui',
    '@nuxt/content',
    '@comark/vue/nuxt',
    'nuxt-og-image',
    'nuxt-studio'
  ],

  components: [
    { path: '~/components/content', pathPrefix: false, global: true },
    '~/components'
  ],

  devtools: {
    enabled: true
  },

  css: ['~/assets/css/main.css'],

  site: {
    url: 'https://infotp.simovi.org'
  },

  content: {
    build: {
      pathMeta: {
        slugifyOptions: { lower: false }
      },
      markdown: {
        toc: {
          searchDepth: 1
        }
      }
    },
    experimental: {
      sqliteConnector: 'native'
    }
  },

  ui: {
    eslint: {
      rules: {
        'no-unknown-classes': 'error',
        'no-conflicting-classes': 'error',
        'no-palette-colors': 'error'
      }
    }
  },

  experimental: {
    asyncContext: true
  },

  compatibilityDate: '2026-06-30',

  eslint: {
    config: {
      stylistic: {
        commaDangle: 'never',
        braceStyle: '1tbs'
      }
    }
  },

  ogImage: {
    zeroRuntime: true
  },

  prerender: {
    routes: [
      '/'
    ],
    crawlLinks: true
  },

  studio: {
    i18n: { defaultLocale: 'es' },
    repository: {
      provider: 'github',
      owner: 'simovilab',
      repo: 'infotp',
      branch: 'docs',
      private: false,
      rootDir: 'docs'
    }
  }
})
