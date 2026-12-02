<template>
  <div class="feedback-sound-preview">
    <VPButton tag="button" type="button" theme="alt" :text="correctLabel" @click="play(true)" />
    <VPButton tag="button" type="button" theme="alt" :text="incorrectLabel" @click="play(false)" />
  </div>
</template>

<script setup>
import { VPButton } from 'vitepress/theme'
import { playFeedbackSound } from '../../src/js/feedback-sounds.js'

defineProps({
  correctLabel: { type: String, default: 'Play correct' },
  incorrectLabel: { type: String, default: 'Play incorrect' },
})

function play(correct) {
  const AudioContext = window.AudioContext || window.webkitAudioContext
  if (!AudioContext) return
  let context
  try {
    context = new AudioContext()
    playFeedbackSound(context, correct)
  } catch {
    // Audio may be unavailable in the browser.
  } finally {
    if (context) window.setTimeout(() => context.close().catch(() => {}), 400)
  }
}
</script>

<style scoped>
.feedback-sound-preview {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.feedback-sound-preview :deep(.VPButton) {
  line-height: 1.8;
  white-space: nowrap;
}
</style>
