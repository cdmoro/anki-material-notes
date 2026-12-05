# Add-on Listing Draft

## Name

Material Multiple Choice Cards

## Short description

Build interactive multiple-choice cards with desktop keyboard shortcuts, configurable feedback, and your choice of Material Design or Anki’s native look.

## Description

**Step right up for the most versatile Multiple Choice note type we’ve ever built for Anki!**

Pick your answers. Flip the card. See what you got right, what you missed, and what to review.

Material Notes brings interactive multiple-choice cards to Anki, with Material Design styling and fine-grained control over how each question looks and behaves. Use it for exam practice, language learning, or any deck where choosing an answer is part of the exercise.

![Two-column answer card with green and red feedback in light and dark mode](screenshots/mc-cover-light-dark.png)

### Review faster with the keyboard

In Anki Desktop, hold **Alt** (**Option ⌥** on Mac) on the question side to reveal numbered badges. Keep holding the key and press a number to select the answer, even when choices are shuffled. Press the same shortcut again to deselect a checkbox. Then use your usual Anki shortcuts to reveal the answer and rate the card, without reaching for the mouse.

![Multiple Choice question with numbered keyboard shortcuts visible](screenshots/mc-keyboard-shortcuts.jpg)

### A quiz that fits your deck

- **One or several correct answers.** The same note type shows radio buttons when one answer is correct and checkboxes when several are correct.
- **Different numbers of choices in the same deck.** The add-on can set up 2–10 option fields. Fill in at least two per question and leave the rest blank. A two-choice question and a five-choice question can use the same note type, with no empty rows. Need more than ten? You can add fields and extend the template by hand.
- **Shuffle the answer choices.** Randomize their order each time the question is shown, so you practice recalling the answer even when it moves. The choices stay in the same order when you reveal the answer.
- **One- or two-column layouts.** Give long answers a full row or lay out short choices side by side.
- **Option labels.** Show letters (A–D), numbers (1–4), Roman numerals (i–iv), or labels from other writing systems such as Greek, Arabic-Indic, or Japanese. You can also hide labels.
- **See how you answered.** Your selections stay visible when you reveal the answer. Choose from three feedback modes, including one that focuses on missed answers and incorrect selections. Add an explanation and a source when a question needs more context.
- **Three feedback palettes.** Choose green/red, blue/orange for learners who have trouble telling red from green, or monochrome, which uses solid and dashed outlines to convey the result without color.
- **Feedback you can recognize at a glance.** Add ✓ and ✕ as cues alongside color, or use 🥳 and 🤔.
- **Optional feedback sounds.** Hear a short cue when you reveal the answer, with a different sound for a fully correct response.

| One correct answer | Several correct answers |
| --- | --- |
| ![Radio buttons with one selected option](screenshots/mc-selection-single.png) | ![Checkboxes with two selected options](screenshots/mc-theme-pink-outlined.png) |

| Letters (A–D) | Numbers (1–4) |
| --- | --- |
| ![The same question with the options labeled A through D](screenshots/mc-labels-letters.jpg) | ![The same question with the options numbered 1 through 4](screenshots/mc-labels-numbers.jpg) |

| Green / red | Blue / orange | Monochrome |
| --- | --- | --- |
| ![Green and red feedback](screenshots/mc-feedback-green-red.png) | ![Blue and orange feedback](screenshots/mc-feedback-blue-orange.png) | ![Monochrome feedback with solid and dashed outlines](screenshots/mc-feedback-monochrome.png) |

![Blue and orange feedback with emoji markers in dark mode](screenshots/mc-feedback-emoji.png)

### Material Design, with colors for every deck

Choose from **30 appearances**, including 11 Material color palettes, 11 country-flag palettes, six Ribbon patterns, the default Material palette, and Anki’s native theme. Try the Argentina palette for a Spanish deck or the Japan palette for a Japanese deck. The Material palettes support light and dark mode and offer **Base**, **Filled**, and **Outlined** finishes. The color and country palettes also offer **Ribbon**. Apply a style to a whole note type or vary it from note to note using tags.

![Multiple Choice question with the United Kingdom flag palette](screenshots/mc-theme-uk.png)

### Prefer Anki’s own look? No problem.

Choose the **Anki** theme to use Anki’s familiar typography, background, radio buttons, and checkboxes. You still get interactive answers, shuffling, layout options, and the same configurable feedback.

![Multiple Choice question with the Anki appearance](screenshots/mc-theme-anki.png)

### One note type, different settings for each question

**Every Multiple Choice behavior setting can be overridden per note with Anki tags.** Change the answer order, layout, labels, feedback mode, feedback palette, symbols, or sound. For example, keep one column as the default and add `note-layout-2` to questions with short choices or `note-shuffle-options-2` to questions you want to shuffle. You can combine both tags on the same note, within the same deck and note type.

### Try the settings pictured here

To change the default for a whole note type, select it in **Tools → Material Notes… → Note settings…** or edit the matching value in the settings block at the top of **Cards… → Front Template**. To change an individual question, add the corresponding tag in the note’s **Tags** field. A valid tag takes precedence over that setting’s default.

| What you see | Add-on setting | Front template default | Tag for one note |
| --- | --- | --- | --- |
| Green / red feedback | **Feedback palette** → Green / red | `"feedbackPalette": "green-red"` | `note-feedback-palette-green-red` |
| Blue / orange feedback | **Feedback palette** → Blue / orange | `"feedbackPalette": "blue-orange"` | `note-feedback-palette-blue-orange` |
| Monochrome feedback | **Feedback palette** → Monochrome | `"feedbackPalette": "monochrome"` | `note-feedback-palette-monochrome` |
| ✓ and ✕ | **Feedback symbols** → ✓ and ✕ | `"feedbackSymbols": "symbols"` | `note-feedback-symbols-2` |
| Two columns | **Default option layout** → 2 columns | `"optionLayout": 2` | `note-layout-2` |
| Letters (A–D) | **Option labels** → Letters | `"optionLabels": "upper-alpha"` | `note-label-option-upper-alpha` |
| Numbers (1–4) | **Option labels** → Numbers | `"optionLabels": "decimal"` | `note-label-option-decimal` |
| Hidden labels | **Option labels** → None | `"optionLabels": "none"` | `note-label-option-none` |
| 🥳 and 🤔 | **Feedback symbols** → Emoji 🥳 and 🤔 | `"feedbackSymbols": "emoji"` | `note-feedback-symbols-3` |
| Shuffled choices | Turn on **Default shuffle** | `"shuffleOptions": true` | `note-shuffle-options-2` |
| Feedback sounds | **Sound feedback** → Enabled | `"soundFeedback": 1` | `note-sound-feedback-2` |

For the themes pictured here, choose **Pink** with the **Outlined** finish, **United Kingdom** with the **Base** finish, or **Anki** in the add-on’s **Palette** picker. If **Dynamic styles (advanced)** is enabled, copy the suggested style tag into the note’s **Tags** field. For a fixed theme in a manually copied template, use the matching class without `Material::` on the outer card element of both templates. [See the style tags guide](https://anki-material-notes.netlify.app/style-tags).

### What the add-on does

Open **Tools → Material Notes…** in Anki Desktop to create a note type with the fields, templates, and styles already in place. Use **Note settings…** later to change its appearance or defaults, or add more option fields up to ten. Defaults such as layout, shuffling, and feedback are stored in the front template, so you can also edit them directly under **Cards… → Front Template**.

### Don’t want to install the add-on? No problem.

Open the interactive demo, answer a question, and flip the card to see the feedback for yourself. When you’re happy with your settings, follow **Copy this card to Anki** to copy the front template, back template, and styling. The copied cards work on their own and still support per-note tags. You can browse the template source on GitHub.

[Try the interactive Multiple Choice demo](https://anki-material-notes.netlify.app/demos/multiple-choice) · [Read the settings guide](https://anki-material-notes.netlify.app/multiple-choice-settings) · [Learn how to add more options](https://anki-material-notes.netlify.app/multiple-choice#add-more-answer-options) · [Browse the source on GitHub](https://github.com/cdmoro/anki-material-notes)

The add-on also includes a **Basic** note type for front-and-back cards with the same Material styles.

## Before publishing

- [ ] Use public image URLs for the screenshots when transferring this draft to AnkiWeb.
- [ ] Confirm the public version in `manifest.json` and the changelog.
- [ ] Merge the release changes into `main` and confirm the GitHub Actions release completed.
- [ ] Install and try the `.ankiaddon` in a supported Anki version.
- [ ] Check the listing’s character limit and formatting requirements.
