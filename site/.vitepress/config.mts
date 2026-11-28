import { defineConfig } from 'vitepress'
import { fileURLToPath } from 'node:url'
import { dirname, resolve } from 'node:path'

const configDir = dirname(fileURLToPath(import.meta.url))

export default defineConfig({
  outDir: resolve(configDir, 'dist'),
  title: 'Material Notes for Anki',
  description: 'Flexible multiple-choice cards with Material themes and accessible feedback.',
  cleanUrls: true,
  locales: {
    root: {
      label: 'English',
      lang: 'en',
      markdown: { codeCopyButton: { tooltipText: 'Copy code', copiedText: 'Copied' } },
    },
    es: {
      label: 'Español', lang: 'es', link: '/es/',
      markdown: { codeCopyButton: { tooltipText: 'Copiar código', copiedText: 'Copiado' } },
    },
    pt: {
      label: 'Português', lang: 'pt', link: '/pt/',
      markdown: { codeCopyButton: { tooltipText: 'Copiar código', copiedText: 'Copiado' } },
    },
    fr: {
      label: 'Français', lang: 'fr', link: '/fr/',
      markdown: { codeCopyButton: { tooltipText: 'Copier le code', copiedText: 'Copié' } },
    },
  },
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
    locales: {
      root: {
        nav: [
          { text: 'Home', link: '/' },
          { text: 'Demos', link: '/demos/' },
          { text: 'Card styling', link: '/card-styling' },
          { text: 'Multiple Choice', link: '/multiple-choice' },
        ],
      },
      es: {
        nav: [
          { text: 'Inicio', link: '/es/' },
          { text: 'Demos', link: '/es/demos/' },
          { text: 'Estilos de tarjetas', link: '/es/card-styling' },
          { text: 'Opción múltiple', link: '/es/multiple-choice' },
        ],
        sidebar: {
          '/es/': [
            { text: 'Empezar', items: [{ text: 'Resumen', link: '/es/' }, { text: 'Demos interactivas', link: '/es/demos/' }] },
            { text: 'Guías', items: [
              { text: 'Estilos de tarjetas', link: '/es/card-styling' },
              { text: 'Opción múltiple', link: '/es/multiple-choice' },
              { text: 'Ajustes de opción múltiple', link: '/es/multiple-choice-settings' },
              { text: 'Etiquetas de estilo', link: '/es/style-tags' },
            ] },
          ],
        },
      },
      pt: {
        nav: [
          { text: 'Início', link: '/pt/' },
          { text: 'Demonstrações', link: '/pt/demos/' },
          { text: 'Estilo dos cartões', link: '/pt/card-styling' },
          { text: 'Múltipla escolha', link: '/pt/multiple-choice' },
        ],
        sidebar: {
          '/pt/': [
            { text: 'Começar', items: [{ text: 'Visão geral', link: '/pt/' }, { text: 'Demonstrações interativas', link: '/pt/demos/' }] },
            { text: 'Guias', items: [
              { text: 'Estilo dos cartões', link: '/pt/card-styling' },
              { text: 'Múltipla escolha', link: '/pt/multiple-choice' },
              { text: 'Configurações de múltipla escolha', link: '/pt/multiple-choice-settings' },
              { text: 'Tags de estilo', link: '/pt/style-tags' },
            ] },
          ],
        },
      },
      fr: {
        nav: [
          { text: 'Accueil', link: '/fr/' },
          { text: 'Démos', link: '/fr/demos/' },
          { text: 'Style des cartes', link: '/fr/card-styling' },
          { text: 'Choix multiple', link: '/fr/multiple-choice' },
        ],
        sidebar: {
          '/fr/': [
            { text: 'Découvrir', items: [{ text: 'Présentation', link: '/fr/' }, { text: 'Démos interactives', link: '/fr/demos/' }] },
            { text: 'Guides', items: [
              { text: 'Style des cartes', link: '/fr/card-styling' },
              { text: 'Choix multiple', link: '/fr/multiple-choice' },
              { text: 'Réglages du choix multiple', link: '/fr/multiple-choice-settings' },
              { text: 'Tags de style', link: '/fr/style-tags' },
            ] },
          ],
        },
      },
    },
  },
})
