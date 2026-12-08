# Material Notes add-on

Create Basic and interactive Multiple Choice note types in Anki Desktop. Manage appearances, set Multiple Choice defaults, and edit selected notes from Browse.

## Install

1. In Anki Desktop, open **Tools → Add-ons → Get Add-ons…** and enter `960490398` from [AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Restart Anki and open **Tools → Material Notes…**.

You can also download the installable file from [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases/latest) and choose **Install from file…**.

![Material Notes manager showing note types, Multiple Choice defaults, and the decks that use the selected type](/screenshots/addon-overview.png)

## Create and configure a note type

Select **New…** and choose **Basic** or **Multiple Choice**. For Multiple Choice, choose between 2 and 10 option fields. Each question can use as many of those fields as it needs, starting with two. The card uses radio buttons for a single correct answer and checkboxes for several.

When creating a Basic type, tick **Generate reverse card** to study each note in both directions. Fill in **Front** and **Back** once to generate two cards that share the same Material style.

For an existing Material Basic type with one card template, select it and choose **Add reverse card…**. The confirmation shows how many cards will be generated from notes with content in **Back**. Existing cards keep their study progress. You can undo the change from Anki’s **Edit** menu.

[Create a reversible Basic type](/screenshots/addon-basic-reverse-create.png) · [Add a reverse card to an existing type](/screenshots/addon-basic-reverse-add.png)

![Create Material note type dialog with Multiple Choice selected](/screenshots/addon-create.png)

Choose the review mode, one column, two columns or Binary, selection counter and limit, shuffling, option labels, and answer feedback in **Settings… → Multiple Choice defaults**. See the [Multiple Choice settings guide](/multiple-choice-settings) for the available values.

![Note type settings with the Multiple Choice defaults tab open](/screenshots/addon-defaults.png)

## Apply styles to existing notes

Choose a fixed appearance when every card of the type should look the same. Enable **Dynamic styles (advanced)** to vary the Material palette, finish, and centering by note. Open **Apply style…** next to **New…** to choose a dynamic note type and apply a style to a deck or to all existing notes of that type. **Current styles** shows what will be replaced before you confirm. See the [style tags guide](/style-tags) for more ways to apply styles.

![Apply style dialog showing current styles and note counts for a science deck](/screenshots/addon-apply-style.png)

## Edit a selection in Browse

- **Apply Material style…** changes the appearance of selected notes that support Material style tags.
- **Edit Multiple Choice settings…** shows the current settings and note type defaults side by side. Change only the settings you need, or choose **Use note type default** to remove an individual override. **Edit note type defaults…** opens the shared settings when the selection uses one managed note type.

![Multiple Choice settings for a selected note showing two columns alongside its one-column default](/screenshots/addon-selected-settings.png)

## Suggest layouts for existing notes

Select Multiple Choice notes or cards in **Browse**, right-click, and choose **Suggest layouts…**. Review the suggested groups, use the buttons to select a whole group or tick individual notes in the **Apply** column, then choose **Apply layouts**.

Binary candidates have two short text options and one correct answer. Before applying, check that ✓ for Option A and ✕ for Option B make sense for the question. For two columns, each choice can have at most four words and 15 characters, including spaces, with up to 11 characters per word. Options with a standalone number and text, such as dates, have a nine-character limit. The scan includes Recall notes and leaves notes with existing layout tags out of the suggestions.

![Suggested layouts with group selection buttons and each note type’s default layout](/screenshots/addon-suggest-layouts.png)

## Convert Basic notes

Select notes of a single type with only `Front` and `Back` in **Browse**, then choose **Convert to Material Basic…**. Choose a style and continue. The add-on creates or reuses the destination type and opens Anki’s **Change Note Type** dialog with that type selected. Material Basic has one card template. For a reversed note, review which card and field mapping you want to keep before confirming.

![Convert to Material Basic dialog for three reversed notes, with the Blue Outlined style selected](/screenshots/addon-convert-basic.png)

## Update existing note types

In **Tools → Material Notes…**, select a note type and choose **Upgrade**. When multiple types have pending updates, use **Upgrade all…** below the list to update them together.

**Upgrade CSS only** refreshes the stylesheets that have updates. Choose **Upgrade templates and CSS** to install new Multiple Choice features. This can replace customized HTML, JavaScript, and CSS. Both options preserve note contents and tags. After closing Material Notes, you can undo the entire upgrade from Anki’s **Edit** menu.

![Upgrade confirmation with stylesheet-only and full upgrade choices](/screenshots/addon-upgrade.png)

[Try the Multiple Choice demo](/demos/multiple-choice) · [Browse the source on GitHub](https://github.com/cdmoro/anki-material-notes)
