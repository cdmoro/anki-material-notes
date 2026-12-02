# Multiple Choice settings with tags

Multiple Choice notes use ordinary Anki tags to set shuffle, option layout, option labels, and feedback per note. This keeps configuration out of the note’s field list. Add or remove tags in Anki’s **Tags** box; the settings apply to every card made from that note.

When creating or editing a Multiple Choice note type, choose **Anki** in the appearance selector to use Anki’s card typography, background, and native radio buttons and checkboxes. It retains answer selection, single or multiple correct answers, shuffling, labels, explanations, sources, feedback palettes and symbols, and one- or two-column layouts. The question separator spans the card; the answer options and content below them are centered and limited to 500 px.

The templates read the tag text through <code v-pre>{{Tags}}</code> independently of the `.note` class. This is why configuration tags still work when the demo copies a template with fixed palette classes instead of <code v-pre>{{Tags}}</code> in its class list. When <code v-pre>{{Tags}}</code> is also in the class list, the script deduplicates the two sources before parsing.

## Available tags

Use at most one valid tag from each category on a note.

### Shuffle options

| Tag | Description | Result |
| --- | --- | --- |
| `note-shuffle-options-1` | Keep choices in their listed order. | A-B-C-D |
| `note-shuffle-options-2` | Shuffle choices on each presentation. The previous order is avoided for an immediate repeat, and the current order is restored on the answer side. | C-D-B-A |

### Option layout

| Tag | Description | Result |
| --- | --- | --- |
| `note-layout-1` | Show choices in one column. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Show choices in two columns. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Option labels

| Tag | Description |
| --- | --- |
| `note-label-option-upper-alpha` | Letters: A, B, C… |
| `note-label-option-decimal` | Decimal numbers: 1, 2, 3… |
| `note-label-option-arabic-indic` | Arabic-Indic numerals: ١، ٢، ٣… |
| `note-label-option-lower-roman` | Lowercase Roman numerals: i, ii, iii… |
| `note-label-option-lower-greek` | Lowercase Greek letters: α, β, γ… |
| `note-label-option-georgian` | Georgian numerals (ა, ბ, გ…). |
| `note-label-option-armenian` | Armenian numerals (Ա, Բ, Գ…). |
| `note-label-option-cjk-ideographic` | Chinese traditional informal numerals: 一、二、三… |
| `note-label-option-hebrew` | Hebrew numerals (<bdi dir="rtl">א, ב, ג…</bdi>). |
| `note-label-option-japanese-informal` | Japanese numerals (一、二、三…). |
| `note-label-option-none` | No labels. |

New Multiple Choice note types default to no option labels. Add `note-label-option-upper-alpha` or another label tag to show labels, or change the note type’s **Option labels** default in the add-on. Existing note types keep the default already saved in their template; choose **None** in **Edit settings…** to change one to the new default.

### Answer feedback

Each preview stacks four options vertically: **A** and **B** are correct, and **C** and **D** are incorrect. You selected **A** and **C**. A filled circle means selected; an empty circle means unselected.

| Tag | Description | Result |
| --- | --- | --- |
| `note-answer-feedback-1` | Highlights every correct option green and selected incorrect options red. **A** is green because it is correct, even though you selected it. (Default for new note types.) | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-2` | Highlights every correct option green and every incorrect option red, whether selected or not. | <span class="feedback-preview" data-mode="2" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-3` | Highlights missed correct options green and selected incorrect options red. **A** stays neutral because you selected it correctly. | <span class="feedback-preview" data-mode="3" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Feedback palette

These previews use the default answer-feedback mode with the same four option states listed above.

| Tag | Description | Results |
| --- | --- | --- |
| `note-feedback-palette-green-red` | Green for correct choices and red for incorrect choices. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-blue-orange` | Blue for correct choices and orange for incorrect choices. | <span class="feedback-preview" data-mode="1" data-palette="blue-orange" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-monochrome` | Solid outlines for correct choices and dashed outlines for incorrect choices. | <span class="feedback-preview" data-mode="1" data-palette="monochrome" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Feedback symbols

| Tag | Description |
| --- | --- |
| `note-feedback-symbols-1` | Hide feedback symbols (default). |
| `note-feedback-symbols-2` | Show ✓ and ✕ on highlighted choices. |
| `note-feedback-symbols-3` | Show 🥳 for highlighted correct choices and 🤔 for highlighted incorrect choices. |

### Feedback sounds

| Tag | Description | Example |
| --- | --- | --- |
| `note-sound-feedback-1` | Disable sound feedback (default). | Silent |
| `note-sound-feedback-2` | Enable soft synthesized sound when revealing an answered card. | <FeedbackSoundPreview /> |

Numbered tags ending in `-1` explicitly select the first behavior for shuffle, layout, answer feedback, feedback symbols, and sound. For example, use `note-layout-1` to force one column on a note type whose default is two columns. Option-label tags use descriptive names instead.

## How answer feedback works

The back keeps your selections visible with radio buttons or checkboxes. The feedback mode determines which options are highlighted. The table uses the default Green / red palette.

| Option on the back | Correct answers and wrong selections | All correct and incorrect options | Missed correct answers and wrong selections |
| --- | --- | --- | --- |
| Correct and selected | Green | Green | Neutral |
| Correct and unselected | Green | Green | Green |
| Incorrect and selected | Red | Red | Red |
| Incorrect and unselected | Neutral | Red | Neutral |

For example, if **A** and **C** are correct and you select **A** and **B**, the default mode shows **A** in green with its box checked, **B** in red with its box checked, **C** in green with its box empty, and **D** with no highlight. The same rules apply to single-answer cards.

The add-on uses this mode for new Multiple Choice note types unless you have a saved creation preference. Existing note types keep their configured feedback when you update the templates. You can change it in **Edit settings…** or override it on an individual note with a tag.

## How feedback palettes and symbols work

**Feedback palette** changes how the highlights look in light and dark mode. It works with all three answer feedback modes and both option layouts.

| Palette | Correct highlight | Incorrect highlight |
| --- | --- | --- |
| **Green / red** (default) | Green background | Red background |
| **Blue / orange** | Blue background | Orange background |
| **Monochrome** | Gray background with a solid outline | Gray background with a dashed outline |

Blue / orange may be easier to distinguish for people with red–green color vision deficiency. Monochrome uses outline patterns to show the result in grayscale, including when symbols are off. Neutral options have no feedback outline.

**Feedback symbols** defaults to **None** and works with any palette. Choose **✓ and ✕** for the original marks, or **Emoji 🥳 and 🤔** as a playful alternative. Correct and incorrect highlighted choices get their corresponding mark; neutral choices stay unmarked. The radio button or checkbox still shows whether you selected that choice. In one column the mark sits at the end of the first line. When marks are on, both sides keep a small space for it so revealing the answer keeps the text wrapping stable. In two columns the mark sits opposite the selection control in the top corner, with the option content centered.

Set these defaults when creating a Multiple Choice (JS) note type or through **Tools → Material Notes… → Edit settings…**. The creation dialog remembers your last choices for future note types. To use per-note overrides on an older managed type, update its templates and styling from the add-on first. For manually copied templates, copy both sides and the stylesheet from the demo. Feedback settings work with either fixed card styling or styling by tags.

## Defaults and invalid tags

Open **Cards… → Front Template** in Anki to edit the defaults for the note type. The JSON object at the top supplies settings for both sides. Keep property names and string values in double quotes and omit the comma after the last property. You can also set these defaults in **Tools → Material Notes… → Edit settings…**.

| Property | Default | Supported values |
| --- | --- | --- |
| `shuffleOptions` | `false` | `true` shuffles the options and `false` keeps their listed order. |
| `optionLabels` | `"none"` | Use the suffix from any `note-label-option-…` tag listed above, such as `"upper-alpha"` for letters or `"decimal"` for numbers. |
| `optionLayout` | `1` | `1` or `2` columns. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2`, or `3` (or `"correct-and-errors"`, `"all"`, or `"mistakes"`), corresponding to feedback tags 1, 2, and 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2`, or `3` (or `"green-red"`, `"blue-orange"`, or `"monochrome"`), corresponding to green/red, blue/orange, and monochrome. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"`, or `"emoji"`. The legacy `showFeedbackSymbols` boolean is still read for existing templates. |
| `soundFeedback` | `0` | `0` (Disabled) or `1` (Enabled). |


The website demo fills in this object from its **Multiple choice settings** panel when you copy the Front template. Each valid per-note tag overrides its corresponding default independently.

Sound uses Web Audio API. It plays once when the back is shown and at least one answer is selected. Correctness requires an exact match of the selected and correct choices; partial matches count as incorrect. No selection stays silent. Clients may block synthesized playback; errors are ignored and do not affect review.

If a value is missing or unsupported, the card uses the default in the table for that setting. For example, `"optionLayout": 3` falls back to one column. If the JSON object has a syntax error, the card uses all the defaults in the table. Valid per-note tags still take precedence in both cases.

Tags must use the exact spelling and a supported value shown above. Unsupported values such as `note-layout-3` and `note-answer-feedback-234523` are ignored. If a note has multiple valid tags from one setting family, that setting falls back to the note type behavior; it does not depend on tag order. Invalid tags do not prevent valid tags from other families from applying.

The add-on reserves tags beginning with `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-`, and `note-sound-feedback-` on Multiple Choice cards. It removes those tags from the card’s CSS classes, including malformed values, so they cannot act as palette, theme, or centering classes. Visual tags such as `note-pink-outlined` and `note-centered` continue to work alongside configuration tags. The optional `Material::` prefix is also accepted.

## Examples

| Tags on the note | Result |
| --- | --- |
| *(no configuration tags)* | Use the note type defaults. |
| `note-shuffle-options-2 note-layout-2` | Shuffle choices and show two columns; use note type defaults for labels and feedback. |
| `note-label-option-none note-answer-feedback-3` | Hide option labels and highlight missed correct answers and wrong selections. |
| `note-pink-outlined note-centered note-layout-1` | Use the pink outlined theme, center card content, and show one column. |
| `note-feedback-palette-blue-orange note-feedback-symbols-2` | Use blue and orange highlights with symbols on the back. |
| `note-sound-feedback-2` | Enable synthesized sound feedback when revealing the answer. |
| `Material::note-feedback-palette-monochrome note-feedback-symbols-1` | Use solid and dashed feedback outlines with symbols hidden. |
| `note-layout-1 note-layout-2` | Use the note type’s default layout because two valid layout tags are present. |

Tags belong to notes rather than individual cards. If one note creates forward and reverse cards, the same configuration tags affect both. For card-specific behavior, use separate notes or separate templates.

## Multiple Choice fields

The configuration tags replace the `Shuffle Options` and `Option Layout` fields. The content fields remain:

- `Question`
- `Option A` and `Option B` (required), plus any additional options up to `Option J`
- `Correct Answers` (required to color answers correctly)
- `Explanation` and `Source` (optional)

In **Correct Answers**, enter letters (`A C` or `A,C`) or option numbers (`1 3`), separated by spaces, commas, or both. Number 1 means Option A. Blank optional choices keep their positions and labels when choices are shuffled.
