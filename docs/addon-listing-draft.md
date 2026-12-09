Create interactive multiple-choice cards for Anki and bring Material styles to the note types you already use. The add-on runs in **Anki Desktop**. After syncing, you can review the cards on desktop or mobile.

[Try the interactive demo and copy the templates](https://anki-material-notes.netlify.app/demos/multiple-choice) · [Read the add-on guide](https://anki-material-notes.netlify.app/add-on)

## Build your questions

Use radio buttons for one correct answer and checkboxes for several. Set up **two to ten option fields** and fill as many as each question needs. Add an explanation or source, shuffle the choices, and choose a layout and labels.

![The same answer card shown as a one-column list and a two-column grid](https://anki-material-notes.netlify.app/screenshots/ankiweb-layouts.png)

![Multiple Choice cards with no labels, letter labels, and number labels](https://anki-material-notes.netlify.app/screenshots/ankiweb-labels.png)

On Anki Desktop, hold **Alt** (**Option ⌥** on Mac) and press a number to select an answer.

## Change how you study

- **Recall mode** hides the options on the front and reveals the correct answers on the back.
- **Binary layout** gives true/false and yes/no questions side-by-side ✓ and ✕ buttons.
- **Show selection count** displays progress such as `(2/3)` and keeps it visible when you reveal the answer. **Limit selections** independently caps the number of choices.

![Recall answer, Binary controls, and a selection counter with disabled options](https://anki-material-notes.netlify.app/screenshots/ankiweb-study-modes.png)

## Choose feedback and appearance

Choose green/red, blue/orange, or monochrome feedback. Add symbols or emoji, plus optional sound or vibration on supported devices.

![Blue and orange feedback, monochrome outlines, and emoji feedback in dark mode](https://anki-material-notes.netlify.app/screenshots/ankiweb-feedback.png)

Use **Base**, **Filled**, **Outlined**, or **Ribbon** with Material palettes. The **Anki** appearance keeps Anki’s familiar card styling.

![The Pink palette in Base, Filled, and Outlined finishes](https://anki-material-notes.netlify.app/screenshots/ankiweb-finishes.png)

## Manage note types in Anki Desktop

Open **Tools → Material Notes…** and select **+** to create a **Basic** or **Multiple Choice** type. You can generate a reverse card when creating a Basic type or add one later.

In **Browse**, use **Convert to Material…** to preview and convert existing Basic or custom types. **Edit Multiple Choice settings…**, **Suggest layouts…**, and **Apply Material style…** let you adjust existing notes. Use **Settings…** to edit a note type’s defaults.

[Multiple Choice settings](https://anki-material-notes.netlify.app/multiple-choice-settings) · [Source and issue tracker](https://github.com/cdmoro/anki-material-notes)

## Changelog

### 0.8.0 · Changes since 0.6.1

- **Convert to Material…** previews both sides and supports Basic, reversed, and Custom types. Custom types keep their fields, template contents, and original CSS.
- **Generate reverse card** and **Add reverse card…** let you study Material Basic in both directions. Existing cards keep their review history.
- **Material Notes…** shows note counts and adds **+** and **−** controls. **Apply style…** includes Custom types with tag-driven templates.
- **Upgrade all…** updates multiple types with a single undo step. Custom upgrades refresh or restore Material CSS while keeping the templates.
- **Multiple Choice** keeps the selection count on the answer side and improves the layout of explanations and sources. Centered text and answer dividers follow the card’s appearance.

For existing Multiple Choice types, choose **Upgrade templates and CSS** in **Tools → Material Notes…** to get the updated selection counter.

[Full changelog](https://github.com/cdmoro/anki-material-notes/blob/main/CHANGELOG.md)
