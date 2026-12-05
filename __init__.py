"""Manage Material Notes note types in the active Anki collection."""

import hashlib
import json
import re
from copy import deepcopy
from html import escape
from pathlib import Path

from anki.consts import MODEL_STD
from anki.errors import AnkiError
from aqt import gui_hooks, mw
from aqt.qt import (
    QAction,
    QApplication,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPalette,
    QPushButton,
    QScrollArea,
    QSettings,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTimer,
    Qt,
    QVBoxLayout,
    QWidget,
)
from aqt.utils import askUser, openLink, showInfo

MODEL_DIR = Path(__file__).resolve().parent / "models"
ADDON_VERSION = json.loads((MODEL_DIR.parent / "manifest.json").read_text(encoding="utf-8"))["version"]
ADDON_CONFIG_KEY = "shuffle_answers_by_default"
OPTION_LAYOUT_CONFIG_KEY = "multiple_choice_option_layout_default"
NOTE_TYPES = json.loads((MODEL_DIR / "presets.json").read_text(encoding="utf-8"))
DOCUMENTATION_URL = "https://anki-material-notes.netlify.app/"
GUIDE_URL = "https://github.com/cdmoro/anki-material-notes/blob/main/docs/using-style-tags.md"
MULTIPLE_CHOICE_SETTINGS_URL = (
    "https://github.com/cdmoro/anki-material-notes/blob/main/docs/multiple-choice-settings.md"
)
COLORS = (
    "Inverted", "Blue", "Purple", "Pink", "Teal", "Green",
    "Orange", "Indigo", "Brown", "Lime", "Red",
)
COUNTRIES = (
    ("Argentina", "ar", "argentina"), ("Brazil", "br", "brazil"),
    ("China", "cn", "china"), ("France", "fr", "france"),
    ("Germany", "de", "germany"), ("Greece", "gr", "greece"),
    ("Italy", "it", "italy"), ("Japan", "jp", "japan"),
    ("Mexico", "mx", "mexico"), ("United Kingdom", "gb", "uk"),
    ("USA", "us", "usa"),
)
PATTERNS = {
    "pattern-checkered": "Checkered Flag",
    "pattern-caution": "Caution Stripes",
    "pattern-rainbow": "Rainbow",
    "pattern-olympic": "Olympic Colors",
    "pattern-roulette": "Roulette",
    "pattern-tv-bars": "TV Color Bars",
}
PALETTE_NAMES = {
    "base": "Default",
    "anki": "Anki",
    **{color.lower(): color for color in COLORS},
    **{f"flag-{slug}": country for country, _, slug in COUNTRIES},
    **PATTERNS,
}
FINISHES = {"base": "Base", "filled": "Filled", "outlined": "Outlined", "ribbon": "Ribbon"}
MULTIPLE_CHOICE_KIND = "multiple-choice"
CREATE_NOTE_TYPE_ORDER = (MULTIPLE_CHOICE_KIND, "basic")
MULTIPLE_CHOICE_DEFAULT_COUNT = 4
MULTIPLE_CHOICE_MAX_COUNT = 10
ANSWER_COLORING_CONFIG_KEY = "answer_coloring_by_default"
ANSWER_COLORING_CORRECT_AND_ERRORS = "correct-and-errors"
ANSWER_COLORING_ALL = "all"
ANSWER_COLORING_MISTAKES = "mistakes"
ANSWER_COLORING_LABELS = {
    ANSWER_COLORING_CORRECT_AND_ERRORS: "Correct answers and wrong selections",
    ANSWER_COLORING_ALL: "All correct and incorrect options",
    ANSWER_COLORING_MISTAKES: "Missed correct answers and wrong selections",
}
FEEDBACK_PALETTE_CONFIG_KEY = "multiple_choice_feedback_palette"
FEEDBACK_SYMBOLS_CONFIG_KEY = "multiple_choice_feedback_symbols"
SOUND_FEEDBACK_CONFIG_KEY = "multiple_choice_sound_feedback"
VIBRATION_FEEDBACK_CONFIG_KEY = "multiple_choice_vibration_feedback"
FEEDBACK_SYMBOL_MODES = ("none", "symbols", "emoji")
DEFAULT_FEEDBACK_PALETTE = "green-red"
FEEDBACK_PALETTE_LABELS = {
    "green-red": "Green / red",
    "blue-orange": "Blue / orange",
    "monochrome": "Monochrome",
}
OPTION_LABELS_LETTERS = "letters"
OPTION_LABELS_NUMBERS = "numbers"
OPTION_LABELS_NONE = "none"
OPTION_LABEL_CHOICES = {
    OPTION_LABELS_NONE: "None",
    OPTION_LABELS_LETTERS: "Letters (A, B, C…)",
    OPTION_LABELS_NUMBERS: "Numbers (1, 2, 3…)",
    "arabic-indic": "Arabic-Indic numerals (١، ٢، ٣…)",
    "lower-roman": "Roman numerals (i, ii, iii…)",
    "lower-greek": "Greek letters (α, β, γ…)",
    "georgian": "Georgian numerals (ა, ბ, გ…)",
    "armenian": "Armenian numerals (Ա, Բ, Գ…)",
    "cjk-ideographic": "Chinese numerals (一、二、三…)",
    "hebrew": "Hebrew numerals (א, ב, ג…)",
    "japanese-informal": "Japanese numerals (一、二、三…)",
}
OPTION_LABEL_ALIASES = {
    "upper-alpha": OPTION_LABELS_LETTERS,
    "decimal": OPTION_LABELS_NUMBERS,
}
OPTION_LABELS = set(OPTION_LABEL_CHOICES) | OPTION_LABEL_ALIASES.keys()
MULTIPLE_CHOICE_DEFAULTS_BLOCK = re.compile(
    r"(<template data-mc(?:2)?-defaults>\s*)(.*?)(\s*</template>)", re.DOTALL
)


def read_model_file(path):
    return path.read_text(encoding="utf-8")


def configured_answer_coloring():
    value = QSettings("Material Notes", "Material Notes").value(
        ANSWER_COLORING_CONFIG_KEY, ANSWER_COLORING_CORRECT_AND_ERRORS, type=str
    )
    return value if value in ANSWER_COLORING_LABELS else ANSWER_COLORING_CORRECT_AND_ERRORS


def normalize_feedback_palette(value):
    return value if isinstance(value, str) and value in FEEDBACK_PALETTE_LABELS else DEFAULT_FEEDBACK_PALETTE


def feedback_palette_picker(value):
    picker = QComboBox()
    for palette, label in FEEDBACK_PALETTE_LABELS.items():
        picker.addItem(label, palette)
    picker.setCurrentIndex(picker.findData(normalize_feedback_palette(value)))
    return picker


def option_labels_picker(value=OPTION_LABELS_NONE):
    picker = QComboBox()
    selected = OPTION_LABEL_ALIASES.get(value, value)
    for style, label in OPTION_LABEL_CHOICES.items():
        # Keep the original spelling of an existing template's equivalent default.
        picker.addItem(label, value if style == selected else style)
    picker.setCurrentIndex(max(0, picker.findData(value)))
    picker.setToolTip(
        "Numbers identify fields: 1 = Option A, 2 = Option B, and so on. "
        "Labels stay with each answer when shuffled."
    )
    return picker


def multiple_choice_defaults_group(dialog):
    group = QGroupBox("Multiple Choice defaults", dialog)
    layout = QFormLayout(group)
    layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
    layout.addRow("Shuffle answers", dialog.shuffle_default)
    layout.addRow("Option layout", dialog.option_layout_default)
    layout.addRow("Answer feedback", dialog.answer_coloring)
    layout.addRow("Feedback palette", dialog.feedback_palette)
    layout.addRow("Feedback symbols", dialog.feedback_symbols)
    layout.addRow("Sound feedback", dialog.sound_feedback)
    layout.addRow("Vibration feedback", dialog.vibration_feedback)
    layout.addRow("Option labels", dialog.option_labels)

    help_label = QLabel(
        "Change these defaults in the add-on’s <b>Note settings…</b> or in the front template. "
        "Configuration tags on a note override the defaults for its cards. "
        f'<a href="{MULTIPLE_CHOICE_SETTINGS_URL}">Multiple Choice settings guide ↗</a>'
    )
    help_label.setWordWrap(True)
    help_label.setOpenExternalLinks(True)
    help_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
    layout.addRow(help_label)
    return group


def css_version(css):
    header, end, _ = css.lstrip().partition("*/")
    if not end or not header.startswith("/*"):
        return None

    version = re.search(
        r"(?:^\s*\*\s*Version:[ \t]*|·[ \t]*)"
        r"(\d+\.\d+\.\d+(?:-[\w.-]+)?(?:\+[\w.-]+)?)[ \t]*\r?$",
        header,
        re.MULTILINE,
    )
    return version.group(1) if version else None


def available_finishes(palette):
    if palette == "anki":
        return ("base",)
    if palette == "base":
        return ("base", "filled", "outlined")
    if palette in PATTERNS:
        return ("ribbon",)
    return tuple(FINISHES)


def normalize_appearance(appearance):
    appearance = dict(appearance or {})
    if appearance.get("palette") == "white":
        appearance["palette"] = "inverted"
    if appearance.get("palette", "base") == "base" and appearance.get("finish") == "ribbon":
        appearance["finish"] = "base"
    if appearance.get("palette") in PATTERNS:
        appearance["finish"] = "ribbon"
    return appearance


def appearance_classes(palette="base", finish="base", centered=False):
    if palette == "base" and finish == "ribbon":
        finish = "base"
    if palette in PATTERNS:
        finish = "ribbon"
    classes = []
    if palette == "anki":
        classes.append("note-anki")
    elif palette != "base" or finish != "base":
        suffix = "" if palette.startswith("flag-") and finish == "base" else f"-{finish}"
        classes.append(f"note-{palette}{suffix}")
    if centered:
        classes.append("note-centered")
    return classes


def add_pattern_palettes(picker):
    picker.insertSeparator(picker.count())
    picker.addItem("Patterns")
    picker.model().item(picker.count() - 1).setEnabled(False)
    for palette, label in PATTERNS.items():
        picker.addItem(label, palette)


def note_ids_by_deck(collection, model_id):
    note_ids = {}
    for card_id in collection.find_cards(f"mid:{model_id}"):
        card = collection.get_card(card_id)
        note_ids.setdefault(card.did, set()).add(card.nid)
    return note_ids


def card_counts_by_deck(collection, model_id):
    counts = {}
    for card_id in collection.find_cards(f"mid:{model_id}"):
        card = collection.get_card(card_id)
        counts[card.did] = counts.get(card.did, 0) + 1
    return counts


def style_tag_classes():
    classes = set()
    for palette in PALETTE_NAMES:
        for finish in available_finishes(palette):
            classes.update(appearance_classes(palette, finish))
        if palette.startswith("flag-"):
            classes.add(f"note-{palette}-base")
    return classes


def replace_style_tags(tags, palette, finish, centered=False):
    style_classes = style_tag_classes()
    # Clear the obsolete tag from notes styled before Default dropped Ribbon.
    style_classes.update(("note-base-ribbon", "note-centered"))
    updated = [tag for tag in tags if tag.removeprefix("Material::") not in style_classes]
    updated.extend(f"Material::{name}" for name in appearance_classes(palette, finish, centered))
    return updated


def multiple_choice_option_count(model=None, requested=None, default=MULTIPLE_CHOICE_DEFAULT_COUNT):
    if requested is not None:
        return max(2, min(MULTIPLE_CHOICE_MAX_COUNT, int(requested)))
    if model and model.get("mfc_option_count"):
        return max(2, min(MULTIPLE_CHOICE_MAX_COUNT, int(model["mfc_option_count"])))
    if model:
        option_fields = {
            field["name"] for field in model["flds"]
            if re.fullmatch(r"Option [A-J]", field["name"])
        }
        if option_fields:
            return max(ord(name[-1]) - ord("A") + 1 for name in option_fields)
    return default


def note_type_kind(model):
    kind = model.get("mfc_kind", "basic")
    if kind == "multiple-choice-2":
        return MULTIPLE_CHOICE_KIND
    if kind == MULTIPLE_CHOICE_KIND:
        fields = {field["name"] for field in model["flds"]}
        if "Option A" not in fields and fields.intersection({"Options", "Correct Options"}):
            return "multiple-choice-legacy"
    return kind


def preset_fields(kind, preset=None, option_count=None):
    preset = preset or NOTE_TYPES[kind]
    if kind != MULTIPLE_CHOICE_KIND:
        return list(preset["fields"])
    count = multiple_choice_option_count(
        requested=option_count, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    )
    options = [f"Option {chr(ord('A') + index)}" for index in range(count)]
    return ["Question", *options, "Correct Answers", "Explanation", "Source"]


def group_multiple_choice_fields(model, option_count):
    option_names = preset_fields(MULTIPLE_CHOICE_KIND, option_count=option_count)[1:1 + option_count]
    fields = model["flds"]
    options = {field["name"]: field for field in fields if field["name"] in option_names}
    start = next((index for index, field in enumerate(fields) if field["name"] in options), len(fields))
    ordered = fields[:start] + [options[name] for name in option_names if name in options]
    ordered.extend(field for field in fields[start:] if field["name"] not in options)
    if ordered == fields:
        return False
    # Keep each field's original ordinal so Anki moves its values when saving.
    model["flds"] = ordered
    return True


def template_content(
    preset, appearance=None, style_application="fixed", shuffle_default=False, option_count=None,
    answer_coloring=ANSWER_COLORING_CORRECT_AND_ERRORS,
    option_labels=OPTION_LABELS_NONE, option_layout_default=1,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none", sound_feedback=0, vibration_feedback=0,
):
    classes = [] if style_application == "tags" else appearance_classes(**(appearance or {}))
    if style_application != "fixed":
        classes.append("{{Tags}}")
    replacement = " " + " ".join(classes) if classes else ""
    templates = {
        key: read_model_file(MODEL_DIR / preset[side]).replace(" {{Tags}}", replacement, 1)
        for key, side in (("qfmt", "front"), ("afmt", "back"))
    }
    if preset.get("front") == "multiple-choice/front.html":
        defaults = json.dumps({
            "shuffleOptions": bool(shuffle_default),
            "optionLabels": option_labels,
            "optionLayout": option_layout_default if option_layout_default in (1, 2) else 1,
            "answerFeedback": answer_coloring,
            "feedbackPalette": normalize_feedback_palette(feedback_palette),
            "feedbackSymbols": feedback_symbols if feedback_symbols in FEEDBACK_SYMBOL_MODES else ("symbols" if feedback_symbols is True else "none"),
            "soundFeedback": sound_feedback if sound_feedback in (0, 1) else 0,
            "vibrationFeedback": vibration_feedback if vibration_feedback in (0, 1) else 0,
        }, indent=4).replace("\n", "\n    ")
        templates["qfmt"] = MULTIPLE_CHOICE_DEFAULTS_BLOCK.sub(
            lambda match: match[1] + defaults + match[3], templates["qfmt"], count=1,
        )
        count = multiple_choice_option_count(
            requested=option_count, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
        )
        for letter in "CDEFGHIJ"[max(0, count - 2):]:
            block = re.escape(f"{{{{#Option {letter}}}}}") + ".*?" + re.escape(f"{{{{/Option {letter}}}}}")
            templates["qfmt"] = re.sub(
                block, "", templates["qfmt"], flags=re.DOTALL,
            )
    return templates


def multiple_choice_template_settings(model):
    """Read defaults edited in Anki, falling back to metadata for older templates."""
    if note_type_kind(model) != MULTIPLE_CHOICE_KIND or not model.get("tmpls"):
        return model
    block = MULTIPLE_CHOICE_DEFAULTS_BLOCK.search(model["tmpls"][0]["qfmt"])
    if not block:
        return model

    def reject_non_json_number(value):
        raise ValueError(f"Invalid JSON number: {value}")

    try:
        defaults = json.loads(block[2], parse_constant=reject_non_json_number)
    except ValueError:
        defaults = {}
    if not isinstance(defaults, dict):
        defaults = {}

    settings = model.copy()
    for key, metadata_key, allowed, fallback in (
        ("shuffleOptions", "mfc_shuffle_default", (False, True), False),
        ("optionLabels", "mfc_option_labels", OPTION_LABELS, OPTION_LABELS_NONE),
        ("optionLayout", "mfc_option_layout_default", (1, 2), 1),
        ("answerFeedback", "mfc_answer_coloring", ANSWER_COLORING_LABELS, ANSWER_COLORING_CORRECT_AND_ERRORS),
        ("feedbackPalette", "mfc_feedback_palette", FEEDBACK_PALETTE_LABELS, DEFAULT_FEEDBACK_PALETTE),
        ("feedbackSymbols", "mfc_feedback_symbols", FEEDBACK_SYMBOL_MODES, "none"),
        ("soundFeedback", "mfc_sound_feedback", (0, 1), 0),
        ("vibrationFeedback", "mfc_vibration_feedback", (0, 1), 0),
    ):
        value = defaults.get(key)
        if key == "feedbackSymbols":
            if isinstance(value, bool):
                value = "symbols" if value else "none"
            elif value is None and defaults.get("showFeedbackSymbols") is True:
                value = "symbols"
        if type(value) is float and value.is_integer():
            value = int(value)
        valid = any(type(value) is type(choice) and value == choice for choice in allowed)
        settings[metadata_key] = value if valid else fallback
    return settings


def suggest_note_type_name(models, kind, style_application, palette, finish):
    label = NOTE_TYPES[kind]["label"]
    style = "Tags" if style_application == "tags" else (
        "Anki" if palette == "anki" else f"{PALETTE_NAMES[palette]} {FINISHES[finish]}"
    )
    base_name = f"Material ({label} - {style})"
    name = base_name
    suffix = 2
    while models.byName(name):
        name = f"{base_name} ({suffix})"
        suffix += 1
    return name


def content_hash(*parts):
    return hashlib.sha1("\0".join(parts).encode("utf-8")).hexdigest()


def record_installed_content(model, kind, css, template):
    model["mfc_managed_by_addon"] = True
    model["mfc_kind"] = kind
    model["mfc_original_css_hash"] = content_hash(css)
    model["mfc_template_hash"] = content_hash(template["qfmt"], template["afmt"])


def create_note_type(
    models, kind, name, appearance=None, style_application="fixed", shuffle_default=False,
    option_count=None, answer_coloring=ANSWER_COLORING_CORRECT_AND_ERRORS,
    option_labels=OPTION_LABELS_NONE, option_layout_default=1,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none", sound_feedback=0, vibration_feedback=0,
):
    preset = NOTE_TYPES[kind]
    if answer_coloring not in ANSWER_COLORING_LABELS:
        answer_coloring = ANSWER_COLORING_CORRECT_AND_ERRORS
    if option_labels not in OPTION_LABELS:
        option_labels = OPTION_LABELS_NONE
    model = models.new(name)
    count = multiple_choice_option_count(
        requested=option_count, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    ) if kind == MULTIPLE_CHOICE_KIND else None
    descriptions = preset.get("field_descriptions", {})
    for field_name in preset_fields(kind, preset, count):
        field = models.newField(field_name)
        field["description"] = descriptions.get(field_name, "")
        models.addField(model, field)

    css = read_model_file(MODEL_DIR / "styles.css")
    template = models.newTemplate("Card 1")
    template.update(template_content(
        preset, appearance, style_application, shuffle_default, count, answer_coloring,
        option_labels, option_layout_default,
        feedback_palette=feedback_palette, feedback_symbols=feedback_symbols,
        sound_feedback=sound_feedback,
        vibration_feedback=vibration_feedback,
    ))
    models.addTemplate(model, template)
    model["css"] = css
    model["mfc_style_application"] = style_application
    model["mfc_shuffle_default"] = bool(shuffle_default)
    if count is not None:
        model["mfc_option_count"] = count
        model["mfc_answer_coloring"] = answer_coloring
        model["mfc_feedback_palette"] = normalize_feedback_palette(feedback_palette)
        model["mfc_feedback_symbols"] = feedback_symbols if feedback_symbols in FEEDBACK_SYMBOL_MODES else ("symbols" if feedback_symbols is True else "none")
        model["mfc_sound_feedback"] = sound_feedback if sound_feedback in (0, 1) else 0
        model["mfc_vibration_feedback"] = vibration_feedback if vibration_feedback in (0, 1) else 0
        model["mfc_option_labels"] = option_labels
        model["mfc_option_layout_default"] = option_layout_default if option_layout_default in (1, 2) else 1
    if appearance:
        model["mfc_appearance"] = appearance
    record_installed_content(model, kind, css, template)
    models.add(model)


def is_legacy_basic(model):
    css = model.get("css", "").lstrip()
    header, end, _ = css.partition("*/")
    if not css.startswith("/*") or not end or not re.search(
        r"^\s*\*\s*Repo:[ \t]+https://github\.com/cdmoro/anki-material-flashcard[ \t]*\r?$",
        header, re.MULTILINE,
    ):
        return False
    if model["type"] != MODEL_STD or {field["name"] for field in model["flds"]} != {"Front", "Back"}:
        return False
    if len(model["tmpls"]) != 1:
        return False
    template = model["tmpls"][0]
    front, back = template["qfmt"], template["afmt"]
    return all(token in front for token in ('class="note front', "{{Front}}", "{{Tags}}")) and all(
        token in back for token in ('class="note back', "{{Back}}", "{{FrontSide}}", "{{Tags}}")
    )


def managed_note_types(models):
    return sorted(
        (
            model for model in models.all()
            if model.get("mfc_managed_by_addon") or is_legacy_basic(model)
        ),
        key=lambda model: model["name"].casefold(),
    )


def stylesheet_needs_upgrade(model, latest_css):
    installed_css = model["css"]
    original_hash = model.get("mfc_original_css_hash")
    if installed_css == latest_css or original_hash == content_hash(latest_css):
        return False

    # A renamed add-on can generate a different header for the same CSS release.
    installed_header, _, installed_rules = installed_css.partition("*/")
    latest_header, _, latest_rules = latest_css.partition("*/")
    marker = "Generated from src/styles/ by make build-css."
    version = css_version(latest_css)
    if version and version == css_version(installed_css) and all(
        marker in header for header in (installed_header, latest_header)
    ):
        if installed_rules == latest_rules:
            return False
        return original_hash != content_hash(installed_header + "*/" + latest_rules)
    return True


def prepare_note_type_upgrade(model, css):
    kind = note_type_kind(model)
    if kind not in NOTE_TYPES or model["type"] != MODEL_STD:
        return "incompatible", None, False

    preset = NOTE_TYPES[kind]
    option_count = multiple_choice_option_count(
        model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    ) if kind == MULTIPLE_CHOICE_KIND else None
    required_fields = preset_fields(kind, preset, option_count)
    model_fields = {field["name"] for field in model["flds"]}
    if not model_fields.issuperset(required_fields) or len(model["tmpls"]) != 1:
        return "incompatible", None, False

    # Fill in descriptions for addon-managed fields without replacing text the
    # user may have entered in Anki's field settings.
    descriptions = preset.get("field_descriptions", {})
    updated = deepcopy(model)
    fields_changed = option_count is not None and group_multiple_choice_fields(updated, option_count)
    for field in updated["flds"]:
        description = descriptions.get(field["name"])
        if description and not field.get("description"):
            field["description"] = description
            fields_changed = True

    installed = model["tmpls"][0]
    adopting_legacy = not model.get("mfc_managed_by_addon") and is_legacy_basic(model)
    style_application = "tags" if adopting_legacy else model.get("mfc_style_application", "legacy")
    settings = multiple_choice_template_settings(model)
    answer_coloring = settings.get("mfc_answer_coloring", ANSWER_COLORING_ALL)
    if answer_coloring not in ANSWER_COLORING_LABELS:
        answer_coloring = ANSWER_COLORING_ALL
    option_labels = settings.get("mfc_option_labels", OPTION_LABELS_NONE)
    if option_labels not in OPTION_LABELS:
        option_labels = OPTION_LABELS_NONE
    appearance = normalize_appearance(model.get("mfc_appearance"))
    feedback_palette = normalize_feedback_palette(settings.get("mfc_feedback_palette"))
    feedback_symbols = settings.get("mfc_feedback_symbols", "none")
    sound_feedback = settings.get("mfc_sound_feedback", 0)
    vibration_feedback = settings.get("mfc_vibration_feedback", 0)
    if feedback_symbols is True:
        feedback_symbols = "symbols"
    if feedback_symbols not in FEEDBACK_SYMBOL_MODES:
        feedback_symbols = "none"
    latest = template_content(
        preset, appearance, style_application,
        settings.get("mfc_shuffle_default", False), option_count,
        answer_coloring, option_labels,
        settings.get("mfc_option_layout_default", 1),
        feedback_palette=feedback_palette, feedback_symbols=feedback_symbols,
        sound_feedback=sound_feedback,
        vibration_feedback=vibration_feedback,
    )
    css_changed = adopting_legacy or stylesheet_needs_upgrade(model, css)
    latest_template_hash = content_hash(latest["qfmt"], latest["afmt"])
    template_changed = adopting_legacy or (
        model.get("mfc_template_hash") != latest_template_hash
        and any(installed[key] != value for key, value in latest.items())
    )
    if not css_changed and not template_changed and not adopting_legacy:
        if fields_changed:
            return "updated", updated, False
        return "up to date", None, False

    custom_css = css_changed and model.get("mfc_original_css_hash") != content_hash(model["css"])
    custom_template = template_changed and model.get("mfc_template_hash") != content_hash(
        installed["qfmt"], installed["afmt"]
    )
    if css_changed:
        updated["css"] = css
    if updated["css"] == css:
        updated["mfc_original_css_hash"] = content_hash(css)
    if template_changed:
        updated["tmpls"][0].update(latest)
    if all(updated["tmpls"][0][key] == value for key, value in latest.items()):
        updated["mfc_template_hash"] = latest_template_hash
    if adopting_legacy:
        updated["mfc_style_application"] = style_application
    if style_application == "fixed":
        updated["mfc_appearance"] = appearance
    if option_count is not None:
        updated["mfc_option_count"] = option_count
        updated["mfc_shuffle_default"] = settings.get("mfc_shuffle_default", False)
        updated["mfc_answer_coloring"] = answer_coloring
        updated["mfc_feedback_palette"] = feedback_palette
        updated["mfc_feedback_symbols"] = feedback_symbols
        updated["mfc_sound_feedback"] = sound_feedback
        updated["mfc_vibration_feedback"] = vibration_feedback
        updated["mfc_option_labels"] = option_labels
        option_layout_default = settings.get("mfc_option_layout_default", 1)
        if option_layout_default not in (1, 2):
            option_layout_default = 1
        updated["mfc_option_layout_default"] = option_layout_default
    updated["mfc_managed_by_addon"] = True
    updated["mfc_kind"] = kind
    return "updated", updated, adopting_legacy or custom_css or custom_template


def update_note_type(models, model, css, confirm_overwrite):
    status, upgraded, requires_confirmation = prepare_note_type_upgrade(model, css)
    if requires_confirmation and not confirm_overwrite(model["name"]):
        return "skipped"
    if upgraded is not None:
        models.save(upgraded)
    return status


def edit_note_type_settings(
    models, model, appearance, style_application, shuffle_default, option_count,
    answer_coloring, option_labels, option_layout_default, confirm_overwrite,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none",
    sound_feedback=0, vibration_feedback=0, confirm_remove_options=None,
):
    kind = note_type_kind(model)
    if kind not in NOTE_TYPES or model["type"] != MODEL_STD:
        return "incompatible"

    preset = NOTE_TYPES[kind]
    is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
    if answer_coloring not in ANSWER_COLORING_LABELS:
        answer_coloring = ANSWER_COLORING_ALL
    if option_labels not in OPTION_LABELS:
        option_labels = OPTION_LABELS_NONE
    if option_layout_default not in (1, 2):
        option_layout_default = 1
    feedback_palette = normalize_feedback_palette(feedback_palette)
    if feedback_symbols is True:
        feedback_symbols = "symbols"
    if feedback_symbols not in FEEDBACK_SYMBOL_MODES:
        feedback_symbols = "none"
    if sound_feedback not in (0, 1):
        sound_feedback = 0
    if vibration_feedback not in (0, 1):
        vibration_feedback = 0

    updated = deepcopy(model)
    current_count = multiple_choice_option_count(
        model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    ) if is_multiple_choice else None
    removed_fields = []
    if is_multiple_choice:
        option_count = multiple_choice_option_count(requested=option_count)
        fields_by_name = {field["name"]: field for field in updated["flds"]}
        for index in range(option_count, current_count):
            field = fields_by_name.get(f"Option {chr(ord('A') + index)}")
            if field is not None:
                removed_fields.append(field["name"])
                models.remove_field(updated, field)
        for index in range(current_count, option_count):
            name = f"Option {chr(ord('A') + index)}"
            if name not in fields_by_name:
                models.add_field(updated, models.new_field(name))
        group_multiple_choice_fields(updated, option_count)

    updated["mfc_style_application"] = style_application
    if appearance:
        updated["mfc_appearance"] = normalize_appearance(appearance)
    updated["mfc_shuffle_default"] = bool(shuffle_default)
    if is_multiple_choice:
        updated["mfc_option_count"] = option_count
        updated["mfc_answer_coloring"] = answer_coloring
        updated["mfc_feedback_palette"] = feedback_palette
        updated["mfc_feedback_symbols"] = feedback_symbols
        updated["mfc_sound_feedback"] = sound_feedback
        updated["mfc_vibration_feedback"] = vibration_feedback
        updated["mfc_option_labels"] = option_labels
        updated["mfc_option_layout_default"] = option_layout_default

    latest = template_content(
        {**preset, "kind": kind}, updated.get("mfc_appearance"), style_application,
        shuffle_default, option_count, answer_coloring, option_labels,
        updated.get("mfc_option_layout_default", 1),
        feedback_palette=feedback_palette, feedback_symbols=feedback_symbols,
        sound_feedback=sound_feedback,
        vibration_feedback=vibration_feedback,
    )
    installed = model["tmpls"][0]
    template_changed = any(installed[key] != value for key, value in latest.items())
    custom_template = model.get("mfc_template_hash") != content_hash(
        installed["qfmt"], installed["afmt"]
    )
    css = read_model_file(MODEL_DIR / "styles.css") if is_multiple_choice else model["css"]
    if is_multiple_choice and (feedback_symbols != "none" or feedback_palette != DEFAULT_FEEDBACK_PALETTE):
        if ".mc-show-feedback-symbols" not in css:
            css = read_model_file(MODEL_DIR / "styles.css")
    custom_css = css != model["css"] and model.get("mfc_original_css_hash") != content_hash(model["css"])
    if (custom_css or (template_changed and custom_template)) and not confirm_overwrite(model["name"]):
        return "skipped"
    if removed_fields and (confirm_remove_options is None or not confirm_remove_options(removed_fields)):
        return "skipped"

    updated["css"] = css
    updated["tmpls"][0].update(latest)
    record_installed_content(updated, kind, css, latest)
    models.save(updated)
    return "updated"


class AppearanceControls(QGroupBox):
    def __init__(self, style_application="fixed", appearance=None, *, allow_anki=True, apply_style=None):
        super().__init__("Appearance")
        appearance = normalize_appearance(appearance)
        self.style_application = QCheckBox("Dynamic styles (advanced)")
        self.style_application.setChecked(style_application == "tags")

        self.palette = QComboBox()
        self.palette.addItem(PALETTE_NAMES["base"], "base")
        if allow_anki:
            self.palette.addItem(PALETTE_NAMES["anki"], "anki")
        self.palette.insertSeparator(self.palette.count())
        for color in COLORS:
            self.palette.addItem(color, color.lower())
        self.palette.insertSeparator(self.palette.count())
        for country, code, slug in COUNTRIES:
            flag = "".join(chr(ord(letter) - ord("a") + 0x1F1E6) for letter in code)
            self.palette.addItem(f"{flag}  {country}", f"flag-{slug}")
        add_pattern_palettes(self.palette)
        saved_palette = appearance.get("palette", "base")
        self.legacy_palette = (
            "anki" if not allow_anki and style_application == "fixed" and saved_palette == "anki" else None
        )
        if self.legacy_palette:
            self.palette.setPlaceholderText("Current style (legacy)")
        self.palette.setCurrentIndex(-1 if self.legacy_palette else max(0, self.palette.findData(saved_palette)))

        self.finish = QComboBox()
        self.centered = QCheckBox("Center card content")
        self.centered.setChecked(bool(appearance.get("centered", False)))

        appearance_layout = QFormLayout(self)
        appearance_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        appearance_layout.addRow(self.style_application)
        appearance_layout.addRow("Palette", self.palette)
        appearance_layout.addRow("Finish", self.finish)
        appearance_layout.addRow("", self.centered)

        self.tag_controls = QWidget()
        self.can_apply_style = style_application == "tags"
        tag_layout = QVBoxLayout(self.tag_controls)
        tag_layout.setContentsMargins(0, 0, 0, 0)
        self.tag_help = QLabel()
        self.tag_help.setWordWrap(True)
        tag_layout.addWidget(self.tag_help)

        self.style_tags = QLineEdit()
        self.style_tags.setReadOnly(True)
        self.style_tags.setAccessibleName("Style tags for the selected appearance")
        self.style_tags.setPlaceholderText("Select an appearance to see its style tag")
        self.copy_tag = QPushButton("Copy tags")
        self.copy_tag.setAutoDefault(False)
        self.copy_tag.setMinimumWidth(self.copy_tag.sizeHint().width())
        self.copy_tag.clicked.connect(self.copy_style_tags)
        tags_row = QHBoxLayout()
        tags_row.addWidget(self.style_tags, 1)
        tags_row.addWidget(self.copy_tag)
        tag_layout.addLayout(tags_row)
        if apply_style is not None:
            self.apply_button = QPushButton("Apply style to existing notes…")
            self.apply_button.setAutoDefault(False)
            self.apply_button.clicked.connect(apply_style)
            self.apply_button.setEnabled(style_application == "tags")
            if style_application != "tags":
                self.apply_button.setToolTip("Enable Dynamic styles first.")
            tag_layout.addWidget(self.apply_button, alignment=Qt.AlignmentFlag.AlignLeft)
        else:
            self.apply_button = None

        guide = QLabel(f'<a href="{GUIDE_URL}">📖 How to use style tags ↗</a>')
        guide.setOpenExternalLinks(True)
        guide.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
        tag_layout.addWidget(guide)
        appearance_layout.addRow(self.tag_controls)

        self.style_application.toggled.connect(self.update_style_application)
        self.palette.currentIndexChanged.connect(lambda: self.update_finishes())
        self.finish.currentIndexChanged.connect(self.update_appearance_preview)
        self.centered.toggled.connect(self.update_appearance_preview)
        self.update_finishes(appearance.get("finish", "base"))
        self.update_style_application()

    def update_finishes(self, selected=None):
        selected = selected or self.finish.currentData()
        palette = self.selected_palette()
        signals_blocked = self.finish.blockSignals(True)
        self.finish.clear()
        for finish in available_finishes(palette):
            self.finish.addItem(FINISHES[finish], finish)
        self.finish.setCurrentIndex(max(0, self.finish.findData(selected)))
        self.finish.blockSignals(signals_blocked)
        self.centered.setVisible(palette != "anki")
        self.update_appearance_preview()

    def update_style_application(self):
        using_tags = self.style_application.isChecked()
        self.tag_controls.setVisible(using_tags)
        if self.apply_button is not None:
            self.apply_button.setEnabled(using_tags and self.can_apply_style)
            if using_tags and not self.can_apply_style:
                self.apply_button.setToolTip("Save the note type with Dynamic styles enabled first.")
        self.update_appearance_preview()

    def style_application_value(self):
        return "tags" if self.style_application.isChecked() else "fixed"

    def selected_palette(self):
        return self.palette.currentData() or self.legacy_palette

    def selected_appearance(self):
        palette = self.selected_palette()
        return {
            "palette": palette,
            "finish": self.finish.currentData(),
            "centered": palette != "anki" and self.centered.isChecked(),
        }

    def update_appearance_preview(self):
        classes = appearance_classes(**self.selected_appearance())
        tags = " ".join(f"Material::{name}" for name in classes)
        self.tag_help.setText(
            "Paste the copied style tag(s) into the note’s Tags field in Anki. Without a palette tag, "
            "the card uses the default Base appearance."
            if tags else
            "The default Base appearance is selected, so no style tag is needed."
        )
        self.style_tags.setText(tags)
        self.style_tags.setToolTip(tags)
        self.copy_tag.setEnabled(bool(tags))
        self.copy_tag.setText("Copy tags")

    def copy_style_tags(self):
        QApplication.clipboard().setText(self.style_tags.text())
        self.copy_tag.setText("Copied!")


class CreateNoteTypeDialog(QDialog):
    def __init__(self, parent, models):
        super().__init__(parent)
        self.models = models
        self.setWindowTitle("Create Material note type")
        self.setMinimumWidth(520)

        self.kind = QComboBox()
        for kind in CREATE_NOTE_TYPE_ORDER:
            preset = NOTE_TYPES[kind]
            self.kind.addItem(preset["label"], kind)
        self.description = QLabel()
        self.description.setWordWrap(True)
        self.name = QLineEdit()
        self.fields = QLabel()
        self.fields.setWordWrap(True)
        self.fields.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        self.option_count = QSpinBox()
        self.option_count.setRange(2, MULTIPLE_CHOICE_MAX_COUNT)
        self.option_count.setValue(MULTIPLE_CHOICE_DEFAULT_COUNT)

        self.shuffle_default = QCheckBox()
        self.shuffle_default.setChecked(bool(QSettings("Material Notes", "Material Notes").value(ADDON_CONFIG_KEY, False, type=bool)))
        self.option_layout_default = QComboBox()
        self.option_layout_default.addItem("1 column", 1)
        self.option_layout_default.addItem("2 columns", 2)
        configured_layout = QSettings("Material Notes", "Material Notes").value(OPTION_LAYOUT_CONFIG_KEY, 1, type=int)
        self.option_layout_default.setCurrentIndex(max(0, self.option_layout_default.findData(configured_layout if configured_layout in (1, 2) else 1)))
        self.answer_coloring = QComboBox()
        for value, label in ANSWER_COLORING_LABELS.items():
            self.answer_coloring.addItem(label, value)
        self.answer_coloring.setCurrentIndex(
            self.answer_coloring.findData(configured_answer_coloring())
        )
        settings = QSettings("Material Notes", "Material Notes")
        self.feedback_palette = feedback_palette_picker(
            settings.value(FEEDBACK_PALETTE_CONFIG_KEY, DEFAULT_FEEDBACK_PALETTE, type=str)
        )
        self.feedback_symbols = QComboBox()
        for value, label in (("none", "None"), ("symbols", "✓ and ✕"), ("emoji", "Emoji 🥳 and 🤔")):
            self.feedback_symbols.addItem(label, value)
        configured_symbols = settings.value(FEEDBACK_SYMBOLS_CONFIG_KEY, "none")
        if isinstance(configured_symbols, bool):
            configured_symbols = "symbols" if configured_symbols else "none"
        self.feedback_symbols.setCurrentIndex(max(0, self.feedback_symbols.findData(configured_symbols)))
        self.sound_feedback = QCheckBox()
        self.sound_feedback.setChecked(settings.value(SOUND_FEEDBACK_CONFIG_KEY, 0, type=int) == 1)
        self.vibration_feedback = QCheckBox()
        self.vibration_feedback.setChecked(settings.value(VIBRATION_FEEDBACK_CONFIG_KEY, 0, type=int) == 1)
        self.vibration_feedback.setToolTip("Uses the device vibration API when available.")
        self.option_labels = option_labels_picker()

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Create")
        buttons.accepted.connect(self.create)
        buttons.rejected.connect(self.reject)

        template_group = QGroupBox("Note type")
        template_layout = QFormLayout(template_group)
        template_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        template_layout.addRow("Template", self.kind)
        template_layout.addRow("", self.description)
        template_layout.addRow("Note type name (optional)", self.name)
        template_layout.addRow("Number of answer options", self.option_count)
        self.option_count_label = template_layout.labelForField(self.option_count)
        template_layout.addRow("Fields to create", self.fields)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)
        layout.addWidget(template_group)
        self.appearance = AppearanceControls()
        self.multiple_choice_controls = multiple_choice_defaults_group(self)
        self.tabs = QTabWidget()
        for group in (self.appearance, self.multiple_choice_controls):
            self.tabs.addTab(group, group.title())
            group.setTitle("")
            group.setFlat(True)
        layout.addWidget(self.tabs)
        layout.addStretch()
        layout.addWidget(buttons)
        self.kind.currentIndexChanged.connect(self.update_preview)
        self.kind.currentIndexChanged.connect(lambda: QTimer.singleShot(0, self.adjustSize))
        self.option_count.valueChanged.connect(self.update_preview)
        self.appearance.style_application.toggled.connect(self.update_suggested_name)
        self.appearance.palette.currentIndexChanged.connect(self.update_suggested_name)
        self.appearance.finish.currentIndexChanged.connect(self.update_suggested_name)
        self.update_preview()

    def suggested_name(self):
        return suggest_note_type_name(
            self.models, self.kind.currentData(), self.appearance.style_application_value(),
            self.appearance.palette.currentData(), self.appearance.finish.currentData(),
        )

    def update_suggested_name(self):
        self.name.setPlaceholderText(self.suggested_name())

    def update_preview(self):
        kind = self.kind.currentData()
        preset = NOTE_TYPES[kind]
        is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
        self.update_suggested_name()
        self.description.setText(preset["description"])
        self.option_count_label.setVisible(is_multiple_choice)
        self.option_count.setVisible(is_multiple_choice)
        self.tabs.setTabVisible(1, is_multiple_choice)
        if not is_multiple_choice:
            self.tabs.setCurrentIndex(0)
        self.fields.setText(", ".join(preset_fields(
            kind, preset, self.option_count.value() if is_multiple_choice else None
        )))

    def create(self):
        name = self.name.text().strip()
        if name and self.models.byName(name):
            showInfo("A note type with that name already exists.", parent=self)
            return
        name = name or self.suggested_name()

        try:
            style_application = self.appearance.style_application_value()
            shuffle_default = self.shuffle_default.isChecked()
            QSettings("Material Notes", "Material Notes").setValue(ADDON_CONFIG_KEY, shuffle_default)
            option_layout_default = self.option_layout_default.currentData()
            QSettings("Material Notes", "Material Notes").setValue(OPTION_LAYOUT_CONFIG_KEY, option_layout_default)
            answer_coloring = self.answer_coloring.currentData()
            feedback_palette = self.feedback_palette.currentData()
            feedback_symbols = self.feedback_symbols.currentData()
            sound_feedback = int(self.sound_feedback.isChecked())
            vibration_feedback = int(self.vibration_feedback.isChecked())
            appearance = self.appearance.selected_appearance()
            create_note_type(
                self.models, self.kind.currentData(), name, appearance, style_application,
                shuffle_default,
                self.option_count.value() if self.kind.currentData() == MULTIPLE_CHOICE_KIND else None,
                answer_coloring,
                option_labels=self.option_labels.currentData(),
                option_layout_default=option_layout_default,
                feedback_palette=feedback_palette, feedback_symbols=feedback_symbols,
                sound_feedback=sound_feedback,
                vibration_feedback=vibration_feedback,
            )
            if self.kind.currentData() == MULTIPLE_CHOICE_KIND:
                settings = QSettings("Material Notes", "Material Notes")
                settings.setValue(ANSWER_COLORING_CONFIG_KEY, answer_coloring)
                settings.setValue(FEEDBACK_PALETTE_CONFIG_KEY, feedback_palette)
                settings.setValue(FEEDBACK_SYMBOLS_CONFIG_KEY, feedback_symbols)
                settings.setValue(SOUND_FEEDBACK_CONFIG_KEY, sound_feedback)
                settings.setValue(VIBRATION_FEEDBACK_CONFIG_KEY, vibration_feedback)
        except (AnkiError, OSError) as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        self.accept()


class EditNoteTypeDialog(QDialog):
    def __init__(self, parent, collection, model, confirm_overwrite):
        super().__init__(parent)
        self.collection = collection
        self.models = collection.models
        self.model = model
        self.confirm_overwrite = confirm_overwrite
        self.setWindowTitle("Edit note type settings")
        self.setMinimumWidth(520)

        kind = note_type_kind(model)
        preset = NOTE_TYPES[kind]
        self.is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
        self.option_count = QSpinBox()
        current_count = multiple_choice_option_count(
            model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
        ) if self.is_multiple_choice else MULTIPLE_CHOICE_DEFAULT_COUNT
        self.option_count.setRange(2, MULTIPLE_CHOICE_MAX_COUNT)
        self.option_count.setValue(current_count)

        self.shuffle_default = QCheckBox()
        settings = multiple_choice_template_settings(model)
        self.shuffle_default.setChecked(bool(settings.get("mfc_shuffle_default", False)))

        self.answer_coloring = QComboBox()
        for value, label in ANSWER_COLORING_LABELS.items():
            self.answer_coloring.addItem(label, value)
        coloring = settings.get("mfc_answer_coloring", ANSWER_COLORING_ALL)
        if coloring not in ANSWER_COLORING_LABELS:
            coloring = ANSWER_COLORING_ALL
        self.answer_coloring.setCurrentIndex(self.answer_coloring.findData(coloring))
        self.feedback_palette = feedback_palette_picker(settings.get("mfc_feedback_palette"))
        self.feedback_symbols = QComboBox()
        for value, label in (("none", "None"), ("symbols", "✓ and ✕"), ("emoji", "Emoji 🥳 and 🤔")):
            self.feedback_symbols.addItem(label, value)
        configured_symbols = settings.get("mfc_feedback_symbols", "none")
        if configured_symbols is True:
            configured_symbols = "symbols"
        self.feedback_symbols.setCurrentIndex(max(0, self.feedback_symbols.findData(configured_symbols)))
        self.sound_feedback = QCheckBox()
        self.sound_feedback.setChecked(settings.get("mfc_sound_feedback", 0) == 1)
        self.vibration_feedback = QCheckBox()
        self.vibration_feedback.setChecked(settings.get("mfc_vibration_feedback", 0) == 1)
        self.vibration_feedback.setToolTip("Uses the device vibration API when available.")
        self.option_labels = option_labels_picker(settings.get("mfc_option_labels", OPTION_LABELS_NONE))
        self.option_layout_default = QComboBox()
        self.option_layout_default.addItem("1 column", 1)
        self.option_layout_default.addItem("2 columns", 2)
        layout_default = settings.get("mfc_option_layout_default", 1)
        self.option_layout_default.setCurrentIndex(max(0, self.option_layout_default.findData(layout_default if layout_default in (1, 2) else 1)))

        note_group = QGroupBox("Note type")
        note_layout = QFormLayout(note_group)
        note_layout.addRow("Name", QLabel(model["name"]))
        if self.is_multiple_choice:
            note_layout.addRow("Number of options", self.option_count)
            note_layout.addRow("Notes using this type", QLabel(str(self.note_count())))

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.save)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(note_group)
        self.appearance = AppearanceControls(
            model.get("mfc_style_application", "legacy"), model.get("mfc_appearance"),
            allow_anki=kind != "basic", apply_style=self.apply_style_to_notes,
        )
        self.multiple_choice_controls = multiple_choice_defaults_group(self)
        if self.is_multiple_choice:
            tabs = QTabWidget()
            for group in (self.appearance, self.multiple_choice_controls):
                tabs.addTab(group, group.title())
                group.setTitle("")
                group.setFlat(True)
            layout.addWidget(tabs)
        else:
            self.multiple_choice_controls.hide()
            layout.addWidget(self.appearance)
        layout.addWidget(buttons)

    def note_count(self):
        return len(self.collection.find_notes(f"mid:{self.model['id']}"))

    def apply_style_to_notes(self):
        if (
            self.model.get("mfc_style_application") != "tags"
            or not self.appearance.style_application.isChecked()
        ):
            return
        dialog = BulkStyleDialog(self, self.collection, self.model, self.appearance.selected_appearance())
        if not dialog.exec():
            return
        try:
            count = dialog.apply_style()
        except AnkiError as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        if count:
            mw.reset()
            showInfo(f"Updated the style on {count} notes.", parent=self)
        else:
            showInfo("The selected notes already use this style.", parent=self)

    def confirm_remove_options(self, field_names):
        return askUser(
            f"Remove {', '.join(field_names)}?\n\n"
            f"Notes using this type: {self.note_count()}. Removing these fields deletes their "
            "contents from every note of this type. Correct Answers stays as entered, so "
            "review any answers that reference the removed options.",
            parent=self,
            defaultno=True,
        )

    def save(self):
        style_application = self.appearance.style_application_value()
        appearance = self.appearance.selected_appearance()
        try:
            result = edit_note_type_settings(
                self.models, self.model, appearance, style_application,
                self.shuffle_default.isChecked(), self.option_count.value(),
                self.answer_coloring.currentData(),
                self.option_labels.currentData(), self.option_layout_default.currentData(),
                self.confirm_overwrite,
                feedback_palette=self.feedback_palette.currentData(),
                feedback_symbols=self.feedback_symbols.currentData(),
                sound_feedback=int(self.sound_feedback.isChecked()),
                vibration_feedback=int(self.vibration_feedback.isChecked()),
                confirm_remove_options=self.confirm_remove_options,
            )
        except (AnkiError, OSError) as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        if result == "skipped":
            showInfo("The settings were not applied.", parent=self)
            return
        if result == "incompatible":
            showInfo("This note type is no longer compatible with the preset.", parent=self)
            return
        self.accept()


class BulkStyleDialog(QDialog):
    def __init__(self, parent, collection, model, appearance):
        super().__init__(parent)
        self.collection = collection
        self.appearance = appearance
        self.setWindowTitle("Apply style to existing notes")
        self.setMinimumWidth(420)

        self.scope = QComboBox()
        self.scope.addItem("All notes of this note type", None)
        self.deck_note_ids = note_ids_by_deck(collection, model["id"])
        self.all_note_ids = set(collection.find_notes(f"mid:{model['id']}"))
        decks = {
            deck_id: collection.decks.get(deck_id)
            for deck_id in self.deck_note_ids
        }
        for deck_id in sorted(
            (deck_id for deck_id, deck in decks.items() if deck),
            key=lambda did: decks[did]["name"].casefold(),
        ):
            self.scope.addItem(f"Deck: {decks[deck_id]['name']}", deck_id)

        warning = QLabel(
            "Tags belong to notes. If a note has cards in other decks, those cards will change style too."
        )
        warning.setWordWrap(True)

        form = QFormLayout()
        form.addRow("Apply to", self.scope)
        tags = replace_style_tags([], **appearance)
        form.addRow("Style tags", QLabel(" ".join(tags) or "Remove custom style tags (Default Base)"))
        self.note_count = QLabel()
        form.addRow("Notes in scope", self.note_count)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
        self.apply_button = buttons.addButton("Apply style", QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setDefault(True)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(warning)
        layout.addWidget(buttons)
        self.scope.currentIndexChanged.connect(self.update_scope)
        self.update_scope()

    def selected_note_ids(self):
        deck_id = self.scope.currentData()
        return self.all_note_ids if deck_id is None else self.deck_note_ids[deck_id]

    def update_scope(self):
        count = len(self.selected_note_ids())
        self.note_count.setText(str(count))
        self.apply_button.setEnabled(count > 0)

    def apply_style(self):
        changed_notes = []
        for note_id in self.selected_note_ids():
            note = self.collection.get_note(note_id)
            tags = replace_style_tags(note.tags, **self.appearance)
            if set(tags) != set(note.tags):
                note.tags = tags
                changed_notes.append(note)
        if changed_notes:
            self.collection.update_notes(changed_notes)
        return len(changed_notes)


class NoteTypesDialog(QDialog):
    UPGRADE_STATE_ROLE = Qt.ItemDataRole.UserRole + 1

    def __init__(self, parent, collection):
        super().__init__(parent)
        self.collection = collection
        self.models = collection.models
        self.setWindowTitle("Material Notes")
        self.resize(810, 460)

        self.note_types = QListWidget()
        self.note_types.setAccessibleName("Managed note types")
        self.empty_message = QLabel("No Material note types yet.")
        self.empty_message.setWordWrap(True)
        create_button = QPushButton("New…")
        create_button.setAccessibleName("New note type")
        create_button.setToolTip("Create a Material note type")
        create_button.setAutoDefault(False)
        create_button.clicked.connect(self.create)

        list_panel = QWidget()
        list_header = QHBoxLayout()
        list_header.addWidget(QLabel("Note types"))
        list_header.addStretch()
        list_header.addWidget(create_button)
        list_layout = QVBoxLayout(list_panel)
        list_layout.setContentsMargins(0, 0, 8, 0)
        list_layout.addLayout(list_header)
        list_layout.addWidget(self.note_types, 1)
        list_layout.addWidget(self.empty_message)

        details_heading = QLabel("Note details")
        details_heading.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeading)
        self.details_title = QLabel()
        self.details_title.setTextFormat(Qt.TextFormat.PlainText)
        self.details_title.setWordWrap(True)
        title_font = self.details_title.font()
        title_font.setBold(True)
        title_font.setPointSizeF(title_font.pointSizeF() * 1.2)
        self.details_title.setFont(title_font)
        self.details = QLabel("Select a note type to see its settings.")
        self.details.setTextFormat(Qt.TextFormat.RichText)
        self.details.setWordWrap(True)
        self.details.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeading)
        self.details_scroll = QScrollArea()
        self.details_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.details_scroll.setWidgetResizable(True)
        self.details_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.details_scroll.setWidget(self.details)

        self.edit_button = QPushButton("Settings…")
        self.edit_button.setToolTip("Note settings…")
        self.edit_button.setAccessibleName("Note settings")
        self.edit_button.setAutoDefault(False)
        self.edit_button.clicked.connect(self.edit_selected)
        self.update_button = QPushButton("Upgrade")
        self.update_button.setToolTip("Upgrade note type")
        self.update_button.setAccessibleName("Upgrade note type")
        self.update_button.setAutoDefault(False)
        self.update_button.clicked.connect(self.update_selected)
        details_header = QHBoxLayout()
        details_header.addWidget(details_heading)
        details_header.addStretch()
        details_header.addWidget(self.edit_button)
        details_header.addWidget(self.update_button)

        details_panel = QWidget()
        details_layout = QVBoxLayout(details_panel)
        details_layout.setContentsMargins(8, 0, 0, 0)
        details_layout.addLayout(details_header)
        details_layout.addWidget(self.details_title)
        details_layout.addWidget(self.details_scroll, 1)

        panels = QSplitter(Qt.Orientation.Horizontal)
        panels.addWidget(list_panel)
        panels.addWidget(details_panel)
        panels.setChildrenCollapsible(False)
        panels.setSizes([330, 440])
        panels.setStretchFactor(1, 1)

        documentation = QPushButton("Documentation")
        close = QPushButton("Close")
        documentation.setAutoDefault(False)
        close.setAutoDefault(False)
        documentation.clicked.connect(lambda: openLink(DOCUMENTATION_URL))
        close.clicked.connect(self.accept)
        footer = QHBoxLayout()
        footer.addWidget(QLabel(f"Version: {ADDON_VERSION}"))
        footer.addStretch()
        footer.addWidget(documentation)
        footer.addWidget(close)

        layout = QVBoxLayout(self)
        layout.addWidget(panels, 1)
        layout.addLayout(footer)
        self.note_types.currentItemChanged.connect(self.show_selected_details)
        self.refresh()

    def refresh(self):
        selected = self.note_types.currentItem()
        selected_name = selected.data(Qt.ItemDataRole.UserRole) if selected else None
        selected_row = 0
        note_types = managed_note_types(self.models)
        css_error = ""
        try:
            css = read_model_file(MODEL_DIR / "styles.css")
        except OSError as error:
            css = None
            css_error = str(error)

        self.note_types.clear()
        for row, model in enumerate(note_types):
            upgrade_state = css_error or False
            if css is not None:
                try:
                    _, upgraded, _ = prepare_note_type_upgrade(model, css)
                    upgrade_state = upgraded is not None
                except OSError as error:
                    upgrade_state = str(error)

            label = model["name"]
            if upgrade_state is True:
                label += " *"
            self.note_types.addItem(label)
            item = self.note_types.item(row)
            item.setData(Qt.ItemDataRole.UserRole, model["name"])
            item.setData(self.UPGRADE_STATE_ROLE, upgrade_state)
            if upgrade_state is True:
                item.setToolTip("Upgrade available")
            if model["name"] == selected_name:
                selected_row = row
        self.empty_message.setVisible(not note_types)
        if note_types:
            self.note_types.setCurrentRow(selected_row)
        else:
            self.show_selected_details()

    def selected_model(self):
        item = self.note_types.currentItem()
        name = item.data(Qt.ItemDataRole.UserRole) if item else None
        return self.models.byName(name) if name else None

    def show_selected_details(self, *_):
        model = self.selected_model()
        self.edit_button.setEnabled(bool(model and model.get("mfc_managed_by_addon")))
        upgrade_state = self.note_types.currentItem().data(self.UPGRADE_STATE_ROLE) if model else False
        self.update_button.setEnabled(upgrade_state is True)
        self.update_button.setVisible(bool(upgrade_state))
        if isinstance(upgrade_state, str):
            self.update_button.setToolTip(f"Cannot load the packaged upgrade: {upgrade_state}")
        else:
            self.update_button.setToolTip(
                "Update the templates and styling for all cards that use the selected note type."
            )
        self.details_title.setText(model["name"] if model else "")
        self.details_title.setVisible(model is not None)
        self.details_scroll.verticalScrollBar().setValue(0)
        if model is None:
            self.details.setText("Select a note type to see its settings.")
            return

        kind = note_type_kind(model)
        appearance = normalize_appearance(model.get("mfc_appearance", {}))
        style_application = model.get("mfc_style_application", "legacy")
        if style_application == "tags":
            style = "Style using tags"
        elif style_application == "legacy" and not appearance:
            style = "Style using tags (legacy)" if model.get("mfc_managed_by_addon") else "Style using tags"
        else:
            palette = PALETTE_NAMES.get(appearance.get("palette", "base"), "Default")
            finish = FINISHES.get(appearance.get("finish", "base"), "Base")
            style = f"{palette} · {finish}"
            if appearance.get("centered"):
                style += " · centered"
        template = escape(NOTE_TYPES[kind]["label"])
        if not model.get("mfc_managed_by_addon"):
            template += " (legacy)"
        appearance_lines = [f"Style: {style}"]
        if kind == MULTIPLE_CHOICE_KIND:
            appearance_lines.append(f"Options: {multiple_choice_option_count(model)}")
        sections = [
            f"<p><b>Template: {template}</b></p>",
            "<p>" + "<br>".join(appearance_lines) + "</p>",
        ]

        if kind == MULTIPLE_CHOICE_KIND:
            settings = multiple_choice_template_settings(model)
            labels = settings.get("mfc_option_labels", OPTION_LABELS_NONE)
            label_style = OPTION_LABEL_ALIASES.get(labels, labels)
            label_summary = OPTION_LABEL_CHOICES.get(label_style, "None")
            shuffle = "Enabled" if settings.get("mfc_shuffle_default", False) else "Disabled"
            option_layout = "2 columns" if settings.get("mfc_option_layout_default") == 2 else "1 column"
            coloring = settings.get("mfc_answer_coloring", ANSWER_COLORING_ALL)
            answer_feedback = ANSWER_COLORING_LABELS.get(coloring, ANSWER_COLORING_LABELS[ANSWER_COLORING_ALL])
            palette = normalize_feedback_palette(settings.get("mfc_feedback_palette"))
            feedback_symbols = settings.get("mfc_feedback_symbols", "none")
            if feedback_symbols is True:
                feedback_symbols = "symbols"
            symbol_summary = feedback_symbols.capitalize() if feedback_symbols in FEEDBACK_SYMBOL_MODES else "None"
            sound = "Enabled" if settings.get("mfc_sound_feedback") == 1 else "Disabled"
            vibration = "Enabled" if settings.get("mfc_vibration_feedback") == 1 else "Disabled"
            defaults = [
                "<b>Default options</b>",
                f"Option labels: {label_summary}",
                f"Shuffle options: {shuffle}",
                f"Option layout: {option_layout}",
                f"Answer feedback: {answer_feedback}",
                f"Feedback palette: {FEEDBACK_PALETTE_LABELS[palette]}",
                f"Feedback symbols: {symbol_summary}",
                f"Sound feedback: {sound}",
                f"Vibration feedback: {vibration}",
            ]
            sections.append("<p>" + "<br>".join(defaults) + "</p>")

        decks = note_ids_by_deck(self.collection, model["id"])
        card_counts = card_counts_by_deck(self.collection, model["id"])
        deck_entries = sorted(
            (
                (deck["name"], deck_id)
                for deck_id in decks
                if (deck := self.collection.decks.get(deck_id))
            ),
            key=lambda entry: entry[0].casefold(),
        )
        if deck_entries:
            items = ""
            for name, deck_id in deck_entries:
                count = card_counts[deck_id]
                label = "card" if count == 1 else "cards"
                items += f"<li>{escape(name)} ({count} {label})</li>"
            sections.extend((
                "<p><b>Used in the following decks:</b></p>",
                f'<ul style="margin-top: 0; margin-left: 0; padding-left: 12px;">{items}</ul>',
            ))
        else:
            sections.append("<p>No cards use this note type yet.</p>")
        self.details.setText("".join(sections))

    def create(self):
        if CreateNoteTypeDialog(self, self.models).exec():
            self.refresh()
            mw.reset()

    def edit_selected(self):
        model = self.selected_model()
        if model and EditNoteTypeDialog(self, self.collection, model, self.confirm_overwrite).exec():
            self.refresh()
            mw.reset()

    def confirm_overwrite(self, name):
        model = self.selected_model()
        if model and model["name"] == name and not model.get("mfc_managed_by_addon"):
            count = len(self.collection.find_notes(f"mid:{model['id']}"))
            return askUser(
                f'Update the legacy Basic type "{name}" with the current Material Notes CSS and templates?\n\n'
                f"Notes using this type: {count}. Their fields and tags will be kept.",
                parent=self,
                defaultno=True,
            )
        return askUser(
            f'The styling or card templates for "{name}" differ from the last installed version.\n\n'
            "Replace the changed styling and templates with the current Material Notes files?",
            parent=self,
            defaultno=True,
        )

    def update_selected(self):
        model = self.selected_model()
        if model is None:
            return

        try:
            css = read_model_file(MODEL_DIR / "styles.css")
            status = update_note_type(self.models, model, css, self.confirm_overwrite)
        except (AnkiError, OSError) as error:
            status = f"could not update ({error})"

        if status == "skipped":
            return

        message = f"{model['name']} — {status}"
        if status == "updated":
            self.refresh()
            mw.reset()
            installed = self.models.get(model["id"])
            if installed and installed["css"] != model["css"]:
                previous = css_version(model["css"])
                current = css_version(installed["css"])
                if previous and current and previous != current:
                    message += f"\nCSS updated from v{previous} to v{current}."
                else:
                    version = f" (v{current})" if current else ""
                    message += f"\nCSS updated{version}."
        elif status == "up to date":
            version = css_version(model["css"])
            if version:
                message += f"\nInstalled CSS: v{version}."
        showInfo(message, parent=self, textFormat="plain")


def show_note_types():
    if mw.col is not None:
        NoteTypesDialog(mw, mw.col).exec()


def setup_menu():
    action = QAction("Material Notes…", mw)
    action.triggered.connect(show_note_types)
    mw.form.menuTools.addAction(action)


gui_hooks.main_window_did_init.append(setup_menu)
