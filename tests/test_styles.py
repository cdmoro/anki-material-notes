import ast
import re
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from utils.build_css import GUIDE, ROOT, render_card_setup_sources, style_tags, update_guide_catalog

try:
    from anki.collection import Collection
    from aqt.qt import QApplication, QSettings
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
        self.assertIn('if (color.startsWith("pattern-")) return ["ribbon"]', finish_picker)
        pattern_group = re.search(r'<optgroup label="Patterns">([\s\S]*?)</optgroup>', palette_select).group(1)
        self.assertEqual(dict(re.findall(r'<option value="([^"]+)">([^<]+)</option>', pattern_group)), patterns)
        for palette in patterns:
            with self.subTest(pattern=palette):
                self.assertEqual(namespace["available_finishes"](palette), ("ribbon",))
                self.assertEqual({tag for tag in tags if tag.startswith(f"note-{palette}-")}, {f"note-{palette}-ribbon"})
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

    def test_card_setup_sources_are_current(self):
        css = (ROOT / "models" / "styles.css").read_text(encoding="utf-8")
        sources = (ROOT / "src" / "js" / "card-setup-sources.js").read_text(encoding="utf-8")
        self.assertEqual(sources, render_card_setup_sources(css))


@unittest.skipIf(Collection is None, "Anki's Python modules are required")
class AnkiStyleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.addon = runpy.run_path(str(ROOT / "__init__.py"))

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
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz", option_count=4)
        model = self.models.byName("Quiz")
        note = self.collection.new_note(model)
        values = {
            "Question": "Question", "Option A": "First", "Option B": "Second",
            "Option C": "Third", "Option D": "Fourth", "Correct Answers": "A,D",
            "Explanation": "Explanation", "Source": "Source",
        }
        for field, value in values.items():
            note[field] = value
        self.collection.add_note(note, 1)

        def resize(count, **kwargs):
            return self.addon["edit_note_type_settings"](
                self.models, self.models.byName("Quiz"), None, "fixed", False, count,
                "correct-and-errors", "none", 1, lambda _: False, **kwargs,
            )

        self.assertEqual(resize(2, confirm_remove_options=lambda _: False), "skipped")
        self.assertEqual(dict(self.collection.get_note(note.id).items()), values)

        def confirm_removed_fields(fields):
            self.assertEqual(fields, ["Option C", "Option D"])
            return True

        self.assertEqual(resize(2, confirm_remove_options=confirm_removed_fields), "updated")
        expected = {field: value for field, value in values.items() if field not in ("Option C", "Option D")}
        self.assertEqual(dict(self.collection.get_note(note.id).items()), expected)
        model = self.models.byName("Quiz")
        self.assertEqual(model["mfc_option_count"], 2)
        self.assertNotIn("{{Option C}}", model["tmpls"][0]["qfmt"])
        self.assertEqual(resize(3), "updated")
        self.assertEqual(dict(self.collection.get_note(note.id).items()), {**expected, "Option C": ""})
        self.assertEqual([field["name"] for field in self.models.by_name("Quiz")["flds"]], [
            "Question", "Option A", "Option B", "Option C", "Correct Answers", "Explanation", "Source",
        ])

    def test_upgrade_moves_appended_option_without_changing_values(self):
        self.addon["create_note_type"](self.models, "multiple-choice", "Quiz", option_count=7)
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
        self.assertEqual([field["name"] for field in upgraded["flds"]][6:], [
            "Option F", "Option G", "Correct Answers", "Explanation", "Source",
        ])
        self.assertEqual(dict(self.collection.get_note(note.id).items()), values)
        self.assertEqual(update(self.models, upgraded, upgraded["css"], lambda _: False), "up to date")

    def test_anki_appearance_keeps_the_shared_template(self):
        templates = self.addon["template_content"](
            self.addon["NOTE_TYPES"]["multiple-choice"],
            {"palette": "anki"},
            "fixed", option_count=4,
        )
        self.assertIn('class="note front question-card note-anki"', templates["qfmt"])
        self.assertIn('class="note back choice-answer-card note-anki"', templates["afmt"])
        self.assertNotIn('"theme"', templates["qfmt"])
        self.assertIn('type = multiple', templates["qfmt"])
        self.assertIn("Persistence.setItem", templates["qfmt"])
        self.assertIn("correct-answer", templates["afmt"])
        self.assertIn("{{Explanation}}", templates["afmt"])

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
        self.assertIn('validChoice("layout", 2)', model["tmpls"][0]["qfmt"])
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
        self.assertTrue(dialog.option_count_label.isVisible())
        self.assertTrue(dialog.tabs.isTabVisible(1))
        dialog.tabs.setCurrentWidget(dialog.multiple_choice_controls)
        self.assertTrue(dialog.sound_feedback.isVisible())
        dialog.kind.setCurrentIndex(dialog.kind.findData("basic"))
        app.processEvents()
        self.assertFalse(dialog.tabs.isTabVisible(1))
        self.assertIs(dialog.tabs.currentWidget(), appearance)
        self.assertFalse(dialog.option_count_label.isVisible())
        self.assertFalse(dialog.option_count.isVisible())
        self.assertFalse(dialog.multiple_choice_controls.isVisible())
        self.assertFalse(dialog.sound_feedback.isVisible())
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Default Base)")
        self.assertFalse(appearance.tag_controls.isVisible())
        self.assertEqual(appearance.style_tags.text(), "")
        appearance.palette.setCurrentIndex(appearance.palette.findData("inverted"))
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Inverted Base)")
        self.assertEqual(appearance.finish.count(), 4)
        appearance.finish.setCurrentIndex(appearance.finish.findData("ribbon"))
        self.assertEqual(dialog.name.placeholderText(), "Material (Basic - Inverted Ribbon)")
        appearance.centered.setChecked(True)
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
        size = dialog.size()
        palette_position = appearance.palette.pos()

        appearance.style_application.setChecked(True)
        app.processEvents()
        self.assertEqual(dialog.size(), size)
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
