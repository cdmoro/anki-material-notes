import { defineConfig } from 'vitepress'
import { fileURLToPath } from 'node:url'
import { dirname, resolve } from 'node:path'

const configDir = dirname(fileURLToPath(import.meta.url))

export default defineConfig({
  outDir: resolve(configDir, 'dist'),
  title: 'Material Notes for Anki',
  description: 'Flexible multiple-choice cards with Material themes and accessible feedback.',
  cleanUrls: true,
  head: [
    ['link', { rel: 'icon', href: '/favicon.ico' }],
  ],
  themeConfig: {
    siteTitle: 'Material Notes',
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Demos', link: '/demos/' },
      { text: 'Card styling', link: '/card-styling' },
      { text: 'Multiple Choice', link: '/multiple-choice' },
    ],
    sidebar: {
      '/': [
        {
          text: 'Get started',
          items: [
            { text: 'Overview', link: '/' },
            { text: 'Interactive demos', link: '/demos/' },
          ],
        },
        {
          text: 'Guides',
          items: [
            { text: 'Card styling', link: '/card-styling' },
            { text: 'Multiple Choice', link: '/multiple-choice' },
            { text: 'Multiple Choice settings', link: '/multiple-choice-settings' },
            { text: 'Style tags', link: '/style-tags' },
          ],
        },
      ],
    },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/cdmoro/anki-material-notes' },
    ],
  },
})
