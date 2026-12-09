Create interactive multiple-choice cards (MCQs) for Anki. Use the same note type for single-answer and multiple-answer questions, then customize the layout, labels, feedback, and appearance for your deck or for individual questions.

The add-on helps you create and manage note types in **Anki Desktop**. The cards work independently of the add-on, so you can review them on desktop or on mobile after syncing with AnkiWeb.

![A multiple-choice answer card in light and dark mode](https://anki-material-notes.netlify.app/screenshots/mc-cover-light-dark.png)

**Want to create cards without installing the add-on?** Open the interactive demo and follow **Copy this card to Anki** to set up the fields and copy the front template, back template, and stylesheet into Anki.

[Try the interactive demo and copy the templates](https://anki-material-notes.netlify.app/demos/multiple-choice)

## Build the questions your deck needs

Use radio buttons for a single correct answer or checkboxes for several. Configure **two to ten option fields** for the note type and fill only the ones each question needs. Add an explanation or source for extra context.

![Single-answer question with radio buttons](https://anki-material-notes.netlify.app/screenshots/mc-selection-single.png)

### One column, two columns, or Binary

Use a **one-column list** for longer answers or put shorter choices side by side in **two columns**. Here’s the same question in both layouts.

| One-column list | Two-column layout |
| --- | --- |
| ![One-column list with the answer choices stacked vertically](https://anki-material-notes.netlify.app/screenshots/mc-feedback-green-red.png) | ![Two-column layout with the answer choices side by side](https://anki-material-notes.netlify.app/screenshots/mc-layout-two-columns.png) |

Shuffle answers and display letters, numbers, labels from other writing systems, or no labels.

| Letter labels | Number labels |
| --- | --- |
| ![Answer choices labeled with letters](https://anki-material-notes.netlify.app/screenshots/mc-labels-letters.jpg) | ![Answer choices labeled with numbers](https://anki-material-notes.netlify.app/screenshots/mc-labels-numbers.jpg) |

On Anki Desktop, hold **Alt** (**Option ⌥** on Mac) and press a number to select an answer.

![Keyboard shortcut badges on a two-column question](https://anki-material-notes.netlify.app/screenshots/mc-keyboard-shortcuts.jpg)

For true/false and yes/no questions, **Binary** shows ✓ for Option A and ✕ for Option B.

![True/false question with ✓ and ✕ controls](https://anki-material-notes.netlify.app/screenshots/mc-layout-binary.png)

### Practice active recall

**Recall** shows the question on the front and reveals only the correct answers on the back, with any explanation and source.

### Selection counter and limit

For questions with more than one correct answer, you can enable either or both settings.

- **Show selection count** adds a live count such as `(1/2)` next to the question.
- **Limit selections** disables unchecked options once you’ve selected the expected number. Deselect a choice to make the others available again.

![Question with two selections, a counter at (2/2), and the other two options disabled](https://anki-material-notes.netlify.app/screenshots/mc-selection-count-limit.png)

## Choose how answers are marked

Three feedback modes let you control what gets highlighted when you reveal the answer. Choose classic green/red, blue/orange, or monochrome with solid and dashed outlines. Add symbols or emoji, and optionally play a short sound or use vibration on supported devices.

| Blue and orange | Monochrome outlines | Emoji feedback |
| --- | --- | --- |
| ![Blue and orange answer feedback](https://anki-material-notes.netlify.app/screenshots/mc-feedback-blue-orange.png) | ![Monochrome feedback with solid and dashed outlines](https://anki-material-notes.netlify.app/screenshots/mc-feedback-monochrome.png) | ![Answer feedback with emoji](https://anki-material-notes.netlify.app/screenshots/mc-feedback-emoji.png) |

## Style your cards

Choose from Material color palettes and country designs. Here’s the same pink palette in **Base**, **Filled**, and **Outlined**.

| Pink Base | Pink Filled | Pink Outlined |
| --- | --- | --- |
| ![Pink palette with the Base finish](https://anki-material-notes.netlify.app/screenshots/mc-theme-pink-base.png) | ![Pink palette with the Filled finish](https://anki-material-notes.netlify.app/screenshots/mc-theme-pink-filled.png) | ![Pink palette with the Outlined finish](https://anki-material-notes.netlify.app/screenshots/mc-theme-pink-outlined.png) |

The **Ribbon** finish adds a colored or patterned strip, like the flag along the top of this United Kingdom card.

![Multiple-answer question with a United Kingdom palette and flag ribbon](https://anki-material-notes.netlify.app/screenshots/mc-theme-uk.png)

## Set defaults and customize individual questions

Open **Tools → Material Notes… → +** to create a note type with its fields, card templates, and stylesheet ready to use. **Settings…** lets you change the defaults for that type. You can also edit Multiple Choice defaults in the front template.

![Multiple Choice defaults in the note type settings](https://anki-material-notes.netlify.app/screenshots/addon-defaults.png)

In **Browse**, right-click selected notes and choose **Edit Multiple Choice settings…** to change layout, labels, feedback, and other settings. The editor shows each current setting beside the note type default. You can change just one setting or return it to its default without memorizing any tag names. Choose **Apply Material style…** from the same menu to change the appearance of compatible notes.

![The Multiple Choice settings dialog for a selected note with a two-column layout](https://anki-material-notes.netlify.app/screenshots/addon-selected-settings.png)

You can also use tags to override Multiple Choice settings per note. For example, keep one column as the default and give just the questions with short answers two columns.

## Manage your note types in Anki

![The Material Notes manager with Multiple Choice defaults and decks in use](https://anki-material-notes.netlify.app/screenshots/addon-overview.png)

- **Apply style…** changes styles on existing notes that use dynamic styling. Choose a deck or all notes of that type and review the current styles before applying the change.
- **Suggest layouts…** scans selected Multiple Choice notes in Browse for one-column, two-column, or Binary candidates. Choose which suggestions to apply as tags.
- **Convert to Material…** brings existing standard note types into Material Notes. Pick a style, preview both sides, then confirm the mapping in Anki’s **Change Note Type** dialog. Custom types keep their fields, template contents, and original CSS. Some custom layouts may need adjustments in Anki’s **Cards…** editor.
- **Upgrade** offers a stylesheet-only update when applicable or a full template and stylesheet update. Anki can undo the upgrade from its **Edit** menu.

## Prefer the familiar Anki look?

Choose **Anki** in the appearance picker. You still get the same interactive answers, layouts, labels, and feedback settings. The water-sports question from the Ribbon example looks like this with the Anki theme.

![The water-sports question with Anki’s familiar styling and checkboxes](https://anki-material-notes.netlify.app/screenshots/mc-theme-anki.png)

[Add-on guide and screenshots](https://anki-material-notes.netlify.app/add-on) · [Settings guide](https://anki-material-notes.netlify.app/multiple-choice-settings) · [Source and issue tracker](https://github.com/cdmoro/anki-material-notes)

## Changelog

### 0.8.0 · Changes since 0.6.1

- **Convert to Material…** in Browse previews and converts standard Basic, reversed, and custom note types. Custom types keep their fields, card template contents, and original CSS. Choose a fixed appearance or apply styles by tag.
- **Generate reverse card** and **Add reverse card…** let you study Material Basic notes in both directions. Existing cards keep their review history.
- **Material Notes…** shows note counts and provides **+** and **−** controls. **Apply style…** includes Custom types with tag-driven templates.
- **Upgrade all…** updates pending note types in one step, with CSS-only and full upgrades and a single undo step. Custom upgrades refresh or restore the Material stylesheet while keeping the card templates.
- **Multiple Choice** keeps the selection count visible on the answer side and gives explanations and sources a cleaner layout.
- **Card styling** balances centered text and keeps the answer divider in Neutral Base, Filled, Outlined, and Ribbon. Colored Base uses the change in background as the divider.

### 0.6.0

#### Multiple Choice note type

- **Recall mode** keeps the question visible and reveals only the correct answers, plus any explanation and source.
- **Binary layout** adds ✓ and ✕ controls for true/false and yes/no questions.
- **Show selection count** adds a live count such as `(1/2)` to questions with multiple correct answers.
- **Limit selections** disables unchecked options once you’ve selected the expected number. Deselect a choice to enable them again.

You can turn the counter and limit on independently. The audio replay button now sits below the question.

#### Anki Desktop add-on

- **Suggest layouts…** finds one-column, two-column, and Binary candidates in selected notes in Browse. Review the list before applying layout tags.
- **Convert to Material Basic…** creates or reuses a styled Basic type and opens Anki’s built-in conversion dialog for existing Front/Back notes.
- Configure the new Multiple Choice settings as note type defaults or override them per note in Browse.

For existing Material Multiple Choice note types, select the type in **Tools → Material Notes… → Upgrade → Upgrade all** to install the new templates and CSS.

[Full release history](https://github.com/cdmoro/anki-material-notes/blob/main/CHANGELOG.md)
