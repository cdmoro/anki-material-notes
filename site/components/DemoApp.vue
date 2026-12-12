<template>
  <div ref="demoPage" class="demo-page" :data-locale="locale" :lang="locale">
    <div ref="demoCard" class="material-demo card" :data-preview-theme="previewTheme">
        <div id="review-window-template" class="review-window" hidden>
                <div class="review-titlebar" aria-hidden="true">
                    <span class="review-window-dots"><i></i><i></i><i></i></span>
                    <strong>Anki</strong>
                    <span></span>
                </div>
                <div class="review-toolbar" aria-hidden="true">
                    <span>Decks</span>
                    <span>Add</span>
                    <span>Browse</span>
                    <span>Stats</span>
                    <span>Sync</span>
                </div>
                <div class="review-content"></div>
                <div class="review-toolbar review-footer">
                    <button class="review-action review-show-answer" type="button">Show Answer</button>
                    <div class="review-ratings">
                        <button class="review-action" type="button">Again</button>
                        <button class="review-action" type="button">Hard</button>
                        <button class="review-action review-good" type="button">Good</button>
                        <button class="review-action" type="button">Easy</button>
                    </div>
                </div>
        </div>
      <component :is="example">
        <h2 id="preview" class="demo-preview-heading">{{ labels.preview }}</h2>
        <div class="demo-controls" role="group" aria-label="Demo controls">
            <button class="demo-control-button demo-icon-button" type="button"
                :aria-label="themeLabel" :title="themeLabel" @click="cycleTheme">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path :d="themeIcons[themeMode]" /></svg>
            </button>
            <div class="demo-control-field">
              <label class="demo-control-label" for="color">Card palette</label>
              <select id="color" aria-label="Card palette">
                  <option value="base">Default</option>
                  <option value="anki">Anki</option>
                  <optgroup label="Colors">
                      <option value="inverted">Inverted</option>
                      <option value="blue">Blue</option>
                      <option value="purple">Purple</option>
                      <option value="pink">Pink</option>
                      <option value="teal">Teal</option>
                      <option value="green">Green</option>
                      <option value="orange">Orange</option>
                      <option value="indigo">Indigo</option>
                      <option value="brown">Brown</option>
                      <option value="lime">Lime</option>
                      <option value="yellow">Yellow</option>
                      <option value="red">Red</option>
                  </optgroup>
                  <optgroup label="Country palettes">
                      <option value="flag-argentina">Argentina</option>
                      <option value="flag-brazil">Brazil</option>
                      <option value="flag-china">China</option>
                      <option value="flag-france">France</option>
                      <option value="flag-germany">Germany</option>
                      <option value="flag-greece">Greece</option>
                      <option value="flag-italy">Italy</option>
                      <option value="flag-japan">Japan</option>
                      <option value="flag-mexico">Mexico</option>
                      <option value="flag-uk">United Kingdom</option>
                      <option value="flag-usa">USA</option>
                  </optgroup>
                  <optgroup label="Patterns">
                      <option value="pattern-checkered">Checkered Flag</option>
                      <option value="pattern-caution">Caution Stripes</option>
                      <option value="pattern-rainbow">Rainbow</option>
                      <option value="pattern-olympic">Olympic Colors</option>
                      <option value="pattern-roulette">Roulette</option>
                      <option value="pattern-tv-bars">TV Color Bars</option>
                  </optgroup>
              </select>
            </div>
            <div class="demo-segmented" role="group" aria-label="Card finish">
              <button v-for="(icon, name) in finishIcons" :key="name" type="button"
                  class="demo-control-button demo-icon-button" :data-finish="name.toLowerCase()"
                  :aria-label="name" :title="name" :aria-pressed="name === 'Base'">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path :d="icon" /></svg>
              </button>
            </div>
            <button id="centered" class="demo-control-button demo-icon-button" type="button"
                aria-label="Center answers" title="Center answers" aria-pressed="false">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M8 10h8M4 14h16M8 18h8" /></svg>
            </button>
            <div v-if="multipleChoice" class="demo-segmented" role="group" aria-label="Selection">
              <button type="button" class="demo-control-button" data-mc-selection="single" aria-pressed="true">Single</button>
              <button type="button" class="demo-control-button" data-mc-selection="multiple" aria-pressed="false">Multiple</button>
            </div>
            <button v-if="multipleChoice" type="button" class="demo-control-button" data-mc-header-toggle
                aria-pressed="true">Show header</button>
        </div>
        <p class="example-template-classes demo-preview-classes">
          <strong>Classes on the outer note element</strong>
          <code data-template-classes hidden></code>
          <span data-no-template-classes hidden>None (default appearance)</span>
        </p>
        <template #setup>
          <section class="example-setup" aria-labelledby="copy-this-card-to-anki">
            <h2 id="copy-this-card-to-anki">{{ labels.copy }}</h2>
            <ol class="example-setup-steps">
              <li>
                <h3>Create a note type</h3>
                <p>In Anki Desktop, go to Tools → Manage Note Types → Add. Choose Add: Basic and give the new note type a name.</p>
              </li>
              <li>
                <h3>Set up the fields</h3>
                <p v-if="multipleChoice">Open Fields… for the new note type. Name the first field Question and the second Header, then add the remaining fields in the order shown below.</p>
                <p v-else>Open Fields… for the new note type. Name the first field Front and the second Back, then add any other fields listed below.</p>
                <div class="example-fields"></div>
              </li>
              <li>
                <h3>Copy the templates and styling</h3>
                <p>Open Cards… for the new note type. Paste Front into Front Template, Back into Back Template, and Style into Styling.</p>
                <div class="example-template-appearance">
                  <label class="template-style-toggle">
                    <input type="checkbox" role="switch">
                    <span>Dynamic styles (advanced)</span>
                  </label>
                  <p class="example-tag-fallback" data-tag-fallback hidden></p>
                  <p class="example-template-classes">
                    <strong data-fixed-class-label>Classes on the outer note element</strong>
                    <strong data-style-tag-label hidden>Recommended style tags to add to each note</strong>
                    <code data-template-classes hidden></code>
                    <span data-no-template-classes hidden>None (default appearance)</span>
                  </p>
                  <div class="example-style-tag-copy copy-controls" data-style-tag-copy hidden>
                    <button type="button" data-copy-style-tags>Copy style tags</button>
                    <span role="status" data-copy-style-status></span>
                  </div>
                  <a :href="withBase(localePath('/style-tags'))">How to use style tags</a>
                </div>
                <div class="example-template-parts"></div>
              </li>
            </ol>
          </section>
        </template>
      </component>
    </div>
  </div>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useData, withBase } from 'vitepress'
import { version } from '../../manifest.json'
import { playFeedbackSound } from '../../src/js/feedback-sounds.js'
import { initializeMaterialNotesDemo } from '../../src/js/main.js'
import '../../src/styles/_page.css'
import '../../models/styles.css'

const props = defineProps({
  example: { type: Object, required: true },
  multipleChoice: Boolean,
  locale: { type: String, default: 'en' },
})

const demoPage = ref(null)
const demoCard = ref(null)
const { isDark } = useData()
const themeModes = ['site', 'light', 'dark']
const themeMode = ref('site')
const previewTheme = computed(() => (themeMode.value === 'site' ? isDark.value : themeMode.value === 'dark') ? 'dark' : 'light')
const demoLabels = {
  en: { preview: 'Preview', copy: 'Copy this card to Anki', theme: 'Card theme', site: 'Match site theme', light: 'Light', dark: 'Dark' },
  es: { preview: 'Vista previa', copy: 'Copiar esta tarjeta a Anki', theme: 'Tema de la tarjeta', site: 'Seguir el tema del sitio', light: 'Claro', dark: 'Oscuro' },
  fr: { preview: 'Aperçu', copy: 'Copier cette carte dans Anki', theme: 'Thème de la carte', site: 'Suivre le thème du site', light: 'Clair', dark: 'Sombre' },
  pt: { preview: 'Prévia', copy: 'Copiar este cartão para o Anki', theme: 'Tema do cartão', site: 'Seguir o tema do site', light: 'Claro', dark: 'Escuro' },
}
const labels = computed(() => demoLabels[props.locale] ?? demoLabels.en)
const themeLabel = computed(() => `${labels.value.theme} — ${labels.value[themeMode.value]}`)
const themeIcons = {
  site: 'M3 4h18v12H3zM12 16v4m-4 0h8',
  light: 'M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0z',
  dark: 'M20.5 14.1A8.5 8.5 0 0 1 9.9 3.5 8.5 8.5 0 1 0 20.5 14.1z',
}
const finishIcons = {
  Base: 'M5 5h14v11H5zM7 19h10',
  Filled: 'M5 5h14v14H5z',
  Outlined: 'M4 4h16v16H4z',
  Ribbon: 'M4 4h16v16H4zM4 8h16',
}

function localePath(path) {
  return props.locale === 'en' ? path : `/${props.locale}${path}`
}

function cycleTheme() {
  themeMode.value = themeModes[(themeModes.indexOf(themeMode.value) + 1) % themeModes.length]
  try {
    localStorage.setItem('note-demo-theme', themeMode.value)
  } catch {
    // The preview still works when storage is unavailable.
  }
}

watch(previewTheme, () => {
  demoCard.value?.dispatchEvent(new Event('previewthemechange'))
}, { flush: 'post' })

let navTitle
let navTitleLabel
let originalNavTitle

onMounted(async () => {
  window.materialNotesPlayFeedbackSound = playFeedbackSound
  window.materialNotesCodeToHtml = (...args) => import('./demo-highlighter.js').then(({ highlightDemoCode }) => highlightDemoCode(...args))
  const page = demoPage.value
  try {
    const savedTheme = localStorage.getItem('note-demo-theme')
    if (themeModes.includes(savedTheme)) themeMode.value = savedTheme
  } catch {
    // Use the site theme when storage is unavailable.
  }
  navTitle = document.querySelector('.VPNavBarTitle .title')
  navTitleLabel = navTitle?.querySelector('span')
  if (navTitleLabel) {
    originalNavTitle = navTitleLabel.textContent
    navTitleLabel.textContent = document.title.split(' | ')[0]
  }
  page.querySelectorAll('a[href="/multiple-choice-settings"]').forEach(link => {
    link.setAttribute('href', withBase(localePath('/multiple-choice-settings')))
  })
  if (!document.getElementById('card-styles')) {
    const stylesheet = document.createElement('link')
    stylesheet.id = 'card-styles'
    stylesheet.rel = 'stylesheet'
    stylesheet.href = `/models/styles.css?v=${version}`
    document.head.append(stylesheet)
  }
  function loadDemoScript(src) {
    return new Promise((resolve, reject) => {
      const script = document.createElement('script')
      script.async = false
      script.src = `${src}?v=${version}`
      script.onload = resolve
      script.onerror = () => reject(new Error(`Couldn’t load ${src}`))
      document.body.append(script)
    }).catch(error => {
      console.error('Material Notes demo failed to initialize:', error)
    })
  }
  await loadDemoScript('/src/js/card-setup-sources.js')
  if (!demoCard.value) return
  initializeMaterialNotesDemo(demoCard.value)
  await loadDemoScript('/src/js/demo-locales.js')
})

onBeforeUnmount(() => {
  if (navTitleLabel && originalNavTitle) navTitleLabel.textContent = originalNavTitle
})
</script>
