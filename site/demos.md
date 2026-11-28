# Interactive demos

<script setup>
import { withBase } from 'vitepress'
</script>

Try the card examples, change their palettes and finishes, and inspect the templates, styling, and fields. The demo includes Basic and Multiple Choice cards plus examples for vocabulary, audio, images, grammar, and symbols.

<div class="demo-frame">
  <iframe :src="withBase('/demo.html')" title="Interactive Material Notes card demo" loading="lazy"></iframe>
</div>

The interactive demo is a standalone page so its Anki-style review controls and template-copy tools remain independent of the documentation site.
