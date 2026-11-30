import { defineConfig } from 'vitepress'
import { fileURLToPath } from 'node:url'
import { dirname, resolve } from 'node:path'

const configDir = dirname(fileURLToPath(import.meta.url))

const demoSidebar = (prefix, sectionTitle, indexTitle, demos) => ({
  text: sectionTitle,
  collapsed: false,
  items: [
    { text: indexTitle, link: `${prefix}/demos/` },
    ...demos.map(([slug, title]) => ({ text: title, link: `${prefix}/demos/${slug}` })),
  ],
})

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
      themeConfig: {
        nav: [
          { text: 'Inicio', link: '/es/' },
          { text: 'Demos', link: '/es/demos/' },
          { text: 'Estilos de tarjetas', link: '/es/card-styling' },
          { text: 'Opción múltiple', link: '/es/multiple-choice' },
        ],
        sidebar: {
          '/es/': [
            { text: 'Empezar', items: [{ text: 'Resumen', link: '/es/' }] },
            demoSidebar('/es', 'Demos interactivas', 'Todas las demos', [
              ['multiple-choice-single', 'Opción múltiple — Una respuesta'],
              ['multiple-choice-multiple', 'Opción múltiple — Varias respuestas'],
              ['basic', 'Pregunta y respuesta'],
              ['vocabulary-with-hints', 'Vocabulario con pistas'],
              ['emoji-and-pills', 'Emojis y etiquetas'],
              ['symbols', 'Símbolos y caracteres'],
              ['audio-stacked', 'Audio debajo de la pregunta'],
              ['audio-inline', 'Audio junto a la pregunta'],
              ['image-only', 'Pregunta con imagen'],
              ['image-and-text', 'Imagen y texto'],
              ['grammar', 'Gramática y uso'],
            ]),
            { text: 'Guías', items: [
              { text: 'Estilos de tarjetas', link: '/es/card-styling' },
              { text: 'Opción múltiple', link: '/es/multiple-choice' },
              { text: 'Ajustes de opción múltiple', link: '/es/multiple-choice-settings' },
              { text: 'Etiquetas de estilo', link: '/es/style-tags' },
            ] },
          ],
        },
      },
    },
    pt: {
      label: 'Português', lang: 'pt', link: '/pt/',
      markdown: { codeCopyButton: { tooltipText: 'Copiar código', copiedText: 'Copiado' } },
      themeConfig: {
        nav: [
          { text: 'Início', link: '/pt/' },
          { text: 'Demonstrações', link: '/pt/demos/' },
          { text: 'Estilo dos cartões', link: '/pt/card-styling' },
          { text: 'Múltipla escolha', link: '/pt/multiple-choice' },
        ],
        sidebar: {
          '/pt/': [
            { text: 'Começar', items: [{ text: 'Visão geral', link: '/pt/' }] },
            demoSidebar('/pt', 'Demonstrações interativas', 'Todas as demonstrações', [
              ['multiple-choice-single', 'Múltipla escolha — Uma resposta'],
              ['multiple-choice-multiple', 'Múltipla escolha — Várias respostas'],
              ['basic', 'Pergunta e resposta'],
              ['vocabulary-with-hints', 'Vocabulário com dicas'],
              ['emoji-and-pills', 'Emojis e etiquetas'],
              ['symbols', 'Símbolos e caracteres'],
              ['audio-stacked', 'Áudio abaixo da pergunta'],
              ['audio-inline', 'Áudio ao lado da pergunta'],
              ['image-only', 'Pergunta com imagem'],
              ['image-and-text', 'Imagem e texto'],
              ['grammar', 'Gramática e uso'],
            ]),
            { text: 'Guias', items: [
              { text: 'Estilo dos cartões', link: '/pt/card-styling' },
              { text: 'Múltipla escolha', link: '/pt/multiple-choice' },
              { text: 'Configurações de múltipla escolha', link: '/pt/multiple-choice-settings' },
              { text: 'Tags de estilo', link: '/pt/style-tags' },
            ] },
          ],
        },
      },
    },
    fr: {
      label: 'Français', lang: 'fr', link: '/fr/',
      markdown: { codeCopyButton: { tooltipText: 'Copier le code', copiedText: 'Copié' } },
      themeConfig: {
        nav: [
          { text: 'Accueil', link: '/fr/' },
          { text: 'Démos', link: '/fr/demos/' },
          { text: 'Style des cartes', link: '/fr/card-styling' },
          { text: 'Choix multiple', link: '/fr/multiple-choice' },
        ],
        sidebar: {
          '/fr/': [
            { text: 'Découvrir', items: [{ text: 'Présentation', link: '/fr/' }] },
            demoSidebar('/fr', 'Démos interactives', 'Toutes les démos', [
              ['multiple-choice-single', 'Choix multiple — Une réponse'],
              ['multiple-choice-multiple', 'Choix multiple — Plusieurs réponses'],
              ['basic', 'Question et réponse'],
              ['vocabulary-with-hints', 'Vocabulaire avec indices'],
              ['emoji-and-pills', 'Émojis et pastilles'],
              ['symbols', 'Symboles et caractères'],
              ['audio-stacked', 'Audio sous la question'],
              ['audio-inline', 'Audio à côté de la question'],
              ['image-only', 'Question avec image'],
              ['image-and-text', 'Image et texte'],
              ['grammar', 'Grammaire et usage'],
            ]),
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
          ],
        },
        demoSidebar('', 'Interactive demos', 'All demos', [
          ['multiple-choice-single', 'Multiple Choice — Single'],
          ['multiple-choice-multiple', 'Multiple Choice — Multiple'],
          ['basic', 'Basic question and answer'],
          ['vocabulary-with-hints', 'Vocabulary with hints'],
          ['emoji-and-pills', 'Emoji and pills'],
          ['symbols', 'Symbols and characters'],
          ['audio-stacked', 'Audio below the prompt'],
          ['audio-inline', 'Audio beside the prompt'],
          ['image-only', 'Image-only prompt'],
          ['image-and-text', 'Image and text prompt'],
          ['grammar', 'Grammar and usage'],
        ]),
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
