# Changelog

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
