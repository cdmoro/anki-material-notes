<template>
  <div class="feedback-vibration-preview">
    <VPButton tag="button" type="button" theme="alt" :text="correctLabel" @click="play(true)" />
    <VPButton tag="button" type="button" theme="alt" :text="incorrectLabel" @click="play(false)" />
    <span v-if="!supported" class="feedback-vibration-status">{{ unsupportedLabel }}</span>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { VPButton } from 'vitepress/theme'

const props = defineProps({
  correctLabel: { type: String, default: 'Try correct vibration' },
  incorrectLabel: { type: String, default: 'Try incorrect vibration' },
  unsupportedLabel: { type: String, default: 'Vibration is unavailable in this browser' },
})

const available = ref(false)
const supported = computed(() => available.value)
let listener

function refreshSupport() {
  available.value = typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function'
}

function play(correct) {
  refreshSupport()
  if (!available.value) return
  try {
    navigator.vibrate(correct ? [70, 105, 175] : [175, 105, 70])
  } catch {
    available.value = false
  }
}

onMounted(() => {
  refreshSupport()
  listener = () => refreshSupport()
  window.addEventListener('pageshow', listener)
})

onUnmounted(() => {
  if (listener) window.removeEventListener('pageshow', listener)
})
</script>

<style scoped>
.feedback-vibration-preview {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
}

.feedback-vibration-preview :deep(.VPButton) {
  line-height: 1.8;
  white-space: nowrap;
}

.feedback-vibration-status {
  font-size: 0.8em;
  opacity: 0.8;
}
</style>
