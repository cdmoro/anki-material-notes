# Multiple Choice

The add-on’s Multiple Choice note type supports both single-answer and multiple-answer questions, using the Material Notes card styles. It creates fields for the question, 2–10 answer options, correct answers, an optional explanation, and an optional source. Choose a color or country palette, a Base, Filled, Outlined, or Ribbon finish, and preview cards in light or dark mode.

Choose the **Anki** appearance from the style selector when you want these interactive questions without Material styling. It keeps Anki’s native radio buttons and checkboxes, centers the question and feedback, uses a full-width separator, and limits the answer content to 500 px. Shuffling, feedback colors and symbols, labels, and one- or two-column layouts remain available.

## Card behavior

Anki shows radio buttons when one choice is correct and checkboxes when multiple choices are correct. On the answer side, your selections remain visible while the card highlights correct answers, missed answers, and incorrect selections.

## Add more answer options

**One note type can have questions with different numbers of choices.** Always fill in **Option A** and **Option B**. Leave any unused option fields empty. Anki only renders a conditional block such as <code v-pre>{{#Option E}}…{{/Option E}}</code> when that field has content, so a note with two answers shows two rows even if the note type has ten option fields.

**With the add-on**, open **Tools → Material Notes…**, select your note type, and choose **Edit settings…**. Increase **Number of options** and save. The add-on adds the fields and updates the template for you, up to ten options.

**To add an option by hand**, follow these steps to add **Option E** to a note type with four options.

1. In Anki Desktop, open a note of that type and choose **Fields… → Add**. Name the field `Option E`.
2. Open **Cards… → Front Template** and add the following block after the last option, inside the `<ol>` list.

   ```html
   {{#Option E}}<li data-choice="E">{{Option E}}</li>{{/Option E}}
   ```

3. Save the template. Fill in **Option E** only on the notes that need it. To mark it correct, include `E` in **Correct Answers**, for example `A,E`. Preview a note with five choices and one with two to check the result.

Repeat the pattern for each new field, using a unique letter that matches its `data-choice` value. You can extend the template past ten choices using **K** through **Z**. For those choices, enter letters in **Correct Answers**. Numeric answer keys support only **1–10**, and identifiers beyond **Z** require changes to the scripts on both sides.

If you extend a note type managed by the add-on, keep a copy of your custom template. Accepting a template replacement in the add-on can overwrite the extra rows.

## Choose defaults

When creating or editing a note type, choose defaults for:

- Shuffling options.
- One- or two-column layout.
- Option labels, including letters, numbers, and other numbering systems.
- Answer feedback mode.
- Feedback palette: green/red, blue/orange, or monochrome.
- Optional ✓ and ✕ feedback symbols, or a playful 🥳 and 🤔 emoji mode.
- Optional sound when revealing the answer.

Monochrome feedback uses solid and dashed outlines to distinguish correct and incorrect options without relying on color. Blue/orange is an alternative to green/red. Layout, labels, feedback mode, palette, symbols, sound, and shuffle can each be overridden per note with Anki tags.

See the [complete Multiple Choice tag reference](./multiple-choice-settings) for valid tags, defaults, and examples. The same defaults can be edited in **Cards… → Front Template** after creation; they are stored in the template and do not require the add-on.

## Use the web demo without the add-on

The [interactive demo](/demos/) lets you set Multiple Choice defaults and copy standalone templates and styling into Anki. Copied templates continue to work without the add-on, and per-note tags remain available.
