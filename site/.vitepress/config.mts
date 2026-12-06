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
  markdown: {
    config(markdown) {
      const copyTitles = new Map([
        ['es', 'Copiar código'],
        ['pt', 'Copiar código'],
        ['fr', 'Copier le code'],
      ])
      const audioLabels = new Map([
        ['es', 'Control de audio'],
        ['pt', 'Controle de áudio'],
        ['fr', 'Commande audio'],
      ])
      const renderFence = markdown.renderer.rules.fence!
      markdown.renderer.rules.fence = (tokens, index, options, env, renderer) => {
        const token = tokens[index]
        const preview = /^html card-preview(?: (cover|pair))?$/.exec(token.info.trim())
        const html = renderFence(tokens, index, options, env, renderer)
        const title = copyTitles.get(env.localeIndex)
        const code = title
          ? html.replace('<button title="Copy Code" class="copy">', `<button title="${title}" class="copy">`)
          : html
        if (!preview) return code

        const layout = preview[1]
        const snippets = layout === 'pair' ? token.content.trim().split(/\n\s*\n/) : [token.content.trim()]
        const audioLabel = audioLabels.get(env.localeIndex) ?? 'Audio control'
        const cards = snippets.map(snippet => {
          // Fill Anki fields only in the preview. VitePress copies the original snippet.
          const content = snippet
            .replaceAll('{{Image}}', '<img src="https://picsum.photos/id/259/600/600" alt="" width="600" height="600">')
            .replaceAll('{{Audio}}', `<span class="replay-button" role="img" aria-label="${audioLabel}">▶</span>`)
          const front = layout === 'cover' ? content : `<div class="body">${content}</div>`
          return `<div class="note front" v-pre>${front}</div>`
        }).join('')
        return `<CardStylingExample><template #preview>${cards}</template>${code}</CardStylingExample>`
      }
    },
  },
  locales: {
    root: {
      label: 'English',
      lang: 'en',
    },
    es: {
      label: 'Español', lang: 'es', link: '/es/',
      description: 'Tarjetas de opción múltiple flexibles con estilos Material y corrección accesible.',
      themeConfig: {
        outline: { label: 'En esta página' },
        docFooter: { prev: 'Página anterior', next: 'Página siguiente' },
        darkModeSwitchLabel: 'Apariencia',
        lightModeSwitchTitle: 'Cambiar al tema claro',
        darkModeSwitchTitle: 'Cambiar al tema oscuro',
        sidebarMenuLabel: 'Menú',
        returnToTopLabel: 'Volver arriba',
        langMenuLabel: 'Cambiar de idioma',
        skipToContentLabel: 'Saltar al contenido',
        nav: [
          { text: 'Inicio', link: '/es/' },
          { text: 'Demos', link: '/es/demos/' },
          { text: 'Estilos de tarjetas', link: '/es/card-styling' },
          { text: 'Opción múltiple', link: '/es/multiple-choice' },
        ],
        sidebar: {
          '/es/': [
            { text: 'Empezar', items: [{ text: 'Resumen', link: '/es/' }, { text: 'Complemento', link: '/es/add-on' }] },
            demoSidebar('/es', 'Demos interactivas', 'Todas las demos', [
              ['multiple-choice', 'Opción múltiple'],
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
      description: 'Cartões de múltipla escolha flexíveis com estilos Material e feedback acessível.',
      themeConfig: {
        outline: { label: 'Nesta página' },
        docFooter: { prev: 'Página anterior', next: 'Próxima página' },
        darkModeSwitchLabel: 'Aparência',
        lightModeSwitchTitle: 'Mudar para o tema claro',
        darkModeSwitchTitle: 'Mudar para o tema escuro',
        sidebarMenuLabel: 'Menu',
        returnToTopLabel: 'Voltar ao topo',
        langMenuLabel: 'Mudar de idioma',
        skipToContentLabel: 'Pular para o conteúdo',
        nav: [
          { text: 'Início', link: '/pt/' },
          { text: 'Demonstrações', link: '/pt/demos/' },
          { text: 'Estilo dos cartões', link: '/pt/card-styling' },
          { text: 'Múltipla escolha', link: '/pt/multiple-choice' },
        ],
        sidebar: {
          '/pt/': [
            { text: 'Começar', items: [{ text: 'Visão geral', link: '/pt/' }, { text: 'Complemento', link: '/pt/add-on' }] },
            demoSidebar('/pt', 'Demonstrações interativas', 'Todas as demonstrações', [
              ['multiple-choice', 'Múltipla escolha'],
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
      description: 'Des cartes à choix multiple flexibles, avec des styles Material et un retour accessible.',
      themeConfig: {
        outline: { label: 'Sur cette page' },
        docFooter: { prev: 'Page précédente', next: 'Page suivante' },
        darkModeSwitchLabel: 'Apparence',
        lightModeSwitchTitle: 'Passer au thème clair',
        darkModeSwitchTitle: 'Passer au thème sombre',
        sidebarMenuLabel: 'Menu',
        returnToTopLabel: 'Retour en haut',
        langMenuLabel: 'Changer de langue',
        skipToContentLabel: 'Aller au contenu',
        nav: [
          { text: 'Accueil', link: '/fr/' },
          { text: 'Démos', link: '/fr/demos/' },
          { text: 'Style des cartes', link: '/fr/card-styling' },
          { text: 'Choix multiple', link: '/fr/multiple-choice' },
        ],
        sidebar: {
          '/fr/': [
            { text: 'Découvrir', items: [{ text: 'Présentation', link: '/fr/' }, { text: 'Module Anki', link: '/fr/add-on' }] },
            demoSidebar('/fr', 'Démos interactives', 'Toutes les démos', [
              ['multiple-choice', 'Choix multiple'],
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
            { text: 'Add-on', link: '/add-on' },
          ],
        },
        demoSidebar('', 'Interactive demos', 'All demos', [
          ['multiple-choice', 'Multiple Choice'],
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
