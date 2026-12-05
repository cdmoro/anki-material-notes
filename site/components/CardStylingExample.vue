<script setup>
import { useData } from 'vitepress'
import '../../models/styles.css'

const { isDark } = useData()
</script>

<template>
  <div class="card-styling-example">
    <div class="card-styling-preview card" :class="{ nightMode: isDark }">
      <slot name="preview" />
    </div>
    <slot />
  </div>
</template>

<style>
.card-styling-example {
  --card-example-toolbar-height: 44px;
  --card-example-padding: clamp(16px, 4vw, 24px);
  border: 1px solid var(--vp-c-divider);
  border-radius: 12px;
  overflow: hidden;
}

.card-styling-example .card-styling-preview {
  display: grid;
  grid-template-columns: minmax(0, 500px);
  justify-content: center;
  gap: 16px;
  padding: var(--card-example-padding);
  background: var(--vp-c-bg);
}

.card-styling-example .card-styling-preview > .note.front {
  width: 100%;
}

.card-styling-example .replay-button {
  justify-content: center;
  width: 32px;
  height: 32px;
  border: 1px solid var(--divider);
  border-radius: 50%;
  font-size: 14px;
}

.vp-doc .card-styling-example > .language-html {
  margin: 0;
  padding-top: var(--card-example-toolbar-height);
  border-top: 1px solid var(--vp-c-divider);
  border-radius: 0;
}

.card-styling-example > .language-html::before {
  position: absolute;
  inset: 0 0 auto;
  height: var(--card-example-toolbar-height);
  border-bottom: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg-soft);
  content: '';
}

.vp-doc .card-styling-example > .language-html code {
  padding-inline: var(--card-example-padding);
}

.vp-doc .card-styling-example .language-html > button.copy {
  top: 6px;
  right: 8px;
  width: 32px;
  height: 32px;
  border-color: transparent;
  background-color: transparent;
  background-size: 16px;
  opacity: 1;
}

.vp-doc .card-styling-example .language-html > button.copy:is(:hover, :focus-visible, .copied) {
  border-color: var(--vp-c-divider);
  background-color: var(--vp-c-bg);
}

.vp-doc .card-styling-example .language-html > button.copy.copied::before {
  height: 32px;
}

.vp-doc .card-styling-example .language-html > button.copy + span.lang {
  top: 0;
  right: auto;
  left: var(--card-example-padding);
  line-height: var(--card-example-toolbar-height);
  text-transform: uppercase;
  opacity: 1;
}
</style>
