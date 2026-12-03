# Style a Basic card

Start with the add-on’s **Basic** note type, which creates **Front** and **Back** fields. You can create as many note types and notes as you need. Copy the Basic Front and Back templates and the shared Styling from the [interactive demo](/demos/), or use the files in the repository.

The style classes below can be added to field content through Anki’s HTML editor. To copy a snippet, use the **Copy HTML** button. The examples show the markup that goes inside a field.

<div class="card-guide" id="card-guide">
<div class="guide-examples">

<article class="guide-example">

## Text blocks and headings

Wrap text content in `text-block`. Add a `subtitle` for a small heading, or use `text-sm`, `text-md`, and `text-base` to adjust supporting text.

```html
<div class="text-block">
  <div class="subtitle">Topic</div>
  <div>Write your main text here.</div>
  <div class="text-md">Add a short explanation.</div>
</div>
```

<button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>

</article>

<article class="guide-example">

## Pills

Use `pill` for compact labels, related words, or categories.

```html
<div class="text-block">
  <div class="subtitle">Related words</div>
  <span class="pill">Lunch</span>
  <span class="pill">Dinner</span>
</div>
```

<button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>

</article>

<article class="guide-example">

## Cover images

Add the image to Anki’s collection, then use its filename in the image source. A `cover` container displays the image edge to edge. This structure usually belongs in the card template around an image field; image markup can also be entered directly in a field.

```html
<div class="cover">{{Image}}</div>
<div class="body">
  <div class="text-block">What is shown?</div>
</div>
```

<button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>

</article>

<article class="guide-example">

## Horizontal and vertical layouts

Combine `flex` with `flex-row` or `flex-col`. These layouts work well for placing audio beside a short prompt or below a longer sentence.

```html
<div class="text-block flex flex-row">
  <span>γειά σου</span>
  {{Audio}}
</div>

<div class="text-block flex flex-col">
  <span>A longer sentence to hear</span>
  {{Audio}}
</div>
```

<button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>

</article>

<article class="guide-example">

## Large symbols and emoji

`symbol` and `emoji` enlarge short content, useful for characters, scripts, or a visual cue.

```html
<div class="symbol">漢字</div>
<div class="subheader">kanji</div>

<div class="emoji">🥣</div>
<div class="text-block">Breakfast</div>
```

<button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>

</article>
</div>
</div>

## Where to add the HTML

For content inside an existing field, open the field’s HTML editor while adding a note. For a new structure around fields, open the note type’s **Cards…** screen and edit its Front or Back Template. The demo’s **Fields** tab provides copyable field examples; the **Front**, **Back**, and **Style** tabs provide the matching templates and stylesheet.

<div class="home-actions"><a class="home-primary" href="/demos/">Open the interactive demo</a></div>

<script setup>
import { onMounted, onUnmounted } from 'vue'

let cleanup = () => {}

onMounted(() => {
  const page = document.querySelector('.vp-doc')
  if (!page) return
  const handler = async (event) => {
    const button = event.target.closest('[data-copy-snippet]')
    if (!button || !page.contains(button)) return
    const code = button.parentElement.querySelector('pre code')?.textContent
    if (!code) return
    try {
      await navigator.clipboard.writeText(code)
      button.textContent = 'Copied!'
      window.setTimeout(() => { button.textContent = 'Copy HTML' }, 1600)
    } catch {
      button.textContent = 'Select and copy the code'
    }
  }
  page.addEventListener('click', handler)
  cleanup = () => {
    page.removeEventListener('click', handler)
  }
})

onUnmounted(() => cleanup())
</script>

<style>
.vp-doc .guide-examples { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 22rem), 1fr)); gap: 1rem; }
.vp-doc .guide-example { min-width: 0; padding: 1rem; border: 1px solid var(--vp-c-divider); border-radius: 12px; background: var(--vp-c-bg-soft); }
.vp-doc .guide-example h3 { margin: 0 0 .35rem; }
.vp-doc .guide-example p { margin: 0 0 .75rem; }
.vp-doc .guide-example pre { max-width: 100%; overflow: auto; padding: .75rem; border-radius: 6px; background: var(--vp-c-bg); font-size: .8rem; }
.vp-doc .guide-copy { padding: .3rem .7rem; border: 1px solid var(--vp-c-divider); border-radius: 6px; background: var(--vp-c-bg); color: inherit; font: inherit; cursor: pointer; }
</style>
