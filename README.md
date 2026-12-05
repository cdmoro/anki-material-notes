# Material Notes for Anki

Create Basic cards and interactive Multiple Choice cards for Anki Desktop. Use the add-on to create and edit note types, or copy the templates from the web demo and use them on their own.

[Try Multiple Choice](https://anki-material-notes.netlify.app/demos/multiple-choice) · [Documentation](https://anki-material-notes.netlify.app/) · [Downloads](https://github.com/cdmoro/anki-material-notes/releases)

![Multiple Choice answer card in two columns with green and red feedback in light and dark mode](docs/screenshots/mc-cover-light-dark.png)

## Multiple Choice

- **Build quizzes with one or several correct answers.** Set up 2–10 option fields with the add-on. Leave unused fields blank to show a different number of choices on each card.
- **Change the order and layout.** Shuffle the choices on each review and arrange them in one or two columns.
- **Choose option labels.** Use letters (A–D), numbers (1–4), Roman numerals, or another supported writing system. You can also hide labels.
- **Make feedback easy to distinguish.** Use green/red, blue/orange, or monochrome outlines. Show ✓ and ✕ or emojis, and optionally play a sound when the answer is revealed.
- **Choose from 30 appearances.** Pick a Material palette, a country flag, one of six Ribbon patterns, or Anki’s native look.
- **Mix settings within one note type.** Set defaults in the add-on or the front template, then override any Multiple Choice behavior setting on an individual note with tags.

<details>
<summary>See more screenshots</summary>

### Single and multiple answers

| One correct answer | Several correct answers |
| --- | --- |
| ![Question with radio buttons and one selected option](docs/screenshots/mc-selection-single.png) | ![Question with checkboxes and two selected options](docs/screenshots/mc-theme-pink-outlined.png) |

### Option labels

| Letters (A–D) | Numbers (1–4) |
| --- | --- |
| ![The same question with the options labeled A through D](docs/screenshots/mc-labels-letters.jpg) | ![The same question with the options numbered 1 through 4](docs/screenshots/mc-labels-numbers.jpg) |

### Feedback palettes

| Green / red | Blue / orange | Monochrome |
| --- | --- | --- |
| ![Correct answer in green and wrong selection in red](docs/screenshots/mc-feedback-green-red.png) | ![Correct answer in blue and wrong selection in orange](docs/screenshots/mc-feedback-blue-orange.png) | ![Correct answer with a solid outline and wrong selection with a dashed outline](docs/screenshots/mc-feedback-monochrome.png) |

### Emoji feedback

![Answer card in dark mode with emojis marking the correct answer and the wrong selection](docs/screenshots/mc-feedback-emoji.png)

### Material finishes

Try Base, Filled, Outlined, and Ribbon in the [interactive demo](https://anki-material-notes.netlify.app/demos/multiple-choice).

| Pink · Base | Pink · Filled | Pink · Outlined |
| --- | --- | --- |
| ![Question with the Pink Base finish](docs/screenshots/mc-theme-pink-base.png) | ![Question with the Pink Filled finish](docs/screenshots/mc-theme-pink-filled.png) | ![Question with the Pink Outlined finish](docs/screenshots/mc-theme-pink-outlined.png) |

### More appearances

| United Kingdom | Anki |
| --- | --- |
| ![Question with the United Kingdom flag palette](docs/screenshots/mc-theme-uk.png) | ![Question with the Anki appearance](docs/screenshots/mc-theme-anki.png) |

Open the two-column example in [light mode](docs/screenshots/mc-layout-two-columns.png) or [dark mode](docs/screenshots/mc-layout-two-columns-dark.png).

</details>

## Get started

- **With the add-on.** Download `material-notes.ankiaddon` from [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases). In Anki Desktop, open **Tools → Add-ons → Install from file…** and select the downloaded file. Restart Anki, open **Tools → Material Notes…**, and select **New…** above the note type list.
- **With copyable templates.** Pick a card in the [demos](https://anki-material-notes.netlify.app/demos/) and follow **Copy this card to Anki** to set up the fields and copy the front, back, and styling.

Enter questions and answers directly in Anki’s fields. Use optional HTML in a field for specific visual details such as pills or custom layouts.

## Guides

- [Multiple Choice](https://anki-material-notes.netlify.app/multiple-choice) and [Multiple Choice settings](https://anki-material-notes.netlify.app/multiple-choice-settings)
- [Style tags](https://anki-material-notes.netlify.app/style-tags) for changing the look of individual notes
- [Basic card styling](https://anki-material-notes.netlify.app/card-styling) for optional elements such as pills, cover images, and symbols

## Develop locally

Run `npm ci` and `npm run docs:dev` to start the documentation and demos locally. The site build also uses Python 3.

| Command | Purpose |
| --- | --- |
| `make test` | Run the Python test suite |
| `make build-css` | Regenerate the card stylesheet and style tag catalogs |
| `make build-addon` | Build the installable `.ankiaddon` package |
| `make install-addon` | Build, replace the installed add-on, and restart Anki on macOS |
| `npm run docs:build` | Build the VitePress site |

`make install-addon` uses `/Applications/Anki.app` and the default Anki data folder. It keeps the add-on's settings and user files. If a template changed, use **Upgrade** in Material Notes to apply it to an existing note type.

`make build-addon` writes `dist/material-notes.ankiaddon`. To publish a release, update the version in [manifest.json](manifest.json), run `make build-css`, and merge the changes into `main`. The [release workflow](.github/workflows/release-addon.yml) builds and publishes the add-on. See the [changelog](CHANGELOG.md) for release notes.

The website is published separately by Netlify using the build and output directory in [netlify.toml](netlify.toml). Website and documentation changes can be published from Netlify’s configured production branch without creating a new add-on release. The GitHub release workflow is independent and runs for add-on manifest changes and version tags.

The image demo uses a [field horsetail photograph by H. Zell](https://commons.wikimedia.org/wiki/File:Equisetum_arvense_001.JPG) under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
