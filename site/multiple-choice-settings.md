# Multiple Choice settings with tags

Per-note settings let you keep one Multiple Choice note type while giving each question the behavior it needs. You can choose whether its options shuffle, use one or two columns, show labels, or display a particular answer feedback style. For example, keep two columns as the default and use one column for a long question; or shuffle most questions while keeping ordered pairs, sequences, or steps in their original order. You do not need to create a separate note type for each combination of settings.

Add a setting tag to a note in Anki’s **Tags** field. That setting applies to every card made from that note; notes without the tag keep the note type’s default. Tags can also change option order, labels, and answer feedback, without adding fields or editing the card template.

The add-on’s **Note settings…** control the defaults for every note of that type. A setting tag changes that behavior for just the note that has the tag. Without that tag, the note keeps the type’s default.

## Quick start: use a different layout on one note

This example keeps the note type’s two-column layout for most questions and changes one question to a single column.

First, set the note type’s default to **2 columns** in **Tools → Material Notes… → Note settings… → Option layout**.

1. In Anki, open **Add** and choose your Multiple Choice note type. Fill in the question and answer fields as usual.
2. In the note editor’s **Tags** field, add `note-layout-1`.
3. Select **Add**. This question uses one column; other notes keep the type’s two-column default.
4. To undo the change, open **Browse**, select the note, and remove `note-layout-1` from its **Tags** field. The note returns to the type’s default layout.

The screenshots show the visual difference. They are examples of the card result; the tag is entered in Anki’s **Tags** field as described above.

| One column | Two columns |
| --- | --- |
| ![Multiple Choice answer shown in one column](/screenshots/mc-feedback-green-red.png) | ![Multiple Choice answer shown in two columns](/screenshots/mc-layout-two-columns.png) |

You can find more tags in the sections below. Use at most one valid tag from each setting category on a note. You can combine tags from different categories, such as `note-layout-1` and `note-label-option-upper-alpha`. Style tags such as `note-pink-outlined` can also be combined with Multiple Choice setting tags.

When creating or editing a Multiple Choice note type, choose **Anki** in the appearance selector to use Anki’s card typography, background, and native radio buttons and checkboxes. It retains answer selection, single or multiple correct answers, shuffling, labels, explanations, sources, feedback palettes and symbols, and one- or two-column layouts. The question separator spans the card; the answer options and content below them are centered and limited to 500 px.

In Anki Desktop, select notes or cards in **Browse**, right-click, and choose **Edit Multiple Choice settings…**. Each control shows the selection’s setting alongside the note type default. Choose **Note type default** to remove an override. When selected notes have different values for a setting, **Keep each note’s current setting** preserves those differences. For a single note type managed by the add-on, **Edit note type defaults…** opens the defaults that apply to every note of that type.

## Suggest layouts for selected notes

In Anki Desktop, select cards or notes in **Browse**, then right-click and choose **Suggest layouts…**. **Binary** is suggested for two text options of up to 12 characters each with one correct answer. **2 columns** is suggested when every option consists of a single image or when all options are short text. Each text option can have up to four words and 15 characters, including spaces, with up to 11 characters per word. Options with a standalone number and text, such as dates, have a nine-character limit. **1 column** is suggested for notes that mix text and images in their options or when neither compact layout fits. Binary takes priority when both compact layouts qualify.

Suggestions start unchecked. **Note type default** shows the saved layout for each row’s note type. **Option size** shows the suggested text size for matching two-column notes. Notes already using two columns can receive a size suggestion on its own. Existing layout and size tags are respected. Review the options, select notes or groups, and click **Apply suggestions**. Recall notes can receive tags that take effect when they return to MCQs. Use **Upgrade note…** to update the card templates and styling on older note types.

## Review with keyboard shortcuts

In Anki Desktop or the web demo, hold **Alt** (**Option ⌥** on Mac) on the front of the card to see a number beside each option. While holding the key, press **1–9** to select by position, or **0** for the tenth option. The numbers follow the visible order when choices are shuffled. For questions with multiple correct answers, press the same shortcut again to deselect a choice.

Release **Alt** or **Option** to hide the badges. In Anki Desktop, you can then use your usual shortcuts to reveal the answer and rate the card.

![A two-column Multiple Choice card showing shortcut badges 1 through 4](/screenshots/mc-keyboard-shortcuts.jpg)

## Available tags

Use at most one valid tag from each category on a note.

### Study mode

| Tag | Description |
| --- | --- |
| `note-recall-mode-1` | Use regular Multiple Choice review (default). |
| `note-recall-mode-2` | Hide the answer options on the front and reveal the correct answers on the back. |

Study mode lets you choose **MCQs** or **Recall**. Recall helps you try to remember the answer before revealing it. The back also shows **Explanation** and **Source** when filled in. Choose **Study mode → Recall** in **Note settings…** to set it as the note type default. For an individual note, choose **Note type default**, **MCQs**, or **Recall** in **Edit Multiple Choice settings…**. In Browse, select Multiple Choice notes or cards, right-click, and choose **Study mode → MCQs**, **Recall**, or **Reset to note type default** to update the selection in bulk. In the deck list, open a deck’s options menu to apply the same actions to compatible notes in that deck and its subdecks. Anki asks you to confirm the number of affected notes. Both menus ignore other note types, deduplicate cards belonging to the same note, and support Anki’s **Undo**. For existing note types, use **Upgrade note…** to update the templates and CSS.

| Recall front | Recall back |
| --- | --- |
| ![Question without the answer options](/screenshots/mc-recall-front.png) | ![Question and correct answers only](/screenshots/mc-recall-back.png) |

### Selection limit and counter

| Tag | Description |
| --- | --- |
| `note-limit-selections-1` | Allow any number of selections (default). |
| `note-limit-selections-2` | Disable unchecked options once the number of selections reaches the number of correct answers. Deselect a choice to re-enable the other options. |
| `note-show-selection-count-1` | Hide the selection count (default). |
| `note-show-selection-count-2` | Append a live count such as `(0/2)` to the question. |

Set **Limit selections** and **Show selection count** independently in **Note settings…**. Both apply only to the front of regular Multiple Choice cards with more than one correct answer. With only the counter enabled, it can show `(3/2)`.

![Question with the counter at (2/2) and remaining choices disabled](/screenshots/mc-selection-count-limit.png)

### Shuffle options

| Tag | Description | Result |
| --- | --- | --- |
| `note-shuffle-options-1` | Keep choices in their listed order. | <ol class="shuffle-preview" role="list"><li>A</li><li>B</li><li>C</li><li>D</li></ol> |
| `note-shuffle-options-2` | Shuffle choices on each presentation. The previous order is avoided for an immediate repeat, and the current order is restored on the answer side. | <ol class="shuffle-preview" role="list"><li>C</li><li>D</li><li>B</li><li>A</li></ol> |

### Option layout

| Tag | Description | Result |
| --- | --- | --- |
| `note-layout-1` | Show choices in one column. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Show choices in two columns. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-3` | Show ✓ and ✕ side by side. | <span class="feedback-preview feedback-preview-layout-2 feedback-preview-binary" aria-hidden="true"><i>✓</i><i data-correct>✕</i></span> |

**Binary** (`note-layout-3`) applies to cards with exactly two options and one correct answer. Enter the positive answer (True or Yes) in Option A and the negative answer (False or No) in Option B. The tiles stay in that order even when shuffling is enabled. The answer text is used as an accessible label, and the feedback palette marks the result. Cards outside these conditions use one column. With Recall enabled, the front hides both tiles and the back shows the correct answer text.

| Material theme | Anki theme |
| --- | --- |
| ![Binary layout in the Material theme](/screenshots/mc-layout-binary.png) | ![Binary layout in the Anki theme](/screenshots/mc-layout-binary-anki.png) |

### Option size

These tags enlarge the answer text on both sides of a two-column card.

| Tag | Size | Suggested when all options share one of these formats |
| --- | --- | --- |
| `note-option-size-1` | Standard | Use this tag to keep the standard size. |
| `note-option-size-2` | Extra large (+35%) | Decimals, times, or sets of text, percentages, fractions, or currency amounts that exceed the XXL limits. Text options can have up to four letters in any case. |
| `note-option-size-3` | XXL (+50%) | Integers of up to three digits, four-digit numbers such as years, text of up to three letters, percentages of up to four characters excluding the space before `%` (`0.8%`, `12%`), fractions of up to three characters (`1/2`, `¾`), or whole currency amounts of up to two digits (`£5`, `£12`). |

Each option can have up to six characters, including spaces. Decimals, percentages, and currency amounts accept a comma or a point. Currency amounts use the same symbol throughout a note, before or after the number (such as `£5`, `£12.50`, or `12,50€` in a euro note). Fractions can use a slash or a single fraction character (`1/2`, `¾`). Times use 24-hour hours and minutes (`9:30`, `14:45`).

### Option labels

| Tag | Description |
| --- | --- |
| `note-label-option-upper-alpha` | Letters (A, B, C…). |
| `note-label-option-decimal` | Decimal numbers (1, 2, 3…). |
| `note-label-option-arabic-indic` | Arabic-Indic numerals (١، ٢، ٣…). |
| `note-label-option-lower-roman` | Lowercase Roman numerals (i, ii, iii…). |
| `note-label-option-lower-greek` | Lowercase Greek letters (α, β, γ…). |
| `note-label-option-georgian` | Georgian numerals (ა, ბ, გ…). |
| `note-label-option-armenian` | Armenian numerals (Ա, Բ, Գ…). |
| `note-label-option-cjk-ideographic` | Chinese traditional informal numerals (一、二、三…). |
| `note-label-option-hebrew` | Hebrew numerals (<bdi dir="rtl">א, ב, ג…</bdi>). |
| `note-label-option-japanese-informal` | Japanese numerals (一、二、三…). |
| `note-label-option-none` | No labels. |

New Multiple Choice note types default to no option labels. Add `note-label-option-upper-alpha` or another label tag to show labels, or change the note type’s **Option labels** default in the add-on. Existing note types keep the default already saved in their template; choose **None** in **Note settings…** to change one to the new default.

![Multiple Choice choices with letter labels](/screenshots/mc-labels-letters.jpg)

### Answer feedback

Each preview stacks four options vertically: **A** and **B** are correct, and **C** and **D** are incorrect. You selected **A** and **C**. A filled circle means selected; an empty circle means unselected.

| Tag | Description | Result |
| --- | --- | --- |
| `note-answer-feedback-1` | Highlights every correct option green and selected incorrect options red. **A** is green because it is correct, even though you selected it. (Default for new note types.) | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-2` | Highlights every correct option green and every incorrect option red, whether selected or not. | <span class="feedback-preview" data-mode="2" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-3` | Highlights missed correct options green and selected incorrect options red. **A** stays neutral because you selected it correctly. | <span class="feedback-preview" data-mode="3" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Feedback palette

These previews use the default answer-feedback mode with the same four option states listed above.

![Multiple Choice answer feedback in green and red](/screenshots/mc-feedback-green-red.png)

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

### Vibration feedback

| Tag | Description |
| --- | --- |
| `note-vibration-feedback-1` | Disable vibration feedback (default). |
| `note-vibration-feedback-2` | Vibrate when revealing an answered card, if the device supports it. | <FeedbackVibrationPreview correct-label="Try correct" incorrect-label="Try incorrect" /> |

Vibration uses two pulses with the same 105 ms gap as the sound notes and matches their 70 ms and 175 ms durations. A correct answer uses a short then long pulse; an incorrect or partial answer uses a long then short pulse.

::: warning iPhone and iPad compatibility
Safari on iOS, including the web view used by AnkiMobile, does not expose `navigator.vibrate()`, so this setting has no effect on iPhone or iPad. Clients without a device vibration API ignore this setting.
:::

Numbered tags ending in `-1` explicitly select the first behavior for recall, shuffle, layout, answer feedback, feedback symbols, sound, and vibration. For example, use `note-layout-1` to force one column on a note type whose default is two columns. Option-label tags use descriptive names instead.

## How answer feedback works

The back keeps your selections visible with radio buttons or checkboxes. The feedback mode determines which options are highlighted. The table uses the default Green / red palette.

| Option on the back | Correct answers and wrong selections | All correct and incorrect options | Missed correct answers and wrong selections |
| --- | --- | --- | --- |
| Correct and selected | Green | Green | Neutral |
| Correct and unselected | Green | Green | Green |
| Incorrect and selected | Red | Red | Red |
| Incorrect and unselected | Neutral | Red | Neutral |

For example, if **A** and **C** are correct and you select **A** and **B**, the default mode shows **A** in green with its box checked, **B** in red with its box checked, **C** in green with its box empty, and **D** with no highlight. The same rules apply to single-answer cards.

The add-on uses this mode for new Multiple Choice note types unless you have a saved creation preference. Existing note types keep their configured feedback when you update the templates. You can change it in **Note settings…** or override it on an individual note with a tag.

## How feedback palettes and symbols work

**Feedback palette** changes how the highlights look in light and dark mode. It works with all three answer feedback modes and both option layouts.

| Palette | Correct highlight | Incorrect highlight |
| --- | --- | --- |
| **Green / red** (default) | Green background | Red background |
| **Blue / orange** | Blue background | Orange background |
| **Monochrome** | Gray background with a solid outline | Gray background with a dashed outline |

Blue / orange may be easier to distinguish for people with red–green color vision deficiency. Monochrome uses outline patterns to show the result in grayscale, including when symbols are off. Neutral options have no feedback outline.

**Feedback symbols** defaults to **None** and works with any palette. Choose **✓ and ✕** for the original marks, or **Emoji 🥳 and 🤔** as a playful alternative. Correct and incorrect highlighted choices get their corresponding mark; neutral choices stay unmarked. The radio button or checkbox still shows whether you selected that choice. In one column the mark sits at the end of the first line. When marks are on, both sides keep a small space for it so revealing the answer keeps the text wrapping stable. In two columns the mark sits opposite the selection control in the top corner, with the option content centered.

Set these defaults when creating a Multiple Choice (JS) note type or through **Tools → Material Notes… → Note settings…**. The creation dialog remembers your last choices for future note types. To use per-note overrides on an older managed type, update its templates and styling from the add-on first. For manually copied templates, copy both sides and the stylesheet from the demo. Feedback settings work with either fixed card styling or styling by tags.

## Defaults and invalid tags

Open **Cards… → Front Template** in Anki to edit the defaults for the note type. The JSON object at the top supplies settings for both sides. Keep property names and string values in double quotes and omit the comma after the last property. You can also set these defaults in **Tools → Material Notes… → Note settings…**.

| Property | Default | Supported values |
| --- | --- | --- |
| `recallMode` | `false` | `false` shows the options; `true` enables Recall. |
| `shuffleOptions` | `false` | `true` shuffles the options and `false` keeps their listed order. |
| `limitSelections` | `false` | `true` limits selections to the number of correct answers. |
| `showSelectionCount` | `false` | `true` shows the selection count. |
| `optionLabels` | `"none"` | Use the suffix from any `note-label-option-…` tag listed above, such as `"upper-alpha"` for letters or `"decimal"` for numbers. |
| `optionLayout` | `1` | `1` for one column, `2` for two columns, or `3` for Binary. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2`, or `3` (or `"correct-and-errors"`, `"all"`, or `"mistakes"`), corresponding to feedback tags 1, 2, and 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2`, or `3` (or `"green-red"`, `"blue-orange"`, or `"monochrome"`), corresponding to green/red, blue/orange, and monochrome. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"`, or `"emoji"`. The legacy `showFeedbackSymbols` boolean is still read for existing templates. |
| `soundFeedback` | `0` | `0` (Disabled) or `1` (Enabled). |
| `vibrationFeedback` | `0` | `0` (Disabled) or `1` (Enabled, where supported). |


The website demo fills in this object from its **Multiple choice settings** panel when you copy the Front template. Each valid per-note tag overrides its corresponding default independently.

Sound uses Web Audio API. It plays once when the back is shown and at least one answer is selected. Vibration follows the same two-note timing and plays once under the same conditions when supported. Correctness requires an exact match of the selected and correct choices; partial matches count as incorrect. No selection stays silent. Clients may block synthesized playback; errors are ignored and do not affect review.

If a value is missing or unsupported, the card uses the default in the table for that setting. For example, `"optionLayout": 4` falls back to one column. If the JSON object has a syntax error, the card uses all the defaults in the table. Valid per-note tags still take precedence in both cases.

Tags must use the exact spelling and a supported value shown above. Unsupported values such as `note-layout-4` and `note-answer-feedback-234523` are ignored. If a note has multiple valid tags from one setting family, that setting falls back to the note type behavior; it does not depend on tag order. Invalid tags do not prevent valid tags from other families from applying.

The add-on reserves tags beginning with `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-`, `note-sound-feedback-`, `note-limit-selections-`, `note-show-selection-count-`, `note-vibration-feedback-`, and `note-recall-mode-` on Multiple Choice cards. It removes those tags from the card’s CSS classes, including malformed values, so they cannot act as palette, theme, or centering classes. Visual tags such as `note-pink-outlined` and `note-centered` continue to work alongside configuration tags. The optional `Material::` prefix is also accepted.

## Examples

| Tags on the note | Result |
| --- | --- |
| *(no configuration tags)* | Use the note type defaults. |
| `note-shuffle-options-2 note-layout-2` | Shuffle choices and show two columns; use note type defaults for labels and feedback. |
| `note-label-option-none note-answer-feedback-3` | Hide option labels and highlight missed correct answers and wrong selections. |
| `note-pink-outlined note-centered note-layout-1` | Use the pink outlined theme, center card content, and show one column. |
| `note-feedback-palette-blue-orange note-feedback-symbols-2` | Use blue and orange highlights with symbols on the back. |
| `note-sound-feedback-2` | Enable synthesized sound feedback when revealing the answer. |
| `note-vibration-feedback-2` | Enable vibration feedback when revealing the answer, where supported. |
| `Material::note-feedback-palette-monochrome note-feedback-symbols-1` | Use solid and dashed feedback outlines with symbols hidden. |
| `note-layout-1 note-layout-2` | Use the note type’s default layout because two valid layout tags are present. |

Tags belong to notes rather than individual cards. If one note creates forward and reverse cards, the same configuration tags affect both. For card-specific behavior, use separate notes or separate templates.

## Multiple Choice fields

The configuration tags replace the `Shuffle Options` and `Option Layout` fields. The content fields remain:

- `Question`
- `Header` (optional)
- `Option A` and `Option B` (required), plus any additional options up to `Option J`
- `Correct Answers` (required to color answers correctly)
- `Explanation` and `Source` (optional)

Use **Header** for a centered line above the question, such as **History of the UK** or **Test 1 · 4/24**. Leave it blank to keep the original spacing. The header appears on both sides, including in Recall mode. Enable **Header**, **Explanation**, and **Source** individually in **Optional fields** when creating the type or later in **Settings…**. New types start with these fields disabled, and template upgrades preserve the enabled fields. When copying the templates by hand, add a field named `Header` before pasting the new front template.

In **Correct Answers**, enter letters (`A C` or `A,C`) or option numbers (`1 3`), separated by spaces, commas, or both. Number 1 means Option A. Blank optional choices keep their positions and labels when choices are shuffled.
