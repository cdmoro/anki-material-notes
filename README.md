# Material Notes for Anki

An Anki add-on and a set of copyable templates for Basic and interactive Multiple Choice cards. Create single- or multiple-answer questions with configurable shuffling and feedback, and choose from Material palettes or an Anki appearance for Multiple Choice.

[Documentation](https://anki-material-notes.netlify.app/) · [Interactive demos](https://anki-material-notes.netlify.app/demos/) · [Downloads](https://github.com/cdmoro/anki-material-notes/releases)

## Get started

- **With the add-on.** Download `material-notes.ankiaddon` from [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases). In Anki Desktop, open **Tools → Add-ons → Install from file…** and select the downloaded file. Restart Anki, then open **Tools → Material Notes… → Create note type…**.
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
| `npm run docs:build` | Build the VitePress site |

`make build-addon` writes `dist/material-notes.ankiaddon`. To publish a release, update the version in [manifest.json](manifest.json), run `make build-css`, and merge the changes into `main`. The [release workflow](.github/workflows/release-addon.yml) builds and publishes the add-on. See the [changelog](CHANGELOG.md) for release notes.

The image demo uses a [field horsetail photograph by H. Zell](https://commons.wikimedia.org/wiki/File:Equisetum_arvense_001.JPG) under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
