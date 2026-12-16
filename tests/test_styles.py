import ast
import json
import re
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from utils.build_css import GUIDE, ROOT, render_card_setup_sources, style_tags, update_guide_catalog

try:
    from anki.collection import Collection
    from aqt.qt import QApplication, QMenu, QSettings, QTreeWidget, Qt, QWidget
except ModuleNotFoundError:
    Collection = None


class StyleCatalogTests(unittest.TestCase):
    def test_catalog_is_current(self):
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        guide = GUIDE.read_text(encoding="utf-8")
        self.assertEqual(guide, update_guide_catalog(guide, css))
        self.assertIn("note-centered", style_tags(css))
        self.assertIn("note-flag-uk-filled", style_tags(css))
        self.assertNotIn("note-white-base", style_tags(css))

    def test_anki_theme_contract_is_exposed_in_addon_and_demo(self):
        addon = (ROOT / "__init__.py").read_text(encoding="utf-8")
        front = (ROOT / "models" / "multiple-choice" / "front.html").read_text(encoding="utf-8")
        demo = (ROOT / "site" / "components" / "DemoApp.vue").read_text(encoding="utf-8")
        self.assertIn('"anki": "Anki"', addon)
        self.assertIn('if palette == "anki"', addon)
        self.assertIn('<option value="anki">Anki</option>', demo)
        self.assertNotIn('id="mc-theme"', demo)
        self.assertNotIn('"theme"', front)

    def test_inverted_palette_parity_across_addon_demo_and_css(self):
        addon_path = ROOT / "__init__.py"
        addon_tree = ast.parse(addon_path.read_text(encoding="utf-8"))
        assignments = {
            target.id: node.value
            for node in addon_tree.body if isinstance(node, ast.Assign)
            for target in node.targets if isinstance(target, ast.Name)
        }
        colors = ast.literal_eval(assignments["COLORS"])
        finishes = ast.literal_eval(assignments["FINISHES"])
        finish_function = next(
            node for node in addon_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "available_finishes"
        )
        normalize_function = next(
            node for node in addon_tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "normalize_appearance"
        )
        patterns = ast.literal_eval(assignments["PATTERNS"])
        namespace = {"FINISHES": finishes, "PATTERNS": patterns}
        exec(compile(ast.Module(body=[finish_function, normalize_function], type_ignores=[]), str(addon_path), "exec"), namespace)

        html = (ROOT / "site" / "components" / "DemoApp.vue").read_text(encoding="utf-8")
        palette_select = re.search(r'<select id="color"[\s\S]*?</select>', html).group(0)
        demo_palettes = dict(re.findall(r'<option value="([^"]+)">([^<]+)</option>', palette_select))
        main_js = (ROOT / "src" / "js" / "main.js").read_text(encoding="utf-8")
        finish_picker = re.search(r"function availableFinishes\(color\)\s*\{([^}]+)\}", main_js).group(1)
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        tags = style_tags(css)

        self.assertIn("Inverted", colors)
        self.assertEqual(demo_palettes.get("inverted"), "Inverted")
        self.assertNotIn("white", demo_palettes)
        self.assertIn("Ribbon:", html)
        for palette in demo_palettes:
            with self.subTest(palette=palette):
                self.assertEqual(f"note-{palette}-ribbon" in tags, palette not in ("anki", "base"))
        self.assertIn('["base", "filled", "outlined", "ribbon"]', finish_picker)
        self.assertIn('if (color.startsWith("pattern-")) return ["base", "ribbon"]', finish_picker)
        pattern_group = re.search(r'<optgroup label="Patterns">([\s\S]*?)</optgroup>', palette_select).group(1)
        self.assertEqual(dict(re.findall(r'<option value="([^"]+)">([^<]+)</option>', pattern_group)), patterns)
        for palette in patterns:
            with self.subTest(pattern=palette):
                self.assertEqual(namespace["available_finishes"](palette), ("base", "ribbon"))
                self.assertEqual(
                    {tag for tag in tags if tag.startswith(f"note-{palette}-")},
                    {f"note-{palette}-base", f"note-{palette}-ribbon"},
                )
                for finish in ("base", "ribbon"):
                    appearance = {"palette": palette, "finish": finish}
                    self.assertEqual(namespace["normalize_appearance"](appearance), appearance)
                self.assertEqual(
                    namespace["normalize_appearance"]({"palette": palette}),
                    {"palette": palette, "finish": "ribbon"},
                )
        self.assertEqual(namespace["available_finishes"]("inverted"), tuple(finishes))
        self.assertEqual(namespace["available_finishes"]("base"), ("base", "filled", "outlined"))
        self.assertEqual(
            namespace["normalize_appearance"]({"palette": "base", "finish": "ribbon"}),
            {"palette": "base", "finish": "base"},
        )
        self.assertEqual(tuple(finishes), ("base", "filled", "outlined", "ribbon"))
        self.assertEqual(namespace["normalize_appearance"]({"palette": "white", "finish": "filled"}), {
            "palette": "inverted", "finish": "filled",
        })
        for style_tag in (
            "note-inverted", "note-inverted-base",
            "note-inverted-filled", "note-inverted-outlined", "note-inverted-ribbon",
        ):
            self.assertIn(style_tag, tags)
        self.assertIn("note-anki", tags)
        self.assertNotIn("note-white-base", tags)
        elements_css = (ROOT / "src" / "styles" / "elements.css").read_text(encoding="utf-8")
        self.assertIn("[data-choice][hidden] {\n  display: none;", elements_css)
        self.assertIn("min-height: 2.4em;", elements_css)
        self.assertIn("width: min(100%, 500px);\n  max-width: 500px;", elements_css)
        self.assertIn("counter(mc-choice, var(--mc-list-style, var(--mc2-list-style, upper-alpha)))", elements_css)
        self.assertIn(":is(.mc-feedback-symbol, .mc2-feedback-symbol):is(.mc-feedback-emoji, .mc2-feedback-emoji)::before", elements_css)
        self.assertIn(".card:has(.note:is(.note-anki, .Material\\:\\:note-anki))", elements_css)
        self.assertIn(".note:is(.note-anki, .Material\\:\\:note-anki).front.question-card > .question", elements_css)
        for style_tag in (
            "note-inverted", "note-inverted-base",
            "note-inverted-filled", "note-inverted-outlined", "note-inverted-ribbon",
        ):
            self.assertIn(f".note.front:is(.{style_tag}, .Material\\:\\:{style_tag}) .question-options", elements_css)
        self.assertIn("color-mix(in srgb, var(--font-color) 22%, var(--surface));", elements_css)
        variant_css = (ROOT / "src" / "styles" / "variants.css").read_text(encoding="utf-8")
        inverted_css = re.search(
            r"\.note:is\(\.note-inverted, \.Material\\:\\:note-inverted\),[\s\S]*?\n\}",
            variant_css,
        ).group(0)
        self.assertIn("--palette-light: #000", inverted_css)
        self.assertIn("--palette-dark: #fff", inverted_css)
        self.assertIn("--ink-light: #fff", inverted_css)
        self.assertIn("--ink-dark: #000", inverted_css)
        self.assertIn("background: var(--palette-front)", variant_css)
        self.assertIn('--ribbon-surface: var(--surface);\n  --front-color: var(--font-color);', variant_css)
        self.assertIn("color: var(--palette-ink)", variant_css)
        self.assertRegex(variant_css, r"(?s)\.note:is\(\.note-inverted-filled, \.Material\\:\\:note-inverted-filled\),.*?--note-background: var\(--palette-fill\);")
        self.assertRegex(variant_css, r"(?s)\.note:is\(\.note-inverted-outlined, \.Material\\:\\:note-inverted-outlined\),.*?--note-border: 2px solid var\(--outline\);")

    def test_pattern_base_tints_only_the_header(self):
        variant_css = (ROOT / "src" / "styles" / "variants.css").read_text(encoding="utf-8")
        selectors = re.findall(r"([^{}]+)\{([^{}]+)\}", variant_css)
        patterns = {
            tag for tag in style_tags(variant_css)
            if tag.startswith("note-pattern-") and tag.endswith("-base")
        }
        for tag in patterns:
            with self.subTest(tag=tag):
                rules = [rule for selector, rule in selectors if f".{tag}," in selector]
                self.assertTrue(any("--accent-color: var(--palette-fill);" in rule for rule in rules))
                self.assertFalse(any("--note-background:" in rule for rule in rules))

    def test_card_setup_sources_are_current(self):
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        sources = (ROOT / "src" / "js" / "card-setup-sources.js").read_text(encoding="utf-8")
        self.assertEqual(sources, render_card_setup_sources(css))

    def test_multiple_choice_selection_has_a_visible_base_highlight_in_both_modes(self):
        css = (ROOT / "src" / "styles" / "elements.css").read_text(encoding="utf-8")
        selector = ".note.front.question-card .question-options [data-choice]:has(input:checked):not(.correct-answer):not(.wrong-answer) {"
        start = css.index(selector)
        rule = css[start:css.index("}", start)]
        self.assertIn("color-mix(in srgb, var(--font-color) 22%, var(--surface))", rule)

        # Base cards without appearance tags must still match the general rule.
        self.assertIn(".note.front.question-card .question-options [data-choice]", css)
        self.assertIn("--surface: #1d1d1d;", (ROOT / "src" / "styles" / "base.css").read_text(encoding="utf-8"))
        self.assertIn("--dark-font-color: #e9e9e9;", (ROOT / "src" / "styles" / "base.css").read_text(encoding="utf-8"))

    def test_basic_answer_divider_resets_the_reviewers_native_hr(self):
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        template = (ROOT / "models" / "back.html").read_text(encoding="utf-8")
        self.assertIn('{{FrontSide}}\n    <hr id="answer">', template)
        divider = re.search(r"\.note\.back > #answer,\s*\.note\.back > \.answer-divider\s*\{([^}]+)\}", css)[1]
        # The reviewer draws an HR with a gray background and a 1 px height even with no border.
        for declaration in ("height: 0;", "background: none;", "border-top: var(--answer-divider-width)"):
            self.assertIn(declaration, divider)
        blue_base_rules = re.findall(r"\.note:is\(\.note-blue-base,[^}]+\}", css)
        self.assertTrue(any("--answer-divider-width: 0px;" in rule for rule in blue_base_rules))

    def test_multiple_choice_selection_count_persists_on_back_and_is_hidden_for_recall(self):
        front = (ROOT / "models" / "multiple-choice" / "front.html").read_text(encoding="utf-8")
        demo = (ROOT / "src" / "js" / "main.js").read_text(encoding="utf-8")
        self.assertIn('const showSelectionCount = multiple && (countTag ? countTag === 2 : defaults.showSelectionCount === true);', front)
        self.assertIn('selectionCount.textContent = `(${selected.size}/${correct.size})`;', front)
        self.assertIn('const selected = new Set(isAnswerSide ? saved?.selected || [] : []);', front)
        self.assertIn('try { saved = Persistence.getItem(stateKey); } catch (_) { saved = null; }', front)
        self.assertIn('if (!isAnswerSide) {\n            try { Persistence.setItem(stateKey, { order, selected: [] }); } catch (_) {}\n        }', front)
        self.assertIn('try { Persistence.setItem(stateKey, { order, selected: Array.from(selected) }); } catch (_) {}', front)
        self.assertIn('const multipleChoiceQuestion = !recallMode && correct.size > 1;', demo)
        self.assertIn('selectionCount.hidden = !multipleChoiceQuestion || !selectionSettings.showSelectionCount;', demo)
        self.assertIn('multipleChoicePreviewSelections.delete(example.id);', demo)


@unittest.skipIf(Collection is None, "Anki's Python modules are required")
class AnkiStyleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Exercise Qt controls and generated HTML without starting a browser process.
        with patch("aqt.qt.QWebEngineView", QWidget):
            cls.addon = runpy.run_path(str(ROOT / "__init__.py"))
        cls.preview_html = cls.enterClassContext(patch.object(cls.addon["AppearancePreview"], "setHtml", create=True))

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.collection = Collection(str(Path(directory.name) / "test.anki2"))
        self.addCleanup(self.collection.close)
        self.models = self.collection.models

    def test_fixed_and_tag_templates_for_every_preset(self):
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        tags = style_tags(css)
        for palette in self.addon["PALETTE_NAMES"]:
            for finish in self.addon["available_finishes"](palette):
                self.assertLessEqual(set(self.addon["appearance_classes"](palette, finish)), tags)

        appearance = {"palette": "pink", "finish": "outlined", "centered": True}
        for kind, preset in self.addon["NOTE_TYPES"].items():
            for mode, expected in (("fixed", "note-pink-outlined note-centered"), ("tags", "{{Tags}}")):
                with self.subTest(kind=kind, mode=mode):
                    templates = self.addon["template_content"](preset, appearance, mode)
                    for template in templates.values():
                        root_classes = re.search(r'<div class="(note (?:front|back)[^"]*)"', template)[1].split()
                        style_classes = {"{{Tags}}", "note-pink-outlined", "note-centered"}
                        self.assertEqual(set(root_classes) & style_classes, set(expected.split()))

    def test_note_type_names(self):
        suggest = self.addon["suggest_note_type_name"]
        self.assertEqual(suggest(self.models, "basic", "fixed", "pink", "outlined"), "Material (Basic - Pink Outlined)")
        self.assertEqual(suggest(self.models, "basic", "fixed", "blue", "filled"), "Material (Basic - Blue Filled)")
        self.assertEqual(
            suggest(self.models, "multiple-choice", "tags", "base", "base"),
            "Material (Multiple Choice - Tags)",
        )
        self.assertEqual(
            suggest(self.models, "multiple-choice-legacy", "fixed", "green", "base"),
            "Material (Multiple Choice (HTML) - Green Base)",
        )
        for expected in ("Material (Basic - Tags)", "Material (Basic - Tags) (2)", "Material (Basic - Tags) (3)"):
            name = suggest(self.models, "basic", "tags", "pink", "outlined")
            self.assertEqual(name, expected)
            self.addon["create_note_type"](self.models, "basic", name, style_application="tags")

    def test_reducing_option_count_requires_confirmation_and_preserves_other_fields(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Quiz", option_count=4,
            optional_fields=("Header", "Explanation", "Source"),
        )
        model = self.models.byName("Quiz")
        note = self.collection.new_note(model)
        values = {
            "Question": "Question", "Option A": "First", "Option B": "Second",
            "Option C": "Third", "Option D": "Fourth", "Correct Answers": "A,D",
            "Explanation": "Explanation", "Source": "Source", "Header": "History of the UK",
        }
        for field, value in values.items():
            note[field] = value
        self.collection.add_note(note, 1)

        def resize(count, **kwargs):
            return self.addon["edit_note_type_settings"](
                self.models, self.models.byName("Quiz"), None, "fixed", False, count,
                "correct-and-errors", "none", 1, lambda _: False, **kwargs,
            )

        self.assertEqual(resize(2, confirm_remove_fields=lambda _: False), "skipped")
        self.assertEqual(dict(self.collection.get_note(note.id).items()), values)

        def confirm_removed_fields(fields):
            self.assertEqual(fields, ["Option C", "Option D"])
            return True

        self.assertEqual(resize(2, confirm_remove_fields=confirm_removed_fields), "updated")
        expected = {field: value for field, value in values.items() if field not in ("Option C", "Option D")}
        self.assertEqual(dict(self.collection.get_note(note.id).items()), expected)
        model = self.models.byName("Quiz")
        self.assertEqual(model["mfc_option_count"], 2)
        self.assertNotIn("{{Option C}}", model["tmpls"][0]["qfmt"])
        self.assertEqual(resize(3), "updated")
        self.assertEqual(dict(self.collection.get_note(note.id).items()), {**expected, "Option C": ""})
        self.assertEqual([field["name"] for field in self.models.by_name("Quiz")["flds"]], [
            "Question", "Header", "Option A", "Option B", "Option C", "Correct Answers", "Explanation", "Source",
        ])

    def test_upgrade_moves_appended_option_without_changing_values(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Quiz", option_count=7,
            optional_fields=("Header", "Explanation", "Source"),
        )
        model = self.models.by_name("Quiz")
        option = next(field for field in model["flds"] if field["name"] == "Option G")
        self.models.reposition_field(model, option, len(model["flds"]) - 1)
        self.models.update_dict(model)
        model = self.models.by_name("Quiz")
        self.assertEqual(model["flds"][-1]["name"], "Option G")
        note = self.collection.new_note(model)
        values = {field["name"]: f"Content for {field['name']}" for field in model["flds"]}
        for name, value in values.items():
            note[name] = value
        self.collection.add_note(note, 1)

        update = self.addon["update_note_type"]
        self.assertEqual(update(self.models, model, model["css"], lambda _: False), "updated")
        upgraded = self.models.by_name("Quiz")
        self.assertEqual([field["name"] for field in upgraded["flds"]], [
            "Question", "Header", "Option A", "Option B", "Option C", "Option D", "Option E",
            "Option F", "Option G", "Correct Answers", "Explanation", "Source",
        ])
        self.assertEqual(dict(self.collection.get_note(note.id).items()), values)
        self.assertEqual(update(self.models, upgraded, upgraded["css"], lambda _: False), "up to date")

    def test_full_upgrade_respects_existing_optional_fields_without_changing_notes_or_cards(self):
        header_block = '{{#Header}}<div class="header">{{Header}}</div>{{/Header}}'
        for existing_header in (False, True):
            with self.subTest(existing_header=existing_header):
                name = f"Quiz {existing_header}"
                optional_fields = ("Header", "Explanation", "Source") if existing_header else ("Explanation", "Source")
                self.addon["create_note_type"](
                    self.models, "multiple-choice", name, recall_mode=True, optional_fields=optional_fields,
                )
                model = self.models.by_name(name)
                template = model["tmpls"][0]
                template["qfmt"] = template["qfmt"].replace(f"        {header_block}\n", "")
                if existing_header:
                    header = model["flds"][1]
                    self.assertEqual(header["name"], "Header")
                    self.models.reposition_field(model, header, len(model["flds"]) - 1)
                self.addon["record_installed_content"](model, "multiple-choice", model["css"], template)
                self.models.update_dict(model)
                model = self.models.by_name(name)

                note = self.collection.new_note(model)
                values = {field: value for field, value in {
                    "Question": "Which year?", "Option A": "1066", "Option B": "1215",
                    "Correct Answers": "A", "Explanation": "The Battle of Hastings", "Source": "History notes",
                    "Header": "Test 1 · 4/24",
                }.items() if field in note}
                for field, value in values.items():
                    note[field] = value
                note.tags = ["history", "note-recall-mode-2"]
                self.collection.add_note(note, 1)
                original_values = dict(note.items())
                original_cards = [card.id for card in note.cards()]

                update = self.addon["update_note_type"]
                self.assertEqual(update(self.models, model, model["css"], lambda _: False, css_only=True), "up to date")
                self.assertEqual(self.models.by_name(name)["flds"], model["flds"])
                css = model["css"] + "\n/* Updated CSS */"
                self.assertEqual(update(self.models, model, css, lambda _: False), "updated")
                upgraded = self.models.by_name(name)
                self.assertEqual(upgraded["flds"], model["flds"])
                self.assertEqual(upgraded["tmpls"][0]["qfmt"].count(header_block), int(existing_header))
                self.assertEqual(update(self.models, upgraded, css, lambda _: False), "up to date")

                saved = self.collection.get_note(note.id)
                self.assertEqual(dict(saved.items()), original_values)
                self.assertCountEqual(saved.tags, note.tags)
                self.assertEqual([card.id for card in saved.cards()], original_cards)
                card = saved.cards()[0]
                markup = '<div class="header">Test 1 · 4/24</div>'
                for html in (card.question(), card.answer()):
                    self.assertEqual(markup in html, existing_header)
                    self.assertNotIn('<div class="header"></div>', html)

    def test_anki_appearance_keeps_the_shared_template(self):
        templates = self.addon["template_content"](
            self.addon["NOTE_TYPES"]["multiple-choice"],
            {"palette": "anki"},
            "fixed", option_count=4, optional_fields=("Explanation",),
        )
        self.assertIn('class="note front question-card note-anki"', templates["qfmt"])
        self.assertIn('class="note back choice-answer-card note-anki"', templates["afmt"])
        self.assertNotIn('"theme"', templates["qfmt"])
        self.assertIn('type = multiple', templates["qfmt"])
        self.assertIn("Persistence.setItem", templates["qfmt"])
        self.assertIn("correct-answer", templates["afmt"])
        self.assertIn("{{Explanation}}", templates["afmt"])

    def test_edit_optional_quiz_fields_confirms_removal_and_preserves_other_data(self):
        app = QApplication.instance() or QApplication([])
        model = self.addon["create_note_type"](self.models, "multiple-choice", "Modular Quiz", option_count=2)
        required = ("Question", "Option A", "Option B", "Correct Answers")
        self.assertEqual(tuple(field["name"] for field in model["flds"]), required)
        for field in ("Header", "Explanation", "Source"):
            self.assertNotIn("{{" + field + "}}", model["tmpls"][0]["qfmt"] + model["tmpls"][0]["afmt"])
        note = self.collection.new_note(model)
        values = dict(zip(required, ("Which year?", "1066", "1215", "A")))
        for name, value in values.items():
            note[name] = value
        self.collection.add_note(note, 1)
        [card_id] = [card.id for card in note.cards()]

        edit = self.addon["EditNoteTypeDialog"]
        confirm_overwrite = Mock(return_value=False)
        native = Mock()
        native.confirm_schema_modification.return_value = True
        confirm = Mock(return_value=False)
        with patch.dict(edit.save.__globals__, {"mw": native, "askUser": confirm, "showInfo": Mock()}):
            dialog = edit(None, self.collection, self.models.by_name("Modular Quiz"), confirm_overwrite)
            for checkbox in dialog.optional_fields.checkboxes.values():
                checkbox.setChecked(True)
            dialog.save()
            confirm.assert_not_called()
            native.confirm_schema_modification.assert_called_once()
            note = self.collection.get_note(note.id)
            for field in ("Header", "Explanation", "Source"):
                self.assertEqual(note[field], "")
                note[field] = f"Content for {field}"
            self.collection.update_note(note)

            dialog = edit(None, self.collection, self.models.by_name("Modular Quiz"), confirm_overwrite)
            dialog.show()
            app.processEvents()
            self.assertTrue(all(checkbox.isChecked() for checkbox in dialog.optional_fields.checkboxes.values()))
            dialog.optional_fields.checkboxes["Header"].setChecked(False)
            dialog.optional_fields.checkboxes["Source"].setChecked(False)
            self.assertTrue(dialog.field_removal_warning.isVisible())
            self.assertIn("Header, Source", dialog.field_removal_warning.text())
            native.reset_mock()
            dialog.save()
            confirm.assert_called_once()
            native.confirm_schema_modification.assert_not_called()
            self.assertEqual(dict(self.collection.get_note(note.id).items()), dict(note.items()))

            confirm.return_value = True
            native.confirm_schema_modification.return_value = False
            dialog.save()
            self.assertEqual(dict(self.collection.get_note(note.id).items()), dict(note.items()))
            native.confirm_schema_modification.return_value = True
            dialog.save()

        model = self.models.by_name("Modular Quiz")
        update = self.addon["update_note_type"]
        self.assertEqual(update(self.models, model, model["css"] + "\n/* New CSS */", confirm_overwrite), "updated")
        saved = self.collection.get_note(note.id)
        self.assertEqual(dict(saved.items()), {**values, "Explanation": "Content for Explanation"})
        [card] = saved.cards()
        self.assertEqual(card.id, card_id)
        self.assertIn("Content for Explanation", card.answer())
        self.assertNotIn("Content for Header", card.answer())
        self.assertNotIn("Content for Source", card.answer())
        confirm_overwrite.assert_not_called()

    def test_basic_header_updates_both_templates_and_preserves_card_generation(self):
        create = self.addon["create_note_type"]
        model = create(self.models, "basic", "Modular Basic")
        self.assertEqual([field["name"] for field in model["flds"]], ["Front", "Back"])
        note = self.collection.new_note(model)
        note["Front"] = "Prompt"
        self.collection.add_note(note, 1)
        [forward_id] = [card.id for card in note.cards()]

        edit = self.addon["edit_note_type_settings"]
        confirm = Mock(return_value=False)

        def set_header(fields, **kwargs):
            return edit(
                self.models, self.models.by_name("Modular Basic"), None, "fixed", False, 4,
                "correct-and-errors", "none", 1, confirm, optional_fields=fields, **kwargs,
            )

        self.assertEqual(set_header(("Header",)), "updated")
        note = self.collection.get_note(note.id)
        note["Header"] = "Topic"
        self.collection.update_note(note)
        self.assertTrue(self.addon["add_reverse_card_to_note_type"](self.models, model["id"]))
        self.assertEqual([card.id for card in note.cards()], [forward_id])
        note["Back"] = "Answer"
        self.collection.update_note(note)
        forward, reverse = note.cards()
        self.assertEqual(forward.id, forward_id)
        for card, prompt in ((forward, "Prompt"), (reverse, "Answer")):
            self.assertIn(f'<div class="header">Topic</div>{prompt}', card.question())
            self.assertEqual(card.answer().count('<div class="header">Topic</div>'), 1)

        model = self.models.by_name("Modular Basic")
        self.assertEqual(self.addon["prepare_note_type_upgrade"](self.models, model, model["css"])[0], "up to date")
        self.assertEqual(set_header((), confirm_remove_fields=lambda fields: fields == ["Header"]), "updated")
        note = self.collection.get_note(note.id)
        self.assertEqual(dict(note.items()), {"Front": "Prompt", "Back": "Answer"})
        self.assertEqual([card.id for card in note.cards()], [forward.id, reverse.id])
        self.assertTrue(all("Topic" not in card.question() for card in note.cards()))
        confirm.assert_not_called()

    def test_anki_is_a_css_appearance_with_native_layout(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Anki MC",
        )
        model = self.models.byName("Anki MC")
        self.assertIn("note-anki", model["css"])
        self.assertIn("max-width: 500px", model["css"])
        self.assertIn("all: revert", model["css"])
        self.assertEqual(self.addon["available_finishes"]("anki"), ("base",))
        self.assertEqual(self.addon["appearance_classes"]("anki"), ["note-anki"])
        self.assertEqual(self.addon["update_note_type"](self.models, model, model["css"], lambda _: True), "up to date")

    def test_multiple_choice_uses_tags_for_card_configuration(self):
        create = self.addon["create_note_type"]
        update = self.addon["update_note_type"]
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        create(self.models, "multiple-choice", "Multiple Choice")
        model = self.models.byName("Multiple Choice")
        field_descriptions = {field["name"]: field.get("description", "") for field in model["flds"]}
        self.assertIn("A or A,C", field_descriptions["Correct Answers"])
        self.assertNotIn("Shuffle Options", field_descriptions)
        self.assertNotIn("Option Layout", field_descriptions)
        self.assertIn('validChoice("shuffle-options", 2)', model["tmpls"][0]["qfmt"])
        self.assertIn('validChoice("layout", 3)', model["tmpls"][0]["qfmt"])
        self.assertIn("note-label-option-", model["tmpls"][0]["qfmt"])
        self.assertIn("note-answer-feedback", model["tmpls"][0]["afmt"])
        self.assertIn('const tagsRaw = "{{Tags}}";', model["tmpls"][0]["qfmt"])
        self.assertIn('const tagsRaw = "{{Tags}}";', model["tmpls"][0]["afmt"])

        # A pre-existing managed note type gains help text and the current templates.
        for field in model["flds"]:
            field["description"] = ""
        legacy_template = model["tmpls"][0]
        for side in ("qfmt", "afmt"):
            legacy_template[side] = legacy_template[side].replace("data-mc-", "data-mc2-")
        legacy_template["qfmt"] = legacy_template["qfmt"].replace('"optionLayout": 1', '"optionLayout": 2')
        self.addon["record_installed_content"](model, "multiple-choice-2", css, legacy_template)
        self.models.save(model)
        model = self.models.byName("Multiple Choice")
        self.assertEqual(self.addon["note_type_kind"](model), "multiple-choice")
        self.assertEqual(update(self.models, model, css, lambda _: True), "updated")
        model = self.models.byName("Multiple Choice")
        self.assertEqual(model["mfc_kind"], "multiple-choice")
        self.assertIn("data-mc-defaults", model["tmpls"][0]["qfmt"])
        self.assertIn('"optionLayout": 2', model["tmpls"][0]["qfmt"])
        self.assertIn("A or A,C", next(f["description"] for f in model["flds"] if f["name"] == "Correct Answers"))

        # User-authored descriptions are left intact.
        correct = next(f for f in model["flds"] if f["name"] == "Correct Answers")
        correct["description"] = "My custom hint"
        self.models.save(model)
        model = self.models.byName("Multiple Choice")
        self.assertEqual(update(self.models, model, css, lambda _: True), "up to date")
        self.assertEqual(
            next(f["description"] for f in self.models.byName("Multiple Choice")["flds"] if f["name"] == "Correct Answers"),
            "My custom hint",
        )

    def test_multiple_choice_feedback_preferences_are_saved_in_front_defaults(self):
        name = "Multiple Choice"
        self.addon["create_note_type"](self.models, "multiple-choice", name)
        model = self.models.byName(name)
        self.assertEqual(model["mfc_feedback_palette"], "green-red")
        self.assertEqual(model["mfc_feedback_symbols"], "none")
        self.assertEqual(model["mfc_vibration_feedback"], 0)
        self.assertIn('"feedbackPalette": "green-red"', model["tmpls"][0]["qfmt"])
        self.assertIn('"feedbackSymbols": "none"', model["tmpls"][0]["qfmt"])
        self.assertIn('"vibrationFeedback": 0', model["tmpls"][0]["qfmt"])

        model["css"] = "/* Previously installed stylesheet */"
        self.addon["record_installed_content"](model, "multiple-choice", model["css"], model["tmpls"][0])
        self.models.save(model)
        result = self.addon["edit_note_type_settings"](
            self.models, model, None, "fixed", False, 4, "correct-and-errors",
            "none", 2, lambda _: False, feedback_palette="blue-orange", feedback_symbols=True,
        )
        self.assertEqual(result, "updated")
        model = self.models.byName(name)
        self.assertEqual(model["mfc_feedback_palette"], "blue-orange")
        self.assertEqual(model["mfc_feedback_symbols"], "symbols")
        self.assertIn(".mc-show-feedback-symbols", model["css"])

        css = model["css"] + "\n/* Updated styling */"
        self.assertEqual(self.addon["update_note_type"](self.models, model, css, lambda _: False), "updated")
        template = self.models.byName(name)["tmpls"][0]
        self.assertIn('"feedbackPalette": "blue-orange"', template["qfmt"])
        self.assertIn('"feedbackSymbols": "symbols"', template["qfmt"])
        self.assertIn("defaults.feedbackPalette", template["afmt"])

    def test_multiple_choice_vibration_feedback_default_survives_template_update(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Vibrating Multiple Choice", vibration_feedback=1,
        )
        model = self.models.byName("Vibrating Multiple Choice")
        self.assertEqual(model["mfc_vibration_feedback"], 1)
        self.assertIn('"vibrationFeedback": 1', model["tmpls"][0]["qfmt"])
        settings = self.addon["multiple_choice_template_settings"](model)
        self.assertEqual(settings["mfc_vibration_feedback"], 1)

    def test_multiple_choice_manual_defaults_survive_an_addon_update(self):
        name = "Multiple Choice"
        self.addon["create_note_type"](self.models, "multiple-choice", name)
        model = self.models.byName(name)
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('"optionLabels": "none"', '"optionLabels": "lower-roman"')
        template["qfmt"] = template["qfmt"].replace('"feedbackPalette": "green-red"', '"feedbackPalette": "monochrome"')
        self.models.save(model)

        model = self.models.byName(name)
        css = model["css"] + "\n/* Updated styling */"
        self.assertEqual(self.addon["update_note_type"](self.models, model, css, lambda _: False), "updated")
        model = self.models.byName(name)
        note = self.collection.new_note(model)
        note["Question"], note["Option A"], note["Option B"], note["Correct Answers"] = "Question", "A", "B", "A"
        self.collection.add_note(note, 1)
        card = note.cards()[0]
        for side in (card.question(), card.answer()):
            self.assertIn('"optionLabels": "lower-roman"', side)
            self.assertIn('"feedbackPalette": "monochrome"', side)

    def test_multiple_choice_invalid_defaults_use_project_fallbacks(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Multiple Choice", option_layout_default=2,
            feedback_palette="blue-orange", feedback_symbols=True,
        )
        model = self.models.byName("Multiple Choice")
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('"optionLayout": 2', '"optionLayout": "2"')
        template["qfmt"] = template["qfmt"].replace('"feedbackPalette": "blue-orange"', '"feedbackPalette": "purple"')
        read_settings = self.addon["multiple_choice_template_settings"]
        settings = read_settings(model)
        self.assertEqual(settings["mfc_option_layout_default"], 1)
        self.assertEqual(settings["mfc_feedback_palette"], "green-red")
        self.assertEqual(settings["mfc_feedback_symbols"], "symbols")

        template["qfmt"] = template["qfmt"].replace('"feedbackSymbols": "symbols"', '"feedbackSymbols": "symbols",')
        self.assertEqual(read_settings(model)["mfc_feedback_symbols"], "none")

    def test_multiple_choice_feedback_emoji_default_and_legacy_boolean(self):
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Multiple Choice", feedback_symbols="emoji",
        )
        model = self.models.byName("Multiple Choice")
        self.assertEqual(model["mfc_feedback_symbols"], "emoji")
        self.assertIn('"feedbackSymbols": "emoji"', model["tmpls"][0]["qfmt"])
        template = model["tmpls"][0]
        current = template["qfmt"]
        for legacy, expected in (
            ('"showFeedbackSymbols": true', "symbols"),
            ('"showFeedbackSymbols": false', "none"),
            ('"feedbackSymbols": true', "symbols"),
            ('"feedbackSymbols": false, "showFeedbackSymbols": true', "none"),
        ):
            with self.subTest(legacy=legacy):
                template["qfmt"] = current.replace('"feedbackSymbols": "emoji"', legacy)
                settings = self.addon["multiple_choice_template_settings"](model)
                self.assertEqual(settings["mfc_feedback_symbols"], expected)

    def test_multiple_choice_defaults_save_preserves_custom_templates_and_styles(self):
        create = self.addon["create_note_type"]
        create(self.models, "multiple-choice", "Customized", style_application="tags")
        model = self.models.by_name("Customized")
        packaged_css = model["css"]
        model["css"] += "\n.card { font-size: 22px; }"
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('"optionLabels": "none"', '"customSetting": true,\n        "optionLabels": "none"')
        template["qfmt"] += "\n<div>Custom question</div>"
        template["afmt"] += "\n<div>Custom answer</div>"
        self.models.update_dict(model)
        upgrade = self.addon["prepare_note_type_upgrade"]
        self.assertEqual(upgrade(self.models, model, packaged_css)[0], "up to date")

        confirm = Mock(return_value=False)
        result = self.addon["edit_note_type_settings"](
            self.models, model, None, "tags", False, 4, "correct-and-errors", "upper-alpha", 1, confirm,
        )
        self.assertEqual(result, "updated")
        confirm.assert_not_called()
        saved = self.models.by_name("Customized")
        self.assertEqual(saved["css"], model["css"])
        self.assertEqual(saved["tmpls"][0]["afmt"], template["afmt"])
        self.assertEqual(saved["tmpls"][0]["qfmt"], template["qfmt"].replace('"none"', '"upper-alpha"', 1))
        self.assertEqual(saved["mfc_option_labels"], "upper-alpha")
        self.assertEqual(upgrade(self.models, saved, packaged_css)[0], "up to date")

    def test_recall_default_refreshes_older_templates_and_can_be_disabled(self):
        name = "Recall Multiple Choice"
        self.addon["create_note_type"](self.models, "multiple-choice", name)
        model = self.models.by_name(name)
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('        "recallMode": false,\n', "")
        template["qfmt"] = template["qfmt"].replace("defaults.recallMode", "false")
        self.addon["record_installed_content"](model, "multiple-choice", model["css"], template)
        self.models.save(model)

        edit = self.addon["edit_note_type_settings"]
        default_choices = self.addon["multiple_choice_default_choices"]
        confirm = Mock(return_value=False)
        for enabled, tag in ((True, "2"), (False, "1")):
            result = edit(
                self.models, self.models.by_name(name), None, "fixed", False, 4,
                "correct-and-errors", "none", 1, confirm, recall_mode=enabled,
            )
            self.assertEqual(result, "updated")
            saved = self.models.by_name(name)
            self.assertIn("defaults.recallMode", saved["tmpls"][0]["qfmt"])
            self.assertEqual(default_choices(saved)["note-recall-mode"], tag)
        confirm.assert_not_called()

    def test_selection_defaults_upgrade_older_templates_independently(self):
        for setting, prop, family in (
            ("limit_selections", "limitSelections", "note-limit-selections"),
            ("show_selection_count", "showSelectionCount", "note-show-selection-count"),
        ):
            with self.subTest(setting=setting):
                name = f"Multiple Choice {setting}"
                self.addon["create_note_type"](self.models, "multiple-choice", name)
                model = self.models.by_name(name)
                template = model["tmpls"][0]
                template["qfmt"] = template["qfmt"].replace(f'        "{prop}": false,\n', "")
                template["qfmt"] = template["qfmt"].replace(f"defaults.{prop}", "false")
                model["css"] = "/* Older stylesheet */"
                self.addon["record_installed_content"](model, "multiple-choice", model["css"], template)
                self.models.save(model)

                confirm = Mock(return_value=False)
                result = self.addon["edit_note_type_settings"](
                    self.models, model, None, "fixed", False, 4, "correct-and-errors",
                    "none", 1, confirm, **{setting: True},
                )
                self.assertEqual(result, "updated")
                saved = self.models.by_name(name)
                defaults = self.addon["read_multiple_choice_defaults"](saved["tmpls"][0]["qfmt"])
                self.assertIs(defaults["limitSelections"], setting == "limit_selections")
                self.assertIs(defaults["showSelectionCount"], setting == "show_selection_count")
                self.assertIn(f"defaults.{prop}", saved["tmpls"][0]["qfmt"])
                self.assertEqual(self.addon["multiple_choice_default_choices"](saved)[family], "2")
                confirm.assert_not_called()

    def test_binary_layout_refreshes_older_templates_and_styles(self):
        name = "Binary Multiple Choice"
        self.addon["create_note_type"](self.models, "multiple-choice", name)
        model = self.models.by_name(name)
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('"mc-binary"', '"legacy-layout"')
        model["css"] = "/* Older stylesheet without Binary */"
        self.addon["record_installed_content"](model, "multiple-choice", model["css"], template)
        self.models.save(model)

        confirm = Mock(return_value=False)
        result = self.addon["edit_note_type_settings"](
            self.models, self.models.by_name(name), None, "fixed", False, 4,
            "correct-and-errors", "none", 3, confirm,
        )
        self.assertEqual(result, "updated")
        confirm.assert_not_called()

        saved = self.models.by_name(name)
        self.assertIn('"mc-binary"', saved["tmpls"][0]["qfmt"])
        self.assertIn('"optionLayout": 3', saved["tmpls"][0]["qfmt"])
        self.assertIn(".mc-binary", saved["css"])
        self.assertEqual(self.addon["multiple_choice_default_choices"](saved)["note-layout"], "3")

    def test_multiple_choice_emoji_mode_refreshes_older_css(self):
        self.addon["create_note_type"](self.models, "multiple-choice", "Multiple Choice")
        model = self.models.byName("Multiple Choice")
        model["css"] = "/* Older stylesheet without feedback symbols */"
        self.addon["record_installed_content"](model, "multiple-choice", model["css"], model["tmpls"][0])
        self.models.save(model)
        result = self.addon["edit_note_type_settings"](
            self.models, self.models.byName("Multiple Choice"), None, "fixed", False, 4,
            "correct-and-errors", "none", 1, lambda _: True, feedback_symbols="emoji",
        )
        self.assertEqual(result, "updated")
        self.assertIn(".mc-feedback-emoji", self.models.byName("Multiple Choice")["css"])

    def test_anki_renders_and_updates_all_style_modes(self):
        appearance = {"palette": "pink", "finish": "outlined"}
        for mode, expected_class in (
            ("fixed", "note-pink-outlined"),
            ("tags", "Material::note-blue-filled"),
            ("legacy", "note-pink-outlined Material::note-blue-filled"),
        ):
            with self.subTest(mode=mode):
                initial_mode = "fixed" if mode == "legacy" else mode
                self.addon["create_note_type"](self.models, "basic", mode, appearance, initial_mode)
                model = self.models.byName(mode)
                if mode == "legacy":
                    del model["mfc_style_application"]
                    template = model["tmpls"][0]
                    preset = self.addon["NOTE_TYPES"]["basic"]
                    template.update(self.addon["template_content"](preset, appearance, "legacy"))
                    self.addon["record_installed_content"](model, "basic", model["css"], template)
                    self.models.save(model)
                old_template = model["tmpls"][0].copy()
                note = self.collection.new_note(model)
                note["Front"] = 'Question<img src="example.png">[sound:example.mp3]'
                note["Back"] = "Answer"
                note.tags = ["Material::note-blue-filled", "subject::science"]
                self.collection.add_note(note, 1)
                card = note.cards()[0]
                for side in (card.question(), card.answer()):
                    self.assertIn(expected_class, side)
                    self.assertEqual("subject::science" in side, mode != "fixed")
                    self.assertIn('<div class="body flex flex-col">Question<img src="example.png">', side)
                self.assertEqual([tag.filename for tag in card.render_output().question_av_tags], ["example.mp3"])
                updated_css = model["css"] + "\n/* Updated style */"
                update = self.addon["update_note_type"]
                self.assertEqual(update(self.models, model, updated_css, lambda _: False), "updated")
                self.assertEqual(self.models.byName(mode)["tmpls"][0], old_template)
                self.assertEqual(self.collection.get_note(note.id)["Back"], "Answer")

    def test_dialog_placeholder_and_create_follow_selected_mode(self):
        app = QApplication.instance() or QApplication([])
        settings_dir = TemporaryDirectory()
        self.addCleanup(settings_dir.cleanup)
        settings = QSettings(str(Path(settings_dir.name) / "test.ini"), QSettings.Format.IniFormat)
        dialog_class = self.addon["CreateNoteTypeDialog"]
        settings_patch = patch.dict(dialog_class.create.__globals__, {"QSettings": lambda *args: settings})
        self.addCleanup(settings_patch.stop)
        settings_patch.start()
        dialog = dialog_class(None, self.models)
        appearance = dialog.appearance
        dialog.show()
        app.processEvents()
        self.assertIn('class="note front question-card ', self.preview_html.call_args.args[0])
        header_markup = '<div class="header">History of the UK</div>'
        self.assertNotIn(header_markup, self.preview_html.call_args.args[0])
        self.assertTrue(all(not checkbox.isChecked() for checkbox in dialog.optional_fields.checkboxes.values()))
        dialog.optional_fields.checkboxes["Source"].setChecked(True)
        dialog.optional_fields.checkboxes["Header"].setChecked(True)
        self.assertIn(header_markup, self.preview_html.call_args.args[0])
        self.assertIn("Question, Header, Option A", dialog.fields.text())
        self.assertTrue(dialog.fields.text().endswith("Correct Answers, Source"))
        self.assertIn('data-choice="B"', self.preview_html.call_args.args[0])
        self.assertIn("<span>Option B</span>", self.preview_html.call_args.args[0])
        self.assertEqual(appearance.dark_preview.isChecked(), self.addon["theme_manager"].night_mode)
        self.assertTrue(dialog.option_count_label.isVisible())
        self.assertTrue(dialog.tabs.isTabVisible(1))
        self.assertFalse(dialog.generate_reverse.isVisible())
        dialog.tabs.setCurrentWidget(dialog.multiple_choice_controls)
        self.assertTrue(dialog.sound_feedback.isVisible())
        dialog.kind.setCurrentIndex(dialog.kind.findData("basic"))
        app.processEvents()
        self.assertFalse(dialog.tabs.isTabVisible(1))
        self.assertIs(dialog.tabs.currentWidget(), appearance)
        self.assertFalse(dialog.option_count_label.isVisible())
        self.assertFalse(dialog.option_count.isVisible())
        self.assertTrue(dialog.generate_reverse.isVisible())
        self.assertFalse(dialog.generate_reverse.isChecked())
        self.assertFalse(dialog.multiple_choice_controls.isVisible())
        self.assertFalse(dialog.sound_feedback.isVisible())
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Default Base)")
        self.assertFalse(appearance.tag_controls.isVisible())
        self.assertEqual(appearance.style_tags.text(), "")
        self.assertIn('class="note back "', self.preview_html.call_args.args[0])
        self.assertTrue(dialog.optional_fields.checkboxes["Source"].isHidden())
        self.assertEqual(dialog.fields.text(), "Front, Back, Header")
        dialog.optional_fields.checkboxes["Header"].setChecked(False)
        appearance.dark_preview.setChecked(True)
        self.assertIn('class="card nightMode preview-stage"', self.preview_html.call_args.args[0])
        appearance.palette.setCurrentIndex(appearance.palette.findData("inverted"))
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Inverted Base)")
        self.assertEqual(appearance.finish.count(), 4)
        appearance.finish.setCurrentIndex(appearance.finish.findData("ribbon"))
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Inverted Ribbon)")
        appearance.centered.setChecked(True)
        self.assertIn("note-inverted-ribbon note-centered", self.preview_html.call_args.args[0])
        app.processEvents()
        fixed_size = dialog.size()
        fixed_palette_position = appearance.palette.pos()
        appearance.style_application.setChecked(True)
        app.processEvents()
        self.assertEqual(dialog.size(), fixed_size)
        self.assertEqual(appearance.palette.pos(), fixed_palette_position)
        self.assertTrue(appearance.palette.isVisible())
        self.assertTrue(appearance.finish.isVisible())
        self.assertTrue(appearance.centered.isVisible())
        self.assertTrue(appearance.tag_controls.isVisible())
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Tags)")
        expected_tags = "Material::note-inverted-ribbon Material::note-centered"
        self.assertEqual(appearance.style_tags.text(), expected_tags)
        appearance.copy_tag.click()
        self.assertEqual(app.clipboard().text(), expected_tags)
        appearance.palette.setCurrentIndex(appearance.palette.findData("anki"))
        self.assertEqual(appearance.style_tags.text(), "Material::note-anki")
        appearance.palette.setCurrentIndex(appearance.palette.findData("base"))
        appearance.centered.setChecked(False)
        self.assertEqual(appearance.style_tags.text(), "")
        self.assertFalse(appearance.copy_tag.isEnabled())
        dialog.create()
        model = self.models.byName("Material (Basic - Tags)")
        self.assertEqual(model["mfc_style_application"], "tags")
        self.assertIn("{{Tags}}", model["tmpls"][0]["qfmt"])
        self.assertEqual(len(model["tmpls"]), 1)

        reverse_dialog = dialog_class(None, self.models)
        reverse_dialog.kind.setCurrentIndex(reverse_dialog.kind.findData("basic"))
        reverse_dialog.generate_reverse.setChecked(True)
        self.assertEqual(reverse_dialog.name.placeholderText(), "Material (Basic + Reverse - Default Base)")
        reverse_dialog.create()
        self.assertEqual(len(self.models.by_name(reverse_dialog.name.placeholderText())["tmpls"]), 2)

    def test_reverse_basic_cards_render_and_follow_edits_and_upgrades(self):
        self.addon["create_note_type"](
            self.models, "basic", "Vocabulary", {"palette": "pink", "finish": "outlined"}, generate_reverse=True,
        )
        model = self.models.by_name("Vocabulary")
        self.assertEqual([field["name"] for field in model["flds"]], ["Front", "Back"])
        note = self.collection.new_note(model)
        note["Front"], note["Back"] = "Question", "Answer"
        self.collection.add_note(note, 1)
        forward, reverse = note.cards()
        self.assertIn(">Question</div>", forward.question())
        self.assertIn('<div class="body">Answer</div>', forward.answer())
        self.assertIn(">Answer</div>", reverse.question())
        self.assertIn('<div class="body">Question</div>', reverse.answer())
        self.assertIn("note-pink-outlined", reverse.question())

        confirm = Mock(return_value=False)
        edit = self.addon["edit_note_type_settings"]
        self.assertEqual(
            edit(self.models, model, None, "tags", False, None, "correct-and-errors", "none", 1, confirm),
            "updated",
        )
        model = self.models.by_name("Vocabulary")
        confirm.assert_not_called()
        self.assertTrue(all("{{Tags}}" in template["qfmt"] for template in model["tmpls"]))
        upgrade = self.addon["update_note_type"]
        self.assertEqual(upgrade(self.models, model, model["css"], confirm), "up to date")

        # Simulate an older packaged template plus a customization on the reverse card.
        latest_css = model["css"]
        model["tmpls"][0]["qfmt"] += "\n<!-- Older template -->"
        self.addon["record_installed_content"](model, "basic", latest_css, *model["tmpls"])
        model["tmpls"][1]["afmt"] += "\n<!-- Custom reverse -->"
        self.models.update_dict(model)
        self.assertEqual(upgrade(self.models, model, latest_css, confirm), "skipped")
        confirm.assert_called_once_with("Vocabulary")
        self.assertEqual(upgrade(self.models, model, latest_css, lambda _: True), "updated")
        updated = self.models.by_name("Vocabulary")
        self.assertNotIn("Older template", updated["tmpls"][0]["qfmt"])
        self.assertNotIn("Custom reverse", updated["tmpls"][1]["afmt"])
        self.assertEqual(upgrade(self.models, updated, latest_css, confirm), "up to date")
        self.assertEqual([card.id for card in note.cards()], [forward.id, reverse.id])

    def test_add_reverse_card_to_existing_basic_counts_cards_and_can_be_undone(self):
        app = QApplication.instance() or QApplication([])
        self.addon["create_note_type"](self.models, "basic", "Vocabulary", {"palette": "pink", "finish": "outlined"})
        model = self.models.by_name("Vocabulary")
        latest_css = model["css"]
        model["css"] += "\n/* Custom CSS */"
        model["tmpls"][0]["afmt"] += "\n<!-- Custom front-to-back template -->"
        self.models.update_dict(model)
        model = self.models.by_name("Vocabulary")

        notes = []
        for back in ("Answer", "", "<br>", '<img src="answer.png">'):
            note = self.collection.new_note(model)
            note["Front"], note["Back"] = "Prompt", back
            self.collection.add_note(note, 1)
            notes.append(note)
        original_cards = [note.cards()[0] for note in notes]
        original_cards[0].reps = 7
        self.collection.update_card(original_cards[0])

        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.assertFalse(dialog.add_reverse_button.isHidden())
        confirm = Mock(side_effect=[False, True])
        globals_ = dialog.add_reverse_card.__func__.__globals__
        with patch.dict(globals_, {"askUser": confirm, "mw": Mock()}):
            dialog.add_reverse_button.click()
            self.assertIn("2 new cards", confirm.call_args.args[0])
            self.assertTrue(confirm.call_args.kwargs["defaultno"])
            self.assertEqual([len(note.cards()) for note in notes], [1, 1, 1, 1])

            dialog.add_reverse_button.click()
            self.assertTrue(dialog.add_reverse_button.isHidden())
            dialog.add_reverse_card()
            self.assertEqual(confirm.call_count, 2)

        updated = self.models.by_name("Vocabulary")
        self.assertEqual(updated["tmpls"][0], model["tmpls"][0])
        self.assertEqual(updated["css"], model["css"])
        self.assertEqual([len(note.cards()) for note in notes], [2, 1, 1, 2])
        self.assertEqual([note.cards()[0].id for note in notes], [card.id for card in original_cards])
        self.assertEqual(notes[0].cards()[0].reps, 7)
        reverse = notes[0].cards()[1]
        self.assertIn(">Answer</div>", reverse.question())
        self.assertIn("note-pink-outlined", reverse.question())
        self.assertEqual(self.addon["prepare_note_type_upgrade"](self.models, updated, latest_css)[0], "up to date")

        self.collection.undo()
        self.assertEqual([len(note.cards()) for note in notes], [1, 1, 1, 1])
        self.assertEqual(notes[0].cards()[0].reps, 7)
        dialog.refresh()
        self.assertFalse(dialog.add_reverse_button.isHidden())

    def test_edit_option_count_warns_on_removal_and_can_be_reset(self):
        app = QApplication.instance() or QApplication([])
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz", option_count=7)
        model = self.models.byName("Quiz")
        dialog = self.addon["EditNoteTypeDialog"](None, self.collection, model, lambda _: False)
        dialog.show()
        app.processEvents()
        self.assertEqual(dialog.option_count.value(), 7)
        self.assertFalse(dialog.reset_option_count.isVisible())
        self.assertFalse(dialog.field_removal_warning.isVisible())

        dialog.option_count.setValue(5)
        self.assertTrue(dialog.reset_option_count.isVisible())
        self.assertTrue(dialog.field_removal_warning.isVisible())
        self.assertIn("Option F, Option G", dialog.field_removal_warning.text())
        dialog.option_count.setValue(8)
        self.assertTrue(dialog.reset_option_count.isVisible())
        self.assertFalse(dialog.field_removal_warning.isVisible())

        dialog.shuffle_default.setChecked(True)
        dialog.upgrade_preference.setCurrentIndex(dialog.upgrade_preference.findData("css"))
        dialog.option_count.setValue(6)
        dialog.reset_option_count.click()
        self.assertEqual(dialog.option_count.value(), 7)
        self.assertFalse(dialog.reset_option_count.isVisible())
        self.assertFalse(dialog.field_removal_warning.isVisible())
        dialog.save()
        model = self.models.byName("Quiz")
        self.assertEqual(model["mfc_option_count"], 7)
        self.assertTrue(model["mfc_shuffle_default"])
        self.assertEqual(model["mfc_upgrade_preference"], "css")

    def test_edit_shows_appearance_and_copies_tags_without_fixing_the_style(self):
        app = QApplication.instance() or QApplication([])
        self.addon["create_note_type"](
            self.models, "multiple-choice", "Quiz",
            appearance={"palette": "blue", "finish": "filled", "centered": True},
        )
        model = self.models.byName("Quiz")
        dialog = self.addon["EditNoteTypeDialog"](None, self.collection, model, lambda _: False)
        appearance = dialog.appearance
        dialog.show()
        app.processEvents()
        self.assertFalse(appearance.tag_controls.isVisible())
        self.assertEqual(appearance.palette.currentData(), "blue")
        self.assertEqual(appearance.finish.currentData(), "filled")
        width = dialog.width()
        palette_position = appearance.palette.pos()

        appearance.style_application.setChecked(True)
        app.processEvents()
        self.assertEqual(dialog.width(), width)
        self.assertEqual(appearance.palette.pos(), palette_position)
        self.assertTrue(all(control.isVisible() for control in (
            appearance.palette, appearance.finish, appearance.centered,
        )))
        self.assertTrue(appearance.tag_controls.isVisible())
        appearance.palette.setCurrentIndex(appearance.palette.findData("green"))
        appearance.copy_tag.click()
        self.assertEqual(app.clipboard().text(), "Material::note-green-filled Material::note-centered")

        dialog.save()
        model = self.models.byName("Quiz")
        self.assertEqual(model["mfc_style_application"], "tags")
        self.assertIn('class="note front question-card {{Tags}}"', model["tmpls"][0]["qfmt"])
        self.assertNotIn("note-green-filled", model["tmpls"][0]["qfmt"])

    def test_apply_style_lists_custom_types_with_tag_driven_card_templates(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        source = self.models.by_name("Basic (and reversed card)")
        source["tmpls"][0]["qfmt"] = '<div class="note front {{Tags}}">{{Front}}</div>'
        css = (ROOT / "models" / "styles.css").read_text()
        styled = self.addon["styled_custom_model"]
        mixed = styled(self.models, source, {}, css)
        mixed["name"] = "Mixed Custom"
        mixed["tmpls"][0]["qfmt"] = source["tmpls"][0]["qfmt"]
        self.models.add(mixed)
        fixed = styled(self.models, source, {}, css)
        fixed["name"] = "Fixed Custom"
        self.models.add(fixed)
        dynamic = styled(self.models, source, {}, css, "tags")
        dynamic["name"] = "Dynamic Custom"
        self.models.add(dynamic)

        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.addCleanup(dialog.close)
        self.assertEqual([model["name"] for model in dialog.dynamic_note_types], ["Dynamic Custom", "Mixed Custom"])
        self.assertTrue(dialog.apply_style_button.isEnabled())
        supports_tags = self.addon["supports_material_style_tags"]
        self.assertTrue(supports_tags(mixed))
        self.assertTrue(supports_tags(dynamic))
        self.assertFalse(supports_tags(fixed))

    def test_bulk_style_previews_conflicts_and_replaces_them_with_one_style(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        self.addon["create_note_type"](self.models, "basic", "Dynamic", style_application="tags")
        model = self.models.by_name("Dynamic")

        def add_note(tags):
            note = self.collection.new_note(model)
            note["Front"], note["Back"] = "Question", "Answer"
            note.tags = tags
            self.collection.add_note(note, 1)
            return note

        conflict = add_note(["note-inverted", "Material::note-lime-filled", "note-centered", "study"])
        aliases = add_note(["note-inverted", "Material::note-inverted-base", "note-centered"])
        other_conflict = add_note(["note-blue", "note-pink-outlined"])
        dialog_class = self.addon["BulkStyleDialog"]

        # Count each conflicting note once. Aliases and centering do not create conflicts.
        multiple = dialog_class(None, self.collection, [model], selection=[conflict, aliases, other_conflict])
        self.addCleanup(multiple.close)
        self.assertIn("2 notes have conflicting style tags", multiple.style_conflicts.text())
        alias_only = dialog_class(None, self.collection, [model], selection=[aliases])
        self.addCleanup(alias_only.close)
        self.assertTrue(alias_only.style_conflicts.isHidden())

        single = dialog_class(None, self.collection, [model], selection=[conflict])
        self.addCleanup(single.close)
        self.assertIn("1 note has conflicting style tags", single.style_conflicts.text())
        self.assertEqual(single.appearance.preview_label.text(), "Current preview")
        self.assertIn('class="note back note-centered note-inverted note-lime-filled"', self.preview_html.call_args.args[0])
        self.assertEqual(single.appearance.selected_appearance(), {
            "palette": "lime", "finish": "filled", "centered": True,
        })
        single.appearance.palette.setCurrentIndex(single.appearance.palette.findData("blue"))
        self.assertEqual(single.appearance.preview_label.text(), "Preview after applying")
        self.assertIn('class="note back note-blue-filled note-centered"', self.preview_html.call_args.args[0])
        single.apply_style()
        self.assertEqual(set(self.collection.get_note(conflict.id).tags), {
            "Material::note-blue-filled", "Material::note-centered", "study",
        })

    def test_apply_style_targets_only_the_selected_dynamic_note_type_and_deck(self):
        app = QApplication.instance() or QApplication([])
        create = self.addon["create_note_type"]
        for name, mode in (("Dynamic", "tags"), ("Other dynamic", "tags"), ("Fixed", "fixed")):
            create(self.models, "basic", name, style_application=mode)

        mixed_deck = self.collection.decks.id("Mixed")
        other_deck = self.collection.decks.id("Other")
        original_tags = ["Material::note-pink-outlined", "subject::science"]

        def add_note(note_type, deck_id, tags=original_tags):
            note = self.collection.new_note(self.models.by_name(note_type))
            note["Front"], note["Back"] = "Question", "Answer"
            note.tags = tags.copy()
            self.collection.add_note(note, deck_id)
            return note.id

        target = add_note("Dynamic", mixed_deck, [*original_tags, "note-pink-outlined"])
        centered = add_note("Dynamic", mixed_deck, ["note-centered", "subject::science"])
        outside_scope = (
            add_note("Other dynamic", mixed_deck),
            add_note("Fixed", mixed_deck),
            add_note("Dynamic", other_deck),
        )
        original_model = self.models.by_name("Dynamic").copy()
        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.addCleanup(app.processEvents)
        self.addCleanup(dialog.close)
        dialog.show()
        app.processEvents()
        self.assertTrue(dialog.apply_style_button.isVisible())
        dialog.note_types.setCurrentRow(1)
        self.assertTrue(dialog.apply_style_button.isEnabled())

        def choose_style(bulk_dialog):
            def current_styles():
                styles = bulk_dialog.current_styles
                return [styles.item(index).text() for index in range(styles.count())]

            note_type = bulk_dialog.note_type
            self.assertEqual([note_type.itemText(index) for index in range(note_type.count())], ["Dynamic", "Other dynamic"])
            self.assertEqual(note_type.currentText(), "Dynamic")
            self.assertEqual(current_styles(), ["Default · Base (1)", "Pink · Outlined (2)", "Centered (1)"])
            bulk_dialog.scope.setCurrentIndex(bulk_dialog.scope.findData(other_deck))
            note_type.setCurrentIndex(note_type.findText("Other dynamic"))
            self.assertEqual(bulk_dialog.scope.findData(other_deck), -1)
            self.assertFalse(bulk_dialog.apply_button.isEnabled())
            bulk_dialog.scope.setCurrentIndex(bulk_dialog.scope.findData(mixed_deck))
            self.assertEqual(current_styles(), ["Pink · Outlined (1)"])
            note_type.setCurrentIndex(note_type.findText("Dynamic"))
            self.assertEqual(bulk_dialog.scope.currentData(), mixed_deck)
            self.assertEqual(bulk_dialog.note_count.text(), "2")
            self.assertEqual(current_styles(), ["Default · Base (1)", "Pink · Outlined (1)", "Centered (1)"])
            self.assertEqual(bulk_dialog.appearance.finish.currentData(), "outlined")
            palette = bulk_dialog.appearance.palette
            palette.setCurrentIndex(palette.findData("blue"))
            finish = bulk_dialog.appearance.finish
            finish.setCurrentIndex(finish.findData("base"))
            return True

        bulk_dialog_class = self.addon["BulkStyleDialog"]
        main_window = Mock()
        with (
            patch.object(bulk_dialog_class, "exec", choose_style),
            patch.dict(dialog.apply_style_to_notes.__globals__, {"showInfo": Mock(), "mw": main_window}),
        ):
            dialog.apply_style_button.click()
        main_window.reset.assert_called_once()

        for note_id in (target, centered):
            self.assertEqual(
                set(self.collection.get_note(note_id).tags), {"Material::note-blue-base", "subject::science"},
            )
        for note_id in outside_scope:
            self.assertEqual(set(self.collection.get_note(note_id).tags), set(original_tags))
        self.assertEqual(self.models.by_name("Dynamic"), original_model)

    def test_browser_actions_edit_only_compatible_selected_notes(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        browser = QWidget()
        browser.col = self.collection
        create = self.addon["create_note_type"]
        create(
            self.models, "basic", "Dynamic", style_application="tags",
            appearance={"palette": "flag-uk", "finish": "base"},
        )
        create(self.models, "basic", "Fixed")
        create(self.models, "multiple-choice", "Quiz")

        def add_note(name, tags):
            note = self.collection.new_note(self.models.by_name(name))
            for field in note.keys():
                note[field] = field
            if name == "Dynamic":
                note["Front"] = "<b>Arts &amp; sciences</b>"
            note.tags = tags
            self.collection.add_note(note, 1)
            return note.id

        style_tags = ["note-pink-outlined", "subject::science"]
        choice_tags = ["Material::note-layout-2", "note-sound-feedback-2", "subject::science"]
        dynamic = add_note("Dynamic", style_tags)
        fixed = add_note("Fixed", style_tags)
        quiz = add_note("Quiz", choice_tags)
        unselected = add_note("Quiz", choice_tags)
        populate_menu = self.addon["add_browser_material_actions"]
        browser.selected_notes = lambda: [fixed]
        menu = QMenu(browser)
        populate_menu(browser, menu)
        self.assertEqual(menu.actions(), [])

        browser.selected_notes = lambda: [dynamic, fixed, quiz, quiz]
        populate_menu(browser, menu)
        actions = [action for action in menu.actions() if not action.isSeparator()]
        self.assertEqual([action.text() for action in actions], [
            "Apply Material style…", "Study mode", "Edit Multiple Choice settings…", "Suggest layouts…",
        ])
        visible_actions = menu.actions()
        self.assertTrue(any(
            visible_actions[index].isSeparator() and visible_actions[index + 1].text() == "Study mode"
            for index in range(len(visible_actions) - 1)
        ))

        def choose_style(dialog):
            self.assertEqual(dialog.note_count.text(), "1")
            self.assertIn('<div class="body">Front</div>', self.preview_html.call_args.args[0])
            self.assertNotIn("Arts", self.preview_html.call_args.args[0])
            self.assertEqual(dialog.appearance.selected_appearance(), {
                "palette": "pink", "finish": "outlined", "centered": False,
            })
            palette = dialog.appearance.palette
            palette.setCurrentIndex(palette.findData("blue"))
            finish = dialog.appearance.finish
            finish.setCurrentIndex(finish.findData("base"))
            return True

        def choose_tags(dialog):
            self.assertFalse(dialog.apply_button.isEnabled())
            recall = dialog.settings["note-recall-mode"]
            layout = dialog.settings["note-layout"]
            shuffle = dialog.settings["note-shuffle-options"]
            self.assertEqual(recall.currentText(), "Note type default")
            self.assertEqual(dialog.default_labels["note-recall-mode"].text(), "MCQs")
            self.assertEqual(layout.currentText(), "2 columns")
            self.assertEqual(dialog.default_labels["note-layout"].text(), "1 column")
            self.assertEqual(shuffle.currentText(), "Note type default")
            mixed = self.addon["MultipleChoiceTagsDialog"](browser, [
                self.collection.get_note(quiz), default_note,
            ], 0)
            self.assertEqual(mixed.settings["note-layout"].currentText(), "Keep each note’s current setting")
            self.assertEqual(mixed.default_labels["note-layout"].text(), "Varies by note type")
            self.assertEqual(mixed.settings["note-shuffle-options"].currentText(), "Note type default")
            self.assertEqual(mixed.selected_settings(), {})
            self.assertTrue(mixed.edit_defaults_button.isHidden())
            layout.setCurrentIndex(layout.findData(""))
            self.assertFalse(dialog.edit_defaults_button.isHidden())
            dialog.edit_defaults_button.click()
            self.assertEqual(dialog.default_labels["note-layout"].text(), "2 columns")
            self.assertEqual(dialog.selected_settings(), {"note-layout": ""})
            shuffle.setCurrentIndex(shuffle.findData("2"))
            recall.setCurrentIndex(recall.findData("2"))
            self.assertTrue(dialog.apply_button.isEnabled())
            return True

        def collection_op(parent, operation):
            return Mock(run_in_background=lambda: operation(self.collection))

        def edit_defaults(dialog):
            controls = dialog.multiple_choice_controls
            self.assertEqual(controls.parent().parent().currentWidget(), controls)
            dialog.option_layout_default.setCurrentIndex(dialog.option_layout_default.findData(2))
            dialog.save()
            return dialog.result()

        create(self.models, "multiple-choice", "Two columns", option_layout_default=2)
        default_note = self.collection.get_note(add_note("Two columns", []))
        main_window = Mock()
        with (
            patch.object(self.addon["BulkStyleDialog"], "exec", choose_style),
            patch.object(self.addon["MultipleChoiceTagsDialog"], "exec", choose_tags),
            patch.object(self.addon["EditNoteTypeDialog"], "exec", edit_defaults),
            patch.dict(populate_menu.__globals__, {"CollectionOp": collection_op, "mw": main_window}),
        ):
            for label in ("Apply Material style…", "Edit Multiple Choice settings…"):
                next(action for action in actions if action.text() == label).trigger()
        main_window.reset.assert_called_once()

        self.assertEqual(set(self.collection.get_note(dynamic).tags), {"Material::note-blue-base", "subject::science"})
        self.assertEqual(set(self.collection.get_note(fixed).tags), set(style_tags))
        self.assertEqual(set(self.collection.get_note(quiz).tags), {
            "Material::note-shuffle-options-2", "Material::note-recall-mode-2",
            "note-sound-feedback-2", "subject::science",
        })
        self.assertEqual(set(self.collection.get_note(unselected).tags), set(choice_tags))

    def test_recall_mode_bulk_tags_keep_all_choices_deduplicate_and_undo(self):
        edit = self.addon["edit_recall_mode_tags"]
        self.assertEqual(edit(["x", "Material::note-recall-mode-0"], "recall"), ["x", "note-recall-mode-2"])
        self.assertEqual(edit(["x", "note-recall-mode-2"], "mcqs"), ["x", "note-recall-mode-1"])
        self.assertEqual(edit([
            "x", "note-recall-mode-0", "Material::note-recall-mode-1", "note-recall-mode-2",
        ], "reset"), ["x"])

        self.addon["create_note_type"](self.models, "multiple-choice", "Recall bulk")
        model = self.models.by_name("Recall bulk")
        note = self.collection.new_note(model)
        for field in note.keys():
            note[field] = field
        note.tags = ["keep", "Material::note-recall-mode-0"]
        self.collection.add_note(note, 1)
        note_id = note.id
        before = list(note.tags)
        updated = self.addon["update_recall_mode_tags"](self.collection, [note_id, note_id], "recall")
        self.assertEqual(updated, 1)
        self.assertEqual(self.collection.get_note(note_id).tags, ["keep", "note-recall-mode-2"])
        self.collection.undo()
        self.assertEqual(self.collection.get_note(note_id).tags, before)

    def test_recall_submenu_only_appears_for_compatible_notes(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        self.addon["create_note_type"](self.models, "multiple-choice", "Recall menu")
        self.addon["create_note_type"](self.models, "basic", "Recall basic")
        ids = []
        for name in ("Recall menu", "Recall basic"):
            note = self.collection.new_note(self.models.by_name(name))
            for field in note.keys():
                note[field] = field
            self.collection.add_note(note, 1)
            ids.append(note.id)
        browser = QWidget()
        browser.col = self.collection
        browser.selected_notes = lambda: [ids[1]]
        menu = QMenu(browser)
        self.addon["add_browser_material_actions"](browser, menu)
        self.assertEqual(menu.actions(), [])
        browser.selected_notes = lambda: [ids[0]]
        self.addon["add_browser_material_actions"](browser, menu)
        action = next(item for item in menu.actions() if item.menu())
        self.assertEqual(action.text(), "Study mode")
        self.assertEqual([item.text() for item in action.menu().actions()], [
            "MCQs", "Recall", "Reset to note type default",
        ])
        ask = Mock()
        with patch.dict(self.addon["apply_recall_mode_bulk"].__globals__, {"askUser": ask, "tooltip": Mock()}):
            action.menu().actions()[1].trigger()
        ask.assert_not_called()
        self.assertIn("note-recall-mode-2", self.collection.get_note(ids[0]).tags)

    def test_deck_recall_indicators_follow_effective_note_modes(self):
        create = self.addon["create_note_type"]
        create(self.models, "multiple-choice", "Recall default", recall_mode=True)
        create(self.models, "multiple-choice", "MCQs default")
        create(self.models, "basic", "Other notes")
        decks = self.collection.decks
        parent = decks.id("Parent")
        child = decks.id("Parent::Child")
        other = decks.id("Other")

        def add_note(model_name, deck_id, tags=()):
            note = self.collection.new_note(self.models.by_name(model_name))
            for field in note.keys():
                note[field] = field
            note.tags = list(tags)
            self.collection.add_note(note, deck_id)
            return note.id

        add_note("Recall default", child)
        add_note("MCQs default", child, ["Material::note-recall-mode-2"])
        overridden = add_note("Recall default", parent, ["note-recall-mode-1"])
        add_note("Other notes", parent, ["note-recall-mode-2"])
        add_note("MCQs default", other, ["note-recall-mode-1", "note-recall-mode-2"])

        counts = self.addon["deck_recall_counts"]
        self.assertEqual(counts(self.collection), {parent: (2, 3), child: (2, 2)})
        parent_node = Mock(deck_id=parent, collapsed=False, children=[Mock(children=[])])
        deck_browser = Mock(mw=Mock(col=self.collection))
        deck_browser._render_data.tree.children = [parent_node]
        links = "".join(f'<a onclick="return pycmd(\'open:{deck_id}\')">Deck</a>' for deck_id in (parent, child, other))
        render = self.addon["render_deck_recall_indicators"]
        expanded = Mock(tree=links, stats="")
        render(deck_browser, expanded)
        self.assertEqual(expanded.tree.count('class="mfc-deck-recall'), 1)
        self.assertIn('title="Recall · 2 of 2 compatible notes"', expanded.tree)
        self.assertTrue(expanded.tree.endswith(f'<a onclick="return pycmd(\'open:{other}\')">Deck</a>'))

        parent_node.collapsed = True
        collapsed = Mock(tree=links, stats="")
        render(deck_browser, collapsed)
        self.assertIn('title="Partial recall · 2 of 3 compatible notes"', collapsed.tree)

        self.addon["update_recall_mode_tags"](self.collection, [overridden], "reset")
        self.assertEqual(counts(self.collection), {parent: (3, 3), child: (2, 2)})

    def test_deck_recall_menu_confirms_parent_changes_only(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        self.addon["create_note_type"](self.models, "multiple-choice", "Deck recall")
        model = self.models.by_name("Deck recall")
        decks = self.collection.decks
        parent = decks.id("Parent")
        child = decks.id("Parent::Child")
        similar = decks.id("Parent elsewhere")

        def add_note(deck_id):
            note = self.collection.new_note(model)
            for field in note.keys():
                note[field] = field
            self.collection.add_note(note, deck_id)
            return note.id

        child_note = add_note(child)
        similar_note = add_note(similar)
        ask = Mock(side_effect=[False, True])
        add_menu = self.addon["add_deck_browser_recall_mode_action"]
        with patch.dict(add_menu.__globals__, {
            "askUser": ask, "tooltip": Mock(), "mw": Mock(col=self.collection),
        }):
            parent_menu = QMenu()
            add_menu(parent_menu, parent)
            parent_modes = next(action.menu() for action in parent_menu.actions() if action.menu())
            parent_modes.actions()[1].trigger()
            self.assertEqual(self.collection.get_note(child_note).tags, [])
            parent_modes.actions()[1].trigger()
            self.assertEqual(self.collection.get_note(child_note).tags, ["note-recall-mode-2"])
            self.assertEqual(self.collection.get_note(similar_note).tags, [])
            self.assertEqual(ask.call_count, 2)
            message = ask.call_args.args[0]
            self.assertIn("1 compatible Multiple Choice notes", message)
            self.assertIn("this deck and its subdecks", message)

            ask.reset_mock()
            child_menu = QMenu()
            add_menu(child_menu, child)
            child_modes = next(action.menu() for action in child_menu.actions() if action.menu())
            child_modes.actions()[2].trigger()
            ask.assert_not_called()
            self.assertEqual(self.collection.get_note(child_note).tags, [])

    def test_layout_suggestions_for_image_options(self):
        self.addon["create_note_type"](self.models, "multiple-choice", "Image quiz")
        model = self.models.by_name("Image quiz")
        remote = '<img src="https://example.com/sign.png" alt="Road sign">'
        local = "<div><img src='sign.png'></div>"
        for options, expected in (
            ([remote, local, remote, local], 2),
            ([remote, local], 2),
            ([remote, "London"], 1),
            ([remote + "<br>Road sign", local], 1),
            ([remote + local, local], 1),
            ([remote + "[sound:sign.mp3]", local], 1),
            (["Yes", "No"], 3),
        ):
            with self.subTest(options=options):
                note = self.collection.new_note(model)
                note["Question"] = "Road signs?" + remote
                note["Correct Answers"] = "A"
                for letter, value in zip("ABCD", options):
                    note[f"Option {letter}"] = value
                self.collection.add_note(note, 1)
                [(_, suggestion)] = self.addon["scan_layout_suggestions"](self.collection, [note.id])
                self.assertEqual(suggestion.layout, expected)

    def test_suggested_option_sizes_preserve_existing_layouts_and_tags(self):
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz")
        self.addon["create_note_type"](self.models, "multiple-choice", "Columns quiz", option_layout_default=2)
        scan = self.addon["scan_layout_suggestions"]
        for options, tags, model_name, expected in (
            (["<b>90</b>", "60", "108", "129"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["1908", "1918", "1988", "1928"], ["note-layout-02"], "Quiz", {"note-option-size": "3"}),
            (["0.8%", "0.5%", "4.8%", "1.5%"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["0,8&nbsp;%", "12%", "100 %"], [], "Columns quiz", {"note-option-size": "3"}),
            (["5.4%", "12%", "0,25 %"], [], "Columns quiz", {"note-option-size": "2"}),
            (["5.4", "1,75", "0.125"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["5.4", "12", "0.125"], [], "Quiz", {"note-layout": "2"}),
            (["SOS", "FMI", "FBI"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["A", "B", "C", "D"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["x", "y", "z"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["AaA", "BBB", "Ccc"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["a", "Bb", "ccc", "Dddd"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["AaA", "BBB", "Ccccc"], [], "Quiz", {"note-layout": "2"}),
            (["A", "B", "1"], [], "Quiz", {"note-layout": "2"}),
            (["1/2", "3⁄4", "⅔"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["1/2", "7/12", "⅔"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["1/2", "3/0", "1/8"], [], "Quiz", {"note-layout": "2"}),
            (["£5", "£12.50", "£8,25"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["5&nbsp;€", "10,50€", "15€"], [], "Columns quiz", {"note-option-size": "2"}),
            (["$5", "$10", "$20"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["5&nbsp;€", "10 €", "15€"], [], "Quiz", {"note-layout": "2", "note-option-size": "3"}),
            (["$5", "$10", "$100"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["¥500", "¥750", "¥1000"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["£5", "$10", "£20"], [], "Quiz", {"note-layout": "2"}),
            (["£100.50", "£10", "£20"], [], "Quiz", {"note-layout": "2"}),
            (["9:30", "14:45", "00:05"], [], "Quiz", {"note-layout": "2", "note-option-size": "2"}),
            (["9:30", "14:60", "24:00"], [], "Quiz", {"note-layout": "2"}),
            (["9:30", "1/2", "3/4"], [], "Quiz", {"note-layout": "2"}),
            (["5%", "1908", "FBI"], [], "Quiz", {"note-layout": "2"}),
            (["1", "2"], [], "Quiz", {"note-layout": "3"}),
            (["1", "2"], [], "Columns quiz", {"note-option-size": "3"}),
            (["1", "2", "3"], ["note-layout-1"], "Quiz", None),
            (["1", "2", "3"], ["note-layout-2", "note-option-size-2"], "Quiz", None),
            (["1", "2", "3"], ["note-option-size-1"], "Quiz", {"note-layout": "2"}),
        ):
            with self.subTest(options=options, tags=tags, model=model_name):
                note = self.collection.new_note(self.models.by_name(model_name))
                note["Question"] = "Choose an option"
                note["Correct Answers"] = "A"
                for letter, value in zip("ABCD", options):
                    note[f"Option {letter}"] = value
                note.tags = tags + ["subject::quiz"]
                self.collection.add_note(note, 1)
                suggestions = list(scan(self.collection, [note.id]))
                if expected is None:
                    self.assertFalse(suggestions)
                    continue
                [(_, suggestion)] = suggestions
                self.assertEqual(suggestion.tag_updates(), expected)
                self.addon["apply_layout_suggestions"](self.collection, {note.id: expected})
                self.assertEqual(
                    set(self.collection.get_note(note.id).tags),
                    {*tags, "subject::quiz", *(f"Material::{key}-{value}" for key, value in expected.items())},
                )

    def test_browser_layout_suggestions_apply_checked_notes_as_one_undo(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        browser = QWidget()
        browser.col = self.collection
        browser.editor = Mock()
        browser.editor.call_after_note_saved.side_effect = lambda callback: callback()
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz")
        model = self.models.by_name("Quiz")

        def add_note(question, options, key="A", tags=(), note_type=model):
            note = self.collection.new_note(note_type)
            note["Question"] = question
            for letter, value in zip("ABCD", options):
                note[f"Option {letter}"] = value
            note["Correct Answers"] = key
            note.tags = list(tags)
            self.collection.add_note(note, 1)
            return note.id

        binary = add_note("Binary setup", ["Yes", "No", "<br>"], "<b>02</b>", ["subject::science"])
        columns = add_note("Short options", ["<b>Tower of London</b>", "A &amp; B", "Reformation", "Up in a tree"])
        unchecked = add_note("Uncheck this", ["Yes", "No"], "A B")
        changed = add_note("Changed during review", ["Yes", "No"])
        other_language = add_note("Japanese options", ["はい", "いいえ"])
        long_binary = add_note("Long binary options", [
            "Solicitors’ charges are usually based on how much time they spend on a case",
            "Solicitors’ charges are based on the value of the case",
        ])
        long_columns = [
            add_note("Big Ben", ["Buckingham Palace", "The Houses of the Parliament", "Trafalgar Square"]),
            add_note("Jury", ["Randomly from the electoral register", "At a polling station", "By a judge"]),
            add_note("Voter registration", ["A voter registration form", "A passport", "A letter"]),
            add_note("Over 15 characters", ["Westminster Hall", "Big Ben", "Hyde Park"]),
            add_note("Over four words", ["In or out of it", "In a car", "At home"]),
            add_note("Over 11 characters in one word", ["Independence", "Reform", "Change"]),
            add_note("18th-century movement", ["Reformation", "Awakening", "Revolution", "Enlightenment"]),
            add_note("Halloween date", ["11 November", "31 October", "11 October", "5 November"], "B"),
            add_note("Over nine characters with a standalone number", ["31 October", "1 May", "2 June"]),
        ]
        medium_pair = add_note("Too long for Binary", ["Hampton Court", "London Bridge"])
        long_word = add_note("Long word", ["x" * 25 + " and words", "Short", "Short"])
        three_lines = add_note("Three lines", ["x" * 16 + " " + "y" * 16 + " " + "z" * 13, "Short", "Short"])
        explicit_layout = add_note("Explicit layout", ["Yes", "No"], tags=["note-layout-01"])
        recall = add_note("Recall", ["Yes", "No"], tags=["Material::note-recall-mode-2"])
        self.addon["create_note_type"](self.models, "multiple-choice", "Recall quiz", recall_mode=True)
        default_recall = add_note(
            "Recall by default", ["Yes", "No"], note_type=self.models.by_name("Recall quiz"),
        )
        self.addon["create_note_type"](self.models, "multiple-choice", "Columns quiz", option_layout_default=2)
        self.addon["create_note_type"](self.models, "multiple-choice", "Binary quiz", option_layout_default=3)
        column_model = self.models.by_name("Columns quiz")
        binary_model = self.models.by_name("Binary quiz")
        list_notes = [
            add_note("Long option", ["A voter registration form", "A passport"], note_type=column_model),
            add_note("Media option", ['<img src="example.png">', "London"], note_type=column_model),
            add_note("Long binary default", ["A voter registration form", "A passport"], note_type=binary_model),
        ]
        existing_columns = add_note("Already in columns", ["20 August", "1 May", "2 June"], note_type=column_model)
        existing_binary = add_note("Already binary", ["Yes", "No"], note_type=binary_model)
        other_list_notes = [long_word, three_lines, long_binary, *long_columns]
        invalid_key = add_note("Invalid answer", ["Yes", "No"], "A C")
        blank_option = add_note("Blank option", ["Yes", "<br>", "London"])
        outside_selection = add_note("Outside selection", ["Yes", "No"])
        browser.selected_notes = lambda: [
            binary, columns, unchecked, changed, long_word, three_lines, explicit_layout, recall, invalid_key, blank_option,
            default_recall, other_language, long_binary, *long_columns, medium_pair, binary,
            *list_notes, existing_columns, existing_binary,
        ]
        menu = QMenu(browser)
        populate_menu = self.addon["add_browser_material_actions"]
        populate_menu(browser, menu)

        def choose_layouts(dialog):
            self.assertFalse(dialog.selected_settings())
            self.assertFalse(dialog.apply_button.isEnabled())
            self.assertEqual({suggestion.note_id: suggestion.layout for _, suggestion in dialog.rows}, {
                binary: 3, columns: 2, unchecked: 2, changed: 3, recall: 3, default_recall: 3,
                other_language: 3, medium_pair: 2, existing_columns: 2, existing_binary: 3,
                **dict.fromkeys(list_notes + other_list_notes, 1),
            })
            checkboxes = {suggestion.note_id: checkbox for checkbox, suggestion in dialog.rows}
            tree = dialog.findChild(QTreeWidget)
            self.assertEqual(tree.headerItem().text(3), "Note type default")
            columns_group = tree.topLevelItem(1)
            defaults = {
                columns_group.child(index).text(1): columns_group.child(index).text(3)
                for index in range(columns_group.childCount())
            }
            self.assertEqual(defaults["Short options"], "1 column")
            self.assertEqual(defaults["Already in columns"], "2 columns")
            self.assertEqual(set(dialog.group_buttons), {1, 2, 3})
            for button, group_checkbox, _ in dialog.group_buttons.values():
                self.assertEqual(group_checkbox.checkState(), Qt.CheckState.Unchecked)
                button.click()
            dialog.group_buttons[1][0].click()
            for note_id in list_notes:
                checkboxes[note_id].click()
            checkboxes[unchecked].click()
            app.processEvents()
            self.assertNotIn(unchecked, dialog.selected_settings())
            two_columns, group_checkbox, _ = dialog.group_buttons[2]
            self.assertEqual(group_checkbox.checkState(), Qt.CheckState.PartiallyChecked)
            self.assertEqual(two_columns.text(), "Select all: 2 columns (4)")
            group_checkbox.click()
            app.processEvents()
            self.assertIn(unchecked, dialog.selected_settings())
            self.assertEqual(two_columns.text(), "Clear: 2 columns (4)")
            self.assertEqual(group_checkbox.checkState(), Qt.CheckState.Checked)
            two_columns.click()
            app.processEvents()
            self.assertEqual(group_checkbox.checkState(), Qt.CheckState.Unchecked)
            self.assertEqual(two_columns.text(), "Select all: 2 columns (4)")
            selected_layouts = {
                binary: 3, changed: 3, recall: 3, default_recall: 3, other_language: 3, existing_binary: 3,
                **dict.fromkeys(list_notes, 1),
            }
            self.assertEqual(dialog.selected_settings(), {
                note_id: {"note-layout": str(layout)} for note_id, layout in selected_layouts.items()
            })
            checkboxes[columns].click()
            app.processEvents()
            self.assertEqual(dialog.apply_button.text(), "Apply suggestions (10)")
            note = self.collection.get_note(changed)
            note.add_tag("Material::note-layout-1")
            self.collection.update_note(note)
            return True

        def query_op(*, parent, op, success):
            return Mock(with_progress=lambda _: Mock(run_in_background=lambda: success(op(self.collection))))

        def collection_op(parent, operation):
            return Mock(run_in_background=lambda: operation(self.collection))

        with (
            patch.object(self.addon["LayoutSuggestionsDialog"], "exec", choose_layouts),
            patch.dict(populate_menu.__globals__, {"CollectionOp": collection_op, "QueryOp": query_op}),
        ):
            next(action for action in menu.actions() if action.text() == "Suggest layouts…").trigger()

        browser.editor.call_after_note_saved.assert_called_once()
        self.assertEqual(set(self.collection.get_note(binary).tags), {"Material::note-layout-3", "subject::science"})
        self.assertEqual(self.collection.get_note(columns).tags, ["Material::note-layout-2"])
        self.assertEqual(self.collection.get_note(changed).tags, ["Material::note-layout-1"])
        self.assertEqual(self.collection.get_note(explicit_layout).tags, ["note-layout-01"])
        self.assertEqual(set(self.collection.get_note(recall).tags), {
            "Material::note-layout-3", "Material::note-recall-mode-2",
        })
        self.assertEqual(self.collection.get_note(default_recall).tags, ["Material::note-layout-3"])
        self.assertEqual(self.collection.get_note(other_language).tags, ["Material::note-layout-3"])
        self.assertEqual(self.collection.get_note(existing_binary).tags, ["Material::note-layout-3"])
        for note_id in list_notes:
            self.assertEqual(self.collection.get_note(note_id).tags, ["Material::note-layout-1"])
        for note_id in (
            unchecked, long_word, three_lines, invalid_key, blank_option, outside_selection,
            long_binary, *long_columns, medium_pair, existing_columns,
        ):
            self.assertFalse(self.collection.get_note(note_id).tags)
        self.collection.undo()
        self.assertEqual(self.collection.get_note(binary).tags, ["subject::science"])
        self.assertFalse(self.collection.get_note(columns).tags)
        self.assertEqual(self.collection.get_note(recall).tags, ["Material::note-recall-mode-2"])
        self.assertFalse(self.collection.get_note(default_recall).tags)
        for note_id in list_notes:
            self.assertFalse(self.collection.get_note(note_id).tags)
        self.assertEqual(self.collection.get_note(changed).tags, ["Material::note-layout-1"])

    def test_browser_basic_conversion_preselects_material_in_native_dialog(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        browser = QWidget()
        browser.col = self.collection
        browser.mw = Mock()
        browser.editor = Mock()
        browser.editor.call_after_note_saved.side_effect = lambda callback: callback()
        source = self.models.by_name("Basic (and reversed card)")
        note = self.collection.new_note(source)
        note["Front"], note["Back"] = "Question", "Answer"
        note.tags = ["study"]
        self.collection.add_note(note, 1)
        original_cards = note.cards()
        browser.selected_notes = lambda: [note.id, note.id]

        class NativeDialog:
            def __init__(self, parent, mw, note_ids, model_id):
                self.note_ids = note_ids
                self._setup_ui(model_id)

            def _setup_ui(self, route):
                old_id, target_id = map(int, route.split("/"))
                assert old_id == source["id"]
                target_ids.append(target_id)
                assert self.note_ids == [note.id]

        menu = QMenu(browser)
        target_ids = []
        addon_globals = self.addon["add_browser_material_actions"].__globals__
        with patch.dict(addon_globals, {"ChangeNotetypeDialog": NativeDialog}):
            self.addon["add_browser_material_actions"](browser, menu)
            action = next(action for action in menu.actions() if not action.isSeparator())
            self.assertEqual(action.text(), "Convert to Material…")
            dialog_class = self.addon["ConvertMaterialDialog"]
            with patch.object(dialog_class, "open", lambda dialog: dialog.reject()):
                action.trigger()
                app.processEvents()
            self.assertEqual(target_ids, [])
            with patch.object(dialog_class, "open", lambda dialog: dialog.accept()):
                action.trigger()
                self.assertEqual(target_ids, [])
                app.processEvents()
                action.trigger()
                app.processEvents()

        self.assertEqual(len(target_ids), 2)
        self.assertEqual(target_ids[0], target_ids[1])
        self.assertEqual(self.collection.get_note(note.id).mid, source["id"])
        self.assertEqual([card.id for card in self.collection.get_note(note.id).cards()], [card.id for card in original_cards])
        target = self.models.get(target_ids[0])
        self.assertTrue(target["mfc_managed_by_addon"])
        self.assertEqual(target["mfc_kind"], "basic")
        request = self.models.change_notetype_info(old_notetype_id=source["id"], new_notetype_id=target["id"]).input
        self.assertEqual(list(request.new_templates), [0, 1])
        self.assertEqual(list(request.new_fields), [0, 1])
        request.note_ids.append(note.id)
        self.models.change_notetype_of_notes(request)
        converted = self.collection.get_note(note.id)
        self.assertEqual(converted.fields, ["Question", "Answer"])
        self.assertEqual(converted.tags, ["study"])
        self.assertEqual([card.id for card in converted.cards()], [card.id for card in original_cards])

    def test_custom_conversion_previews_vocabulary_with_media(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        browser = QWidget()
        browser.col = self.collection
        browser.mw = Mock()
        browser.mw.prepare_card_text_for_display.side_effect = lambda html: html
        source = self.models.new("Vocabulary with media")
        for name in ("Word", "Image", "WordSound", "DefinitionPrefix", "Definition"):
            self.models.add_field(source, self.models.new_field(name))
        template = self.models.new_template("Card 1")
        template["qfmt"] = "{{Word}} {{Image}} {{WordSound}}"
        template["afmt"] = "{{FrontSide}}<hr id=answer>{{DefinitionPrefix}} {{Definition}}"
        self.models.add_template(source, template)
        self.models.add(source)
        note = self.collection.new_note(source)
        note.fields = ["hora", '<img src="clock.png">', "[sound:word.mp3]", "(n) fem.", "o’clock"]
        self.collection.add_note(note, 1)
        css = (ROOT / "models" / "styles.css").read_text()
        dialog = self.addon["ConvertMaterialDialog"](browser, source, [note.id], 0, css)
        self.addCleanup(dialog.close)
        self.assertIn('<div class="body">Front</div>', self.preview_html.call_args.args[0])
        self.assertIn('<div class="body">Back</div>', self.preview_html.call_args.args[0])
        self.assertNotIn("hora", self.preview_html.call_args.args[0])

        class PreviewWebView(QWidget):
            stdHtml = Mock()
            cleanup = Mock()
            set_bridge_command = Mock()
            eval = Mock()

            def __init__(self, parent, *, kind):
                super().__init__(parent)

        preview_class = self.addon["MaterialConversionPreview"]

        def check_preview(preview_dialog):
            script = PreviewWebView.eval.call_args.args[0]
            self.assertTrue(script.startswith("_showQuestion("))
            self.assertIn("hora", script)
            self.assertIn("clock.png", script)
            self.assertEqual(preview_dialog.card.question_av_tags()[0].filename, "word.mp3")
            preview_dialog.side.setCurrentIndex(1)
            script = PreviewWebView.eval.call_args.args[0]
            self.assertTrue(script.startswith("_showAnswer("))
            self.assertIn(json.dumps("o’clock")[1:-1], script)
            preview_dialog.reject()

        with (
            patch.dict(preview_class.__init__.__globals__, {"AnkiWebView": PreviewWebView}),
            patch.object(self.addon["theme_manager"], "body_classes_for_card_ord", return_value="card card1"),
            patch.object(preview_class, "open", check_preview),
        ):
            dialog.preview()
        self.assertEqual(self.collection.get_note(note.id).mid, source["id"])

    def test_custom_conversion_preserves_fields_templates_and_card_mapping(self):
        source = self.models.by_name("Basic (optional reversed card)")
        source["css"] = '@import url("_font.css");\n.card { letter-spacing: 1px; }'
        source["tmpls"][0]["afmt"] += "\n<section>{{#Add Reverse}}Optional{{/Add Reverse}}</section>"
        source["tmpls"][0]["bqfmt"] = "<em>{{Front}}</em>"
        self.models.update_dict(source)
        notes = []
        for optional in ("", "yes"):
            note = self.collection.new_note(source)
            note.fields = ["Question", "Answer", optional]
            self.collection.add_note(note, 1)
            notes.append(note)
        card_ids = [[card.id for card in note.cards()] for note in notes]
        self.assertEqual([len(cards) for cards in card_ids], [1, 2])
        self.assertTrue(self.addon["can_convert_to_material"](source))
        self.assertEqual(self.addon["stock_basic_template_count"](self.collection, source), 0)
        basic = self.models.by_name("Basic")
        basic["tmpls"][0]["qfmt"] = "<em>{{Front}}</em>"
        self.assertEqual(self.addon["stock_basic_template_count"](self.collection, basic), 0)

        css = ".note { color: blue; }"
        appearance = {"palette": "blue", "finish": "outlined"}
        styled = self.addon["styled_custom_model"]
        destination = self.addon["material_custom_destination"]
        model = styled(self.models, source, appearance, css)
        self.assertNotIn(source["css"], model["css"])
        self.assertIn("note-blue-outlined", model["tmpls"][0]["qfmt"])
        self.assertIn("<div>{{Back}}</div>", model["tmpls"][0]["afmt"])
        self.assertNotIn("Optional", model["tmpls"][0]["afmt"])
        self.assertIn("<div>{{Front}}</div>", model["tmpls"][0]["bqfmt"])
        self.assertNotIn("<em>", model["tmpls"][0]["bqfmt"])
        preview = notes[1].ephemeral_card(1, custom_note_type=model).render_output()
        self.assertIn("Answer", preview.question_text)
        self.assertIn('id="answer"', preview.answer_text)
        target = destination(self.models, model)
        self.assertEqual(destination(self.models, styled(self.models, source, appearance, css))["id"], target["id"])
        self.assertEqual(target["flds"], source["flds"])
        self.assertIn(target["id"], [model["id"] for model in self.addon["managed_note_types"](self.models)])
        request = self.models.change_notetype_info(old_notetype_id=source["id"], new_notetype_id=target["id"]).input
        self.assertEqual(list(request.new_fields), [0, 1, 2])
        self.assertEqual(list(request.new_templates), [0, 1])
        request.note_ids.extend(note.id for note in notes)
        self.models.change_notetype_of_notes(request)
        for note, expected_cards in zip(notes, card_ids):
            converted = self.collection.get_note(note.id)
            self.assertEqual(converted.fields, note.fields)
            self.assertEqual([card.id for card in converted.cards()], expected_cards)

        target["css"] += "\n.manual { display: block; }"
        target["tmpls"][0]["qfmt"] = target["tmpls"][0]["qfmt"].replace("{{Front}}", "<em>{{Front}}</em>")
        self.models.update_dict(target)
        edit = self.addon["edit_note_type_settings"]
        self.assertEqual(edit(self.models, target, {}, "tags", False, 4, "", "", 1, Mock()), "updated")
        target = self.models.get(target["id"])
        self.assertTrue(self.addon["supports_material_style_tags"](target))
        self.assertIn("<em>{{Front}}</em>", target["tmpls"][0]["qfmt"])
        upgrade = self.addon["prepare_note_type_upgrade"]
        for css_only in (True, False):
            status, upgraded, confirm = upgrade(self.models, target, ".note { color: red; }", css_only=css_only)
            self.assertEqual(status, "updated")
            self.assertFalse(confirm)
            self.assertEqual(upgraded["tmpls"], target["tmpls"])
            self.assertNotIn(source["css"], upgraded["css"])
            self.assertTrue(upgraded["css"].endswith("\n.manual { display: block; }"))

    def test_cloze_conversion_keeps_deletion_groups_and_existing_cards(self):
        source = self.models.by_name("Cloze")
        self.assertTrue(self.addon["can_convert_to_material"](source))
        appearance = {"palette": "teal", "finish": "filled"}
        css = (ROOT / "models" / "styles.css").read_text()
        styled = self.addon["styled_custom_model"]
        destination = self.addon["material_custom_destination"]
        for mode in ("fixed", "tags"):
            with self.subTest(mode=mode):
                note = self.collection.new_note(source)
                note["Text"] = "{{c1::Rome}} is in {{c3::Italy}} and {{c1::Europe}}."
                note["Back Extra"] = "Geography"
                note.tags = ["study"]
                self.collection.add_note(note, 1)
                original_cards = [(card.id, card.ord) for card in note.cards()]
                self.assertEqual([ordinal for _, ordinal in original_cards], [0, 2])

                model = styled(self.models, source, appearance, css, mode)
                self.assertEqual(model["type"], source["type"])
                self.assertIn("{{cloze:Text}}", model["tmpls"][0]["qfmt"])
                self.assertIn("{{cloze:Text}}", model["tmpls"][0]["afmt"])
                self.assertNotIn("{{FrontSide}}", model["tmpls"][0]["afmt"])
                self.assertNotIn(source["css"], model["css"])
                self.assertFalse(self.addon["stylesheet_needs_upgrade"](model, css))
                target = destination(self.models, model)
                self.assertFalse(self.addon["can_convert_to_material"](target))
                request = self.models.change_notetype_info(old_notetype_id=source["id"], new_notetype_id=target["id"]).input
                request.note_ids.append(note.id)
                if mode == "tags":
                    self.addon["convert_notes_with_style_tags"](self.collection, request, appearance)
                else:
                    self.models.change_notetype_of_notes(request)

                converted = self.collection.get_note(note.id)
                self.assertEqual(converted.fields, note.fields)
                self.assertEqual([(card.id, card.ord) for card in converted.cards()], original_cards)
                first, third = converted.cards()
                self.assertEqual(first.question().count('class="cloze"'), 2)
                self.assertIn('data-cloze="Italy" data-ordinal="3"', third.question())
                self.assertIn("Geography", third.answer())
                self.assertIn('data-ordinal="3">Italy</span>', third.answer())
                style = "Material::note-teal-filled" if mode == "tags" else "note-teal-filled"
                self.assertIn(f'class="note front {style}', third.question())

    def test_custom_conversion_detects_fields_by_side_and_keeps_conditions(self):
        source = self.models.by_name("Basic (optional reversed card)")
        template = source["tmpls"][0]
        template["qfmt"] = '<h1>{{Front}}</h1>{{#Add Reverse}}<em>{{text:Back}}</em>{{/Add Reverse}}'
        template["afmt"] = '<script>const value = "{{Front}}";</script><!-- {{Add Reverse}} --><p>{{Back}}</p>'
        model = self.addon["styled_custom_model"](self.models, source, {}, "")
        front = model["tmpls"][0]["qfmt"]
        back = model["tmpls"][0]["afmt"]
        self.assertIn("{{#Add Reverse}}<div>{{text:Back}}</div>{{/Add Reverse}}", front)
        self.assertIn("<div>{{Back}}</div>", back)
        self.assertIn('{{FrontSide}}\n    <hr id="answer">', back)
        self.assertNotIn("{{Front}}", back)
        self.assertNotIn("{{Add Reverse}}", back)

        template["qfmt"] = "<style>.card { color: red; }</style><b>Static prompt</b>"
        with self.assertRaisesRegex(ValueError, "No visible fields"):
            self.addon["styled_custom_model"](self.models, source, {}, "")

    def test_custom_conversion_uses_template_order_for_each_side(self):
        source = self.models.new("Vocabulary")
        for name in ("Front", "Translation", "Def", "Audio", "ExampleSound", "Header", "Example"):
            self.models.add_field(source, self.models.new_field(name))
        template = self.models.new_template("Card 1")
        template["qfmt"] = '<header>{{Header}}</header>{{Front}}<p>{{Def}}</p>{{Audio}}'
        template["afmt"] = '{{FrontSide}}<hr id="answer">{{Example}} {{Translation}} {{ExampleSound}}'
        self.models.add_template(source, template)
        self.models.add(source)

        converted = self.addon["styled_custom_model"](self.models, source, {}, "", "tags")
        card = converted["tmpls"][0]
        self.assertEqual(
            re.findall(r"<div>\{\{(.*?)\}\}</div>", card["qfmt"]),
            ["Header", "Front", "Def", "Audio"],
        )
        self.assertEqual(
            re.findall(r"<div>\{\{(.*?)\}\}</div>", card["afmt"]),
            ["Example", "Translation", "ExampleSound"],
        )
        self.assertEqual(card["afmt"].count("{{FrontSide}}"), 1)
        self.assertEqual(converted["flds"], source["flds"])

    def test_material_conversion_replaces_old_style_tags_only_after_confirmation(self):
        app = QApplication.instance() or QApplication([])
        browser = QWidget()
        browser.col = self.collection
        source = self.models.by_name("Basic")
        source["tmpls"][0]["qfmt"] = '<div class="note front note-blue-base {{Tags}}">{{Front}}</div>'
        source["tmpls"][0]["afmt"] = (
            '<div class="note back {{Tags}}">{{FrontSide}}<hr id="answer"><div class="body">{{Back}}</div></div>'
        )
        source["css"] = (
            r".note.front { background: blue; } .Material\:\:note-blue-base { color: navy; }"
            "\n.note.back > #answer { border-top: 1px solid gray; height: 1px; background: gray; }"
        )
        self.models.update_dict(source)
        note = self.collection.new_note(source)
        note.fields = ["Question", "Answer"]
        old_tags = ["note-blue", "Material::note-blue-base", "study"]
        note.tags = old_tags
        self.collection.add_note(note, 1)
        card_id = note.cards()[0].id
        css = (ROOT / "models" / "styles.css").read_text()
        dialog = self.addon["ConvertMaterialDialog"](browser, source, [note.id], 0, css)
        self.addCleanup(app.processEvents)
        self.addCleanup(dialog.close)
        dialog.resize(360, dialog.sizeHint().height())
        dialog.show()
        app.processEvents()
        self.assertFalse(dialog.appearance.style_application.isHidden())
        self.preview_html.reset_mock()
        dialog.appearance.style_application.setChecked(True)
        app.processEvents()
        appearance = dialog.appearance
        self.preview_html.assert_not_called()
        self.assertLess(appearance.preview.geometry().bottom(), appearance.style_application.geometry().top())
        self.assertLess(appearance.style_application.geometry().bottom(), appearance.tag_controls.geometry().top())
        self.assertTrue(appearance.tag_controls.rect().contains(appearance.style_tags.geometry()))
        self.assertTrue(dialog.rect().contains(appearance.geometry()))
        dialog.appearance.palette.setCurrentIndex(dialog.appearance.palette.findData("flag-france"))
        appearance = dialog.appearance.selected_appearance()
        style_application = dialog.appearance.style_application_value()
        self.assertEqual(style_application, "tags")
        self.assertTrue(self.addon["can_convert_to_material"](source))

        styled = self.addon["styled_custom_model"]
        fixed = styled(self.models, source, appearance, css)
        fixed_html = note.ephemeral_card(custom_note_type=fixed).render_output().question_text
        self.assertTrue(fixed_html.startswith('<div class="note front note-flag-france">'))
        self.assertFalse(self.addon["supports_material_style_tags"](fixed))
        self.assertNotIn(".mfc-custom", fixed["css"])
        fixed_back = note.ephemeral_card(custom_note_type=fixed).render_output().answer_text
        self.assertIn('<div class="note back ', fixed_back)
        self.assertIn('<hr id="answer">', fixed_back)
        self.assertNotIn(source["css"], fixed["css"])

        model = styled(self.models, source, appearance, css, style_application)
        target = self.addon["material_custom_destination"](self.models, model)
        self.assertEqual(set(self.collection.get_note(note.id).tags), set(old_tags))
        request = self.models.change_notetype_info(old_notetype_id=source["id"], new_notetype_id=target["id"]).input
        request.note_ids.append(note.id)
        self.addon["convert_notes_with_style_tags"](self.collection, request, appearance)
        converted = self.collection.get_note(note.id)
        self.assertEqual(converted.mid, target["id"])
        self.assertEqual(set(converted.tags), {"Material::note-flag-france", "study"})
        self.assertEqual(converted.cards()[0].id, card_id)
        self.assertIn('class="note front Material::note-flag-france study"', converted.cards()[0].question())
        self.collection.undo()
        original = self.collection.get_note(note.id)
        self.assertEqual(original.mid, source["id"])
        self.assertEqual(set(original.tags), set(old_tags))

    def test_custom_upgrade_restores_missing_markers_and_keeps_mixed_templates(self):
        source = self.models.by_name("Basic (and reversed card)")
        css = (ROOT / "models" / "styles.css").read_text()
        model = self.addon["styled_custom_model"](self.models, source, {}, css)
        model.pop("mfc_custom_layout")
        model["tmpls"][1]["qfmt"] = '<div class="note front mfc-custom"><div class="body">{{Back}}</div></div>'
        model["tmpls"][0]["qfmt"] = '<div class="note front {{Tags}}">{{Front}}</div>'
        model["tmpls"][0]["afmt"] = '<div class="note back {{Tags}}">{{FrontSide}}<hr id="answer">{{Back}}</div>'
        prepare = self.addon["prepare_note_type_upgrade"]
        needs_upgrade = self.addon["stylesheet_needs_upgrade"]

        for pasted in (css, css + "\n.manual { letter-spacing: 1px; }"):
            with self.subTest(pasted_length=len(pasted)):
                model["css"] = pasted
                self.assertTrue(needs_upgrade(model, css))
                status, updated, confirm = prepare(self.models, model, css, css_only=True)
                self.assertEqual(status, "updated")
                self.assertFalse(confirm)
                self.assertEqual(updated["tmpls"], model["tmpls"])
                self.assertEqual(updated["flds"], model["flds"])
                before, managed, after = self.addon["custom_stylesheet_parts"](updated["css"])
                self.assertIn(":is(.mfc-custom, .note:not(:where(.mfc-custom .note)))", managed)
                self.assertEqual(after, "")
                if pasted == css:
                    self.assertEqual(before, "")
                else:
                    self.assertTrue(before.startswith(pasted))
                    self.assertNotIn("@layer material-notes", managed)
                self.assertFalse(needs_upgrade(updated, css))
                self.assertEqual(prepare(self.models, updated, css, css_only=True)[0], "up to date")

    def test_css_only_and_full_upgrades_can_be_undone(self):
        self.addon["create_note_type"](self.models, "basic", "Quiz", style_application="tags")
        model = self.models.by_name("Quiz")
        css = model["css"]
        model["css"] = "/* Legacy CSS\n * Repo: https://github.com/cdmoro/anki-material-flashcard\n */\n.card {}"
        for key in ("mfc_managed_by_addon", "mfc_original_css_hash", "mfc_template_hash"):
            del model[key]
        model["tmpls"][0]["qfmt"] += "\n<div>Custom front</div>"
        model["tmpls"][0]["afmt"] += "\n<div>Custom back</div>"
        self.models.update_dict(model)
        original = self.models.by_name("Quiz")
        note = self.collection.new_note(original)
        note["Front"], note["Back"], note.tags = "Question", "Answer", ["my-tag"]
        self.collection.add_note(note, 1)

        update = self.addon["update_note_type"]
        self.assertEqual(update(self.models, original, css, lambda _: True, css_only=True), "updated")
        styled = self.models.by_name("Quiz")
        self.assertEqual(styled["css"], css)
        self.assertEqual(styled["tmpls"], original["tmpls"])
        self.assertEqual(styled["flds"], original["flds"])
        self.assertTrue(self.addon["is_legacy_basic"](styled))
        self.assertEqual(update(self.models, styled, css, lambda _: True, css_only=True), "up to date")

        self.assertEqual(update(self.models, styled, css, lambda _: True), "updated")
        upgraded = self.models.by_name("Quiz")
        self.assertNotIn("Custom front", upgraded["tmpls"][0]["qfmt"])
        self.assertNotIn("Custom back", upgraded["tmpls"][0]["afmt"])
        self.assertTrue(upgraded["mfc_managed_by_addon"])
        after = self.collection.get_note(note.id)
        self.assertEqual((after["Front"], after["Back"], after.tags), ("Question", "Answer", ["my-tag"]))

        for expected in (styled, original):
            self.collection.undo()
            restored = self.models.by_name("Quiz")
            for key in ("css", "tmpls", "flds", "mfc_managed_by_addon", "mfc_legacy_basic"):
                self.assertEqual(restored.get(key), expected.get(key))

    def test_manager_counts_notes_and_confirms_deleting_a_used_note_type(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        create = self.addon["create_note_type"]
        create(self.models, "basic", "Empty")
        used = create(self.models, "basic", "Two card directions", generate_reverse=True)
        note = self.collection.new_note(used)
        note.fields = ["Question", "Answer"]
        self.collection.add_note(note, 1)
        self.assertEqual(len(note.cards()), 2)

        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.assertEqual(dialog.note_types.item(0).text(), "Empty [0 notes]")
        self.assertEqual(dialog.note_types.item(1).text(), "Two card directions [1 note]")
        dialog.note_types.setCurrentRow(1)
        operation = Mock()
        operation.success.return_value = operation
        main_window = Mock()
        main_window.confirm_schema_modification.side_effect = [False, True]
        with patch.dict(dialog.remove_selected.__func__.__globals__, {
            "askUser": Mock(side_effect=[False, True, True]),
            "mw": main_window,
            "remove_notetype": Mock(return_value=operation),
        }) as globals_:
            dialog.remove_button.click()
            main_window.confirm_schema_modification.assert_not_called()
            dialog.remove_button.click()
            globals_["remove_notetype"].assert_not_called()
            dialog.remove_button.click()
            globals_["remove_notetype"].assert_called_once_with(parent=dialog, notetype_id=used["id"])
            self.assertIn("1 note and its cards", globals_["askUser"].call_args.args[0])
            self.assertTrue(globals_["askUser"].call_args.kwargs["defaultno"])

        changes = self.models.remove(used["id"])
        operation.success.call_args.args[0](changes)
        operation.run_in_background.assert_called_once()
        self.assertEqual(dialog.note_types.count(), 1)
        self.assertEqual(dialog.selected_model()["name"], "Empty")
        self.assertIsNone(self.models.get(used["id"]))

    def test_upgrade_all_updates_pending_types_and_can_be_undone(self):
        app = QApplication.instance() or QApplication([])
        create = self.addon["create_note_type"]
        for name in ("Old CSS A", "Old CSS B", "Old Template", "Current"):
            create(self.models, "basic", name)
        current = self.models.by_name("Current")
        for name in ("Old CSS A", "Old CSS B"):
            model = self.models.by_name(name)
            model["css"] = ".card {}"
            model.pop("mfc_original_css_hash")
            model["tmpls"][0]["qfmt"] += "\n<div>Custom front</div>"
            self.models.update_dict(model)

        model = self.models.by_name("Old Template")
        original_templates = [template.copy() for template in model["tmpls"]]
        model["tmpls"][0]["afmt"] += "\n<div>Old back</div>"
        model.pop("mfc_template_hash")
        self.models.update_dict(model)

        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.assertFalse(dialog.upgrade_all_button.isHidden())
        globals_ = dialog.upgrade_all.__func__.__globals__
        undo_before = self.collection.undo_status().last_step
        with (
            patch.dict(globals_, {"mw": Mock(), "showInfo": Mock()}),
            patch.object(dialog, "choose_upgrade_mode", side_effect=[None, "css", "full"]) as confirm,
        ):
            dialog.upgrade_all_button.click()
            self.assertEqual(confirm.call_count, 1)
            self.assertEqual(self.collection.undo_status().last_step, undo_before)

            dialog.upgrade_all_button.click()
            self.assertEqual(confirm.call_count, 2)
            for name in ("Old CSS A", "Old CSS B"):
                styled = self.models.by_name(name)
                self.assertEqual(styled["css"], current["css"])
                self.assertIn("Custom front", styled["tmpls"][0]["qfmt"])
            self.assertEqual(self.models.by_name("Old Template"), model)
            self.assertTrue(dialog.upgrade_all_button.isHidden())

            self.collection.undo()
            dialog.refresh()
            for name in ("Old CSS A", "Old CSS B"):
                self.assertEqual(self.models.by_name(name)["css"], ".card {}")
            self.assertFalse(dialog.upgrade_all_button.isHidden())

            dialog.upgrade_all_button.click()
            self.assertEqual(confirm.call_count, 3)
            self.assertTrue(dialog.upgrade_all_button.isHidden())
            self.assertNotIn("Old back", self.models.by_name("Old Template")["tmpls"][0]["afmt"])
            self.assertEqual(self.models.by_name("Current"), current)

        self.collection.undo()
        for name in ("Old CSS A", "Old CSS B"):
            self.assertEqual(self.models.by_name(name)["css"], ".card {}")
        self.assertEqual(self.models.by_name("Old Template"), model)
        self.collection.undo()
        self.assertEqual(self.models.by_name("Old Template")["tmpls"], original_templates)

    def test_upgrade_preferences_preserve_custom_templates_and_skip_bulk_updates(self):
        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.processEvents)
        create = self.addon["create_note_type"]
        original = {}
        for name in ("CSS Quiz", "Full Quiz", "Skipped Quiz"):
            model = create(self.models, "multiple-choice", name)
            self.models.add_field(model, self.models.new_field("Audio"))
            model["tmpls"][0]["afmt"] += "\n<div>{{Audio}}</div>"
            model["css"] = ".card {}"
            model.pop("mfc_original_css_hash")
            model.pop("mfc_template_hash")
            self.models.update_dict(model)
            original[name] = self.models.get(model["id"])

        settings_class = self.addon["EditNoteTypeDialog"]
        confirm_overwrite = Mock(return_value=False)
        for name, preference in (("CSS Quiz", "css"), ("Skipped Quiz", "skip")):
            settings = settings_class(None, self.collection, original[name], confirm_overwrite)
            settings.upgrade_preference.setCurrentIndex(settings.upgrade_preference.findData(preference))
            settings.save()
            saved = self.models.by_name(name)
            self.assertEqual(saved, {**original[name], "mfc_upgrade_preference": preference})
            original[name] = saved
        confirm_overwrite.assert_not_called()

        dialog = self.addon["NoteTypesDialog"](None, self.collection)
        self.assertIn("CSS only", dialog.note_types.item(0).text())
        self.assertIn("Skip upgrades", dialog.note_types.item(2).text())
        with (
            patch.dict(dialog.upgrade_all.__func__.__globals__, {"mw": Mock(), "showInfo": Mock()}),
            patch.object(dialog, "choose_upgrade_mode", side_effect=[None, "full", None, "full"]) as confirm,
        ):
            dialog.note_types.setCurrentRow(0)
            dialog.update_button.click()
            self.assertFalse(confirm.call_args.kwargs["full_available"])
            self.assertEqual(self.models.by_name("CSS Quiz"), original["CSS Quiz"])

            dialog.upgrade_all_button.click()
            self.assertIn("CSS Quiz · CSS only", confirm.call_args.kwargs["details"])
            self.assertNotIn("Skipped Quiz", confirm.call_args.kwargs["details"])
            styled = self.models.by_name("CSS Quiz")
            full = self.models.by_name("Full Quiz")
            self.assertEqual(styled["css"], full["css"])
            self.assertNotEqual(styled["css"], original["CSS Quiz"]["css"])
            self.assertEqual(styled["tmpls"], original["CSS Quiz"]["tmpls"])
            self.assertNotIn("{{Audio}}", full["tmpls"][0]["afmt"])
            self.assertEqual(self.models.by_name("Skipped Quiz"), original["Skipped Quiz"])
            self.assertTrue(dialog.upgrade_all_button.isHidden())

            dialog.note_types.setCurrentRow(2)
            dialog.update_button.click()
            self.assertIn("Skip upgrades", confirm.call_args.args[1])
            self.assertEqual(self.models.by_name("Skipped Quiz"), original["Skipped Quiz"])
            dialog.update_button.click()
            upgraded = self.models.by_name("Skipped Quiz")
            self.assertEqual(upgraded["mfc_upgrade_preference"], "skip")
            self.assertNotIn("{{Audio}}", upgraded["tmpls"][0]["afmt"])

    def test_upgrade_ignores_multiple_choice_template_formatting(self):
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz", option_count=7)
        model = self.models.by_name("Quiz")
        template = model["tmpls"][0]
        template["qfmt"] = re.sub(r"\n(?: {12}\n)+(?=        </ol>)", "\n", template["qfmt"]).rstrip("\n")
        template["afmt"] = template["afmt"].strip()
        model["mfc_template_hash"] = self.addon["content_hash"]("Previous template")
        prepare_upgrade = self.addon["prepare_note_type_upgrade"]
        css = model["css"]

        self.assertEqual(prepare_upgrade(self.models, model, css), ("up to date", None, False))
        status, updated, confirm = prepare_upgrade(self.models, model, css + "\n.card { color: red; }\n")
        self.assertEqual(status, "updated")
        self.assertFalse(confirm)
        self.assertEqual(updated["tmpls"][0], template)

        template["afmt"] = template["afmt"].replace("navigator?.vibrate", "navigator?.customVibrate")
        status, updated, confirm = prepare_upgrade(self.models, model, css)
        self.assertEqual(status, "updated")
        self.assertTrue(confirm)
        self.assertIn("navigator?.vibrate", updated["tmpls"][0]["afmt"])

    def test_upgrade_ignores_a_renamed_css_header_and_keeps_current_custom_template(self):
        self.addon["create_note_type"](self.models, "basic", "Custom Basic")
        model = self.models.byName("Custom Basic")
        packaged_css = model["css"]
        _, separator, rest = packaged_css.partition(" · ")
        model["css"] = "/* Previous add-on name" + separator + rest
        self.addon["record_installed_content"](model, "basic", model["css"], model["tmpls"][0])
        template = model["tmpls"][0]
        template["qfmt"] = template["qfmt"].replace('class="body"', 'class="body flex"')
        self.models.save(model)

        update = self.addon["update_note_type"]
        self.assertEqual(update(self.models, model, packaged_css, lambda _: False), "up to date")
        next_version_css = re.sub(r"( · )\d+\.\d+\.\d+", r"\g<1>99.0.0", packaged_css, count=1)
        self.assertEqual(update(self.models, model, next_version_css, lambda _: False), "up to date")
        new_css = packaged_css + "\n.card { --note-padding: 20px; }"
        self.assertEqual(update(self.models, model, new_css, lambda _: False), "updated")
        installed = self.models.byName("Custom Basic")
        self.assertEqual(installed["css"], new_css)
        self.assertEqual(installed["tmpls"][0]["qfmt"], template["qfmt"])

    def test_tags_can_be_replaced_and_removed_on_the_same_note(self):
        self.addon["create_note_type"](self.models, "basic", "Basic - Tags", style_application="tags")
        note = self.collection.new_note(self.models.byName("Basic - Tags"))
        note["Front"], note["Back"] = "Question", "Answer"
        note.tags = ["note-pink-outlined", "subject::science"]
        self.collection.add_note(note, 1)
        card_id = note.cards()[0].id

        for tag in ("Material::note-blue-filled", None):
            note.tags = ["subject::science", tag] if tag else ["subject::science"]
            self.collection.update_note(note)
            card = self.collection.get_card(card_id)
            for side in (card.question(), card.answer()):
                self.assertNotIn("note-pink-outlined", side.split("</style>")[-1])
                self.assertIn("subject::science", side)
                self.assertEqual("Material::note-blue-filled" in side, tag is not None)
