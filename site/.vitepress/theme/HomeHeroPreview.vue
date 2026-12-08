<script setup lang="ts">
import { withBase } from 'vitepress'

defineProps<{ alt: string }>()

const lightSrc = withBase('/screenshots/mc-layout-two-columns.png')
const darkSrc = withBase('/screenshots/mc-layout-two-columns-dark.png')
</script>

<template>
  <div class="home-hero-preview">
    <div class="preview-stack">
      <div class="preview-card">
        <img class="preview-light" :src="lightSrc" :alt="alt" width="524" height="534" />
        <img class="preview-dark" :src="darkSrc" :alt="alt" width="524" height="532" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.home-hero-preview {
  --preview-glow-opacity: .66;
  --preview-back: #c4c2ee;
  --preview-shadow: rgb(39 37 85 / 20%);
  display: grid;
  place-items: center;
  position: relative;
  isolation: isolate;
  width: 100%;
  padding: 20px 16px 24px;
}

.dark .home-hero-preview {
  --preview-glow-opacity: .74;
  --preview-back: #3c3867;
  --preview-shadow: rgb(0 0 0 / 45%);
}

.home-hero-preview::before {
  position: absolute;
  z-index: -1;
  inset: -8% 0;
  background: url('./home-hero-glow.webp') center / contain no-repeat;
  mask-image: radial-gradient(ellipse at center, #000 42%, transparent 73%);
  opacity: var(--preview-glow-opacity);
  content: '';
}

.preview-stack {
  position: relative;
  width: min(72%, 320px);
}

.preview-stack::before {
  position: absolute;
  inset: 1% 0 0;
  border-radius: 10px;
  background: var(--preview-back);
  box-shadow: 0 12px 25px var(--preview-shadow);
  transform: translate(-4%, 2%) rotate(-9deg);
  content: '';
}

.preview-card {
  position: relative;
  overflow: hidden;
  aspect-ratio: 500 / 506;
  border-radius: 8px;
  box-shadow: 0 16px 36px var(--preview-shadow);
  transform: rotate(3deg);
}

.preview-card img {
  position: absolute;
  /* Both captures show a 500 × 506 px card starting at (12, 12). */
  top: calc(-12 / 506 * 100%);
  left: calc(-12 / 500 * 100%);
  width: calc(524 / 500 * 100%);
  max-width: none;
  height: auto;
}

html:not(.dark) .preview-dark,
.dark .preview-light {
  display: none;
}
</style>
