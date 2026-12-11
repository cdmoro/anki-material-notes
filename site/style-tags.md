# Using style tags

Dynamic styles let you keep one note type and give each note a different appearance. For example, use the same Basic note type for pink outlined cards and blue filled cards instead of creating a separate note type for each style. All cards made from one note share its tags and appearance.

You do not need to know anything about Anki tags in advance: the add-on shows the style tag to copy, and Anki applies it to the note’s cards. You can still choose a fixed style if every note of the type should look the same.

Style tags set a note’s color and finish. **Base** uses the palette as an accent, **Filled** tints the card, and **Outlined** gives the card a border.

**Ribbon** moves the Base header color to a thin stripe at the top and uses a neutral card background in light and dark mode. Country palettes keep their flag stripe. Ribbon uses the default palette’s text color in each mode and keeps the selected palette’s accents. The default palette offers Base, Filled, and Outlined. For example, use `Material::note-blue-ribbon`.

## Choose how to apply styles

| Style application | Where to set the appearance | What it applies to |
| --- | --- | --- |
| **Fixed style** (default) | Choose a palette and finish when creating the note type. | Every note of that type uses the same style. |
| **Dynamic styles (advanced)** | Choose a palette and finish in the add-on, then copy the suggested style tag into each note’s **Tags** field. | Notes of the same type can have different styles. All cards from one note share its tags. |

## Set up the note type

### With the add-on

1. In Anki Desktop, open **Tools → Material Notes…** and select **+** above the note type list.
2. Choose a template, then choose the palette, finish, and centering you want.
3. Select **Dynamic styles (advanced)**. The add-on shows the style tag for the appearance you chose. Select **Copy tags**.
4. Enter a name or leave it blank to use the suggestion, such as `Material (Basic - Tags)`, then select **Create**.

## Add a style to a note

1. Open **Add** in Anki and select the new note type. Fill in the note’s fields as usual.
2. In the **Tags** field in the Add window, paste the copied style tag. For example, `Material::note-pink-outlined` applies the Pink palette with an outline. You can keep your other tags in the same field.
3. Select **Add**. The style tag belongs to the note, so all cards made from that note use the style.

If you chose the default Base appearance, no style tag is needed. A note without a palette tag already uses that appearance.

## Change or remove a style

1. Open **Browse** and select the note you want to change. In the note editor, find its **Tags** field.
2. To change its appearance, remove its current style tag and add the new one, such as replacing `Material::note-pink-outlined` with `Material::note-blue-filled`. Keep any tags you use for organization.
3. To return to the default appearance, remove the style tag. With dynamic styles enabled, a note without a style tag uses the stylesheet’s default Base appearance. The appearance chosen in the add-on is a suggested tag in this mode; it is not a fixed fallback.

Changes to a note’s tags affect all cards made from that note, including forward and reverse cards. If you want cards from one note to look different, use separate note types or card templates.

To restyle a selection in Anki Desktop, select the notes or cards in **Browse**, right-click, and choose **Apply Material style…**. The dialog shows how many selected notes support Material style tags and how many will be skipped.

In Anki Desktop, open **Tools → Material Notes…** and choose **Apply style…** below the note type list. In **Note type**, select a type that uses **Dynamic styles (advanced)**. Pick an appearance, then choose all notes of that type or only notes with cards in one deck. The dialog lists the current styles and the number of notes using each, with centering counted separately. Select **Apply style** to replace the style tags and keep other tags.

For a predictable result, use **one palette-and-finish style tag per note**. More than one style tag can combine effects; the order of tags in Anki does not decide which one wins. You can add the optional `note-centered` tag alongside a style tag.

## Advanced: set up templates manually

In Anki Desktop, open **Cards…** for your note type and paste the Material Notes [stylesheet](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) into **Styling**. Put `{{Tags}}` in the class list of the outer `.note` element on the front and back. If you copied a fixed-style template from the demo, replace its palette and finish class with `{{Tags}}` and keep the template’s structural classes.

```html
<!-- Front Template outer element -->
<div class="note front {{Tags}}">

<!-- Back Template outer element -->
<div class="note back {{Tags}}">
```

The repository’s [Basic front](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) and [Basic back](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) already include `{{Tags}}`. For a fixed manual style, replace `{{Tags}}` with a class such as `note-pink-outlined` on both sides.

Use either the fixed appearance class or `{{Tags}}` for style selection. Combining them does not make a tag reliably override the fixed class: CSS resolves matching rules by specificity and stylesheet order, not by when a tag was added in Anki.

Use the spellings below as shown. Each tag can be entered as written or with the `Material::` prefix. For example, `note-green-base` and `Material::note-green-base` produce the same appearance. The prefix groups the tags under **Material** in Anki.

For the full Multiple Choice configuration tag list and examples, see the [Multiple Choice settings guide](./multiple-choice-settings).

For more about tags in Anki, see the [Anki Manual](https://docs.ankiweb.net/editing.html#using-tags).

## Available palette tags

The Base aliases produce the same result as the corresponding Base tags. A dash indicates an unavailable tag. The default Base appearance applies with no palette tag. Anki is a single native-style appearance for Multiple Choice, with centered content, native controls, and square answer borders. Country palettes add a flag-inspired stripe to the front. Inverted uses black in light mode and white in dark mode for the Base header and the Ribbon stripe.

Country and pattern stripes are 8 px high. Solid-color ribbons are 4 px high. Patterns offer Base with a tinted question header and Ribbon with a neutral card background in light and dark mode.

<!-- BEGIN STYLE TAG CATALOG -->

| Palette | Base | Filled | Outlined | Ribbon | Base alias |
| --- | --- | --- | --- | --- | --- |
| Default | — | `note-base-filled` | `note-base-outlined` | — | — |
| Anki | `note-anki` | — | — | — | `note-anki` |
| Blue | `note-blue-base` | `note-blue-filled` | `note-blue-outlined` | `note-blue-ribbon` | `note-blue` |
| Brown | `note-brown-base` | `note-brown-filled` | `note-brown-outlined` | `note-brown-ribbon` | `note-brown` |
| Green | `note-green-base` | `note-green-filled` | `note-green-outlined` | `note-green-ribbon` | `note-green` |
| Indigo | `note-indigo-base` | `note-indigo-filled` | `note-indigo-outlined` | `note-indigo-ribbon` | `note-indigo` |
| Inverted | `note-inverted-base` | `note-inverted-filled` | `note-inverted-outlined` | `note-inverted-ribbon` | `note-inverted` |
| Lime | `note-lime-base` | `note-lime-filled` | `note-lime-outlined` | `note-lime-ribbon` | `note-lime` |
| Orange | `note-orange-base` | `note-orange-filled` | `note-orange-outlined` | `note-orange-ribbon` | `note-orange` |
| Pink | `note-pink-base` | `note-pink-filled` | `note-pink-outlined` | `note-pink-ribbon` | `note-pink` |
| Purple | `note-purple-base` | `note-purple-filled` | `note-purple-outlined` | `note-purple-ribbon` | `note-purple` |
| Red | `note-red-base` | `note-red-filled` | `note-red-outlined` | `note-red-ribbon` | `note-red` |
| Teal | `note-teal-base` | `note-teal-filled` | `note-teal-outlined` | `note-teal-ribbon` | `note-teal` |
| Yellow | `note-yellow-base` | `note-yellow-filled` | `note-yellow-outlined` | `note-yellow-ribbon` | `note-yellow` |
| Argentina | `note-flag-argentina-base` | `note-flag-argentina-filled` | `note-flag-argentina-outlined` | `note-flag-argentina-ribbon` | `note-flag-argentina` |
| Brazil | `note-flag-brazil-base` | `note-flag-brazil-filled` | `note-flag-brazil-outlined` | `note-flag-brazil-ribbon` | `note-flag-brazil` |
| China | `note-flag-china-base` | `note-flag-china-filled` | `note-flag-china-outlined` | `note-flag-china-ribbon` | `note-flag-china` |
| France | `note-flag-france-base` | `note-flag-france-filled` | `note-flag-france-outlined` | `note-flag-france-ribbon` | `note-flag-france` |
| Germany | `note-flag-germany-base` | `note-flag-germany-filled` | `note-flag-germany-outlined` | `note-flag-germany-ribbon` | `note-flag-germany` |
| Greece | `note-flag-greece-base` | `note-flag-greece-filled` | `note-flag-greece-outlined` | `note-flag-greece-ribbon` | `note-flag-greece` |
| Italy | `note-flag-italy-base` | `note-flag-italy-filled` | `note-flag-italy-outlined` | `note-flag-italy-ribbon` | `note-flag-italy` |
| Japan | `note-flag-japan-base` | `note-flag-japan-filled` | `note-flag-japan-outlined` | `note-flag-japan-ribbon` | `note-flag-japan` |
| Mexico | `note-flag-mexico-base` | `note-flag-mexico-filled` | `note-flag-mexico-outlined` | `note-flag-mexico-ribbon` | `note-flag-mexico` |
| United Kingdom | `note-flag-uk-base` | `note-flag-uk-filled` | `note-flag-uk-outlined` | `note-flag-uk-ribbon` | `note-flag-uk` |
| USA | `note-flag-usa-base` | `note-flag-usa-filled` | `note-flag-usa-outlined` | `note-flag-usa-ribbon` | `note-flag-usa` |

### Patterns

| Pattern | Base | Ribbon |
| --- | --- | --- |
| Caution Stripes | `note-pattern-caution-base` | `note-pattern-caution-ribbon` |
| Checkered Flag | `note-pattern-checkered-base` | `note-pattern-checkered-ribbon` |
| Olympic Colors | `note-pattern-olympic-base` | `note-pattern-olympic-ribbon` |
| Rainbow | `note-pattern-rainbow-base` | `note-pattern-rainbow-ribbon` |
| Roulette | `note-pattern-roulette-base` | `note-pattern-roulette-ribbon` |
| TV Color Bars | `note-pattern-tv-bars-base` | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
