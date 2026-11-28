<script setup>
import { withBase } from 'vitepress'
</script>

<div class="home-hero">
  <p class="home-eyebrow">Material Multiple Choice Cards for Anki</p>
  <h1>Make study questions clearer, more personal, and easier to review.</h1>
  <p class="home-lede">Create flexible multiple-choice cards with detailed answer feedback, wrapped in Material Notes colors, finishes, and light or dark themes.</p>
  <div class="home-actions">
    <a class="home-primary" :href="withBase('/demos/')">Explore the demos</a>
    <a class="home-secondary" href="https://github.com/cdmoro/anki-material-notes/releases">Get the add-on</a>
  </div>
  <p class="home-note">Templates copied from the demo work independently of the add-on.</p>
</div>

<div class="home-stats">
  <div><strong>2–10</strong><span>answer options</span></div>
  <div><strong>3</strong><span>feedback palettes</span></div>
  <div><strong>Light + dark</strong><span>card themes</span></div>
  <div><strong>Per note</strong><span>tag overrides</span></div>
</div>

## Multiple Choice, styled with Material Notes

Use one card template for single-answer and multiple-answer questions. Choose one or two columns, shuffle options, select answer labels, and tune answer feedback. The Material Notes styles are built into the cards: select a color or country palette, choose a finish, and preview in light or dark mode. Monochrome feedback distinguishes correct and incorrect options with solid and dashed outlines, so answer feedback does not rely on color alone.

<div class="home-cards">
  <a :href="withBase('/multiple-choice')"><strong>Multiple Choice cards</strong><span>Flexible options, accessible feedback, labels, and per-note settings.</span></a>
  <a :href="withBase('/card-styling')"><strong>Material card styles</strong><span>The same palettes and finishes used by Multiple Choice.</span></a>
  <a :href="withBase('/demos/')"><strong>Try the demos</strong><span>Preview cards, change settings, and copy templates into Anki.</span></a>
</div>

## Basic cards and more examples

The add-on creates **Multiple Choice** and **Basic** note types. Use the demo’s card styling guide to add text blocks, cover images, pills, flexible layouts, symbols, and emoji to Basic cards. The other examples show how these styles can be used for vocabulary, audio, images, grammar, and symbols.

<div class="home-actions"><a class="home-primary" :href="withBase('/card-styling')">Learn to style a Basic card</a></div>

## Install the add-on

Download the latest `.ankiaddon` from [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases), then install it in Anki Desktop through **Tools → Add-ons → Install from file**.
