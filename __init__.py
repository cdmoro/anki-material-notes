"""Manage Material Notes note types in the active Anki collection."""

import hashlib
import json
import re
from collections import Counter
from copy import deepcopy
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple
from unicodedata import category

from anki.consts import MODEL_CLOZE, MODEL_STD
from anki.errors import AnkiError, NotFoundError
from anki.models import StockNotetypeKind
from anki.utils import ids2str
from aqt import gui_hooks, mw
from aqt.operations import CollectionOp, QueryOp
from aqt.operations.notetype import remove_notetype
from aqt.qt import (
    QAction,
    QApplication,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHeaderView,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QMenu,
    QPalette,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QSettings,
    QSizePolicy,
    QSpinBox,
    QSplitter,
    QStyle,
    QStyleOptionButton,
    QStylePainter,
    QTabWidget,
    QTimer,
    QTreeWidget,
    QTreeWidgetItem,
    Qt,
    QVBoxLayout,
    QWebEngineView,
    QWidget,
)
from aqt.sound import play_clicked_audio
from aqt.theme import theme_manager
from aqt.utils import askUser, openLink, showInfo, tooltip
from aqt.webview import AnkiWebView, AnkiWebViewKind

try:
    from anki.notetypes_pb2 import ChangeNotetypeRequest
    from aqt.changenotetype import ChangeNotetypeDialog
except ImportError:
    ChangeNotetypeDialog = None

MODEL_DIR = Path(__file__).resolve().parent / "models"
ADDON_VERSION = json.loads((MODEL_DIR.parent / "manifest.json").read_text(encoding="utf-8"))["version"]
ADDON_CONFIG_KEY = "shuffle_answers_by_default"
RECALL_MODE_CONFIG_KEY = "multiple_choice_recall_mode"
LIMIT_SELECTIONS_CONFIG_KEY = "multiple_choice_limit_selections"
SHOW_SELECTION_COUNT_CONFIG_KEY = "multiple_choice_show_selection_count"
OPTION_LAYOUT_CONFIG_KEY = "multiple_choice_option_layout_default"
NOTE_TYPES = json.loads((MODEL_DIR / "presets.json").read_text(encoding="utf-8"))
DOCUMENTATION_URL = "https://anki-material-notes.netlify.app/"
GUIDE_URL = "https://anki-material-notes.netlify.app/style-tags"
MULTIPLE_CHOICE_SETTINGS_URL = f"{DOCUMENTATION_URL}multiple-choice-settings"
COLORS = (
    "Inverted", "Blue", "Purple", "Pink", "Teal", "Green",
    "Orange", "Indigo", "Brown", "Lime", "Yellow", "Red",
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
CUSTOM_KIND = "custom"
UPGRADE_PREFERENCES = {
    "full": "Templates and CSS",
    "css": "CSS only",
    "skip": "Skip upgrades",
}
UPGRADE_PREFERENCE_KEY = "mfc_upgrade_preference"
CUSTOM_CSS_START = "/* Material Notes: managed styles start */"
CUSTOM_CSS_END = "/* Material Notes: managed styles end */"
TEMPLATE_SIDES = (("qfmt", "front"), ("afmt", "back"), ("bqfmt", "front"), ("bafmt", "back"))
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
REVIEW_MODE_CHOICES = {False: "MCQs", True: "Recall"}
OPTION_LAYOUT_CHOICES = {1: "1 column", 2: "2 columns", 3: "Binary"}
OPTION_SIZE_CHOICES = {2: "Extra large", 3: "XXL"}
OPTION_SIZE_MAX_LENGTH = 6
OPTION_SIZE_FORMATS = (
    (re.compile(r"\d{1,3}"), 3),
    (re.compile(r"\d{4}"), 3),
    (re.compile(r"\d+[.,]\d+"), 2),
    (re.compile(r"(?:[01]?[0-9]|2[0-3]):[0-5][0-9]"), 2),
)
OPTION_SIZE_PERCENTAGE = re.compile(r"\d+(?:[.,]\d+)?\s?%")
OPTION_SIZE_FRACTION = re.compile(r"\d+\s?[/⁄]\s?(?!0+$)\d+|[¼-¾⅐-⅞↉]")
OPTION_SIZE_CURRENCY = re.compile(r"(?:([^\d\s])\s?)?\d+(?:[.,]\d+)?(?:\s?([^\d\s]))?")
TWO_COLUMN_OPTION_LENGTH = 15
TWO_COLUMN_OPTION_WORDS = 4
TWO_COLUMN_WORD_LENGTH = 11
TWO_COLUMN_NUMBER_AND_TEXT_LENGTH = 9
BINARY_OPTION_LENGTH = 12
LAYOUT_ANSWER_KEY = re.compile(r"\s*(?:[A-Za-z]|[0-9]+)(?:(?:\s*,\s*|\s+)(?:[A-Za-z]|[0-9]+))*\s*")
LAYOUT_MEDIA = re.compile(r"<(?:img|audio|video|svg|iframe|object|math)\b|\[sound:|\\\(|\\\[", re.IGNORECASE)
LAYOUT_LINE_BREAK = re.compile(r"<(?:br\b[^>]*|/(?:div|p|li|tr)\s*)>", re.IGNORECASE)
MULTIPLE_CHOICE_TAG_SETTINGS = (
    ("Study mode", "note-recall-mode", {"1": REVIEW_MODE_CHOICES[False], "2": REVIEW_MODE_CHOICES[True]}),
    ("Shuffle options", "note-shuffle-options", {"1": "Keep listed order", "2": "Shuffle"}),
    ("Limit selections", "note-limit-selections", {"1": "Disabled", "2": "Enabled"}),
    ("Show selection count", "note-show-selection-count", {"1": "Disabled", "2": "Enabled"}),
    ("Option layout", "note-layout", {str(value): label for value, label in OPTION_LAYOUT_CHOICES.items()}),
    ("Option labels", "note-label-option", {
        **{key: label for key, label in OPTION_LABEL_CHOICES.items() if key not in OPTION_LABEL_ALIASES.values()},
        **{key: OPTION_LABEL_CHOICES[value] for key, value in OPTION_LABEL_ALIASES.items()},
    }),
    ("Answer feedback", "note-answer-feedback", {
        "1": ANSWER_COLORING_LABELS[ANSWER_COLORING_CORRECT_AND_ERRORS],
        "2": ANSWER_COLORING_LABELS[ANSWER_COLORING_ALL],
        "3": ANSWER_COLORING_LABELS[ANSWER_COLORING_MISTAKES],
    }),
    ("Feedback palette", "note-feedback-palette", FEEDBACK_PALETTE_LABELS),
    ("Feedback symbols", "note-feedback-symbols", {"1": "None", "2": "✓ and ✕", "3": "Emoji 🥳 and 🤔"}),
    ("Sound feedback", "note-sound-feedback", {"1": "Disabled", "2": "Enabled"}),
    ("Vibration feedback", "note-vibration-feedback", {"1": "Disabled", "2": "Enabled"}),
)
MULTIPLE_CHOICE_DEFAULTS_BLOCK = re.compile(
    r"(<template data-mc(?:2)?-defaults>\s*)(.*?)(\s*</template>)", re.DOTALL
)
MULTIPLE_CHOICE_DEFAULT_FIELDS = (
    ("recallMode", "mfc_recall_mode", REVIEW_MODE_CHOICES, False),
    ("shuffleOptions", "mfc_shuffle_default", (False, True), False),
    ("limitSelections", "mfc_limit_selections", (False, True), False),
    ("showSelectionCount", "mfc_show_selection_count", (False, True), False),
    ("optionLabels", "mfc_option_labels", OPTION_LABELS, OPTION_LABELS_NONE),
    ("optionLayout", "mfc_option_layout_default", OPTION_LAYOUT_CHOICES, 1),
    ("answerFeedback", "mfc_answer_coloring", ANSWER_COLORING_LABELS, ANSWER_COLORING_CORRECT_AND_ERRORS),
    ("feedbackPalette", "mfc_feedback_palette", FEEDBACK_PALETTE_LABELS, DEFAULT_FEEDBACK_PALETTE),
    ("feedbackSymbols", "mfc_feedback_symbols", FEEDBACK_SYMBOL_MODES, "none"),
    ("soundFeedback", "mfc_sound_feedback", (0, 1), 0),
    ("vibrationFeedback", "mfc_vibration_feedback", (0, 1), 0),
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


def review_mode_picker(recall_mode):
    picker = QComboBox()
    for value, label in REVIEW_MODE_CHOICES.items():
        picker.addItem(label, value)
    picker.setCurrentIndex(picker.findData(recall_mode is True))
    picker.setToolTip("Recall hides all options on the front and reveals only the correct answers on the back.")
    return picker


def multiple_choice_defaults_group(dialog):
    group = QGroupBox("Multiple Choice defaults", dialog)
    layout = QFormLayout(group)
    layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
    layout.addRow("Study mode", dialog.recall_mode)
    dialog.limit_selections.setToolTip("Limit selections to the number of correct answers when there is more than one.")
    layout.addRow("Limit selections", dialog.limit_selections)
    dialog.show_selection_count.setToolTip("Append a count such as (0/2) to the question when there is more than one correct answer.")
    layout.addRow("Show selection count", dialog.show_selection_count)
    layout.addRow("Shuffle answers", dialog.shuffle_default)
    dialog.option_layout_default.setToolTip(
        "Binary shows ✓ for Option A and ✕ for Option B on cards with two options and one correct answer."
    )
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
        return ("base", "ribbon")
    return tuple(FINISHES)


def normalize_appearance(appearance):
    appearance = dict(appearance or {})
    if appearance.get("palette") == "white":
        appearance["palette"] = "inverted"
    if appearance.get("palette", "base") == "base" and appearance.get("finish") == "ribbon":
        appearance["finish"] = "base"
    if appearance.get("palette") in PATTERNS and appearance.get("finish") not in ("base", "ribbon"):
        appearance["finish"] = "ribbon"
    return appearance


def appearance_classes(palette="base", finish="base", centered=False):
    if palette == "base" and finish == "ribbon":
        finish = "base"
    if palette in PATTERNS and finish not in ("base", "ribbon"):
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


def style_tag_labels():
    labels = {"note-centered": "Centered", "note-base-ribbon": "Default · Ribbon (legacy)"}
    for palette, name in PALETTE_NAMES.items():
        for finish in available_finishes(palette):
            label = name if palette == "anki" else f"{name} · {FINISHES[finish]}"
            for style_class in appearance_classes(palette, finish):
                labels[style_class] = label
        if palette.startswith("flag-"):
            labels[f"note-{palette}-base"] = labels[f"note-{palette}"]
    labels["note-inverted"] = labels["note-inverted-base"]
    return labels


STYLE_TAG_LABELS = style_tag_labels()
STYLE_TAG_APPEARANCES = {
    style_class: (palette, finish)
    for palette in PALETTE_NAMES
    for finish in available_finishes(palette)
    for style_class in appearance_classes(palette, finish)
}
STYLE_TAG_APPEARANCES.update({
    "note-inverted": ("inverted", "base"),
    "note-white": ("inverted", "base"),
    "note-white-base": ("inverted", "base"),
    **{f"note-{color.lower()}": (color.lower(), "base") for color in COLORS},
    **{f"note-{palette}-base": (palette, "base") for palette in PALETTE_NAMES if palette.startswith("flag-")},
})
for style_class, (palette, finish) in STYLE_TAG_APPEARANCES.items():
    canonical = appearance_classes(palette, finish)[0]
    STYLE_TAG_LABELS.setdefault(style_class, STYLE_TAG_LABELS[canonical])


def note_style_classes(tags):
    return {tag.removeprefix("Material::") for tag in tags} & STYLE_TAG_LABELS.keys()


def note_style_appearances(classes):
    return {STYLE_TAG_APPEARANCES[name] for name in classes & STYLE_TAG_APPEARANCES.keys()}


def suggested_replacement_appearance(classes):
    styles = note_style_appearances(classes)
    if len(styles) > 1:
        # A single explicit finish is a useful starting point when base styles also exist.
        styles = {style for style in styles if style[1] != "base"}
    palette, finish = next(iter(styles)) if len(styles) == 1 else ("base", "base")
    return {"palette": palette, "finish": finish, "centered": "note-centered" in classes}


def replace_style_tags(tags, palette, finish, centered=False):
    updated = [tag for tag in tags if tag.removeprefix("Material::") not in STYLE_TAG_LABELS]
    updated.extend(f"Material::{name}" for name in appearance_classes(palette, finish, centered))
    return updated


def replace_multiple_choice_tags(tags, settings):
    prefixes = tuple(f"{family}-" for family in settings)
    updated = [tag for tag in tags if not tag.removeprefix("Material::").startswith(prefixes)]
    updated.extend(f"Material::{family}-{value}" for family, value in settings.items() if value)
    return updated


def multiple_choice_note_setting(tags, family, choices):
    prefix = f"{family}-"
    tokens = {tag.removeprefix("Material::") for tag in tags}
    values = [token[len(prefix):] for token in tokens if token.startswith(prefix)]
    if family in ("note-shuffle-options", "note-layout", "note-feedback-symbols"):
        values = [value.lstrip("0") for value in values]
    valid = [value for value in values if value in choices]
    if len(valid) > 1:
        return None
    return valid[0] if valid else ""


def notes_with_updated_tags(collection, note_ids, edit_tags):
    changed_notes = []
    for note_id in note_ids:
        note = collection.get_note(note_id)
        tags = edit_tags(note.tags)
        if set(tags) != set(note.tags):
            note.tags = tags
            changed_notes.append(note)
    return changed_notes


RECALL_MODE_TAGS = ("note-recall-mode-0", "note-recall-mode-1", "note-recall-mode-2")


def edit_recall_mode_tags(tags, mode):
    updated = [tag for tag in tags if tag.removeprefix("Material::") not in RECALL_MODE_TAGS]
    if mode in ("mcqs", "recall"):
        token = "note-recall-mode-1" if mode == "mcqs" else "note-recall-mode-2"
        updated.append(token)
    return updated


def update_recall_mode_tags(collection, note_ids, mode):
    notes = notes_with_updated_tags(collection, sorted(set(note_ids)), lambda tags: edit_recall_mode_tags(tags, mode))
    if notes:
        collection.update_notes(notes)
    return len(notes)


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


def multiple_choice_fields_to_remove(model, current_count, option_count):
    field_names = {field["name"] for field in model["flds"]}
    removed_options = (f"Option {chr(ord('A') + index)}" for index in range(option_count, current_count))
    return [name for name in removed_options if name in field_names]


def note_type_kind(model):
    kind = model.get("mfc_kind", "basic")
    if kind == "multiple-choice-2":
        return MULTIPLE_CHOICE_KIND
    if kind == MULTIPLE_CHOICE_KIND:
        fields = {field["name"] for field in model["flds"]}
        if "Option A" not in fields and fields.intersection({"Options", "Correct Options"}):
            return "multiple-choice-legacy"
    return kind


def preset_fields(kind, preset=None, option_count=None, optional_fields=()):
    preset = preset or NOTE_TYPES[kind]
    optional = preset.get("optional_fields", ())
    fields = [name for name in preset["fields"] if name not in optional or name in optional_fields]
    if kind == MULTIPLE_CHOICE_KIND:
        count = multiple_choice_option_count(
            requested=option_count, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
        )
        position = fields.index("Option B") + 1
        fields[position:position] = [f"Option {letter}" for letter in "CDEFGHIJ"[:count - 2]]
    return fields


def enabled_optional_fields(model, preset):
    names = {field["name"] for field in model["flds"]}
    return tuple(name for name in preset.get("optional_fields", ()) if name in names)


def note_type_fields_to_remove(model, current_count, option_count, current_optional, optional_fields):
    removed = multiple_choice_fields_to_remove(model, current_count, option_count) if current_count is not None else []
    return removed + [name for name in current_optional if name not in optional_fields]


def group_multiple_choice_fields(model, option_count):
    option_names = [name for name in preset_fields(MULTIPLE_CHOICE_KIND, option_count=option_count)
                    if name.startswith("Option ")]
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


def insert_optional_fields(models, model, preset, field_order, added_fields):
    fields = model["flds"]
    for name in added_fields:
        field = models.new_field(name)
        field["description"] = preset["field_descriptions"][name]
        earlier_fields = field_order[:field_order.index(name)]
        positions = {item["name"]: index for index, item in enumerate(fields)}
        position = next((positions[item] + 1 for item in reversed(earlier_fields) if item in positions), len(fields))
        # Existing fields keep their ordinals so Anki can remap their contents.
        fields.insert(position, field)


def template_content(
    preset, appearance=None, style_application="fixed", shuffle_default=False, option_count=None,
    answer_coloring=ANSWER_COLORING_CORRECT_AND_ERRORS,
    option_labels=OPTION_LABELS_NONE, option_layout_default=1,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none", sound_feedback=0, vibration_feedback=0,
    recall_mode=False,
    limit_selections=False, show_selection_count=False, optional_fields=(),
):
    replacement = template_style_classes(appearance, style_application)
    templates = {
        key: read_model_file(MODEL_DIR / preset[side]).replace(" {{Tags}}", replacement, 1)
        for key, side in (("qfmt", "front"), ("afmt", "back"))
    }
    if preset["front"] == "front.html" and "Header" in optional_fields:
        # Header alone must not generate a card, including on the reverse template.
        header = '{{#Front}}{{#Header}}<div class="header">{{Header}}</div>{{/Header}}{{/Front}}'
        templates["qfmt"] = templates["qfmt"].replace("{{Front}}", header + "{{Front}}", 1)
    if preset["front"] == "multiple-choice/front.html":
        defaults = {
            "recallMode": recall_mode is True,
            "shuffleOptions": bool(shuffle_default),
            "limitSelections": limit_selections is True,
            "showSelectionCount": show_selection_count is True,
            "optionLabels": option_labels,
            "optionLayout": option_layout_default if option_layout_default in OPTION_LAYOUT_CHOICES else 1,
            "answerFeedback": answer_coloring,
            "feedbackPalette": normalize_feedback_palette(feedback_palette),
            "feedbackSymbols": feedback_symbols if feedback_symbols in FEEDBACK_SYMBOL_MODES else ("symbols" if feedback_symbols is True else "none"),
            "soundFeedback": sound_feedback if sound_feedback in (0, 1) else 0,
            "vibrationFeedback": vibration_feedback if vibration_feedback in (0, 1) else 0,
        }
        templates["qfmt"] = render_multiple_choice_defaults(templates["qfmt"], defaults)
        count = multiple_choice_option_count(
            requested=option_count, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
        )
        for letter in "CDEFGHIJ"[max(0, count - 2):]:
            block = re.escape(f"{{{{#Option {letter}}}}}") + ".*?" + re.escape(f"{{{{/Option {letter}}}}}")
            templates["qfmt"] = re.sub(
                block, "", templates["qfmt"], flags=re.DOTALL,
            )
        for name in preset["optional_fields"]:
            if name not in optional_fields:
                block = re.escape(f"{{{{#{name}}}}}") + ".*?" + re.escape(f"{{{{/{name}}}}}")
                for side, html in templates.items():
                    templates[side] = re.sub(r"(?m)^[ \t]*" + block + r"[ \t]*\n", "", html, flags=re.DOTALL)
    return templates


def template_style_classes(appearance, style_application):
    classes = [] if style_application == "tags" else appearance_classes(**(appearance or {}))
    if style_application != "fixed":
        classes.append("{{Tags}}")
    return " " + " ".join(classes) if classes else ""


def render_multiple_choice_defaults(front, defaults):
    text = json.dumps(defaults, indent=4).replace("\n", "\n    ")
    return MULTIPLE_CHOICE_DEFAULTS_BLOCK.sub(lambda match: match[1] + text + match[3], front, count=1)


def read_multiple_choice_defaults(front):
    block = MULTIPLE_CHOICE_DEFAULTS_BLOCK.search(front)
    if not block:
        return None

    def reject_non_json_number(value):
        raise ValueError(f"Invalid JSON number: {value}")

    try:
        defaults = json.loads(block[2], parse_constant=reject_non_json_number)
    except ValueError:
        return None
    return defaults if isinstance(defaults, dict) else None


def multiple_choice_template_settings(model):
    """Read defaults edited in Anki, falling back to metadata for older templates."""
    if note_type_kind(model) != MULTIPLE_CHOICE_KIND or not model.get("tmpls"):
        return model
    block = MULTIPLE_CHOICE_DEFAULTS_BLOCK.search(model["tmpls"][0]["qfmt"])
    if not block:
        return model

    defaults = read_multiple_choice_defaults(model["tmpls"][0]["qfmt"]) or {}

    settings = model.copy()
    for key, metadata_key, allowed, fallback in MULTIPLE_CHOICE_DEFAULT_FIELDS:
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


def multiple_choice_default_choices(model):
    settings = multiple_choice_template_settings({**model, "mfc_kind": MULTIPLE_CHOICE_KIND})
    label = settings.get("mfc_option_labels", OPTION_LABELS_NONE)
    if not isinstance(label, str) or label not in OPTION_LABELS:
        label = OPTION_LABELS_NONE
    symbols = settings.get("mfc_feedback_symbols", "none")
    layout = settings.get("mfc_option_layout_default")
    return {
        "note-recall-mode": "2" if settings.get("mfc_recall_mode") is True else "1",
        "note-shuffle-options": "2" if settings.get("mfc_shuffle_default") is True else "1",
        "note-limit-selections": "2" if settings.get("mfc_limit_selections") is True else "1",
        "note-show-selection-count": "2" if settings.get("mfc_show_selection_count") is True else "1",
        "note-layout": str(layout if layout in OPTION_LAYOUT_CHOICES else 1),
        "note-label-option": {value: alias for alias, value in OPTION_LABEL_ALIASES.items()}.get(label, label),
        "note-answer-feedback": {
            ANSWER_COLORING_CORRECT_AND_ERRORS: "1", ANSWER_COLORING_ALL: "2", ANSWER_COLORING_MISTAKES: "3",
        }.get(settings.get("mfc_answer_coloring"), "1"),
        "note-feedback-palette": normalize_feedback_palette(settings.get("mfc_feedback_palette")),
        "note-feedback-symbols": {True: "2", "symbols": "2", "emoji": "3"}.get(symbols, "1"),
        "note-sound-feedback": "2" if settings.get("mfc_sound_feedback") in (1, "1") else "1",
        "note-vibration-feedback": "2" if settings.get("mfc_vibration_feedback") in (1, "1") else "1",
    }


def suggest_note_type_name(models, kind, style_application, palette, finish, *, generate_reverse=False):
    label = "Basic + Reverse" if kind == "basic" and generate_reverse else NOTE_TYPES[kind]["label"]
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


def reverse_basic_template(template):
    reversed_fields = {"Front": "Back", "Back": "Front"}
    return {
        side: re.sub(r"\{\{([#/]?)(Front|Back)\}\}",
                     lambda match: "{{" + match[1] + reversed_fields[match[2]] + "}}", template[side])
        for side in ("qfmt", "afmt")
    }


def append_reverse_template(models, model, forward):
    name = "Reverse (2)" if model["tmpls"][0]["name"].casefold() == "reverse" else "Reverse"
    reverse = models.new_template(name)
    reverse.update(reverse_basic_template(forward))
    reverse["mfc_reverse_card"] = True
    models.add_template(model, reverse)
    return reverse


def can_add_reverse_card(model):
    return bool(
        model and model.get("mfc_managed_by_addon") and note_type_kind(model) == "basic"
        and model["type"] == MODEL_STD and len(model["tmpls"]) == 1
        and model["tmpls"][0].get("mfc_reverse_card") is not True
        and {"Front", "Back"}.issubset(field["name"] for field in model["flds"])
    )


def count_new_reverse_cards(collection, model):
    # Use Anki's template condition to decide which Back fields generate a card.
    probe = {**model["tmpls"][0], "qfmt": "{{#Back}}reverse-ready{{/Back}}", "afmt": ""}
    count = 0
    for note_id in collection.find_notes(f'mid:{model["id"]}'):
        note = collection.get_note(note_id)
        card = note.ephemeral_card(custom_template=probe)
        count += card.render_output().question_text.startswith("reverse-ready")
    return count


def add_reverse_card_to_note_type(models, model_id):
    model = models.get(model_id)
    if not can_add_reverse_card(model):
        return False

    updated = deepcopy(model)
    forward = template_content(
        NOTE_TYPES["basic"], normalize_appearance(model.get("mfc_appearance")),
        model.get("mfc_style_application", "legacy"),
        optional_fields=enabled_optional_fields(model, NOTE_TYPES["basic"]),
    )
    reverse = append_reverse_template(models, updated, forward)

    # Keep any existing custom HTML recognizable by the upgrade and settings flows.
    installed = model["tmpls"][0]
    recorded_hash = model.get("mfc_template_hash")
    for baseline in (forward, installed):
        if recorded_hash == template_content_hash((baseline,)):
            updated["mfc_template_hash"] = template_content_hash((baseline, reverse))
            break
    models.update_dict(updated)
    return True


def managed_template_indices(model):
    templates = model["tmpls"]
    if note_type_kind(model) == "basic" and len(templates) == 2:
        reverse = [i for i, template in enumerate(templates) if template.get("mfc_reverse_card") is True]
        if len(reverse) == 1:
            # Keep the forward template first when hashing, even after an Anki reorder.
            return (1 - reverse[0], reverse[0])
    return (0,)


def template_content_hash(templates):
    return content_hash(*(template[side] for template in templates for side in ("qfmt", "afmt")))


def record_installed_content(model, kind, css, template, *additional_templates):
    model["mfc_managed_by_addon"] = True
    model["mfc_kind"] = kind
    model["mfc_original_css_hash"] = content_hash(css)
    model["mfc_template_hash"] = template_content_hash((template, *additional_templates))


def create_note_type(
    models, kind, name, appearance=None, style_application="fixed", shuffle_default=False,
    option_count=None, answer_coloring=ANSWER_COLORING_CORRECT_AND_ERRORS,
    option_labels=OPTION_LABELS_NONE, option_layout_default=1,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none", sound_feedback=0, vibration_feedback=0,
    recall_mode=False,
    limit_selections=False, show_selection_count=False, generate_reverse=False, optional_fields=(),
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
    for field_name in preset_fields(kind, preset, count, optional_fields):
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
        recall_mode=recall_mode,
        limit_selections=limit_selections,
        show_selection_count=show_selection_count,
        optional_fields=optional_fields,
    ))
    models.addTemplate(model, template)
    if kind == "basic" and generate_reverse:
        append_reverse_template(models, model, template)
    model["css"] = css
    model["mfc_style_application"] = style_application
    model["mfc_shuffle_default"] = bool(shuffle_default)
    if count is not None:
        model["mfc_option_count"] = count
        model["mfc_recall_mode"] = recall_mode is True
        model["mfc_limit_selections"] = limit_selections is True
        model["mfc_show_selection_count"] = show_selection_count is True
        model["mfc_answer_coloring"] = answer_coloring
        model["mfc_feedback_palette"] = normalize_feedback_palette(feedback_palette)
        model["mfc_feedback_symbols"] = feedback_symbols if feedback_symbols in FEEDBACK_SYMBOL_MODES else ("symbols" if feedback_symbols is True else "none")
        model["mfc_sound_feedback"] = sound_feedback if sound_feedback in (0, 1) else 0
        model["mfc_vibration_feedback"] = vibration_feedback if vibration_feedback in (0, 1) else 0
        model["mfc_option_labels"] = option_labels
        model["mfc_option_layout_default"] = option_layout_default if option_layout_default in OPTION_LAYOUT_CHOICES else 1
    if appearance:
        model["mfc_appearance"] = appearance
    record_installed_content(model, kind, css, *model["tmpls"])
    models.add(model)
    return model


def is_legacy_basic(model):
    css = model.get("css", "").lstrip()
    header, end, _ = css.partition("*/")
    has_legacy_header = css.startswith("/*") and end and re.search(
        r"^\s*\*\s*Repo:[ \t]+https://github\.com/cdmoro/anki-material-flashcard[ \t]*\r?$",
        header, re.MULTILINE,
    )
    if not has_legacy_header and not model.get("mfc_legacy_basic"):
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


def custom_styles_block(css, *, layered=True):
    # Custom types can mix converted templates and existing Material templates.
    # Inside a converted wrapper, only the outer frame receives the shared styles.
    root = ":is(.mfc-custom, .note:not(:where(.mfc-custom .note)))"
    css = re.sub(r"\.note(?![\w-])", lambda _: root, css)
    # The imported CSS can contain its own unlayered divider rule. Apply the
    # shared Material divider in that same cascade, scoped to the converted back.
    divider = re.search(
        rf"{re.escape(root)}\.back > #answer,\n{re.escape(root)}\.back > \.answer-divider \{{[^}}]+\}}\n",
        css,
    )
    divider_css = ""
    if divider:
        divider_css = divider[0].replace(
            f"{root}.back > .answer-divider {{",
            f"{root}.back > .answer-divider,\n"
            ".mfc-custom.back > .body > :is(#answer, .answer-divider),\n"
            '.mfc-custom.back > .body > [class~="note"].back > :is(#answer, .answer-divider) {',
        )
        css = css[:divider.start()] + css[divider.end():]

    rules = (
        f"{css}\n"
        ".mfc-custom.back .mfc-custom.front,\n"
        ".mfc-custom.back .mfc-custom.front > .body { display: contents; }\n"
        ".card .mfc-custom.front { text-align: inherit; }\n"
    )
    if layered:
        rules = f"@layer material-notes {{\n{rules}}}\n"
    return (
        f"{CUSTOM_CSS_START}\n{rules}"
        ".mfc-custom > .body .note:is(.front, .back),\n"
        ".mfc-custom.back .mfc-custom.front { display: contents; color: inherit; }\n"
        f"{divider_css}"
        f"{CUSTOM_CSS_END}"
    )


def custom_stylesheet_parts(css):
    before, start, remainder = css.rpartition(CUSTOM_CSS_START)
    block, end, after = remainder.partition(CUSTOM_CSS_END)
    if start and end:
        return before, start + block + end, after
    return None


def updated_custom_stylesheet(model, latest_css):
    installed = model["css"]
    parts = custom_stylesheet_parts(installed)
    if parts is None:
        # A stylesheet pasted into Styling replaces the markers. An exact copy of
        # the current generated CSS can be safely adopted without duplicating it.
        before = "" if installed.strip() == latest_css.strip() else installed
        if before:
            before += "\n\n"
        after = ""
    else:
        before, _, after = parts

    if model.get("mfc_custom_layout") == "fields":
        if model["type"] == MODEL_CLOZE:
            latest_css += "\n.note .cloze { font-weight: bold; text-decoration: underline; }"
        return f"{before}{CUSTOM_CSS_START}\n{latest_css}\n{CUSTOM_CSS_END}{after}"

    # Give the current rules precedence over an older standalone Material sheet.
    generated_header = "Generated from src/styles/ by make build-css."
    old_wrappers = any(
        template.get(field, "").startswith(f'<div class="note {side} mfc-custom')
        for template in model["tmpls"] for field, side in TEMPLATE_SIDES
    )
    layered = generated_header not in before.partition("*/")[0] and not old_wrappers
    return before + custom_styles_block(latest_css, layered=layered) + after


def stylesheet_needs_upgrade(model, latest_css):
    if note_type_kind(model) == CUSTOM_KIND:
        return model["css"] != updated_custom_stylesheet(model, latest_css)

    installed_css = model["css"]
    original_hash = model.get("mfc_original_css_hash")
    if installed_css == latest_css or original_hash == content_hash(latest_css):
        return False

    # A renamed add-on can generate a different header for the same CSS release.
    installed_header, _, installed_rules = installed_css.partition("*/")
    latest_header, _, latest_rules = latest_css.partition("*/")
    marker = "Generated from src/styles/ by make build-css."
    version = css_version(latest_css)
    if all(marker in header for header in (installed_header, latest_header)):
        if installed_rules == latest_rules:
            return False
        if version and version == css_version(installed_css):
            return original_hash != content_hash(installed_header + "*/" + latest_rules)
    return True


def multiple_choice_templates_match(installed, latest):
    def front(template):
        # The documentation link in the opening comment does not require an upgrade.
        source = template["qfmt"].replace(
            f"Supported values: {MULTIPLE_CHOICE_SETTINGS_URL} -->",
            f"Supported values: {MULTIPLE_CHOICE_SETTINGS_URL} -->",
            1,
        )
        # Unused options can leave blank lines before the list's closing tag.
        return re.sub(r"\n(?:[ \t]*\n)+(?=[ \t]*</ol>)", "\n", source, count=1).rstrip("\r\n")

    # The back starts with a script tag that may be saved without its indent.
    return front(installed) == front(latest) and (
        installed["afmt"].lstrip(" \t").rstrip("\r\n") == latest["afmt"].lstrip(" \t").rstrip("\r\n")
    )


def upgrade_preference(model):
    default = "css" if note_type_kind(model) == CUSTOM_KIND else "full"
    preference = model.get(UPGRADE_PREFERENCE_KEY, default)
    if preference in UPGRADE_PREFERENCES and not (preference == "full" and default == "css"):
        return preference
    return default


def prepare_note_type_upgrade(models, model, css, *, css_only=False):
    kind = note_type_kind(model)
    if kind == CUSTOM_KIND and model["type"] in (MODEL_STD, MODEL_CLOZE):
        latest = updated_custom_stylesheet(model, css)
        if model["css"] == latest:
            return "up to date", None, False
        updated = deepcopy(model)
        updated["css"] = latest
        return "updated", updated, False

    if kind not in NOTE_TYPES or model["type"] != MODEL_STD:
        return "incompatible", None, False

    preset = NOTE_TYPES[kind]
    option_count = multiple_choice_option_count(
        model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    ) if kind == MULTIPLE_CHOICE_KIND else None
    required_fields = set(preset_fields(kind, preset, option_count))
    model_fields = {field["name"] for field in model["flds"]}
    template_indices = managed_template_indices(model)
    if not model_fields.issuperset(required_fields) or len(model["tmpls"]) != len(template_indices):
        return "incompatible", None, False

    adopting_legacy = not model.get("mfc_managed_by_addon") and is_legacy_basic(model)
    css_changed = stylesheet_needs_upgrade(model, css)
    custom_css = css_changed and model.get("mfc_original_css_hash") != content_hash(model["css"])
    if css_only:
        if not css_changed:
            return "up to date", None, False
        updated = deepcopy(model)
        updated["css"] = css
        updated["mfc_original_css_hash"] = content_hash(css)
        if adopting_legacy:
            # Keep the legacy type discoverable after replacing its identifying CSS header.
            updated["mfc_legacy_basic"] = True
        return "updated", updated, custom_css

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

    installed = [model["tmpls"][index] for index in template_indices]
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
    recall_mode = settings.get("mfc_recall_mode") is True
    limit_selections = settings.get("mfc_limit_selections") is True
    show_selection_count = settings.get("mfc_show_selection_count") is True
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
        recall_mode=recall_mode,
        limit_selections=limit_selections,
        show_selection_count=show_selection_count,
        optional_fields=enabled_optional_fields(model, preset),
    )
    latest_templates = [latest]
    if len(template_indices) == 2:
        latest_templates.append(reverse_basic_template(latest))
    latest_template_hash = template_content_hash(latest_templates)
    installed_template_hash = template_content_hash(installed)
    templates_match = (
        multiple_choice_templates_match(installed[0], latest) if option_count is not None
        else installed_template_hash == latest_template_hash
    )
    template_changed = adopting_legacy or (
        model.get("mfc_template_hash") != latest_template_hash and not templates_match
    )
    if not css_changed and not template_changed and not adopting_legacy:
        if fields_changed:
            return "updated", updated, False
        return "up to date", None, False

    custom_template = template_changed and model.get("mfc_template_hash") != installed_template_hash
    if css_changed:
        updated["css"] = css
    if updated["css"] == css:
        updated["mfc_original_css_hash"] = content_hash(css)
    if template_changed:
        for index, formats in zip(template_indices, latest_templates):
            updated["tmpls"][index].update(formats)
    if template_changed or installed_template_hash == latest_template_hash:
        updated["mfc_template_hash"] = latest_template_hash
    if adopting_legacy:
        updated["mfc_style_application"] = style_application
        updated.pop("mfc_legacy_basic", None)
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
        updated["mfc_recall_mode"] = recall_mode is True
        updated["mfc_limit_selections"] = limit_selections is True
        updated["mfc_show_selection_count"] = show_selection_count is True
        updated["mfc_option_labels"] = option_labels
        option_layout_default = settings.get("mfc_option_layout_default", 1)
        if option_layout_default not in OPTION_LAYOUT_CHOICES:
            option_layout_default = 1
        updated["mfc_option_layout_default"] = option_layout_default
    updated["mfc_managed_by_addon"] = True
    updated["mfc_kind"] = kind
    return "updated", updated, adopting_legacy or custom_css or custom_template


def update_note_type(models, model, css, confirm_overwrite, *, css_only=False):
    status, upgraded, requires_confirmation = prepare_note_type_upgrade(models, model, css, css_only=css_only)
    if requires_confirmation and not confirm_overwrite(model["name"]):
        return "skipped"
    if upgraded is not None:
        models.update_dict(upgraded)
    return status


def save_multiple_choice_defaults(models, model, requested, latest):
    installed = model["tmpls"][0]
    defaults = read_multiple_choice_defaults(installed["qfmt"])
    if defaults is None:
        return False

    current = multiple_choice_template_settings(model)
    changes = {
        key: requested[field] for key, field, _, _ in MULTIPLE_CHOICE_DEFAULT_FIELDS
        if current[field] != requested[field]
    }
    preference = requested.get(UPGRADE_PREFERENCE_KEY)
    if not changes:
        if preference is not None and preference != model.get(UPGRADE_PREFERENCE_KEY):
            updated = deepcopy(model)
            updated[UPGRADE_PREFERENCE_KEY] = preference
            models.update_dict(updated)
        return True
    needs_feedback_css = (
        changes.get("feedbackSymbols", "none") != "none"
        or changes.get("feedbackPalette", DEFAULT_FEEDBACK_PALETTE) != DEFAULT_FEEDBACK_PALETTE
    )
    if needs_feedback_css and ".mc-show-feedback-symbols" not in model["css"]:
        return False
    if changes.get("optionLayout") == 3 and (
        ".mc-binary" not in model["css"] or '"mc-binary"' not in installed["qfmt"]
    ):
        return False

    if changes.get("recallMode") is True and "defaults.recallMode" not in installed["qfmt"]:
        return False
    if changes.get("limitSelections") is True and (
        "defaults.limitSelections" not in installed["qfmt"] or "data-mc-selection-disabled" not in model["css"]
    ):
        return False
    if changes.get("showSelectionCount") is True and (
        "defaults.showSelectionCount" not in installed["qfmt"] or ".mc-selection-count" not in model["css"]
    ):
        return False

    updated = deepcopy(model)
    if preference is not None:
        updated[UPGRADE_PREFERENCE_KEY] = preference
    updated["tmpls"][0]["qfmt"] = render_multiple_choice_defaults(installed["qfmt"], {**defaults, **changes})
    for key, field, _, _ in MULTIPLE_CHOICE_DEFAULT_FIELDS:
        if key in changes:
            updated[field] = changes[key]

    # Move the baseline forward only if it already matched this release.
    previous_defaults = {key: current[field] for key, field, _, _ in MULTIPLE_CHOICE_DEFAULT_FIELDS}
    previous_front = render_multiple_choice_defaults(latest["qfmt"], previous_defaults)
    if model.get("mfc_template_hash") == content_hash(previous_front, latest["afmt"]):
        updated["mfc_template_hash"] = content_hash(latest["qfmt"], latest["afmt"])
    models.save(updated)
    return True


def edit_note_type_settings(
    models, model, appearance, style_application, shuffle_default, option_count,
    answer_coloring, option_labels, option_layout_default, confirm_overwrite,
    *, feedback_palette=DEFAULT_FEEDBACK_PALETTE, feedback_symbols="none",
    sound_feedback=0, vibration_feedback=0, recall_mode=False,
    limit_selections=False, show_selection_count=False, confirm_remove_fields=None,
    preferred_upgrade=None, optional_fields=None, confirm_schema_change=None,
):
    kind = note_type_kind(model)
    updated = deepcopy(model)
    if preferred_upgrade is not None:
        updated[UPGRADE_PREFERENCE_KEY] = preferred_upgrade
    if kind == CUSTOM_KIND and model["type"] in (MODEL_STD, MODEL_CLOZE):
        current_style = model["mfc_style_application"]
        current_appearance = normalize_appearance(model.get("mfc_appearance"))
        appearance = normalize_appearance(appearance)
        fields_layout = model.get("mfc_custom_layout") == "fields"
        for template in updated["tmpls"]:
            for field, side in TEMPLATE_SIDES:
                if not template.get(field):
                    continue
                current = custom_template_opening(side, current_appearance, current_style, fields_layout)
                opening = custom_template_opening(side, appearance, style_application, fields_layout)
                if not fields_layout and not template[field].startswith(current):
                    current = current.replace('<div class="', '<div class="note ', 1)
                    opening = opening.replace('<div class="', '<div class="note ', 1)
                if not template[field].startswith(current):
                    return "incompatible"
                template[field] = opening + template[field][len(current):]
        updated["mfc_style_application"] = style_application
        updated["mfc_appearance"] = appearance
        models.update_dict(updated)
        return "updated"

    if kind not in NOTE_TYPES or model["type"] != MODEL_STD:
        return "incompatible"

    preset = NOTE_TYPES[kind]
    is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
    if answer_coloring not in ANSWER_COLORING_LABELS:
        answer_coloring = ANSWER_COLORING_ALL
    if option_labels not in OPTION_LABELS:
        option_labels = OPTION_LABELS_NONE
    if option_layout_default not in OPTION_LAYOUT_CHOICES:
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

    current_count = multiple_choice_option_count(
        model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
    ) if is_multiple_choice else None
    current_optional = enabled_optional_fields(model, preset)
    optional_fields = current_optional if optional_fields is None else tuple(
        name for name in preset.get("optional_fields", ()) if name in optional_fields
    )
    if is_multiple_choice:
        option_count = multiple_choice_option_count(requested=option_count)
    removed_fields = note_type_fields_to_remove(model, current_count, option_count, current_optional, optional_fields)
    added_optional = [name for name in optional_fields if name not in current_optional]
    fields_by_name = {field["name"]: field for field in updated["flds"]}
    for name in removed_fields:
        models.remove_field(updated, fields_by_name[name])
    if is_multiple_choice:
        for index in range(current_count, option_count):
            name = f"Option {chr(ord('A') + index)}"
            if name not in fields_by_name:
                models.add_field(updated, models.new_field(name))
        group_multiple_choice_fields(updated, option_count)
    insert_optional_fields(
        models, updated, preset, preset_fields(kind, preset, option_count, optional_fields), added_optional,
    )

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
        updated["mfc_recall_mode"] = recall_mode is True
        updated["mfc_limit_selections"] = limit_selections is True
        updated["mfc_show_selection_count"] = show_selection_count is True
        updated["mfc_option_labels"] = option_labels
        updated["mfc_option_layout_default"] = option_layout_default

    latest = template_content(
        {**preset, "kind": kind}, updated.get("mfc_appearance"), style_application,
        shuffle_default, option_count, answer_coloring, option_labels,
        updated.get("mfc_option_layout_default", 1),
        feedback_palette=feedback_palette, feedback_symbols=feedback_symbols,
        sound_feedback=sound_feedback,
        vibration_feedback=vibration_feedback,
        recall_mode=recall_mode,
        limit_selections=limit_selections,
        show_selection_count=show_selection_count,
        optional_fields=optional_fields,
    )
    if (
        is_multiple_choice and option_count == current_count and len(model["tmpls"]) == 1
        and optional_fields == current_optional
        and style_application == model.get("mfc_style_application", "legacy")
        and appearance_classes(**normalize_appearance(model.get("mfc_appearance")))
        == appearance_classes(**normalize_appearance(updated.get("mfc_appearance")))
        and save_multiple_choice_defaults(models, model, updated, latest)
    ):
        return "updated"
    template_indices = managed_template_indices(model)
    latest_templates = [latest]
    if len(template_indices) == 2:
        latest_templates.append(reverse_basic_template(latest))
    installed_hash = template_content_hash(model["tmpls"][index] for index in template_indices)
    template_changed = installed_hash != template_content_hash(latest_templates)
    custom_template = model.get("mfc_template_hash") != installed_hash
    css = read_model_file(MODEL_DIR / "styles.css") if is_multiple_choice else model["css"]
    if is_multiple_choice and (feedback_symbols != "none" or feedback_palette != DEFAULT_FEEDBACK_PALETTE):
        if ".mc-show-feedback-symbols" not in css:
            css = read_model_file(MODEL_DIR / "styles.css")
    custom_css = css != model["css"] and model.get("mfc_original_css_hash") != content_hash(model["css"])
    if (custom_css or (template_changed and custom_template)) and not confirm_overwrite(model["name"]):
        return "skipped"
    if removed_fields and (confirm_remove_fields is None or not confirm_remove_fields(removed_fields)):
        return "skipped"
    if (removed_fields or added_optional or (is_multiple_choice and option_count != current_count)) and (
        confirm_schema_change is not None and not confirm_schema_change()
    ):
        return "skipped"

    updated["css"] = css
    for index, formats in zip(template_indices, latest_templates):
        updated["tmpls"][index].update(formats)
    record_installed_content(updated, kind, css, *latest_templates)
    models.save(updated)
    return "updated"


class AppearancePreview(QWebEngineView):
    def __init__(self):
        super().__init__()
        self.stylesheet = read_model_file(MODEL_DIR / "styles.css")
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAccessibleName("Card appearance preview")

    def render_sample(self, classes, kind, night_mode, show_header=False):
        body_class = "card nightMode" if night_mode else "card"
        style_classes = " ".join(classes)
        is_multiple_choice = kind in (MULTIPLE_CHOICE_KIND, "multiple-choice-legacy")
        surround = self.palette().color(QPalette.ColorRole.Window).name()
        header = '<div class="header">History of the UK</div>' if show_header else ""
        if is_multiple_choice:
            self.setFixedHeight(152 if kind == MULTIPLE_CHOICE_KIND else 128)
            options = "".join(
                f'<li data-choice="{letter}"><label><input type="radio" {checked}>'
                f'<span>Option {letter}</span></label></li>'
                for letter, checked in (("A", "checked"), ("B", ""))
            )
            sample = f"""
                <div class="note front question-card {style_classes}">
                    <div class="body question front-content">{header}<div>Question</div></div>
                    <div class="body question-options"><ol class="mc-labeled mc-no-labels">{options}</ol></div>
                </div>
            """
        else:
            self.setFixedHeight(116 if kind == "basic" else 92)
            sample = f"""
                <div class="note back {style_classes}">
                    <div class="note front {style_classes}"><div class="body">{header}Front</div></div>
                    <hr id="answer">
                    <div class="body">Back</div>
                </div>
            """
        self.setHtml(f"""<!doctype html>
            <html lang="en"><head><meta charset="utf-8">
            <style>{self.stylesheet}
                html {{ overflow: hidden; background: {surround}; }}
                body.preview-stage {{
                    --note-padding: 5px;
                    --note-font-size: 13px;
                    --front-font-size: 14px;
                    --note-width: 360px;
                    --border-radius: 8px;
                    box-sizing: border-box;
                    display: grid;
                    grid-template-columns: minmax(0, 1fr);
                    align-content: center;
                    min-height: 100vh;
                    margin: 0;
                    padding: 8px 12px;
                    border: 1px solid var(--divider);
                    border-radius: 8px;
                    background: color-mix(in srgb, var(--surface) 65%, var(--background));
                }}
                .preview-stage > .note {{ width: 100%; }}
                .preview-stage .note .body {{ line-height: 1.25; }}
                .preview-stage .note.front.question-card > .body {{
                    padding-block: 5px;
                }}
                .preview-stage .note .header {{ margin-bottom: 4px; }}
                .preview-stage .note .question-options ol.mc-labeled {{
                    --mc-row-padding-block: 2px;
                    --mc-input-size: 12px;
                }}
                .preview-stage .note .question-options ol.mc-labeled > li {{
                    margin: 0;
                }}
                .preview-stage .note .question-options ol.mc-labeled > li + li {{
                    margin-top: 4px;
                }}
                .preview-stage .note .question-options ol.mc-labeled > li > label {{
                    align-items: center;
                    min-height: 24px;
                    padding: 3px 8px;
                }}
                .preview-stage .note .question-options ol.mc-labeled > li input {{
                    inline-size: 12px;
                    block-size: 12px;
                    inset-block-start: auto;
                    margin-block-start: 0;
                    transform: none;
                }}
            </style></head><body class="{body_class} preview-stage">{sample}</body></html>
        """)


class AppearanceControls(QGroupBox):
    def __init__(
        self, style_application="fixed", appearance=None, *, kind="basic",
        allow_anki=True, tag_help_text=None,
    ):
        super().__init__("Appearance")
        self.tag_help_text = tag_help_text
        self.preview_kind = kind
        self.preview_has_header = False
        self.current_preview_classes = None
        self.preview_title = "Preview after applying" if style_application is None else "Preview"
        appearance = normalize_appearance(appearance)
        self.style_application = QCheckBox("Dynamic styles (advanced)")
        self.style_application.setChecked(style_application == "tags")
        self.style_application.setVisible(style_application is not None)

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

        appearance_layout = QVBoxLayout(self)
        fields = QFormLayout()
        fields.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        fields.addRow("Palette", self.palette)
        fields.addRow("Finish", self.finish)
        fields.addRow("", self.centered)
        appearance_layout.addLayout(fields)
        light_preview = QRadioButton("Light")
        self.dark_preview = QRadioButton("Dark")
        self.dark_preview.setChecked(theme_manager.night_mode)
        light_preview.setChecked(not theme_manager.night_mode)
        preview_modes = QHBoxLayout()
        self.preview_label = QLabel(self.preview_title)
        preview_modes.addWidget(self.preview_label)
        preview_modes.addStretch()
        preview_modes.addWidget(light_preview)
        preview_modes.addWidget(self.dark_preview)
        self.preview = AppearancePreview()
        appearance_layout.addLayout(preview_modes)
        appearance_layout.addWidget(self.preview)
        appearance_layout.addWidget(self.style_application)

        self.tag_controls = QWidget()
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
        guide = QLabel(f'<a href="{GUIDE_URL}">📖 How to use style tags ↗</a>')
        guide.setOpenExternalLinks(True)
        guide.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
        tag_layout.addWidget(guide)
        appearance_layout.addWidget(self.tag_controls)

        self.style_application.toggled.connect(self.tag_controls.setVisible)
        self.palette.currentIndexChanged.connect(lambda: self.update_finishes())
        self.finish.currentIndexChanged.connect(self.update_appearance_preview)
        self.centered.toggled.connect(self.update_appearance_preview)
        self.dark_preview.toggled.connect(self.render_preview)
        self.tag_controls.setVisible(self.style_application.isChecked())
        self.update_finishes(appearance.get("finish", "base"))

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

    def set_preview_kind(self, kind, *, show_header=False):
        if (kind, show_header) != (self.preview_kind, self.preview_has_header):
            self.preview_kind = kind
            self.preview_has_header = show_header
            self.render_preview()

    def show_current_appearance(self, classes, appearance):
        palette_index = self.palette.findData(appearance["palette"])
        if not self.palette.model().item(palette_index).isEnabled():
            palette_index = self.palette.findData("base")
        self.palette.setCurrentIndex(palette_index)
        self.centered.setChecked(appearance["centered"])
        self.update_finishes(appearance["finish"])
        self.current_preview_classes = sorted(classes)
        self.preview_label.setText("Current preview")
        self.render_preview()

    def render_preview(self):
        classes = self.current_preview_classes
        if classes is None:
            classes = appearance_classes(**self.selected_appearance())
        self.preview.render_sample(classes, self.preview_kind, self.dark_preview.isChecked(), self.preview_has_header)

    def update_appearance_preview(self):
        self.current_preview_classes = None
        self.preview_label.setText(self.preview_title)
        self.render_preview()
        classes = appearance_classes(**self.selected_appearance())
        tags = " ".join(f"Material::{name}" for name in classes)
        self.tag_help.setText(self.tag_help_text or (
            "Paste the copied style tag(s) into the note’s Tags field in Anki. Without a palette tag, "
            "the card uses the default Base appearance."
            if tags else
            "The default Base appearance is selected, so no style tag is needed."
        ))
        self.style_tags.setText(tags)
        self.style_tags.setToolTip(tags)
        self.copy_tag.setEnabled(bool(tags))
        self.copy_tag.setText("Copy tags")

    def copy_style_tags(self):
        QApplication.clipboard().setText(self.style_tags.text())
        self.copy_tag.setText("Copied!")


class OptionalFieldsControls(QHBoxLayout):
    def __init__(self, names, enabled=()):
        super().__init__()
        self.checkboxes = {}
        for name in names:
            checkbox = QCheckBox(name)
            checkbox.setChecked(name in enabled)
            self.checkboxes[name] = checkbox
            self.addWidget(checkbox)
        self.addStretch()

    def selected(self, names):
        return tuple(name for name in names if self.checkboxes[name].isChecked())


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
        optional_names = dict.fromkeys(
            name for kind in CREATE_NOTE_TYPE_ORDER for name in NOTE_TYPES[kind].get("optional_fields", ())
        )
        self.optional_fields = OptionalFieldsControls(optional_names)
        self.option_count = QSpinBox()
        self.option_count.setRange(2, MULTIPLE_CHOICE_MAX_COUNT)
        self.option_count.setValue(MULTIPLE_CHOICE_DEFAULT_COUNT)
        self.generate_reverse = QCheckBox("Generate reverse card")
        self.generate_reverse.setToolTip("Create a second card that shows Back first and reveals Front.")

        self.shuffle_default = QCheckBox()
        self.shuffle_default.setChecked(bool(QSettings("Material Notes", "Material Notes").value(ADDON_CONFIG_KEY, False, type=bool)))
        self.option_layout_default = QComboBox()
        for value, label in OPTION_LAYOUT_CHOICES.items():
            self.option_layout_default.addItem(label, value)
        configured_layout = QSettings("Material Notes", "Material Notes").value(OPTION_LAYOUT_CONFIG_KEY, 1, type=int)
        self.option_layout_default.setCurrentIndex(max(0, self.option_layout_default.findData(configured_layout)))
        self.answer_coloring = QComboBox()
        for value, label in ANSWER_COLORING_LABELS.items():
            self.answer_coloring.addItem(label, value)
        self.answer_coloring.setCurrentIndex(
            self.answer_coloring.findData(configured_answer_coloring())
        )
        settings = QSettings("Material Notes", "Material Notes")
        self.recall_mode = review_mode_picker(settings.value(RECALL_MODE_CONFIG_KEY, False, type=bool))
        self.limit_selections = QCheckBox()
        self.limit_selections.setChecked(settings.value(LIMIT_SELECTIONS_CONFIG_KEY, False, type=bool))
        self.show_selection_count = QCheckBox()
        self.show_selection_count.setChecked(settings.value(SHOW_SELECTION_COUNT_CONFIG_KEY, False, type=bool))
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
        template_layout.addRow(self.generate_reverse)
        template_layout.addRow("Optional fields", self.optional_fields)
        template_layout.addRow("Fields to create", self.fields)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)
        layout.addWidget(template_group)
        self.appearance = AppearanceControls(kind=self.kind.currentData())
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
        for checkbox in self.optional_fields.checkboxes.values():
            checkbox.toggled.connect(self.update_preview)
        self.generate_reverse.toggled.connect(self.update_suggested_name)
        self.appearance.style_application.toggled.connect(self.update_suggested_name)
        self.appearance.palette.currentIndexChanged.connect(self.update_suggested_name)
        self.appearance.finish.currentIndexChanged.connect(self.update_suggested_name)
        self.update_preview()

    def suggested_name(self):
        return suggest_note_type_name(
            self.models, self.kind.currentData(), self.appearance.style_application_value(),
            self.appearance.palette.currentData(), self.appearance.finish.currentData(),
            generate_reverse=self.generate_reverse.isChecked(),
        )

    def update_suggested_name(self):
        self.name.setPlaceholderText(self.suggested_name())

    def update_preview(self):
        kind = self.kind.currentData()
        preset = NOTE_TYPES[kind]
        is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
        optional_names = preset.get("optional_fields", ())
        optional_fields = self.optional_fields.selected(optional_names)
        for name, checkbox in self.optional_fields.checkboxes.items():
            checkbox.setVisible(name in optional_names)
        self.appearance.set_preview_kind(kind, show_header="Header" in optional_fields)
        self.update_suggested_name()
        self.description.setText(preset["description"])
        self.option_count_label.setVisible(is_multiple_choice)
        self.option_count.setVisible(is_multiple_choice)
        self.generate_reverse.setVisible(kind == "basic")
        self.tabs.setTabVisible(1, is_multiple_choice)
        if not is_multiple_choice:
            self.tabs.setCurrentIndex(0)
        self.fields.setText(", ".join(preset_fields(
            kind, preset, self.option_count.value() if is_multiple_choice else None, optional_fields,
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
            recall_mode = self.recall_mode.currentData()
            limit_selections = self.limit_selections.isChecked()
            show_selection_count = self.show_selection_count.isChecked()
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
                recall_mode=recall_mode,
                limit_selections=limit_selections,
                show_selection_count=show_selection_count,
                generate_reverse=self.generate_reverse.isChecked(),
                optional_fields=self.optional_fields.selected(
                    NOTE_TYPES[self.kind.currentData()].get("optional_fields", ())
                ),
            )
            if self.kind.currentData() == MULTIPLE_CHOICE_KIND:
                settings = QSettings("Material Notes", "Material Notes")
                settings.setValue(ANSWER_COLORING_CONFIG_KEY, answer_coloring)
                settings.setValue(FEEDBACK_PALETTE_CONFIG_KEY, feedback_palette)
                settings.setValue(FEEDBACK_SYMBOLS_CONFIG_KEY, feedback_symbols)
                settings.setValue(SOUND_FEEDBACK_CONFIG_KEY, sound_feedback)
                settings.setValue(VIBRATION_FEEDBACK_CONFIG_KEY, vibration_feedback)
                settings.setValue(RECALL_MODE_CONFIG_KEY, recall_mode)
                settings.setValue(LIMIT_SELECTIONS_CONFIG_KEY, limit_selections)
                settings.setValue(SHOW_SELECTION_COUNT_CONFIG_KEY, show_selection_count)
        except (AnkiError, OSError) as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        self.accept()


def confirm_note_type_overwrite(parent, name):
    return askUser(
        f'The styling or card templates for "{name}" differ from the last installed version.\n\n'
        "Replace the changed styling and templates with the current Material Notes files?",
        parent=parent,
        defaultno=True,
    )


class EditNoteTypeDialog(QDialog):
    def __init__(self, parent, collection, model, confirm_overwrite, *, show_defaults=False):
        super().__init__(parent)
        self.collection = collection
        self.models = collection.models
        self.model = model
        self.confirm_overwrite = confirm_overwrite
        self.setWindowTitle("Edit note type settings")
        self.setMinimumWidth(520)

        kind = note_type_kind(model)
        preset = NOTE_TYPES.get(kind, {})
        self.optional_names = preset.get("optional_fields", ())
        self.saved_optional_fields = enabled_optional_fields(model, preset)
        self.optional_fields = OptionalFieldsControls(self.optional_names, self.saved_optional_fields)
        self.is_multiple_choice = kind == MULTIPLE_CHOICE_KIND
        self.option_count = QSpinBox()
        self.saved_option_count = multiple_choice_option_count(
            model, default=preset.get("option_count_default", MULTIPLE_CHOICE_DEFAULT_COUNT)
        ) if self.is_multiple_choice else MULTIPLE_CHOICE_DEFAULT_COUNT
        self.option_count.setRange(2, MULTIPLE_CHOICE_MAX_COUNT)
        self.option_count.setValue(self.saved_option_count)

        self.shuffle_default = QCheckBox()
        settings = multiple_choice_template_settings(model)
        self.shuffle_default.setChecked(bool(settings.get("mfc_shuffle_default", False)))
        self.recall_mode = review_mode_picker(settings.get("mfc_recall_mode"))
        self.limit_selections = QCheckBox()
        self.limit_selections.setChecked(settings.get("mfc_limit_selections") is True)
        self.show_selection_count = QCheckBox()
        self.show_selection_count.setChecked(settings.get("mfc_show_selection_count") is True)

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
        for value, label in OPTION_LAYOUT_CHOICES.items():
            self.option_layout_default.addItem(label, value)
        layout_default = settings.get("mfc_option_layout_default", 1)
        self.option_layout_default.setCurrentIndex(max(0, self.option_layout_default.findData(layout_default)))

        note_group = QGroupBox("Note type")
        note_group_layout = QVBoxLayout(note_group)
        note_layout = QFormLayout()
        note_group_layout.addLayout(note_layout)
        note_layout.addRow("Name", QLabel(model["name"]))
        self.upgrade_preference = QComboBox()
        preferences = ("css", "skip") if kind == CUSTOM_KIND else UPGRADE_PREFERENCES
        for value in preferences:
            self.upgrade_preference.addItem(UPGRADE_PREFERENCES[value], value)
        self.upgrade_preference.setCurrentIndex(self.upgrade_preference.findData(upgrade_preference(model)))
        self.upgrade_preference.setToolTip(
            "CSS only preserves the card templates. Skip upgrades excludes this type from Upgrade all."
        )
        note_layout.addRow("Upgrades", self.upgrade_preference)
        if self.is_multiple_choice:
            option_count_label = QLabel("Number of options")
            option_count_label.setBuddy(self.option_count)
            self.reset_option_count = QPushButton("Reset")
            self.reset_option_count.setAccessibleName("Reset number of options")
            self.reset_option_count.setAutoDefault(False)
            self.reset_option_count.clicked.connect(lambda: self.option_count.setValue(self.saved_option_count))
            option_count_row = QHBoxLayout()
            option_count_row.addWidget(self.option_count)
            option_count_row.addWidget(QLabel(f"Saved: {self.saved_option_count}"))
            option_count_row.addWidget(self.reset_option_count)
            option_count_row.addStretch()
            note_layout.addRow(option_count_label, option_count_row)
            note_layout.addRow("Notes using this type", QLabel(str(self.note_count())))
        if self.optional_names:
            note_layout.addRow("Optional fields", self.optional_fields)
        self.field_removal_warning = QLabel()
        self.field_removal_warning.setWordWrap(True)
        note_group_layout.addWidget(self.field_removal_warning)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.save)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(note_group)
        self.appearance = AppearanceControls(
            model.get("mfc_style_application", "legacy"), model.get("mfc_appearance"),
            kind=kind,
            allow_anki=kind == MULTIPLE_CHOICE_KIND or kind == "multiple-choice-legacy",
        )
        self.multiple_choice_controls = multiple_choice_defaults_group(self)
        if self.is_multiple_choice:
            tabs = QTabWidget()
            for group in (self.appearance, self.multiple_choice_controls):
                tabs.addTab(group, group.title())
                group.setTitle("")
                group.setFlat(True)
            if show_defaults:
                tabs.setCurrentWidget(self.multiple_choice_controls)
            layout.addWidget(tabs)
        else:
            self.multiple_choice_controls.hide()
            layout.addWidget(self.appearance)
        layout.addWidget(buttons)
        self.option_count.valueChanged.connect(self.update_field_controls)
        for checkbox in self.optional_fields.checkboxes.values():
            checkbox.toggled.connect(self.update_field_controls)
        self.update_field_controls()
        self.saved_settings = self.settings_values()

    def update_field_controls(self):
        count = self.option_count.value()
        if self.is_multiple_choice:
            self.reset_option_count.setVisible(count != self.saved_option_count)
        optional_fields = self.optional_fields.selected(self.optional_names)
        self.appearance.set_preview_kind(note_type_kind(self.model), show_header="Header" in optional_fields)
        removed_fields = note_type_fields_to_remove(
            self.model, self.saved_option_count if self.is_multiple_choice else None, count,
            self.saved_optional_fields, optional_fields,
        )
        if removed_fields:
            self.field_removal_warning.setText(
                f"Saving will remove {', '.join(removed_fields)} and delete their contents "
                "from every note of this type."
            )
        self.field_removal_warning.setVisible(bool(removed_fields))

    def note_count(self):
        return len(self.collection.find_notes(f"mid:{self.model['id']}"))

    def confirm_remove_fields(self, field_names):
        message = (
            f"Remove {', '.join(field_names)}?\n\n"
            f"Notes using this type: {self.note_count()}. Removing these fields deletes their "
            "contents from every note of this type."
        )
        if any(name.startswith("Option ") for name in field_names):
            message += " Review any Correct Answers that reference the removed options."
        return askUser(
            message,
            parent=self,
            defaultno=True,
        )

    def settings_values(self):
        return dict(
            appearance=self.appearance.selected_appearance(),
            style_application=self.appearance.style_application_value(),
            shuffle_default=self.shuffle_default.isChecked(),
            option_count=self.option_count.value(),
            optional_fields=self.optional_fields.selected(self.optional_names),
            answer_coloring=self.answer_coloring.currentData(),
            option_labels=self.option_labels.currentData(),
            option_layout_default=self.option_layout_default.currentData(),
            feedback_palette=self.feedback_palette.currentData(),
            feedback_symbols=self.feedback_symbols.currentData(),
            sound_feedback=int(self.sound_feedback.isChecked()),
            vibration_feedback=int(self.vibration_feedback.isChecked()),
            recall_mode=self.recall_mode.currentData(),
            limit_selections=self.limit_selections.isChecked(),
            show_selection_count=self.show_selection_count.isChecked(),
        )

    def save(self):
        settings = self.settings_values()
        preference = self.upgrade_preference.currentData()
        preference_changed = preference != upgrade_preference(self.model)
        try:
            if preference_changed and settings == self.saved_settings:
                updated = {**self.model, UPGRADE_PREFERENCE_KEY: preference}
                self.models.update_dict(updated)
                result = "updated"
            else:
                result = edit_note_type_settings(
                    self.models, self.model, **settings,
                    confirm_overwrite=self.confirm_overwrite,
                    confirm_remove_fields=self.confirm_remove_fields,
                    confirm_schema_change=mw.confirm_schema_modification if mw is not None else None,
                    preferred_upgrade=preference if preference_changed else None,
                )
        except (AnkiError, OSError) as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        if result == "skipped":
            showInfo("The settings were not applied.", parent=self)
            return
        if result == "incompatible":
            showInfo("This note type’s templates are no longer compatible with these settings.", parent=self)
            return
        self.accept()


class BulkStyleDialog(QDialog):
    def __init__(self, parent, collection, note_types, initial_model_id=None, *, selection=None, skipped=0):
        super().__init__(parent)
        self.collection = collection
        self.selection = selection
        self.scope_initialized = False
        self.setWindowTitle("Apply style to existing notes")
        self.setMinimumWidth(420)

        self.models_by_id = {model["id"]: model for model in note_types}
        self.note_type = QComboBox()
        for model in note_types:
            self.note_type.addItem(model["name"], model["id"])
        self.note_type.setCurrentIndex(max(0, self.note_type.findData(initial_model_id)))
        model = self.models_by_id[self.note_type.currentData()]
        sample_model = self.models_by_id[selection[0].mid] if selection else model
        self.appearance = AppearanceControls(None, kind=note_type_kind(sample_model))
        self.appearance.setTitle("Style to apply")
        self.scope = QComboBox()
        self.scope.setPlaceholderText("Choose a deck or all notes")

        warning = QLabel(
            "Applying a style replaces style tags on the selected notes. "
            "If a note has cards in other decks, those cards will change style too."
        )
        warning.setWordWrap(True)
        browse_hint = QLabel("To change the style of individual notes, edit their style tags in Browse.")
        browse_hint.setWordWrap(True)

        form = QFormLayout()
        if self.selection is None:
            form.addRow("Note type", self.note_type)
            form.addRow("Apply to", self.scope)
        else:
            self.note_type.hide()
            self.scope.hide()
            form.addRow("Apply to", QLabel("Selected Material notes in Browse"))
            if skipped:
                form.addRow("Skipped", QLabel(f"{skipped} selected notes without Material style-tag support"))
        self.note_count = QLabel()
        form.addRow("Notes in scope", self.note_count)
        self.current_styles = QListWidget()
        self.current_styles.setAccessibleName("Current styles by note count")
        self.current_styles.setSelectionMode(QListWidget.SelectionMode.NoSelection)
        form.addRow("Current styles", self.current_styles)
        self.style_conflicts = QLabel()
        self.style_conflicts.setWordWrap(True)
        form.addRow(self.style_conflicts)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
        self.apply_button = buttons.addButton("Apply style", QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setDefault(True)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(self.appearance)
        layout.addWidget(warning)
        if self.selection is None:
            layout.addWidget(browse_hint)
        layout.addWidget(buttons)
        self.scope.currentIndexChanged.connect(self.update_scope)
        self.note_type.currentIndexChanged.connect(self.update_note_type)
        if self.selection is None:
            self.update_note_type()
        else:
            self.note_tags = {note.id: " ".join(note.tags) for note in self.selection}
            self.update_palette_availability(note_types)
            self.update_scope()

    def update_palette_availability(self, note_types):
        palette = self.appearance.palette
        anki_index = palette.findData("anki")
        allow_anki = all(note_type_kind(model) != "basic" for model in note_types)
        if not allow_anki and palette.currentIndex() == anki_index and self.appearance.current_preview_classes is None:
            palette.setCurrentIndex(palette.findData("base"))
        palette.model().item(anki_index).setEnabled(allow_anki)

    def update_note_type(self):
        model_id = self.note_type.currentData()
        model = self.models_by_id[model_id]
        self.update_palette_availability([model])

        previous_deck_id = self.scope.currentData()
        use_all_notes = self.scope.count() == 0 or (self.scope.currentIndex() == 0)
        self.deck_note_ids = note_ids_by_deck(self.collection, model_id)
        self.note_tags = dict(self.collection.db.all("SELECT id, tags FROM notes WHERE mid = ?", model_id))
        decks = [self.collection.decks.get(deck_id) for deck_id in self.deck_note_ids]
        signals_blocked = self.scope.blockSignals(True)
        self.scope.clear()
        self.scope.addItem("All notes of this note type", None)
        for deck in sorted((deck for deck in decks if deck), key=lambda deck: deck["name"].casefold()):
            self.scope.addItem(f"Deck: {deck['name']}", deck["id"])
        if use_all_notes:
            self.scope.setCurrentIndex(0)
        else:
            self.scope.setCurrentIndex(self.scope.findData(previous_deck_id) if previous_deck_id is not None else -1)
        self.scope.blockSignals(signals_blocked)
        self.update_scope()

    def selected_note_ids(self):
        if self.selection is not None:
            return self.note_tags.keys()
        if self.scope.currentIndex() < 0:
            return ()
        deck_id = self.scope.currentData()
        return self.note_tags.keys() if deck_id is None else self.deck_note_ids[deck_id]

    def update_scope(self):
        note_ids = self.selected_note_ids()
        preview_current_style = not self.scope_initialized or self.appearance.current_preview_classes is not None
        self.scope_initialized = True
        if self.selection is None:
            model = self.models_by_id[self.note_type.currentData()]
            self.appearance.set_preview_kind(note_type_kind(model))
        if preview_current_style:
            sample_id = next(iter(note_ids), None) if self.selection is not None else min(note_ids, default=None)
            classes = note_style_classes(self.note_tags.get(sample_id, "").split())
            self.appearance.show_current_appearance(classes, suggested_replacement_appearance(classes))
        self.note_count.setText(str(len(note_ids)))
        self.apply_button.setEnabled(bool(note_ids))

        centered_label = STYLE_TAG_LABELS["note-centered"]
        counts = Counter()
        conflicting_notes = 0
        for note_id in note_ids:
            classes = note_style_classes(self.note_tags[note_id].split())
            styles = {STYLE_TAG_LABELS[style_class] for style_class in classes}
            palette_styles = styles - {centered_label}
            conflicting_notes += len(palette_styles) > 1
            if not palette_styles:
                styles.add("Default · Base")
            counts.update(styles)

        centered_count = counts.pop(centered_label, 0)
        rows = [f"{style} ({count})" for style, count in sorted(counts.items())]
        if centered_count:
            rows.append(f"{centered_label} ({centered_count})")
        self.current_styles.clear()
        self.current_styles.addItems(rows or ["No notes in scope"])
        visible_rows = min(self.current_styles.count(), 5)
        self.current_styles.setFixedHeight(
            visible_rows * self.current_styles.sizeHintForRow(0) + 2 * self.current_styles.frameWidth()
        )
        if conflicting_notes:
            subject = "1 note has" if conflicting_notes == 1 else f"{conflicting_notes} notes have"
            self.style_conflicts.setText(
                f"{subject} conflicting style tags. Apply a style to replace them with one appearance."
            )
        self.style_conflicts.setVisible(bool(conflicting_notes))

    def notes_with_updated_style(self):
        appearance = self.appearance.selected_appearance()
        return notes_with_updated_tags(
            self.collection, self.selected_note_ids(), lambda tags: replace_style_tags(tags, **appearance),
        )

    def apply_style(self):
        notes = self.notes_with_updated_style()
        if notes:
            self.collection.update_notes(notes)
        return len(notes)


class MultipleChoiceTagsDialog(QDialog):
    def __init__(self, parent, notes, skipped):
        super().__init__(parent)
        self.setWindowTitle("Edit Multiple Choice settings")
        self.setMinimumWidth(640)
        self.settings = {}
        self.initial_settings = {}
        self.default_labels = {}

        form = QFormLayout()
        form.addRow("Notes in scope", QLabel(str(len(notes))))
        if skipped:
            form.addRow("Skipped", QLabel(f"{skipped} notes without editable Multiple Choice settings"))

        self.note_types = {}
        for note in notes:
            if note.mid not in self.note_types:
                self.note_types[note.mid] = note.note_type()

        grid = QGridLayout()
        grid.addWidget(QLabel("Note type default"), 0, 2)
        grid.setColumnStretch(1, 2)
        grid.setColumnStretch(2, 1)
        for row, (title, family, choices) in enumerate(MULTIPLE_CHOICE_TAG_SETTINGS, start=1):
            values = {multiple_choice_note_setting(note.tags, family, choices) for note in notes}
            initial = values.pop() if len(values) == 1 else None
            picker = QComboBox()
            if initial is None:
                picker.addItem("Keep each note’s current setting" if len(notes) > 1 else "Keep current setting", None)
            picker.addItem("Note type default", "")
            for value, label in choices.items():
                picker.addItem(label, value)
            picker.setCurrentIndex(0 if initial is None else picker.findData(initial))
            picker.currentIndexChanged.connect(self.update_apply_button)
            self.settings[family] = picker
            self.initial_settings[family] = initial
            label = QLabel(title)
            label.setBuddy(picker)
            grid.addWidget(label, row, 0)
            grid.addWidget(picker, row, 1)
            default = QLabel()
            default.setTextFormat(Qt.TextFormat.PlainText)
            default.setWordWrap(True)
            self.default_labels[family] = default
            grid.addWidget(default, row, 2)
        self.refresh_defaults()

        self.edit_defaults_button = QPushButton("Edit note type defaults…")
        self.edit_defaults_button.setAutoDefault(False)
        model = next(iter(self.note_types.values())) if len(self.note_types) == 1 else None
        can_edit_defaults = bool(model and model.get("mfc_managed_by_addon") and note_type_kind(model) == MULTIPLE_CHOICE_KIND)
        self.edit_defaults_button.setVisible(can_edit_defaults)
        if can_edit_defaults:
            self.edit_defaults_button.setToolTip("Change the defaults for every note of this type")
            self.edit_defaults_button.clicked.connect(self.edit_defaults)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
        self.apply_button = buttons.addButton("Apply settings", QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setDefault(True)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        self.update_apply_button()

        footer = QHBoxLayout()
        footer.addWidget(self.edit_defaults_button)
        footer.addStretch()
        footer.addWidget(buttons)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addLayout(grid)
        layout.addLayout(footer)

    def refresh_defaults(self):
        defaults_by_type = [(model["name"], multiple_choice_default_choices(model)) for model in self.note_types.values()]
        for _, family, choices in MULTIPLE_CHOICE_TAG_SETTINGS:
            defaults = [(name, choices[settings[family]]) for name, settings in defaults_by_type]
            distinct = {value for _, value in defaults}
            label = self.default_labels[family]
            label.setText(defaults[0][1] if len(distinct) == 1 else "Varies by note type")
            details = "<br>".join(escape(f"{name}: {value}") for name, value in sorted(defaults))
            label.setToolTip(f"<qt>{details}</qt>" if len(distinct) > 1 else "")

    def edit_defaults(self):
        collection = self.parent().col
        model_id = next(iter(self.note_types))
        model = collection.models.get(model_id)
        dialog = EditNoteTypeDialog(
            self, collection, model, lambda name: confirm_note_type_overwrite(self, name), show_defaults=True,
        )
        if dialog.exec():
            self.note_types[model_id] = collection.models.get(model_id)
            self.refresh_defaults()
            mw.reset()

    def selected_settings(self):
        return {
            family: picker.currentData() for family, picker in self.settings.items()
            if picker.currentData() is not None and picker.currentData() != self.initial_settings[family]
        }

    def update_apply_button(self):
        self.apply_button.setEnabled(bool(self.selected_settings()))


class SegmentedPushButton(QPushButton):
    def __init__(self, text, *, left):
        super().__init__(text)
        self.left_segment = left
        self.setFixedWidth(32)

    def paintEvent(self, event):
        style = QStyleOptionButton()
        self.initStyleOption(style)
        background = QStyleOptionButton(style)
        background.text = ""
        # Draw the standard button past the shared edge to clip its inner corners.
        extension = self.height()
        background.rect = background.rect.adjusted(
            0 if self.left_segment else -extension, 0,
            extension if self.left_segment else 0, 0,
        )
        painter = QStylePainter(self)
        painter.drawControl(QStyle.ControlElement.CE_PushButton, background)
        painter.drawControl(QStyle.ControlElement.CE_PushButtonLabel, style)
        if self.left_segment:
            painter.setOpacity(0.18)
            painter.setPen(style.palette.color(QPalette.ColorRole.ButtonText))
            edge = self.width() - 1
            inset = self.height() // 4
            painter.drawLine(edge, inset, edge, self.height() - inset - 1)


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
        create_button = SegmentedPushButton("+", left=True)
        create_button.setAccessibleName("New note type")
        create_button.setToolTip("Create a Material note type")
        create_button.setAutoDefault(False)
        create_button.clicked.connect(self.create)
        self.remove_button = SegmentedPushButton("−", left=False)
        self.remove_button.setAccessibleName("Delete note type")
        self.remove_button.setToolTip("Delete the selected note type")
        self.remove_button.setAutoDefault(False)
        self.remove_button.clicked.connect(self.remove_selected)
        self.apply_style_button = QPushButton("Apply style…")
        self.apply_style_button.setToolTip("Change the style of existing notes that use Dynamic styles")
        self.apply_style_button.setAutoDefault(False)
        self.apply_style_button.clicked.connect(self.apply_style_to_notes)
        self.upgrade_all_button = QPushButton("Upgrade all…")
        self.upgrade_all_button.setToolTip("Upgrade all Material note types with pending updates")
        self.upgrade_all_button.setAutoDefault(False)
        self.upgrade_all_button.clicked.connect(self.upgrade_all)

        type_group = QWidget()
        type_buttons = QHBoxLayout(type_group)
        type_buttons.setContentsMargins(0, 0, 0, 0)
        type_buttons.setSpacing(0)
        type_buttons.addWidget(create_button)
        type_buttons.addWidget(self.remove_button)

        list_panel = QWidget()
        list_header = QHBoxLayout()
        list_header.addWidget(QLabel("Note types"))
        list_header.addStretch()
        list_header.addWidget(type_group)
        list_actions = QHBoxLayout()
        list_actions.addStretch()
        list_actions.addWidget(self.upgrade_all_button)
        list_actions.addWidget(self.apply_style_button)
        list_layout = QVBoxLayout(list_panel)
        list_layout.setContentsMargins(0, 0, 8, 0)
        list_layout.addLayout(list_header)
        list_layout.addWidget(self.note_types, 1)
        list_layout.addWidget(self.empty_message)
        list_layout.addLayout(list_actions)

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
        self.add_reverse_button = QPushButton("Add reverse card…")
        self.add_reverse_button.setAutoDefault(False)
        self.add_reverse_button.clicked.connect(self.add_reverse_card)
        self.update_button = QPushButton("Upgrade")
        self.update_button.setToolTip("Upgrade note type")
        self.update_button.setAccessibleName("Upgrade note type")
        self.update_button.setAutoDefault(False)
        self.update_button.clicked.connect(self.update_selected)
        details_header = QHBoxLayout()
        details_header.addWidget(details_heading)
        details_header.addStretch()
        details_header.addWidget(self.edit_button)

        details_footer = QWidget()
        details_footer.setMinimumHeight(self.apply_style_button.sizeHint().height())
        details_actions = QHBoxLayout(details_footer)
        details_actions.setContentsMargins(0, 0, 0, 0)
        details_actions.addStretch()
        details_actions.addWidget(self.add_reverse_button)
        details_actions.addWidget(self.update_button)

        details_panel = QWidget()
        details_layout = QVBoxLayout(details_panel)
        details_layout.setContentsMargins(8, 0, 0, 0)
        details_layout.addLayout(details_header)
        details_layout.addWidget(self.details_title)
        details_layout.addWidget(self.details_scroll, 1)
        details_layout.addWidget(details_footer)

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
        selected_row = max(self.note_types.currentRow(), 0)
        note_types = managed_note_types(self.models)
        note_counts = {entry.id: entry.use_count for entry in self.models.all_use_counts()}
        self.can_remove_note_type = len(note_counts) > 1
        self.dynamic_note_types = [
            model for model in note_types
            if (
                supports_material_style_tags(model) if note_type_kind(model) == CUSTOM_KIND
                else model.get("mfc_style_application") == "tags"
            )
        ]
        self.apply_style_button.setEnabled(bool(self.dynamic_note_types))
        css_error = ""
        try:
            css = read_model_file(MODEL_DIR / "styles.css")
        except OSError as error:
            css = None
            css_error = str(error)

        self.note_types.clear()
        pending_count = 0
        for row, model in enumerate(note_types):
            preference = upgrade_preference(model)
            upgrade_state = css_error or False
            if css is not None:
                try:
                    _, upgraded, _ = prepare_note_type_upgrade(self.models, model, css, css_only=preference == "css")
                    upgrade_state = upgraded is not None
                except OSError as error:
                    upgrade_state = str(error)

            count = note_counts.get(model["id"], 0)
            unit = "note" if count == 1 else "notes"
            label = f'{model["name"]} [{count} {unit}]'
            if UPGRADE_PREFERENCE_KEY in model and preference != "full":
                label += f" · {UPGRADE_PREFERENCES[preference]}"
            if upgrade_state is True and preference != "skip":
                label += " *"
                pending_count += 1
            self.note_types.addItem(label)
            item = self.note_types.item(row)
            item.setData(Qt.ItemDataRole.UserRole, model["name"])
            item.setData(self.UPGRADE_STATE_ROLE, upgrade_state)
            if upgrade_state is True:
                item.setToolTip(
                    "Excluded from Upgrade all. An upgrade is available from the note details."
                    if preference == "skip" else "Upgrade available"
                )
            if model["name"] == selected_name:
                selected_row = row
        self.empty_message.setVisible(not note_types)
        self.upgrade_all_button.setVisible(pending_count > 1)
        if note_types:
            self.note_types.setCurrentRow(min(selected_row, len(note_types) - 1))
        else:
            self.show_selected_details()

    def selected_model(self):
        item = self.note_types.currentItem()
        name = item.data(Qt.ItemDataRole.UserRole) if item else None
        return self.models.byName(name) if name else None

    def show_selected_details(self, *_):
        model = self.selected_model()
        self.remove_button.setEnabled(bool(model and self.can_remove_note_type))
        self.edit_button.setEnabled(bool(model and model.get("mfc_managed_by_addon")))
        self.add_reverse_button.setVisible(can_add_reverse_card(model))
        upgrade_state = self.note_types.currentItem().data(self.UPGRADE_STATE_ROLE) if model else False
        self.update_button.setEnabled(upgrade_state is True)
        self.update_button.setVisible(bool(upgrade_state))
        if isinstance(upgrade_state, str):
            self.update_button.setToolTip(f"Cannot load the packaged upgrade: {upgrade_state}")
        else:
            self.update_button.setToolTip(
                "Update the Material styles for all cards that use the selected note type."
                if model and (note_type_kind(model) == CUSTOM_KIND or upgrade_preference(model) == "css") else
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
        template = "Custom" if kind == CUSTOM_KIND else escape(NOTE_TYPES[kind]["label"])
        if model["type"] == MODEL_CLOZE:
            template = "Cloze"
        if not model.get("mfc_managed_by_addon"):
            template += " (legacy)"
        appearance_lines = [f"Style: {style}", f"Upgrades: {UPGRADE_PREFERENCES[upgrade_preference(model)]}"]
        if len(managed_template_indices(model)) == 2:
            appearance_lines.append("Cards: Front → Back and Back → Front")
        if kind == CUSTOM_KIND:
            if style_application != "tags" and supports_material_style_tags(model):
                appearance_lines.append("Compatible card templates also use style tags.")
            appearance_lines.append(f"Card templates: {len(model['tmpls'])}")
            if custom_stylesheet_parts(model["css"]) is None:
                appearance_lines.append("Material CSS: Managed styles missing")
            elif upgrade_state is True:
                appearance_lines.append("Material CSS: Update available")
            elif upgrade_state is False:
                appearance_lines.append("Material CSS: Up to date")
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
            mode = REVIEW_MODE_CHOICES[settings.get("mfc_recall_mode") is True]
            limit = "Enabled" if settings.get("mfc_limit_selections") is True else "Disabled"
            selection_count = "Enabled" if settings.get("mfc_show_selection_count") is True else "Disabled"
            option_layout = OPTION_LAYOUT_CHOICES.get(settings.get("mfc_option_layout_default"), OPTION_LAYOUT_CHOICES[1])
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
                f"Mode: {mode}",
                f"Limit selections: {limit}",
                f"Show selection count: {selection_count}",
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

    def remove_selected(self):
        model = self.selected_model()
        if model is None or not self.can_remove_note_type:
            return

        count = self.models.use_count(model)
        message = f'Delete the note type "{model["name"]}"?'
        if count:
            affected = "1 note and its cards" if count == 1 else f"{count} notes and their cards"
            message += f"\n\nThis will also delete {affected}."
        if not askUser(message, parent=self, defaultno=True) or not mw.confirm_schema_modification():
            return

        remove_notetype(parent=self, notetype_id=model["id"]).success(lambda _: self.refresh()).run_in_background()

    def edit_selected(self):
        model = self.selected_model()
        if model and EditNoteTypeDialog(self, self.collection, model, self.confirm_overwrite).exec():
            self.refresh()
            mw.reset()

    def add_reverse_card(self):
        model = self.selected_model()
        if not can_add_reverse_card(model):
            return

        try:
            count = count_new_reverse_cards(self.collection, model)
            label = "card" if count == 1 else "cards"
            if not askUser(
                f'Add a reverse card to "{model["name"]}"?\n\n'
                f"This will create {count} new {label} for existing notes with content in Back. "
                "Future notes of this type will also generate a reverse card when Back has content.\n\n"
                "After closing Material Notes, you can undo this from Anki’s Edit menu.",
                parent=self,
                defaultno=True,
            ):
                return
            changed = add_reverse_card_to_note_type(self.models, model["id"])
        except (AnkiError, OSError) as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return

        self.refresh()
        if changed:
            mw.reset()

    def apply_style_to_notes(self):
        if not self.dynamic_note_types:
            return
        selected = self.selected_model()
        try:
            dialog = BulkStyleDialog(
                self, self.collection, self.dynamic_note_types, selected["id"] if selected else None,
            )
            if not dialog.exec():
                return
            count = dialog.apply_style()
        except AnkiError as error:
            showInfo(str(error), parent=self, textFormat="plain")
            return
        if count:
            mw.reset()
            showInfo(f"Updated the style on {count} notes.", parent=self)
        else:
            showInfo("The selected notes already use this style.", parent=self)

    def confirm_overwrite(self, name):
        return confirm_note_type_overwrite(self, name)

    def choose_upgrade_mode(
        self, title, question, css_message, *, css_available, details="",
        full_available=True, full_label="Upgrade templates and CSS",
    ):
        dialog = QMessageBox(self)
        dialog.setWindowTitle(title)
        dialog.setIcon(QMessageBox.Icon.Warning)
        dialog.setTextFormat(Qt.TextFormat.PlainText)
        dialog.setText(question)
        template_warning = (
            "For Basic and Multiple Choice, upgrading templates and CSS can overwrite custom CSS, HTML and JavaScript. "
            if full_available else ""
        )
        dialog.setInformativeText(
            f"{css_message}\n\n"
            f"{template_warning}For Custom types, upgrades refresh only the Material styles. "
            "Upgrades keep your note contents and tags.\n\n"
            "After closing Material Notes, you can undo the upgrade from Anki’s Edit menu."
        )
        if details:
            dialog.setDetailedText(details)
        cancel = dialog.addButton(QMessageBox.StandardButton.Cancel)
        css_button = dialog.addButton("Upgrade CSS only", QMessageBox.ButtonRole.ActionRole)
        modes = {css_button: "css"}
        if full_available:
            full_button = dialog.addButton(full_label, QMessageBox.ButtonRole.ActionRole)
            modes[full_button] = "full"
        css_button.setEnabled(css_available)
        dialog.setDefaultButton(cancel)
        dialog.setEscapeButton(cancel)
        dialog.exec()
        selected = dialog.clickedButton()
        return modes.get(selected)

    def update_selected(self):
        model = self.selected_model()
        if model is None:
            return

        try:
            css = read_model_file(MODEL_DIR / "styles.css")
            css_available = stylesheet_needs_upgrade(model, css)
            preference = upgrade_preference(model)
            question = f'Upgrade "{model["name"]}"?'
            if preference == "skip":
                question += "\n\nThis type is set to Skip upgrades. Your choice applies only to this upgrade."
            if note_type_kind(model) == CUSTOM_KIND:
                mode = "css" if askUser(
                    f'{question}\n\n'
                    "Your card templates and CSS outside the Material styles block are preserved.",
                    parent=self, defaultno=True,
                ) else None
            else:
                mode = self.choose_upgrade_mode(
                    "Upgrade note type", question,
                    "Upgrade CSS only replaces the stylesheet, including any custom CSS. It keeps your card HTML."
                    if css_available else "The CSS is already up to date.",
                    css_available=css_available,
                    full_available=preference != "css",
                )
            if mode is None:
                return
            status = update_note_type(
                self.models, model, css, lambda _: True, css_only=preference == "css" or mode == "css",
            )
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
                if note_type_kind(model) == CUSTOM_KIND:
                    message += "\nMaterial styles updated."
                else:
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

    def upgrade_all(self):
        try:
            css = read_model_file(MODEL_DIR / "styles.css")
            preferred_upgrades = []
            css_upgrades = []
            details = []
            for model in managed_note_types(self.models):
                preference = upgrade_preference(model)
                if preference == "skip":
                    continue
                _, upgraded, _ = prepare_note_type_upgrade(self.models, model, css, css_only=preference == "css")
                if upgraded is None:
                    continue
                preferred_upgrades.append(upgraded)
                if preference == "css":
                    details.append(f'{model["name"]} · CSS only')
                    styled = upgraded
                else:
                    details.append(model["name"])
                    _, styled, _ = prepare_note_type_upgrade(self.models, model, css, css_only=True)
                if styled is not None:
                    css_upgrades.append(styled)
        except OSError as error:
            showInfo(f"Could not prepare the upgrades.\n{error}", parent=self, textFormat="plain")
            return

        if not preferred_upgrades:
            self.refresh()
            return

        css_count = len(css_upgrades)
        css_message = (
            f"CSS updates are available for {css_count} of these note types. "
            "Upgrade CSS only keeps the card HTML."
            if css_count else "The CSS is already up to date for these note types."
        )
        css_only_count = sum(upgrade_preference(model) == "css" for model in preferred_upgrades)
        if css_only_count:
            css_message += "\n\nTypes set to CSS only will keep their templates with either choice."
        mode = self.choose_upgrade_mode(
            "Upgrade all note types", f"Upgrade {len(preferred_upgrades)} pending note types?", css_message,
            css_available=bool(css_upgrades),
            details="\n".join(details),
            full_available=css_only_count < len(preferred_upgrades),
            full_label="Upgrade using preferences" if css_only_count else "Upgrade templates and CSS",
        )
        if mode is None:
            return

        upgrades = css_upgrades if mode == "css" else preferred_upgrades
        undo_step = None
        updated_count = 0
        failure = ""
        try:
            for upgraded in upgrades:
                self.models.update_dict(upgraded)
                updated_count += 1
                if undo_step is None:
                    undo_step = self.collection.undo_status().last_step
                else:
                    self.collection.merge_undo_entries(undo_step)
        except AnkiError as error:
            failure = f'\nUpgrade stopped at "{upgraded["name"]}".\n{error}'

        self.refresh()
        if updated_count:
            mw.reset()
        label = "note type" if updated_count == 1 else "note types"
        showInfo(f"Upgraded {updated_count} {label}.{failure}", parent=self, textFormat="plain")


def show_note_types():
    if mw.col is not None:
        NoteTypesDialog(mw, mw.col).exec()


def setup_menu():
    action = QAction("Material Notes…", mw)
    action.triggered.connect(show_note_types)
    mw.form.menuTools.addAction(action)


def template_uses_material_style_tags(html, *, custom):
    for _, classes in re.findall(r'''(?<![\w-])class\s*=\s*(["'])(.*?)\1''', html, re.DOTALL):
        tokens = set(classes.split())
        if custom:
            if "mfc-custom" in tokens or ("note" in tokens and tokens.intersection(("front", "back"))):
                # A fixed conversion wrapper can contain an old tag-driven frame.
                return "{{Tags}}" in tokens
        elif {"note", "{{Tags}}"} <= tokens:
            return True
    return False


def supports_material_style_tags(model):
    if not (model.get("mfc_managed_by_addon") or r".Material\:\:note-" in model.get("css", "")):
        return False
    custom = note_type_kind(model) == CUSTOM_KIND
    return any(
        template_uses_material_style_tags(template[side], custom=custom)
        for template in model["tmpls"]
        for side in ("qfmt", "afmt")
    )


def supports_multiple_choice_tags(model):
    return any(
        "{{Tags}}" in template["qfmt"] and "data-mc-front" in template["qfmt"]
        for template in model["tmpls"]
    )


class LayoutSuggestion(NamedTuple):
    note_id: int
    layout: int
    default_layout: int
    question: str
    options: tuple[str, ...]
    option_size: int | None
    apply_layout: bool

    def tag_updates(self):
        updates = {"note-layout": str(self.layout)} if self.apply_layout else {}
        if self.option_size:
            updates["note-option-size"] = str(self.option_size)
        return updates


def layout_field_text(value, preserve_breaks=True):
    html = re.sub(r"<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>", "", value, flags=re.IGNORECASE | re.DOTALL)
    if preserve_breaks:
        html = LAYOUT_LINE_BREAK.sub("\n", html)
    return unescape(re.sub(r"</?[a-z][^>]*>", "", html, flags=re.IGNORECASE))


class LayoutImageOption(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.image_count = 0
        self.has_other_content = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "img" and any(name == "src" and (value or "").strip() for name, value in attrs):
            self.image_count += 1
        elif tag not in {"a", "b", "br", "div", "em", "font", "i", "p", "span", "strong", "u"}:
            self.has_other_content = True

    def handle_data(self, data):
        if data.strip():
            self.has_other_content = True


def suggest_note_layout(note, supports_binary, default_layout, supports_option_size):
    tags = {tag.casefold().removeprefix("material::") for tag in note.tags}
    has_layout_tag = any(tag.startswith("note-layout-") for tag in tags)
    can_suggest_size = supports_option_size and not any(tag.startswith("note-option-size-") for tag in tags)
    explicit_layout = multiple_choice_note_setting(note.tags, "note-layout", {"1", "2", "3"})
    if has_layout_tag and (explicit_layout != "2" or not can_suggest_size):
        return None
    fields = dict(note.items())
    options = {}
    compact_text = True
    all_image_options = True
    for letter in "ABCDEFGHIJ":
        raw = fields.get(f"Option {letter}", "")
        visible = layout_field_text(raw)
        text = re.sub(r"[ \t\n\r\f]+", " ", visible).strip()
        has_media = bool(LAYOUT_MEDIA.search(raw))
        if not text and not has_media:
            # Mandatory options always render. Some empty-looking HTML also renders in optional fields.
            if letter in "AB" or re.sub(r"<br\s*/?>", "", raw, flags=re.IGNORECASE).strip():
                return None
            continue
        options[letter] = text or "[Media]"
        compact_text = compact_text and not has_media and "\n" not in visible.strip()
        if all_image_options and has_media:
            image_option = LayoutImageOption(raw)
            all_image_options = image_option.image_count == 1 and not image_option.has_other_content
        else:
            all_image_options = False

    answer_key = layout_field_text(fields.get("Correct Answers", ""), preserve_breaks=False)
    if not LAYOUT_ANSWER_KEY.fullmatch(answer_key):
        return None
    number_to_letter = {str(index): letter for index, letter in enumerate("ABCDEFGHIJ", start=1)}
    correct = {
        number_to_letter.get(token.lstrip("0"), token)
        for token in re.findall(r"[A-Z]|[0-9]+", answer_key.upper())
    }
    if not correct <= options.keys():
        return None

    choices = tuple(options.values())
    option_size = suggest_option_size(choices) if compact_text and can_suggest_size else None
    binary = (
        compact_text and supports_binary and len(choices) == 2 and len(correct) == 1
        and all(len(choice) <= BINARY_OPTION_LENGTH for choice in choices)
    )
    if has_layout_tag or (default_layout == 2 and option_size):
        layout = 2
    elif binary:
        layout = 3
    elif all_image_options or (compact_text and all(fits_two_column_option(choice) for choice in choices)):
        layout = 2
    else:
        layout = 1
    if layout != 2:
        option_size = None
    if has_layout_tag and not option_size:
        return None
    apply_layout = not has_layout_tag and not (option_size and default_layout == 2)
    question = " ".join(layout_field_text(fields.get("Question", "")).split())
    return LayoutSuggestion(note.id, layout, default_layout, question, choices, option_size, apply_layout)


def suggest_option_size(choices):
    longest = max(map(len, choices))
    if longest > OPTION_SIZE_MAX_LENGTH:
        return None
    for pattern, size in OPTION_SIZE_FORMATS:
        if all(pattern.fullmatch(choice) for choice in choices):
            return size
    if all(OPTION_SIZE_PERCENTAGE.fullmatch(choice) for choice in choices):
        return 3 if all(len(choice.removesuffix("%").rstrip()) <= 3 for choice in choices) else 2
    if longest <= 4 and all(choice.isalpha() for choice in choices):
        return 3 if longest <= 3 else 2
    if all(OPTION_SIZE_FRACTION.fullmatch(choice) for choice in choices):
        return 3 if longest <= 3 else 2
    symbols = {option_currency_symbol(choice) for choice in choices}
    if len(symbols) == 1 and None not in symbols:
        symbol = symbols.pop()
        amounts = [choice.strip(symbol).strip() for choice in choices]
        return 3 if all(len(amount) <= 2 and amount.isdecimal() for amount in amounts) else 2
    return None


def option_currency_symbol(text):
    match = OPTION_SIZE_CURRENCY.fullmatch(text)
    if match:
        prefix, suffix = match.groups()
        symbol = prefix or suffix
        if symbol and not (prefix and suffix) and category(symbol) == "Sc":
            return symbol
    return None


def fits_two_column_option(text):
    words = text.split(" ")
    # Leave room for a standalone number and its text to stay on the same line.
    has_number_and_text = any(word.isdecimal() for word in words) and any(char.isalpha() for char in text)
    length_limit = TWO_COLUMN_NUMBER_AND_TEXT_LENGTH if has_number_and_text else TWO_COLUMN_OPTION_LENGTH
    return (
        len(text) <= length_limit
        and len(words) <= TWO_COLUMN_OPTION_WORDS
        and all(len(word) <= TWO_COLUMN_WORD_LENGTH for word in words)
    )


def scan_layout_suggestions(collection, note_ids):
    settings_by_type = {}
    for note_id in note_ids:
        try:
            note = collection.get_note(note_id)
        except NotFoundError:
            continue
        if note.mid not in settings_by_type:
            model = note.note_type()
            settings = None
            if model and supports_multiple_choice_tags(model):
                front = model["tmpls"][0]["qfmt"]
                if "mc-two-columns" in front:
                    default_layout = int(multiple_choice_default_choices(model)["note-layout"])
                    settings = (
                        "mc-binary" in front,
                        default_layout,
                        "mcOptionSize" in front and "data-mc-option-size" in model["css"],
                    )
            settings_by_type[note.mid] = settings
        settings = settings_by_type[note.mid]
        if settings is not None:
            suggestion = suggest_note_layout(note, *settings)
            if suggestion is not None:
                yield note, suggestion


class LayoutSuggestionsDialog(QDialog):
    def __init__(self, parent, suggestions):
        super().__init__(parent)
        self.setWindowTitle("Suggest layouts")
        self.resize(900, 460)
        self.rows = []
        self.group_buttons = {}
        selection_buttons = QHBoxLayout()

        tree = QTreeWidget()
        tree.setHeaderLabels(["Apply", "Question", "Options", "Note type default", "Option size"])
        tree.setTreePosition(1)
        tree.header().setSectionsMovable(False)
        tree.header().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        tree.header().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        tree.header().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        tree.header().setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        tree.header().setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        tree.header().setStretchLastSection(False)
        for layout_id, name in OPTION_LAYOUT_CHOICES.items():
            group = [suggestion for suggestion in suggestions if suggestion.layout == layout_id]
            if not group:
                continue
            section = QTreeWidgetItem(tree, ["", f"{name} ({len(group)})"])
            group_checkbox = self.add_apply_checkbox(tree, section, f"Select or clear all {name} suggestions")
            checkboxes = []
            for suggestion in sorted(group, key=lambda item: item.question.casefold()):
                question = suggestion.question or "[No question text]"
                options = "  ·  ".join(suggestion.options)
                default_layout = OPTION_LAYOUT_CHOICES[suggestion.default_layout]
                option_size = OPTION_SIZE_CHOICES.get(suggestion.option_size, "")
                row = QTreeWidgetItem(section, ["", question, options, default_layout, option_size])
                row.setToolTip(1, f"<qt>{escape(question)}</qt>")
                row.setToolTip(2, "<qt>" + "<br>".join(map(escape, suggestion.options)) + "</qt>")
                if not suggestion.apply_layout:
                    row.setToolTip(4, "Apply this option size using the existing two-column layout.")
                checkbox = self.add_apply_checkbox(tree, row, f"Apply to {question}")
                checkboxes.append(checkbox)
                self.rows.append((checkbox, suggestion))
            button = QPushButton()
            button.setAutoDefault(False)
            button.clicked.connect(lambda _checked, items=checkboxes: self.toggle_group(items))
            group_checkbox.clicked.connect(lambda _checked, items=checkboxes: self.toggle_group(items))
            selection_buttons.addWidget(button)
            self.group_buttons[layout_id] = (button, group_checkbox, checkboxes)
        selection_buttons.addStretch()
        tree.expandAll()

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
        self.apply_button = buttons.addButton("Apply suggestions", QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setDefault(True)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        self.selection_timer = QTimer(self)
        self.selection_timer.setSingleShot(True)
        self.selection_timer.timeout.connect(self.update_apply_button)
        for checkbox, _ in self.rows:
            checkbox.toggled.connect(lambda: self.selection_timer.start(0))
        self.update_apply_button()

        instructions = QLabel(
            "Review the suggested layouts and option sizes, then select individual notes or whole "
            "groups using the Apply checkboxes or the group buttons. Applying suggestions adds tags."
        )
        instructions.setWordWrap(True)
        layout = QVBoxLayout(self)
        layout.addWidget(instructions)
        layout.addLayout(selection_buttons)
        layout.addWidget(tree)
        layout.addWidget(buttons)

    def add_apply_checkbox(self, tree, item, label):
        checkbox = QCheckBox()
        checkbox.setAccessibleName(label)
        item.setSizeHint(0, checkbox.sizeHint())
        tree.setItemWidget(item, 0, checkbox)
        return checkbox

    def toggle_group(self, checkboxes):
        checked = not all(checkbox.isChecked() for checkbox in checkboxes)
        for checkbox in checkboxes:
            checkbox.setChecked(checked)

    def selected_settings(self):
        return {
            suggestion.note_id: suggestion.tag_updates()
            for checkbox, suggestion in self.rows if checkbox.isChecked()
        }

    def update_apply_button(self):
        for layout_id, (button, group_checkbox, checkboxes) in self.group_buttons.items():
            checked_count = sum(checkbox.isChecked() for checkbox in checkboxes)
            state = Qt.CheckState.Unchecked
            if checked_count == len(checkboxes):
                state = Qt.CheckState.Checked
            elif checked_count:
                state = Qt.CheckState.PartiallyChecked
            group_checkbox.setTristate(state == Qt.CheckState.PartiallyChecked)
            group_checkbox.setCheckState(state)
            action = "Clear" if state == Qt.CheckState.Checked else "Select all"
            button.setText(f"{action}: {OPTION_LAYOUT_CHOICES[layout_id]} ({len(checkboxes)})")
        selected = len(self.selected_settings())
        self.apply_button.setText(f"Apply suggestions ({selected})")
        self.apply_button.setEnabled(bool(selected))


def apply_layout_suggestions(collection, selected):
    notes = []
    for note, suggestion in scan_layout_suggestions(collection, selected):
        updates = suggestion.tag_updates()
        if selected[note.id] == updates:
            note.tags = replace_multiple_choice_tags(note.tags, updates)
            notes.append(note)
    return collection.update_notes(notes)


def suggest_browser_layouts(browser, note_ids):
    def review(suggestions):
        if not suggestions:
            showInfo("No layout or option size suggestions for the selected notes.", parent=browser)
            return
        dialog = LayoutSuggestionsDialog(browser, suggestions)
        if dialog.exec():
            selected = dialog.selected_settings()
            CollectionOp(browser, lambda col: apply_layout_suggestions(col, selected)).run_in_background()

    QueryOp(
        parent=browser,
        op=lambda col: [suggestion for _, suggestion in scan_layout_suggestions(col, note_ids)],
        success=review,
    ).with_progress("Checking option layouts…").run_in_background()


def update_browser_notes(browser, updated):
    if updated:
        CollectionOp(browser, lambda col: col.update_notes(updated)).run_in_background()
    else:
        showInfo("No changes were needed.", parent=browser)


def apply_style_to_browser_selection(browser, notes, note_types, skipped):
    try:
        dialog = BulkStyleDialog(browser, browser.col, note_types, selection=notes, skipped=skipped)
        if not dialog.exec():
            return
        updated = dialog.notes_with_updated_style()
    except AnkiError as error:
        showInfo(str(error), parent=browser, textFormat="plain")
        return
    update_browser_notes(browser, updated)


def edit_browser_multiple_choice_settings(browser, notes, skipped):
    dialog = MultipleChoiceTagsDialog(browser, notes, skipped)
    if not dialog.exec():
        return
    settings = dialog.selected_settings()
    try:
        updated = notes_with_updated_tags(
            browser.col, (note.id for note in notes), lambda tags: replace_multiple_choice_tags(tags, settings),
        )
    except AnkiError as error:
        showInfo(str(error), parent=browser, textFormat="plain")
        return
    update_browser_notes(browser, updated)


def confirm_recall_mode_bulk(parent, note_ids):
    unique_ids = sorted(set(note_ids))
    if not unique_ids:
        return False
    return askUser(f"Change Study mode for {len(unique_ids)} compatible Multiple Choice notes?", parent=parent)


def apply_recall_mode_bulk(parent, collection, note_ids, mode):
    if not confirm_recall_mode_bulk(parent, note_ids):
        return
    try:
        changed = update_recall_mode_tags(collection, note_ids, mode)
    except AnkiError as error:
        showInfo(str(error), parent=parent, textFormat="plain")
        return
    if changed and getattr(mw, "state", None) == "deckBrowser":
        mw.deckBrowser.refresh()
    tooltip(f"Updated {changed} notes", parent=parent)


def add_recall_mode_submenu(menu, parent, collection, note_ids):
    unique_ids = sorted(set(note_ids))
    if not unique_ids:
        return None
    submenu = QMenu("Study mode", menu)
    menu.addMenu(submenu)
    for label, mode in (("MCQs", "mcqs"), ("Recall", "recall"), ("Reset to note type default", "reset")):
        action = submenu.addAction(label)
        action.triggered.connect(
            lambda _checked=False, mode=mode: apply_recall_mode_bulk(parent, collection, unique_ids, mode)
        )
    return submenu


def can_convert_to_material(model):
    return (
        ChangeNotetypeDialog is not None and model["type"] in (MODEL_STD, MODEL_CLOZE)
        and not model.get("mfc_managed_by_addon") and not supports_multiple_choice_tags(model)
    )


def stock_basic_template_count(collection, source):
    count = len(source["tmpls"])
    if source["type"] != MODEL_STD or count not in (1, 2) or [field["name"] for field in source["flds"]] != ["Front", "Back"]:
        return 0
    stock_kind = StockNotetypeKind.KIND_BASIC if count == 1 else StockNotetypeKind.KIND_BASIC_AND_REVERSED
    stock = json.loads(collection._backend.get_stock_notetype_legacy(stock_kind))
    if any(source.get(key) != stock.get(key) for key in ("sortf", "did", "latexPre", "latexPost", "latexsvg")):
        return 0
    if source["css"].strip() != stock["css"].strip():
        return 0
    for group in ("flds", "tmpls"):
        for current, default in zip(source[group], stock[group]):
            if any(current.get(key) != value for key, value in default.items() if key not in ("ord", "id")):
                return 0
    return count


def material_basic_destination(models, appearance, count, css, style_application="fixed"):
    forward = template_content(NOTE_TYPES["basic"], appearance, style_application)
    formats = [forward, reverse_basic_template(forward)] if count == 2 else [forward]
    for model in managed_note_types(models):
        templates = model["tmpls"]
        if (
            note_type_kind(model) == "basic" and model["type"] == MODEL_STD
            and [field["name"] for field in model["flds"]] == ["Front", "Back"]
            and model.get("mfc_style_application") == style_application and model["css"] == css
            and [template["name"] for template in templates] == ["Card 1", "Reverse"][:count]
            and template_content_hash(templates) == template_content_hash(formats)
        ):
            return model
    name = suggest_note_type_name(
        models, "basic", style_application, appearance["palette"], appearance["finish"], generate_reverse=count == 2,
    )
    return create_note_type(models, "basic", name, appearance, style_application, generate_reverse=count == 2)


def custom_template_opening(side, appearance, style_application, fields_layout=False):
    classes = template_style_classes(appearance, style_application)
    if fields_layout:
        return f'<div class="note {side}{classes}">'
    return f'<div class="{side} mfc-custom{classes}"><div class="body">'


def template_field_blocks(html, fields):
    # Only field expressions in the visible template body become rows.
    body = re.sub(
        r"<!--.*?-->|<(script|style|template)\b[^>]*>.*?</\1\s*>|</?[a-z][^>]*>",
        "", html, flags=re.IGNORECASE | re.DOTALL,
    )
    sections = []
    blocks = {}
    for match in re.finditer(r"\{\{\s*([^{}]+?)\s*\}\}", body):
        expression = match[1]
        if expression.startswith(("#", "^")):
            sections.append((expression[0], expression[1:].strip()))
        elif expression.startswith("/"):
            if sections and sections[-1][1] == expression[1:].strip():
                sections.pop()
        elif expression.rsplit(":", 1)[-1].strip() in fields:
            blocks.setdefault((expression, tuple(sections)), None)
    return blocks


def material_field_template(html, fields, basic, side):
    rows = []
    for (expression, sections) in template_field_blocks(html, fields):
        content = "<div>{{" + expression + "}}</div>"
        for operator, field in reversed(sections):
            content = "{{" + operator + field + "}}" + content + "{{/" + field + "}}"
        rows.append(content)

    field_rows = "\n        " + "\n        ".join(rows) + "\n    " if rows else ""
    if side == "front":
        return basic["qfmt"].replace("{{Front}}", field_rows) if rows else ""
    return basic["afmt"].replace("{{Back}}", field_rows)


def styled_custom_model(models, source, appearance, css, style_application="fixed"):
    model = models.copy(source, add=False)
    model["name"] = f'{source["name"]} (Material)'
    model.pop("originalStockKind", None)
    model["mfc_managed_by_addon"] = True
    model["mfc_kind"] = CUSTOM_KIND
    model["mfc_style_application"] = style_application
    model["mfc_appearance"] = appearance
    model["mfc_custom_source_id"] = source["id"]
    model["mfc_custom_layout"] = "fields"
    fields = {field["name"] for field in model["flds"]}
    basic = template_content(NOTE_TYPES["basic"], appearance, style_application)
    if model["type"] == MODEL_CLOZE:
        # Cloze renders the same field with its deletion revealed on the answer.
        basic["afmt"] = basic["afmt"].replace('    {{FrontSide}}\n    <hr id="answer">\n', "")
    for template in model["tmpls"]:
        for field, side in TEMPLATE_SIDES:
            if template.get(field):
                template[field] = material_field_template(template[field], fields, basic, side)
        if not template["qfmt"]:
            raise ValueError(f'No visible fields were detected on the front of "{template["name"]}". '
                             "Add the fields in Anki’s Cards editor before converting.")
        if not template["afmt"]:
            template["afmt"] = basic["afmt"].replace("{{Back}}", "")
    model["css"] = ""
    model["css"] = updated_custom_stylesheet(model, css)
    return model


def material_custom_destination(models, model):
    keys = ("type", "flds", "tmpls", "css", "sortf", "did", "latexPre", "latexPost", "latexsvg")
    for current in managed_note_types(models):
        if (
            note_type_kind(current) == CUSTOM_KIND
            and current.get("mfc_custom_source_id") == model["mfc_custom_source_id"]
            and current.get("mfc_style_application") == model["mfc_style_application"]
            and all(current.get(key) == model.get(key) for key in keys)
        ):
            return current
    base_name = model["name"]
    suffix = 2
    while models.by_name(model["name"]):
        model["name"] = f"{base_name} ({suffix})"
        suffix += 1
    models.add(model)
    return model


class MaterialConversionPreview(QDialog):
    def __init__(self, parent, browser, note_ids, model, initial_tag_appearance=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.browser = browser
        self.note_ids = note_ids
        self.model = model
        self.initial_tag_appearance = initial_tag_appearance
        self.samples = {}
        self.card = None
        self.setWindowTitle("Material card preview")
        self.resize(680, 480)
        self.template = QComboBox()
        if model["type"] == MODEL_CLOZE:
            ordinals = browser.col.db.list(
                f"SELECT DISTINCT ord FROM cards WHERE nid IN {ids2str(note_ids)} ORDER BY ord"
            )
            for ordinal in ordinals:
                self.template.addItem(f"c{ordinal + 1}", ordinal)
        else:
            for ordinal, template in enumerate(model["tmpls"]):
                self.template.addItem(template["name"], ordinal)
        self.side = QComboBox()
        self.side.addItems(["Front", "Back"])
        controls = QFormLayout()
        controls.addRow("Cloze deletion" if model["type"] == MODEL_CLOZE else "Card template", self.template)
        controls.addRow("Side", self.side)
        self.web = AnkiWebView(self, kind=AnkiWebViewKind.PREVIEWER)
        self.web.stdHtml(
            browser.mw.reviewer.revHtml(),
            css=["css/reviewer.css"],
            js=["js/mathjax.js", "js/vendor/mathjax/tex-chtml-full.js", "js/reviewer.js"],
            context=browser.mw.reviewer,
        )
        self.web.set_bridge_command(self.on_card_command, self)
        self.finished.connect(self.web.cleanup)
        close = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        close.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addLayout(controls)
        layout.addWidget(self.web, 1)
        layout.addWidget(close)
        self.template.currentIndexChanged.connect(self.render_card)
        self.side.currentIndexChanged.connect(self.render_card)
        self.render_card()

    def on_card_command(self, command):
        if command.startswith("play:") and self.card:
            play_clicked_audio(command, self.card)

    def render_card(self):
        ordinal = self.template.currentData()
        if ordinal is None:
            return
        if ordinal not in self.samples:
            # Prefer a selected note that actually generates this card.
            sample = self.browser.col.db.scalar(
                f"SELECT nid FROM cards WHERE ord = ? AND nid IN {ids2str(self.note_ids)} ORDER BY nid LIMIT 1",
                ordinal,
            )
            note = self.browser.col.get_note(sample or self.note_ids[0])
            if self.initial_tag_appearance is not None:
                note.tags = replace_style_tags(note.tags, **self.initial_tag_appearance)
            self.samples[ordinal] = note.ephemeral_card(ordinal, custom_note_type=self.model, fill_empty=not sample)
        self.card = self.samples[ordinal]
        question, answer = (
            re.sub(r"\[\[type:[^\]]*\]\]", "", self.browser.mw.prepare_card_text_for_display(side))
            for side in (self.card.question(), self.card.answer())
        )
        body = json.dumps(theme_manager.body_classes_for_card_ord(ordinal))
        if self.side.currentIndex() == 0:
            self.web.eval(f"_showQuestion({json.dumps(question)}, {json.dumps(answer)}, {body});")
        else:
            self.web.eval(f"_showAnswer({json.dumps(answer)}, {body});")


class ConvertMaterialDialog(QDialog):
    def __init__(self, browser, source, note_ids, basic_count, css):
        super().__init__(browser)
        self.browser = browser
        self.source = source
        self.note_ids = note_ids
        self.basic_count = basic_count
        self.css = css
        self.setWindowTitle("Convert to Material")
        self.setMinimumWidth(360)
        self.appearance = AppearanceControls(
            allow_anki=False,
            tag_help_text="The chosen style replaces existing Material style tags on the converted notes.",
        )

        form = QFormLayout()
        name = QLabel(source["name"])
        name.setTextFormat(Qt.TextFormat.PlainText)
        form.addRow("Source note type", name)
        form.addRow("Notes in scope", QLabel(str(len(note_ids))))
        template = {0: "Custom", 1: "Basic", 2: "Basic + Reverse"}[basic_count]
        if source["type"] == MODEL_CLOZE:
            template = "Cloze"
        form.addRow("Material template", QLabel(template))

        hint = QLabel(
            "Material Notes reuses a matching type or creates one. "
            "Review the field and card mapping in Anki before confirming."
        )
        hint.setWordWrap(True)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel)
        preview = buttons.addButton("Preview cards…", QDialogButtonBox.ButtonRole.ActionRole)
        preview.setAutoDefault(False)
        preview.clicked.connect(self.preview)
        buttons.addButton("Continue…", QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setDefault(True)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(self.appearance)
        if not basic_count:
            warning = QLabel(
                ("Cloze deletions continue to generate cards by group. " if source["type"] == MODEL_CLOZE else "")
                + "Material uses the fields from each side in their original order. "
                "Recreate any custom layout or styling in Anki’s Cards editor."
            )
            warning.setWordWrap(True)
            layout.addWidget(warning)
            guide = QLabel(f'<a href="{DOCUMENTATION_URL}card-styling">Material styles and classes ↗</a>')
            guide.setOpenExternalLinks(True)
            layout.addWidget(guide)
        layout.addWidget(hint)
        layout.addWidget(buttons)
        self.appearance.style_application.toggled.connect(self.fit_content)

    def fit_content(self):
        layout = self.layout()
        layout.activate()
        width = self.width()
        self.resize(width, layout.totalHeightForWidth(width))

    def preview(self):
        appearance = self.appearance.selected_appearance()
        style_application = self.appearance.style_application_value()
        try:
            if self.basic_count:
                model = deepcopy(self.source)
                model["css"] = self.css
                forward = template_content(NOTE_TYPES["basic"], appearance, style_application)
                model["tmpls"][0].update(forward)
                if self.basic_count == 2:
                    model["tmpls"][1].update(reverse_basic_template(forward))
            else:
                model = styled_custom_model(self.browser.col.models, self.source, appearance, self.css, style_application)
            dialog = MaterialConversionPreview(
                self, self.browser, self.note_ids, model,
                initial_tag_appearance=appearance if style_application == "tags" else None,
            )
            dialog.open()
        except (AnkiError, OSError, ValueError) as error:
            showInfo(str(error), parent=self, textFormat="plain")


def convert_notes_with_style_tags(collection, request, appearance):
    changes = collection.models.change_notetype_of_notes(request)
    undo_step = collection.undo_status().last_step
    try:
        notes = notes_with_updated_tags(collection, request.note_ids, lambda tags: replace_style_tags(tags, **appearance))
        if not notes:
            return changes
        collection.update_notes(notes)
    except AnkiError:
        if collection.undo_status().last_step == undo_step:
            collection.undo()
        raise
    return collection.merge_undo_entries(undo_step)


def open_material_conversion(browser, note_ids, source, destination, initial_tag_appearance=None):
    class MaterialChangeNotetypeDialog(ChangeNotetypeDialog):
        def _setup_ui(self, notetype_id):
            # Anki accepts the destination as the second segment of this native route.
            super()._setup_ui(f"{notetype_id}/{destination['id']}")

        def save(self, data):
            if initial_tag_appearance is None:
                return super().save(data)
            request = ChangeNotetypeRequest.FromString(data)
            if request.new_notetype_id != destination["id"]:
                return super().save(data)
            if not self.mw.confirm_schema_modification():
                return
            request.note_ids.extend(note_ids)

            def on_done(_):
                tooltip(f"Updated {len(note_ids)} notes", parent=browser)
                self.reject()

            CollectionOp(
                self, lambda col: convert_notes_with_style_tags(col, request, initial_tag_appearance),
            ).success(on_done).run_in_background()

    MaterialChangeNotetypeDialog(browser, browser.mw, note_ids, source["id"])


def convert_browser_notes_to_material(browser, note_ids, source):
    try:
        css = read_model_file(MODEL_DIR / "styles.css")
        basic_count = stock_basic_template_count(browser.col, source)
        dialog = ConvertMaterialDialog(browser, source, note_ids, basic_count, css)
    except (AnkiError, OSError) as error:
        showInfo(str(error), parent=browser, textFormat="plain")
        return
    dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
    dialog.accepted.connect(lambda: finish_material_conversion(dialog))
    dialog.open()


def finish_material_conversion(dialog):
    browser = dialog.browser
    appearance = dialog.appearance.selected_appearance()
    style_application = dialog.appearance.style_application_value()
    try:
        models = browser.col.models
        if dialog.basic_count:
            destination = material_basic_destination(
                models, appearance, dialog.basic_count, dialog.css, style_application,
            )
        else:
            model = styled_custom_model(models, dialog.source, appearance, dialog.css, style_application)
            destination = material_custom_destination(models, model)
    except (AnkiError, OSError, ValueError) as error:
        showInfo(str(error), parent=browser, textFormat="plain")
        return
    open_material_conversion(
        browser, dialog.note_ids, dialog.source, destination,
        initial_tag_appearance=appearance if style_application == "tags" else None,
    )


def add_browser_material_actions(browser, menu):
    note_ids = list(dict.fromkeys(browser.selected_notes()))
    style_notes = []
    choice_notes = []
    compatibility = {}
    selected_models = {}
    style_types = {}
    for note_id in note_ids:
        note = browser.col.get_note(note_id)
        if note.mid not in compatibility:
            model = note.note_type()
            selected_models[note.mid] = model
            compatible_style = bool(model and supports_material_style_tags(model))
            compatible_choices = bool(model and supports_multiple_choice_tags(model))
            compatibility[note.mid] = (compatible_style, compatible_choices)
            if compatible_style:
                style_types[note.mid] = model
        compatible_style, compatible_choices = compatibility[note.mid]
        if compatible_style:
            style_notes.append(note)
        if compatible_choices:
            choice_notes.append(note)
    source = next(iter(selected_models.values())) if len(selected_models) == 1 else None
    can_convert = source is not None and can_convert_to_material(source)
    if style_notes or choice_notes or can_convert:
        menu.addSeparator()
    if style_notes:
        models = sorted(style_types.values(), key=lambda model: model["name"].casefold())
        action = menu.addAction("Apply Material style…")
        action.triggered.connect(
            lambda: apply_style_to_browser_selection(browser, style_notes, models, len(note_ids) - len(style_notes))
        )
    if can_convert:
        action = menu.addAction("Convert to Material…")
        action.triggered.connect(
            lambda: browser.editor.call_after_note_saved(
                # Leave the editor's JavaScript callback before creating a web view.
                lambda: QTimer.singleShot(0, lambda: convert_browser_notes_to_material(browser, note_ids, source))
            )
        )
    if choice_notes:
        menu.addSeparator()
        add_recall_mode_submenu(menu, browser, browser.col, [note.id for note in choice_notes])
        action = menu.addAction("Edit Multiple Choice settings…")
        action.triggered.connect(
            lambda: edit_browser_multiple_choice_settings(browser, choice_notes, len(note_ids) - len(choice_notes))
        )
        action = menu.addAction("Suggest layouts…")
        action.triggered.connect(
            lambda: browser.editor.call_after_note_saved(
                lambda: suggest_browser_layouts(browser, [note.id for note in choice_notes])
            )
        )


def deck_recall_counts(collection):
    defaults = {
        model["id"]: multiple_choice_template_settings(model).get("mfc_recall_mode") is True
        for model in collection.models.all() if supports_multiple_choice_tags(model)
    }
    if not defaults:
        return {}

    deck_ids = {deck.name: deck.id for deck in collection.decks.all_names_and_ids()}
    ancestors = {}
    for name, deck_id in deck_ids.items():
        parts = name.split("::")
        ancestors[deck_id] = [
            deck_ids[parent] for end in range(1, len(parts) + 1)
            if (parent := "::".join(parts[:end])) in deck_ids
        ]

    totals = Counter()
    active = Counter()
    seen = set()
    rows = collection.db.all(f"""
        SELECT DISTINCT c.did, n.id, n.mid, n.tags
        FROM cards c JOIN notes n ON n.id = c.nid
        WHERE n.mid IN {ids2str(defaults)}
    """)
    for deck_id, note_id, model_id, tags in rows:
        override = multiple_choice_note_setting(tags.split(), "note-recall-mode", ("1", "2"))
        recall = override == "2" if override else defaults[model_id]
        for ancestor in ancestors.get(deck_id, ()):
            key = (ancestor, note_id)
            if key in seen:
                continue
            seen.add(key)
            totals[ancestor] += 1
            active[ancestor] += recall
    return {deck_id: (count, totals[deck_id]) for deck_id, count in active.items() if count}


DECK_LINK = re.compile(r"""(onclick="return pycmd\('open:(\d+)'\)">[^<]*</a>)""")


def expanded_parent_deck_ids(nodes):
    for node in nodes:
        if node.children and not node.collapsed:
            yield node.deck_id
            yield from expanded_parent_deck_ids(node.children)


def render_deck_recall_indicators(deck_browser, content):
    counts = deck_recall_counts(deck_browser.mw.col)
    if not counts:
        return
    expanded_parents = set(expanded_parent_deck_ids(deck_browser._render_data.tree.children))

    def add_indicator(match):
        deck_id = int(match[2])
        if deck_id not in counts or deck_id in expanded_parents:
            return match[0]
        active, total = counts[deck_id]
        label = "Recall" if active == total else "Partial recall"
        modifier = "" if active == total else " mfc-deck-recall-partial"
        title = f"{label} · {active} of {total} compatible notes"
        return (
            f'{match[0]} <span class="mfc-deck-recall{modifier}" '
            f'role="img" title="{title}" aria-label="{title}">R</span>'
        )

    content.tree = DECK_LINK.sub(add_indicator, content.tree)
    content.stats += """<style>
        .mfc-deck-recall {
            --recall-ink: var(--fg-subtle, #666);
            display: inline-grid;
            place-items: center;
            box-sizing: border-box;
            inline-size: 1.55em;
            block-size: 1.55em;
            margin-inline-start: .35em;
            vertical-align: .06em;
            font-size: .75em;
            font-weight: 700;
            line-height: 1;
            color: var(--canvas, #fff);
            border: 1px solid var(--recall-ink);
            border-radius: 50%;
            background: var(--recall-ink);
        }
        .mfc-deck-recall-partial {
            color: var(--fg, #202020);
            background: linear-gradient(
                to right, color-mix(in srgb, var(--recall-ink) 32%, transparent) 50%, transparent 50%
            );
        }
    </style>"""


def refresh_deck_recall_indicators(changes, _handler):
    if (changes.note or changes.notetype) and not changes.study_queues and mw.state == "deckBrowser":
        mw.deckBrowser.refresh()


def add_deck_browser_recall_mode_action(menu, deck_id):
    collection = mw.col
    deck = collection.decks.get(deck_id) if deck_id else None
    if not deck:
        return
    # Anki's deck search includes child decks when the deck name ends in *.
    deck_name = deck["name"]
    note_ids = set()
    escaped_deck_name = deck_name.replace('"', '\\"')
    for card_id in collection.find_cards(f'deck:"{escaped_deck_name}*"'):
        card = collection.get_card(card_id)
        note_ids.add(card.nid)
    compatible = []
    for note_id in note_ids:
        note = collection.get_note(note_id)
        model = note.note_type()
        if model and supports_multiple_choice_tags(model):
            compatible.append(note_id)
    if not compatible:
        return
    menu.addSeparator()
    add_recall_mode_submenu(menu, mw, collection, compatible)


gui_hooks.main_window_did_init.append(setup_menu)
gui_hooks.browser_will_show_context_menu.append(add_browser_material_actions)
if hasattr(gui_hooks, "deck_browser_will_show_options_menu"):
    gui_hooks.deck_browser_will_show_options_menu.append(add_deck_browser_recall_mode_action)
gui_hooks.deck_browser_will_render_content.append(render_deck_recall_indicators)
gui_hooks.operation_did_execute.append(refresh_deck_recall_indicators)
