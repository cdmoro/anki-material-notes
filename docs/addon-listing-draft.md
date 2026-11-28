# Add-on Listing Draft

## Name

Material Multiple Choice Cards for Anki — Flexible Feedback & Themes

## Short description

Create polished Material-style note types and flexible multiple-choice cards with per-note settings, accessible feedback, and light and dark themes.

## Description

Create polished, interactive multiple-choice cards for Anki, styled with Material Notes themes. The Multiple Choice note type supports single and multiple correct answers, 2–10 options, and detailed controls for layout, labels, shuffling, and answer feedback. Apply the Material card styles to make questions clearer and give each deck or note its own look.

Choose from a broad set of color palettes, including country-flag palettes, then apply a Base, Filled, or Outlined finish. Flag palettes add a distinctive visual cue to a deck. Use a fixed appearance for a whole note type or tags to style individual notes. Cards support light and dark themes.

### Multiple Choice, built for flexible study decks

Use one interactive template for both single-answer and multiple-answer questions. Anki presents radio buttons for one correct answer and checkboxes when there are several. On the answer side, your selections stay visible while the card shows correct answers, missed answers, and incorrect selections.

Create a note type with 2–10 answer options, then choose its default behavior. Multiple Choice settings include:

- **Shuffle options:** keep the entered order or shuffle choices for each presentation.
- **One or two columns:** use a compact two-column layout when it suits the content or deck.
- **Option labels:** show no labels, letters, decimal numbers, or other supported numbering systems.
- **Answer feedback:** highlight correct answers and wrong selections, all correct and incorrect choices, or missed answers and wrong selections.
- **Feedback palettes:** choose green/red, blue/orange, or monochrome. The monochrome mode distinguishes correct and incorrect choices with solid and dashed outlines, so the feedback does not rely on color alone. Blue/orange is another option for learners who find red/green distinctions difficult.
- **Feedback symbols:** optionally show ✓ and ✕ alongside highlighted choices.

**[Image: Multiple Choice front — add a screenshot of one of your language or exam study questions, showing the Material card styling]**

**[Image: Multiple Choice answer — add a screenshot showing your selections and the correct, missed, or incorrect choices]**

### Set options per note with tags

Anki tags can override each Multiple Choice setting on an individual note, without adding configuration fields. For example, use `note-layout-2` for two columns, `note-shuffle-options-2` to shuffle choices, or `note-feedback-palette-monochrome` for color-independent feedback. Tags also control label style, feedback mode, and whether feedback symbols appear.

Settings work independently, so a note can combine two columns, a particular numbering style, and a chosen feedback palette. With no valid setting tag, the card uses the note type’s defaults. Visual style tags such as `note-pink-outlined` can be used alongside Multiple Choice configuration tags.

**[Image: Multiple Choice settings — add a screenshot of a note showing configuration tags, or the card template defaults]**

### Material styles are built into the cards

The Multiple Choice note type uses the same Material Notes styles as Basic cards. Choose from a range of colors and country-flag palettes, with Base, Filled, and Outlined finishes where available. Flag palettes give a deck a distinctive visual accent. Use light or dark themes, apply a fixed appearance to the note type, or use style tags to vary it note by note.

**[Image: Palette examples — show several color and country-flag palettes in light or dark mode]**

### Edit defaults in Anki, or use the web demo on its own

After creating a Multiple Choice note type, edit its defaults from **Cards… → Front Template**. The settings are stored in the card template, so you can adjust them in Anki without relying on the add-on. Per-note tags remain available as overrides.

The [interactive web demo](https://anki-material-notes.netlify.app) lets you preview cards and copy the front template, back template, and styling into Anki. Its **Card setup** controls let you configure Multiple Choice defaults before copying. Templates copied from the demo work independently of the add-on; tags can still customize settings on individual notes.

**[Image: Web demo — show the Multiple Choice Card setup controls and copy buttons]**

### Also included: Basic cards and a standalone style demo

The add-on also creates a simple **Basic** note type with Front and Back fields, using the same Material styles. The web demo includes additional examples for vocabulary, audio, images, grammar, symbols, and other study material. Preview them and copy their templates into Anki; templates copied from the demo work without the add-on.

## Links

- Interactive demo: https://anki-material-notes.netlify.app
- Source and documentation: https://github.com/cdmoro/anki-material-notes
- Multiple Choice settings guide: https://github.com/cdmoro/anki-material-notes/blob/main/docs/multiple-choice-settings.md

## Before publishing

- [ ] Replace image placeholders with current screenshots from Anki and the web demo.
- [x] Set the first public add-on version in `manifest.json` (`1.0.0`).
- [ ] Merge the release changes into `main` and confirm the GitHub Actions release completed.
- [ ] Install and try the `.ankiaddon` in a supported Anki version.
- [ ] Check the listing’s character limit and formatting requirements.
