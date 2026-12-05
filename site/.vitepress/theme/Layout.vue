<script setup lang="ts">
import { useData } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import HomeHeroPreview from './HomeHeroPreview.vue'

const { frontmatter } = useData()
</script>

<template>
  <DefaultTheme.Layout>
    <template v-if="frontmatter.hero?.previewAlt" #home-hero-image>
      <HomeHeroPreview :alt="frontmatter.hero.previewAlt" />
    </template>
  </DefaultTheme.Layout>
</template>
