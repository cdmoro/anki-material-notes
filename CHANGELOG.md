# Changelog

## Unreleased

- **Study mode** settings and bulk actions use **Note type default**, **MCQs**, and **Recall**. Browse and deck actions apply the matching mode tags and can be undone.
- **Optional fields** can be enabled when creating or editing a note type. Multiple Choice supports **Header**, **Explanation**, and **Source**. Basic supports **Header**, including on reverse cards. Template upgrades preserve enabled fields. Removing a field asks for confirmation before deleting its contents.
- Each note type can prefer templates and CSS, CSS only, or skipping bulk upgrades.
- The Multiple Choice answer side omits the feedback block when there is no feedback, explanation, or source to show.

## 0.8.1

### Anki Desktop add-on

- **Convert to Material…** supports Cloze notes. Preview individual deletion groups before converting and keep existing cards by mapping them in Anki’s Change Note Type dialog.
- Custom standard note types are converted to Material Basic layouts using the fields from each side in template order. Recreate any custom layout, CSS, or JavaScript in Anki’s Cards editor.
- Appearance dialogs include a live card preview with light and dark modes. **Apply style…** previews the current appearance on open and counts notes with conflicting style tags.

## 0.8.0

### Anki Desktop add-on

- **Convert to Material…** previews both sides of a card and converts existing standard note types from Browse. Basic types keep both directions when present. Custom types keep their fields, template contents, and original CSS. Choose a fixed appearance or apply Material styles with tags.
- **Apply style…** includes Custom types with tag-driven templates. **Upgrade** refreshes their Material CSS and can restore the managed styles after a stylesheet was pasted manually.
- **Material Notes…** shows note counts and groups creation and deletion under **+** and **−**. Deleting a type asks for confirmation and shows how many notes are affected.

### Card styling

- Multiple Choice keeps the selection count visible when the answer is revealed.
- Left-aligned text uses normal wrapping and centered content uses balanced wrapping. Colored Base cards use the change in background to separate the question and answer. Neutral Base, Filled, Outlined, and Ribbon keep the divider.

## 0.7.0

### Anki Desktop add-on

- **Generate reverse card** creates a Material Basic type that reviews each note in both directions.
- **Add reverse card…** adds the reverse direction to an existing Material Basic type. Preview the number of new cards, keep the original cards’ study progress, and undo the change from Anki’s **Edit** menu.
- **Upgrade all…** updates pending Material note types in one step. Choose CSS only or templates and CSS, and undo the entire batch from Anki’s **Edit** menu.

### Multiple Choice note type

- The answer side shows explanations in a styled panel and displays sources without a fixed label.
- Questions, two-column options, and centered Recall answers wrap more evenly. In the Anki appearance, the explanation uses the same corner radius as the options and a subtle background.

## 0.6.1

- **Suggest layouts…** uses stricter two-column suggestions for long words and options like dates that can wrap awkwardly on phones.
- Select or clear a whole layout group with its checkbox or the button above the list. The button shows the total number of notes in the group.

## 0.6.0

### Multiple Choice note type

- **Recall mode** shows the question on the front and reveals the correct answers, plus any explanation or source, on the back.
- **Binary** adds side-by-side ✓ and ✕ controls for true/false and yes/no questions with two options and one correct answer.
- **Show selection count** appends a live count such as `(1/2)` to questions with multiple correct answers.
- **Limit selections** disables unchecked options once the number of selections reaches the number of correct answers. Deselecting a choice makes the others available again.

The counter and limit can be enabled independently and are off by default. The audio replay button now sits below the question.

### Anki Desktop add-on

- **Browse → Suggest layouts…** finds candidates for one column, two columns, or Binary in selected Multiple Choice notes. Review the suggestions before applying layout tags. Existing layout tags are respected.
- **Browse → Convert to Material Basic…** creates or reuses a styled Basic note type and opens Anki’s **Change Note Type** dialog for the selected Front/Back notes.
- Recall, Binary, the counter, and the selection limit are available as note type defaults and individual overrides in Browse. The website demo also supports these settings in its copyable templates.

## 0.5.1

- Adds a note type picker, deck scope, and a summary of current styles to **Apply style…**.
- Adds **Apply Material style…** and **Edit Multiple Choice settings…** to the Browse context menu. The settings dialog shows selected values, note type defaults, and a shortcut to edit the shared defaults.
- Saves Multiple Choice defaults in place when the existing template supports the change, preserving custom HTML and CSS.
- Shows the saved number of options and adds confirmation before removing option fields.
- Offers CSS-only and full note type upgrades with Anki undo, and ignores formatting-only template differences in upgrade detection.
- Adds an illustrated add-on guide and updates the AnkiWeb listing.

## 0.5.0

- Adds the Ribbon finish for color and country palettes.
- Adds six Ribbon patterns with neutral card colors and a separate palette category in the add-on and demos.
- Updates the flag stripes for Brazil and the United States.
- Adds an Anki appearance for Multiple Choice, retaining interactive answers and feedback without Material card styling.
- Multiple Choice uses note tags for shuffle, layout, option labels, and answer feedback instead of configuration fields.
- Adds numbered per-note tags for shuffle, layout, and answer feedback.
- New Multiple Choice note types highlight all correct answers in green and wrong selections in red by default.
- New Multiple Choice note types hide option labels by default.
- Adds Green / red, Blue / orange, and Monochrome feedback palettes, plus optional ✓ and ✕ symbols with stable option wrapping when the answer is revealed. Palette and symbol settings can be overridden with note tags.
- Adds bulk style changes for tag-styled note types, across all notes or notes appearing in a selected deck.
- Shows the decks containing notes of the selected managed note type.
- Replaced the White palette with Inverted. The question header is black in light mode and white in dark mode.
- Enabled Base, Filled, and Outlined finishes for Inverted.
- Migrates the saved White appearance on managed note types to Inverted when their styles are updated.
- Updates the README and screenshots, translates the VitePress guides, and packages the add-on as the release artifact.
