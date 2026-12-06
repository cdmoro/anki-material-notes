# Material Notes add-on

Create Basic and interactive Multiple Choice note types in Anki Desktop. Manage appearances, set Multiple Choice defaults, and edit selected notes from Browse.

## Install

1. Download `material-notes.ankiaddon` from [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases/latest).
2. In Anki Desktop, open **Tools → Add-ons → Install from file…** and select the downloaded file.
3. Restart Anki and open **Tools → Material Notes…**.

![Material Notes manager showing note types, Multiple Choice defaults, and the decks that use the selected type](/screenshots/addon-overview.png)

## Create and configure a note type

Select **New…** and choose **Basic** or **Multiple Choice**. For Multiple Choice, choose between 2 and 10 option fields. Each question can use as many of those fields as it needs, starting with two. The card uses radio buttons for a single correct answer and checkboxes for several.

![Create Material note type dialog with Multiple Choice selected](/screenshots/addon-create.png)

Open **Settings… → Multiple Choice defaults** to set shuffling, one or two columns, option labels, answer feedback, feedback palette, symbols, sounds, and vibration. Notes that use the type’s defaults pick up the changes. Read the [Multiple Choice settings guide](/multiple-choice-settings) for the available values and their effects.

![Note type settings with the Multiple Choice defaults tab open](/screenshots/addon-defaults.png)

## Apply styles to existing notes

Choose a fixed appearance when every card of the type should look the same. Enable **Dynamic styles (advanced)** to vary the Material palette, finish, and centering by note. Open **Apply style…** next to **New…** to choose a dynamic note type and apply a style to a deck or to all existing notes of that type. **Current styles** shows what will be replaced before you confirm. See the [style tags guide](/style-tags) for more ways to apply styles.

![Apply style dialog showing current styles and note counts for a science deck](/screenshots/addon-apply-style.png)

## Edit a selection in Browse

- **Apply Material style…** changes the appearance of selected notes that support Material style tags.
- **Edit Multiple Choice settings…** shows the current settings and note type defaults side by side. Change only the settings you need, or choose **Use note type default** to remove an individual override. **Edit note type defaults…** opens the shared settings when the selection uses one managed note type.

![Multiple Choice settings for a selected note showing two columns alongside its one-column default](/screenshots/addon-selected-settings.png)

## Convert Basic notes

Select notes of a single type with only `Front` and `Back` in **Browse**, then choose **Convert to Material Basic…**. Choose a style and continue. The add-on creates or reuses the destination type and opens Anki’s **Change Note Type** dialog with that type selected. Material Basic has one card template. For a reversed note, review which card and field mapping you want to keep before confirming.

![Convert to Material Basic dialog for three reversed notes, with the Blue Outlined style selected](/screenshots/addon-convert-basic.png)

## Update an existing note type

When an update is available, select the type in **Tools → Material Notes…** and choose **Upgrade**. **Upgrade CSS only** refreshes the stylesheet when a CSS update is available. **Upgrade all** can replace customized HTML and JavaScript as well as CSS. Both options preserve note contents and tags. After closing Material Notes, you can undo the upgrade from Anki’s **Edit** menu.

![Upgrade confirmation with stylesheet-only and full upgrade choices](/screenshots/addon-upgrade.png)

[Try the Multiple Choice demo](/demos/multiple-choice) · [Browse the source on GitHub](https://github.com/cdmoro/anki-material-notes)
