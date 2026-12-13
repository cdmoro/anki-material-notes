<script setup>
import CardStylingExample from './components/CardStylingExample.vue'
</script>

# Style a Basic card

Start with the add-on’s **Basic** note type, which creates **Front** and **Back** fields. You can create as many note types and notes as you need. Copy the Basic Front and Back templates and the shared Styling from the [interactive demo](/demos/), or use the files in the repository.

The style classes below can be added to field content through Anki’s HTML editor. To copy a snippet, use the copy button in the HTML toolbar. The examples show the markup that goes inside a field.

## Text blocks and headings

Wrap text content in `text-block`. Add a `subtitle` for a small heading, or use `text-sm`, `text-md`, `text-lg`, `text-xl`, `text-xxl`, and `text-base` to adjust supporting text.

```html card-preview
<div class="text-block">
  <div class="subtitle">Topic</div>
  <div>Write your main text here.</div>
  <div class="text-md">Add a short explanation.</div>
</div>
```

Use `header` for a small italic heading above the main text. Paste this example into the HTML editor for **Front** on a Basic note. The class works with any note type that uses the shared Material styles.

```html card-preview
<div class="header">History of the UK</div>
<div class="text-block">When was the Battle of Hastings?</div>
```

## Pills

Use `pill` for compact labels, related words, or categories.

```html card-preview
<div class="text-block">
  <div class="subtitle">Related words</div>
  <span class="pill">Lunch</span>
  <span class="pill">Dinner</span>
</div>
```

## Cover images

## Information banners

Use `info-banner` to set off an explanation, note, or other supporting information. It works in any note type that uses the shared Material styles.

```html card-preview
<div class="text-block info-banner">
  A useful detail to remember.
</div>
```

## Cover images

Add the image to Anki’s collection, then use its filename in the image source. A `cover` container displays the image edge to edge. This structure usually belongs in the card template around an image field; image markup can also be entered directly in a field.

```html card-preview cover
<div class="cover">{{Image}}</div>
<div class="body">
  <div class="text-block">What is shown?</div>
</div>
```

## Horizontal and vertical layouts

Combine `flex` with `flex-row` or `flex-col`. These layouts work well for placing audio beside a short prompt or below a longer sentence.

```html card-preview pair
<div class="text-block flex flex-row">
  <span>γειά σου</span>
  {{Audio}}
</div>

<div class="text-block flex flex-col">
  <span>A longer sentence to hear</span>
  {{Audio}}
</div>
```

## Large symbols and emoji

`symbol` and `emoji` enlarge short content, useful for characters, scripts, or a visual cue.

```html card-preview pair
<div class="symbol">漢字</div>
<div class="subheader">kanji</div>

<div class="emoji">🥣</div>
<div class="text-block">Breakfast</div>
```

## Where to add the HTML

For content inside an existing field, open the field’s HTML editor while adding a note. For a new structure around fields, open the note type’s **Cards…** screen and edit its Front or Back Template. The demo’s **Fields** tab provides copyable field examples; the **Front**, **Back**, and **Style** tabs provide the matching templates and stylesheet.

<div class="home-actions"><a class="home-primary" href="/demos/">Open the interactive demo</a></div>
