export function initializeMaterialNotesDemo(card) {
const examples = card.querySelectorAll(".card-example");
const notes = card.querySelectorAll(".card-example .note");
const colorSelect = document.querySelector("#color");
const finishes = document.querySelectorAll("[data-finish]");
const templatePreviews = new Map();
const codeHighlightObservers = new WeakMap();
const optionCountPreference = "note-mc-option-count";
const answerModePreference = "note-mc-answer-mode";
const optionLabelPreference = "note-mc-option-labels";
const answerFeedbackPreference = "note-mc-answer-feedback";
const feedbackPalettePreference = "note-mc-feedback-palette";
const feedbackSymbolsPreference = "note-mc-feedback-symbols";
const soundFeedbackPreference = "note-mc-sound-feedback";
const vibrationFeedbackPreference = "note-mc-vibration-feedback";
const optionLayoutPreference = "note-mc-option-layout";
const shuffleDefaultPreference = "note-mc-shuffle-default";
const recallModePreference = "note-mc-recall-mode";
const selectionPreferenceKeys = {
    limitSelections: "note-mc-limit-selections",
    showSelectionCount: "note-mc-show-selection-count",
};
const selectionSettings = Object.fromEntries(Object.entries(selectionPreferenceKeys)
    .map(([setting, key]) => [setting, readPreference(key) === "true"]));
const savedOptionCount = Number(readPreference(optionCountPreference));
const initialOptionCount = Number.isInteger(savedOptionCount) && savedOptionCount >= 2 && savedOptionCount <= 10
    ? savedOptionCount : 4;
const savedAnswerFeedback = readPreference(answerFeedbackPreference);
const savedOptionLayout = readPreference(optionLayoutPreference)
    ?? readPreference("note-mc2-option-layout-multiple-choice-2")
    ?? readPreference("note-mc2-option-layout-multiple-choice-2-single");
let currentOptionLayout = ["1", "2", "3"].includes(savedOptionLayout) ? savedOptionLayout : "1";
let currentShuffleDefault = readPreference(shuffleDefaultPreference) === "true";
let recallMode = readPreference(recallModePreference) === "true";
let currentAnswerFeedback = ["correct-and-errors", "all", "mistakes"].includes(savedAnswerFeedback)
    ? savedAnswerFeedback : "correct-and-errors";
const savedFeedbackPalette = readPreference(feedbackPalettePreference);
let currentFeedbackPalette = ["green-red", "blue-orange", "monochrome"].includes(savedFeedbackPalette)
    ? savedFeedbackPalette : "green-red";
const savedFeedbackSymbols = readPreference(feedbackSymbolsPreference);
let feedbackSymbols = ["none", "symbols", "emoji"].includes(savedFeedbackSymbols)
    ? savedFeedbackSymbols : savedFeedbackSymbols === "true" ? "symbols" : "none";
const savedSoundFeedback = readPreference(soundFeedbackPreference);
let soundFeedback = savedSoundFeedback === "1" ? 1 : 0;
const savedVibrationFeedback = readPreference(vibrationFeedbackPreference);
let vibrationFeedback = savedVibrationFeedback === "1" ? 1 : 0;
const labelStyleValues = ["upper-alpha", "decimal", "arabic-indic", "lower-roman", "lower-greek", "georgian", "armenian", "cjk-ideographic", "hebrew", "japanese-informal", "none"];
const savedOptionLabels = readPreference(optionLabelPreference);
const initialOptionLabels = labelStyleValues.includes(savedOptionLabels) ? savedOptionLabels : "none";
const keys = {
    style: "note-card-style",
    view: "note-view",
    centered: "note-centered",
    templateStyle: "note-template-style",
};
let templateStyle = readPreference(keys.templateStyle) === "tags" ? "tags" : "classes";

function readPreference(key) {
    try {
        const value = localStorage.getItem(key);
        return value ?? (key.startsWith("note-mc-")
            ? localStorage.getItem(key.replace(/^note-mc-/, "note-mc2-")) : null);
    } catch {
        return null;
    }
}

function savePreference(key, value) {
    try {
        localStorage.setItem(key, value);
    } catch {
        // The preview still works when storage is unavailable.
    }
}

function availableFinishes(color) {
    if (color === "anki") return ["base"];
    if (color === "base") return ["base", "filled", "outlined"];
    if (color.startsWith("pattern-")) return ["base", "ribbon"];
    return ["base", "filled", "outlined", "ribbon"];
}

const savedVariant = readPreference(keys.style) ?? readPreference("note-variant") ?? "";
const savedStyle = /^note-(.+)-(base|filled|outlined|ribbon)$/.exec(savedVariant);
const savedPalette = savedStyle?.[1] || savedVariant.replace(/^note-/, "");
colorSelect.value = (savedPalette === "white" ? "inverted" : savedPalette) || "base";

let finish = (colorSelect.value && savedStyle?.[2]) || "base";
if (!colorSelect.value) colorSelect.value = "base";
let appliedVariant = "";

function updateTemplatePreviews() {
    examples.forEach(example => {
        const classes = styleClasses(example.querySelector(".note.front"));
        example.querySelectorAll("[data-template-classes]").forEach(value => {
            value.textContent = classes;
            value.hidden = !classes;
        });
        example.querySelectorAll("[data-no-template-classes]").forEach(empty => {
            empty.hidden = Boolean(classes);
        });
        example.querySelector("[data-fixed-class-label]").hidden = templateStyle === "tags";
        example.querySelector("[data-style-tag-label]").hidden = templateStyle !== "tags";
        const tagFallback = example.querySelector("[data-tag-fallback]");
        tagFallback.hidden = templateStyle !== "tags";
        tagFallback.textContent = classes
            ? "Copy the style tag(s) shown below into the note’s Tags field. Without a palette tag, the card uses the default Base appearance."
            : "The default Base appearance is selected, so no style tag is needed.";
        const tagCopy = example.querySelector("[data-style-tag-copy]");
        if (tagCopy) {
            tagCopy.hidden = templateStyle !== "tags";
            tagCopy.dataset.tags = classes;
            tagCopy.querySelector("[data-copy-style-tags]").disabled = !classes;
        }
    });
    for (const [note, { code, content, raw }] of templatePreviews) {
        if (raw) {
            const classes = styleClasses(note);
            const standalone = content.replace(
                /(<template data-mc-defaults>\s*)([\s\S]*?)(\s*<\/template>)/,
                (_, start, defaults, end) => {
                    const settings = {
                        ...JSON.parse(defaults),
                        recallMode,
                        shuffleOptions: currentShuffleDefault,
                        ...selectionSettings,
                        optionLabels: selectedOptionLabelStyle(),
                        optionLayout: Number(currentOptionLayout),
                        answerFeedback: currentAnswerFeedback,
                        feedbackPalette: currentFeedbackPalette,
                        feedbackSymbols,
                        soundFeedback,
                        vibrationFeedback,
                    };
                    return start + JSON.stringify(settings, null, 4).replace(/\n/g, "\n    ") + end;
                },
            );
            const styled = templateStyle === "tags" ? standalone
                : standalone.replace(/(\bclass="[^"]*)\{\{Tags\}\}([^"]*")/g, `$1${classes}$2`);
            setCodeContent(code, note.closest(".multiple-choice-js-example") ? limitMultipleChoiceTemplate(styled) : styled);
        } else {
            const classes = templateClassName(note);
            const optionStyle = note.closest(".multiple-choice-js-example")
                ? selectedOptionLabelStyle() : null;
            const configuredContent = optionStyle
                ? content.replace(/<ol type="A"[^>]*>/, `<ol type="A" style="list-style-type: ${optionStyle};"${optionStyle === "none" ? ' class="mc-no-labels"' : ""}>`)
                : content;
            setCodeContent(code, '<div class="' + classes + '">\n' + configuredContent + '\n</div>');
        }
    }
}

function limitMultipleChoiceTemplate(template) {
    const count = selectedOptionCount();
    let limited = template;
    for (let index = count; index < 10; index++) {
        const letter = String.fromCharCode(65 + index);
        const field = `Option ${letter}`;
        limited = limited.replace(new RegExp(`\\s*\\{\\{#${field}\\}\\}[\\s\\S]*?\\{\\{/${field}\\}\\}`, "g"), "");
    }
    return limited;
}

function isStyleClass(name) {
    return name.startsWith("note-") || name.startsWith("Material::note-");
}

function styleClasses(note) {
    const centered = "Material::note-centered";
    const classes = Array.from(note.classList)
        .filter(isStyleClass)
        .map(name => name.replace(/^note-/, "Material::note-"));
    const ordered = classes.filter(name => name !== centered);
    if (classes.includes(centered)) ordered.push(centered);
    return ordered.join(" ");
}

function templateClassName(note) {
    const structural = Array.from(note.classList)
        .filter(name => name !== "mc-base-default" && !isStyleClass(name));
    const appearance = templateStyle === "tags" ? "{{Tags}}" : styleClasses(note);
    if (appearance) structural.push(appearance);
    return structural.join(" ");
}

function selectedOptionLabelStyle() {
    return document.querySelector("[data-mc-label-select]")?.value || initialOptionLabels || "none";
}

function selectedOptionCount() {
    return Number(document.querySelector("[data-mc-count-select]")?.value) || initialOptionCount;
}

function updateVariant() {
    const color = colorSelect.value;
    const allowed = availableFinishes(color);
    if (!allowed.includes(finish)) finish = allowed[0];

    const variant = color === "anki" ? "note-anki"
        : color.startsWith("flag-") && finish === "base" ? "note-" + color
        : color === "base" && finish === "base" ? ""
        : "note-" + color + "-" + finish;
    notes.forEach(note => {
        if (appliedVariant) note.classList.remove(appliedVariant);
        note.classList.toggle("mc-base-default", !variant);
        if (variant) note.classList.add(variant);
    });
    appliedVariant = variant;
    updateTemplatePreviews();

    finishes.forEach(button => {
        button.disabled = !allowed.includes(button.dataset.finish);
        button.setAttribute("aria-pressed", button.dataset.finish === finish);
    });
    savePreference(keys.style, variant);
}

colorSelect.addEventListener("change", updateVariant);
finishes.forEach(button => {
    button.addEventListener("click", () => {
        finish = button.dataset.finish;
        updateVariant();
    });
});
updateVariant();

function setupToggle(id, key, initialValue, apply) {
    const button = document.getElementById(id);
    function update(enabled) {
        button.setAttribute("aria-pressed", enabled);
        apply(enabled);
    }
    function select(enabled) {
        update(enabled);
        savePreference(key, enabled);
    }
    update(initialValue);
    button.addEventListener("click", () => {
        select(button.getAttribute("aria-pressed") !== "true");
    });
    return select;
}

card.addEventListener("previewthemechange", () => {
    card.querySelectorAll(".review-window:not(#review-window-template)").forEach(window => {
        window.classList.toggle("nightMode", card.dataset.previewTheme === "dark");
    });
    updateTemplatePreviews();
});

setupToggle("centered", keys.centered, readPreference(keys.centered) === "true", enabled => {
    notes.forEach(note => {
        note.classList.toggle("note-centered", enabled);
    });
    updateTemplatePreviews();
});

const storedView = readPreference(keys.view) ?? readPreference("note-side");
const showAnswer = storedView === "true" || storedView === "back";
const wrongChoices = document.querySelectorAll("[data-preview-wrong-choice]");
const multipleChoicePreviewSelections = new Map();
function setAnswerVisible(enabled) {
    card.classList.toggle("front-side", !enabled);
    if (enabled) card.querySelectorAll(".mc-shortcuts-visible")
        .forEach(list => list.classList.remove("mc-shortcuts-visible"));
    wrongChoices.forEach(choice => choice.classList.toggle("wrong-answer", enabled));
    updateMultipleChoicePreview(enabled);
    if (!enabled) document.querySelectorAll(".multiple-choice-js-example .choice-answer-card")
        .forEach(back => {
            delete back.dataset.mcSoundFeedbackPlayed;
            delete back.dataset.mcVibrationFeedbackPlayed;
        });
    savePreference(keys.view, enabled);
}

function normalizeMultipleChoiceAnswers(raw, available) {
    const text = raw.trim();
    const answerPattern = /^(?:[A-Z]|\d+)(?:(?:\s*,\s*|\s+)(?:[A-Z]|\d+))*$/i;
    if (!text || !answerPattern.test(text)) return [];
    return (text.toUpperCase().match(/[A-Z]|\d+/g) || []).map(token => {
        if (/^[A-Z]$/.test(token)) return token;
        const number = Number(token);
        return number >= 1 && number <= 10 ? String.fromCharCode(64 + number) : null;
    }).filter(choice => choice && available.has(choice));
}

function usesBinaryLayout(example, layout = currentOptionLayout) {
    return layout === "3" && example.dataset.mcSelection === "single";
}

function resetMultipleChoicePreview(example) {
    const back = example.querySelector(".choice-answer-card");
    delete back.dataset.mcSoundFeedbackPlayed;
    delete back.dataset.mcVibrationFeedbackPlayed;
    const list = example.querySelector(".question-options ol");
    const previousOrder = Array.from(list.querySelectorAll("[data-choice]"));
    const canonicalOrder = [...previousOrder].sort((a, b) => a.dataset.choice.localeCompare(b.dataset.choice));
    // Trim before shuffling so the required options and their correct answers stay visible.
    const binary = usesBinaryLayout(example);
    const count = binary ? 2 : selectedOptionCount();
    setMultipleChoiceSample(example, binary ? "binary" : example.dataset.mcSelection);
    const options = canonicalOrder.slice(0, count);
    const available = new Set(options.map(option => option.dataset.choice));
    const answers = example.querySelector('[data-example-field="Correct Answers"]').textContent;
    const correctCount = new Set(normalizeMultipleChoiceAnswers(answers, available)).size;
    if (currentShuffleDefault && !binary) {
        for (let index = options.length - 1; index > 0; index--) {
            const other = Math.floor(Math.random() * (index + 1));
            [options[index], options[other]] = [options[other], options[index]];
        }
        // With two choices, always forcing a different order would just alternate them.
        if (options.length > 2 && options.every((option, index) => option === previousOrder[index])) {
            [options[0], options[1]] = [options[1], options[0]];
        }
    }

    multipleChoicePreviewSelections.delete(example.id);
    previousOrder.forEach(option => {
        const input = option.querySelector("input");
        input.checked = false;
        input.type = correctCount > 1 ? "checkbox" : "radio";
        if (binary) {
            input.setAttribute("aria-label", option.querySelector(".mc-option-content").textContent);
            card.closest(".demo-page")?.translateDemoTree?.(input);
        } else {
            input.removeAttribute("aria-label");
        }
    });
    list.append(...options, ...canonicalOrder.slice(count));
}

function updateMultipleChoicePreview(showAnswer) {
    document.querySelectorAll(".multiple-choice-js-example").forEach(example => {
        const back = example.querySelector(".choice-answer-card");
        back.dataset.mcFeedbackPalette = currentFeedbackPalette;
        const optionList = example.querySelector(".question-options ol");
        const binary = usesBinaryLayout(example);
        const count = binary ? 2 : selectedOptionCount();
        const answers = example.querySelector('[data-example-field="Correct Answers"]')?.textContent.trim() || "";
        const allOptions = Array.from(example.querySelectorAll("[data-choice]"));
        const options = allOptions.slice(0, count);
        const available = new Set(options.map(option => option.dataset.choice));
        const correct = new Set(normalizeMultipleChoiceAnswers(answers, available));
        const selected = multipleChoicePreviewSelections.get(example.id) || new Set();
        const multipleChoiceQuestion = !recallMode && correct.size > 1;
        const interactiveMultiple = multipleChoiceQuestion && !showAnswer;
        const limitSelections = interactiveMultiple && selectionSettings.limitSelections;
        if (limitSelections && selected.size > correct.size) {
            Array.from(selected).slice(correct.size).forEach(choice => selected.delete(choice));
        }
        const selectionCount = example.querySelector(".mc-selection-count");
        selectionCount.hidden = !multipleChoiceQuestion || !selectionSettings.showSelectionCount;
        selectionCount.textContent = selectionCount.hidden ? "" : `(${selected.size}/${correct.size})`;
        const recallPreview = example.querySelector("[data-mc-recall-preview]");
        optionList.closest(".question-card").toggleAttribute("data-mc-recall-front", recallMode && !showAnswer);
        optionList.parentElement.hidden = recallMode;
        recallPreview.hidden = !recallMode || !showAnswer;
        example.querySelector("[data-mc-binary-help]").hidden = currentOptionLayout !== "3" || binary;
        optionList.classList.toggle("mc-binary", binary);
        optionList.classList.toggle("mc-two-columns", binary || currentOptionLayout === "2");
        optionList.classList.toggle("mc-no-labels", binary || selectedOptionLabelStyle() === "none");
        allOptions.forEach((option, index) => { option.hidden = index >= count; });
        if (recallMode) {
            optionList.classList.remove("mc-shortcuts-visible");
            const correctOptions = options.filter(option => showAnswer && correct.has(option.dataset.choice))
                .sort((a, b) => a.dataset.choice.localeCompare(b.dataset.choice));
            recallPreview.querySelector("ol").replaceChildren(...correctOptions.map(option => {
                const item = document.createElement("li");
                const content = option.querySelector(".mc-option-content");
                item.append(...Array.from(content.childNodes, node => node.cloneNode(true)));
                return item;
            }));
            return;
        }

        optionList.classList.toggle("mc-show-feedback-symbols", !binary && feedbackSymbols !== "none");
        optionList.dataset.mcFeedbackSymbols = binary ? "none" : feedbackSymbols;
        const exactMatch = selected.size > 0 && selected.size === correct.size
            && Array.from(correct).every(choice => selected.has(choice));
        allOptions.forEach(option => {
            const choice = option.dataset.choice;
            const selectedChoice = selected.has(choice);
            const isCorrect = correct.has(choice);
            const highlightCorrect = isCorrect && (currentAnswerFeedback !== "mistakes" || !selectedChoice);
            const highlightWrong = !isCorrect && (currentAnswerFeedback === "all" || selectedChoice);
            option.classList.toggle("correct-answer", showAnswer && highlightCorrect);
            option.classList.toggle("wrong-answer", showAnswer && highlightWrong);
            option.classList.toggle("missed-answer", showAnswer && !selectedChoice && isCorrect);
            option.querySelector(".mc-feedback-symbol")?.remove();
            const input = option.querySelector("input");
            if (binary && showAnswer && (highlightCorrect || highlightWrong)) {
                input.setAttribute("aria-description", highlightCorrect ? "Correct" : "Incorrect");
                card.closest(".demo-page")?.translateDemoTree?.(input);
            } else {
                input.removeAttribute("aria-description");
            }
            if (!binary && showAnswer && !option.hidden && feedbackSymbols !== "none" && (highlightCorrect || highlightWrong)) {
                const symbol = document.createElement("span");
                symbol.className = "mc-feedback-symbol";
                symbol.setAttribute("role", "img");
                symbol.setAttribute("aria-label", highlightCorrect ? "Correct" : "Incorrect");
                if (feedbackSymbols === "emoji") {
                    symbol.classList.add("mc-feedback-emoji");
                    symbol.textContent = highlightCorrect ? "🥳" : "🤔";
                }
                option.append(symbol);
            }
        });
        if (showAnswer && soundFeedback === 1 && selected.size > 0
            && back.dataset.mcSoundFeedbackPlayed !== "true") {
            back.dataset.mcSoundFeedbackPlayed = "true";
            try {
                const AudioContext = window.AudioContext || window.webkitAudioContext;
                let context = window.mcSoundContext;
                if ((!context || context.state === "closed") && AudioContext) {
                    context = new AudioContext();
                    window.mcSoundContext = context;
                }
                if (context) {
                    window.materialNotesPlayFeedbackSound(context, exactMatch);
                    window.setTimeout(() => {
                        context.close().catch(() => {});
                        if (window.mcSoundContext === context) window.mcSoundContext = null;
                    }, 400);
                }
            } catch (_) { /* Ignore unavailable or blocked audio. */ }
        }
        if (showAnswer && vibrationFeedback === 1 && selected.size > 0
            && back.dataset.mcVibrationFeedbackPlayed !== "true") {
            back.dataset.mcVibrationFeedbackPlayed = "true";
            const vibrate = window.navigator?.vibrate;
            if (typeof vibrate === "function") {
                try { vibrate.call(window.navigator, exactMatch ? [70, 105, 175] : [175, 105, 70]); } catch (_) {}
            }
        }
        allOptions.forEach(option => {
            const input = option.querySelector("input");
            input.checked = selected.has(option.dataset.choice);
            const limited = limitSelections && selected.size >= correct.size && !input.checked;
            input.disabled = showAnswer || limited;
            option.toggleAttribute("data-mc-selection-disabled", limited);
        });
        const feedback = example.querySelector("[data-mc-feedback]");
        if (feedback) feedback.hidden = true;
    });
}

const reviewModeButtons = card.querySelectorAll("[data-mc-mode]");
function updateReviewModeButtons() {
    reviewModeButtons.forEach(button => {
        button.setAttribute("aria-pressed", button.dataset.mcMode === (recallMode ? "recall" : "mcqs"));
    });
}
updateReviewModeButtons();
reviewModeButtons.forEach(button => {
    button.addEventListener("click", () => {
        if (button.getAttribute("aria-pressed") === "true") return;
        recallMode = button.dataset.mcMode === "recall";
        savePreference(recallModePreference, String(recallMode));
        updateReviewModeButtons();
        document.querySelectorAll(".multiple-choice-js-example").forEach(resetMultipleChoicePreview);
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
});

const optionLabelSelects = document.querySelectorAll("[data-mc-label-select]");
optionLabelSelects.forEach(select => {
    select.value = initialOptionLabels;
    select.addEventListener("change", () => {
        optionLabelSelects.forEach(other => { other.value = select.value; });
        savePreference(optionLabelPreference, select.value);
        updateMultipleChoiceLabels(select.value);
        updateTemplatePreviews();
    });
});

const optionCountSelects = document.querySelectorAll("[data-mc-count-select]");
optionCountSelects.forEach(select => {
    select.value = String(initialOptionCount);
    select.addEventListener("change", () => {
        optionCountSelects.forEach(other => { other.value = select.value; });
        savePreference(optionCountPreference, select.value);
        card.querySelectorAll(".multiple-choice-js-example").forEach(example => {
            if (!usesBinaryLayout(example)) resetMultipleChoicePreview(example);
        });
        updateMultipleChoicePreview(card.classList.contains("front-side") === false);
        updateTemplatePreviews();
        updateMultipleChoiceFields();
    });
});

const answerFeedbackSelects = document.querySelectorAll("[data-mc-feedback-select]");
answerFeedbackSelects.forEach(select => {
    select.value = currentAnswerFeedback;
    select.addEventListener("change", () => {
        answerFeedbackSelects.forEach(other => { other.value = select.value; });
        currentAnswerFeedback = select.value;
        savePreference(answerFeedbackPreference, select.value);
        updateMultipleChoicePreview(card.classList.contains("front-side") === false);
        updateTemplatePreviews();
    });
});

const feedbackPaletteButtons = card.querySelectorAll("button[data-mc-feedback-palette]");
function updateFeedbackPaletteButtons() {
    feedbackPaletteButtons.forEach(button => {
        button.setAttribute("aria-pressed", button.dataset.mcFeedbackPalette === currentFeedbackPalette);
    });
}
updateFeedbackPaletteButtons();
feedbackPaletteButtons.forEach(button => {
    button.addEventListener("click", () => {
        if (button.getAttribute("aria-pressed") === "true") return;
        currentFeedbackPalette = button.dataset.mcFeedbackPalette;
        updateFeedbackPaletteButtons();
        savePreference(feedbackPalettePreference, currentFeedbackPalette);
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
});

const feedbackSymbolSelects = document.querySelectorAll("[data-mc-feedback-symbols-toggle]");
feedbackSymbolSelects.forEach(select => {
    select.value = feedbackSymbols;
    select.addEventListener("change", () => {
        feedbackSymbols = select.value;
        feedbackSymbolSelects.forEach(other => { other.value = feedbackSymbols; });
        savePreference(feedbackSymbolsPreference, feedbackSymbols);
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
});

const soundFeedbackToggle = card.querySelector("[data-mc-sound-feedback-toggle]");
if (soundFeedbackToggle) {
    soundFeedbackToggle.checked = soundFeedback === 1;
    soundFeedbackToggle.addEventListener("change", () => {
        soundFeedback = Number(soundFeedbackToggle.checked);
        savePreference(soundFeedbackPreference, String(soundFeedback));
        document.querySelectorAll(".multiple-choice-js-example .choice-answer-card").forEach(back => { delete back.dataset.mcSoundFeedbackPlayed; });
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
}

const vibrationFeedbackToggle = card.querySelector("[data-mc-vibration-feedback-toggle]");
if (vibrationFeedbackToggle) {
    vibrationFeedbackToggle.checked = vibrationFeedback === 1;
    vibrationFeedbackToggle.addEventListener("change", () => {
        vibrationFeedback = Number(vibrationFeedbackToggle.checked);
        savePreference(vibrationFeedbackPreference, String(vibrationFeedback));
        document.querySelectorAll(".multiple-choice-js-example .choice-answer-card").forEach(back => { delete back.dataset.mcVibrationFeedbackPlayed; });
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
}

const shuffleToggle = card.querySelector("[data-mc-shuffle-toggle]");
if (shuffleToggle) {
    shuffleToggle.checked = currentShuffleDefault;
    shuffleToggle.addEventListener("change", () => {
        currentShuffleDefault = shuffleToggle.checked;
        savePreference(shuffleDefaultPreference, String(currentShuffleDefault));
        card.querySelectorAll(".multiple-choice-js-example").forEach(resetMultipleChoicePreview);
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
}

card.querySelectorAll("[data-mc-selection-setting]").forEach(toggle => {
    const setting = toggle.dataset.mcSelectionSetting;
    toggle.checked = selectionSettings[setting];
    toggle.addEventListener("change", () => {
        selectionSettings[setting] = toggle.checked;
        savePreference(selectionPreferenceKeys[setting], String(toggle.checked));
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateTemplatePreviews();
    });
});

const headerToggle = card.querySelector("[data-mc-header-toggle]");
headerToggle?.addEventListener("click", () => {
    const showHeader = headerToggle.getAttribute("aria-pressed") !== "true";
    headerToggle.setAttribute("aria-pressed", String(showHeader));
    card.querySelectorAll('.multiple-choice-js-example [data-example-field="Header"]').forEach(header => {
        header.hidden = !showHeader;
    });
});

const selectionButtons = document.querySelectorAll("[data-mc-selection]");
function applyAnswerMode(example, mode) {
    example.dataset.mcSelection = mode;
    selectionButtons.forEach(button => {
        button.setAttribute("aria-pressed", button.dataset.mcSelection === mode);
    });
}

function saveAnswerMode(mode) {
    savePreference(answerModePreference, mode);
    const url = new URL(window.location.href);
    if (url.searchParams.has("answers")) {
        url.searchParams.set("answers", mode);
        window.history.replaceState(window.history.state, "", url);
    }
}

const optionLayoutButtons = card.querySelectorAll("[data-mc-layout]");
function updateOptionLayout() {
    optionLayoutButtons.forEach(button => {
        button.setAttribute("aria-pressed", button.dataset.mcLayout === currentOptionLayout);
    });
}
updateOptionLayout();
optionLayoutButtons.forEach(button => {
    button.addEventListener("click", () => {
        const previousLayout = currentOptionLayout;
        currentOptionLayout = button.dataset.mcLayout;
        savePreference(optionLayoutPreference, currentOptionLayout);
        updateOptionLayout();
        card.querySelectorAll(".multiple-choice-js-example").forEach(example => {
            const wasBinary = usesBinaryLayout(example, previousLayout);
            if (currentOptionLayout === "3" && example.dataset.mcSelection === "multiple") {
                applyAnswerMode(example, "single");
                saveAnswerMode("single");
            }
            if (wasBinary !== usesBinaryLayout(example)) {
                resetMultipleChoicePreview(example);
            }
        });
        updateMultipleChoicePreview(!card.classList.contains("front-side"));
        updateMultipleChoiceFields();
        updateTemplatePreviews();
    });
});

function updateMultipleChoiceLabels(style) {
    document.querySelectorAll(".multiple-choice-js-example .question-options ol:not(.mc-recall-answers)").forEach(list => {
        list.style.listStyleType = style;
        list.style.setProperty("--mc-list-style", style);
        list.classList.toggle("mc-no-labels", list.classList.contains("mc-binary") || style === "none");
    });
    templatePreviews.forEach(({ code, content, raw }, note) => {
        if (!raw && note.closest(".multiple-choice-js-example")) {
            const configuredContent = content.replace(/<ol type="A">/, `<ol type="A" style="list-style-type: ${style};" class="${style === "none" ? "mc-no-labels" : ""}">`);
            code.textContent = '<div class="' + note.className + '">\n' + configuredContent + '\n</div>';
        }
    });
}

function ensureMultipleChoicePreviewOptions(example) {
    const list = example.querySelector(".question-options ol");
    for (let index = 0; index < 10; index++) {
        const letter = String.fromCharCode(65 + index);
        const option = document.createElement("li");
        option.dataset.choice = letter;
        option.dataset.exampleField = `Option ${letter}`;
        if (index >= 2) option.dataset.exampleIf = option.dataset.exampleField;
        list.append("\n                            ", option);
    }
    list.append("\n                        ");
}

const multipleChoiceSamples = {
    binary: {
        header: "Solar system",
        question: "Venus is known as the Red Planet.",
        options: ["True", "False"],
        answers: "B",
        explanation: "Mars is known as the Red Planet. Iron minerals on its surface give it a reddish appearance.",
        source: "Solar system quiz · True or false",
    },
    single: {
        header: "Solar system · 1/10",
        question: "Which planet is known as the Red Planet?",
        options: ["Venus", "Mars", "Jupiter", "Mercury", "Earth", "Saturn", "Uranus", "Neptune", "Kepler-22b", "Proxima Centauri b"],
        answers: "B",
        explanation: "Iron minerals on Mars' surface give it a reddish appearance.",
        source: "Solar system quiz · Question 1",
    },
    multiple: {
        header: "Solar system · 4/10",
        question: "Which planets in our solar system are classified as ice giants?",
        options: ["Neptune", "Uranus", "Saturn", "Jupiter", "Earth", "Mars", "Venus", "Mercury", "Kepler-22b", "Proxima Centauri b"],
        answers: "A,B",
        explanation: "Uranus and Neptune are ice giants. Jupiter and Saturn are gas giants.",
        source: "Solar system quiz · Question 4",
    },
};

function setMultipleChoiceSample(example, mode) {
    const { header, question, options, answers, explanation, source } = multipleChoiceSamples[mode];
    const fields = { Header: header, Question: question, "Correct Answers": answers, Explanation: explanation, Source: source };
    Object.entries(fields).forEach(([name, value]) => {
        example.querySelector(`[data-example-field="${name}"]`).textContent = value;
    });
    options.forEach((value, index) => {
        const letter = String.fromCharCode(65 + index);
        example.querySelector(`[data-choice="${letter}"] .mc-option-content`).textContent = value;
    });
}

function updateMultipleChoiceFields() {
    const count = selectedOptionCount();
    document.querySelectorAll(".multiple-choice-js-example .example-fields").forEach(panel => {
        const example = panel.closest(".card-example");
        const fields = new Map(Array.from(example.querySelectorAll("[data-example-field]"),
            field => [field.dataset.exampleField, field]));
        const available = new Set(Array.from({ length: count }, (_, index) => String.fromCharCode(65 + index)));
        panel.querySelector("[data-option-fields] code").textContent =
            `Option A – Option ${String.fromCharCode(64 + count)} (${count})`;
        panel.querySelector("[data-optional-option-fields]").hidden = count === 2;
        const rows = panel.querySelectorAll("dl > div:not([data-option-fields])");
        rows.forEach(row => {
            const name = row.querySelector("dt code")?.textContent || "";
            const field = fields.get(name);
            if (field) {
                const value = field.textContent.trim();
                row.querySelector("dd").textContent = name === "Correct Answers"
                    ? normalizeMultipleChoiceAnswers(value, available).join(",") : value;
            }
        });
    });
}

document.querySelectorAll(".multiple-choice-js-example").forEach(example => {
    ensureMultipleChoicePreviewOptions(example);
    const options = Array.from(example.querySelectorAll("[data-choice]"));
    const list = example.querySelector(".question-options ol");
    list?.classList.add("mc-labeled");
    if (list) {
        list.style.listStyleType = initialOptionLabels;
    }
    list?.classList.toggle("mc-no-labels", initialOptionLabels === "none");
    options.forEach(option => {
        const label = document.createElement("label");
        const input = document.createElement("input");
        input.name = example.id + "-preview-answer";
        input.value = option.dataset.choice;
        input.addEventListener("change", () => {
            const selected = multipleChoicePreviewSelections.get(example.id) || new Set();
            if (input.type === "radio") selected.clear();
            if (input.checked) selected.add(option.dataset.choice);
            else selected.delete(option.dataset.choice);
            multipleChoicePreviewSelections.set(example.id, selected);
            if (soundFeedback === 1 && !window.mcSoundContext) {
                try {
                    const AudioContext = window.AudioContext || window.webkitAudioContext;
                    if (AudioContext) window.mcSoundContext = new AudioContext();
                } catch (_) {}
            }
            updateMultipleChoicePreview(!card.classList.contains("front-side"));
        });
        const content = document.createElement("span");
        content.className = "mc-option-content";
        content.append(...Array.from(option.childNodes));
        const icon = document.createElement("span");
        icon.className = "mc-binary-icon";
        icon.setAttribute("aria-hidden", "true");
        label.append(input, content, icon);
        option.replaceChildren(label);
        const badge = document.createElement("span");
        badge.className = "mc-shortcut-badge";
        badge.setAttribute("aria-hidden", "true");
        option.append(badge);
    });
    const hideShortcuts = () => list.classList.remove("mc-shortcuts-visible");
    document.addEventListener("keydown", event => {
        if (!event.altKey) {
            hideShortcuts();
            return;
        }
        if (recallMode || !card.classList.contains("front-side") || event.defaultPrevented || event.isComposing
            || event.ctrlKey || event.metaKey || event.shiftKey) return;
        const target = event.target;
        if (target.isContentEditable || target.closest?.("textarea, select, input:not([type=radio], [type=checkbox])")) return;
        list.classList.add("mc-shortcuts-visible");
        const digit = /^(?:Digit|Numpad)([0-9])$/.exec(event.code)?.[1];
        if (digit === undefined || event.repeat) return;
        const index = digit === "0" ? 9 : Number(digit) - 1;
        const option = list.children[index];
        if (!option || option.hidden) return;
        const input = option.querySelector("input");
        event.preventDefault();
        if (!input.disabled) input.click();
    });
    window.addEventListener("keyup", event => {
        if (event.key === "Alt" || /^Alt(?:Left|Right)$/.test(event.code) || !event.altKey) hideShortcuts();
    }, { capture: true });
    window.addEventListener("blur", hideShortcuts);
    const url = new URL(window.location.href);
    const linkedMode = url.searchParams.get("answers");
    const savedMode = readPreference(answerModePreference);
    const initialMode = linkedMode === "single" || linkedMode === "multiple" ? linkedMode : savedMode;
    applyAnswerMode(example, initialMode === "multiple" ? "multiple" : "single");
    selectionButtons.forEach(button => {
        button.addEventListener("click", () => {
            if (button.getAttribute("aria-pressed") === "true") return;
            const mode = button.dataset.mcSelection;
            saveAnswerMode(mode);
            applyAnswerMode(example, mode);
            resetMultipleChoicePreview(example);
            setAnswerVisible(false);
            updateMultipleChoiceFields();
        });
    });
});
updateMultipleChoiceLabels(initialOptionLabels);

document.querySelectorAll("[data-hint-field] .hint").forEach(link => {
    const hint = document.getElementById(link.getAttribute("aria-controls"));
    link.addEventListener("click", event => {
        event.preventDefault();
        link.hidden = true;
        hint.hidden = false;
        hint.focus();
    });
});

function dedent(html) {
    const lines = html.replace(/^\s*\n/, "").trimEnd().split("\n");
    const indent = Math.min(...lines.filter(line => line.trim()).map(line => line.match(/^ */)[0].length));
    return lines.map(line => line.slice(indent)).join("\n");
}

function templateContent(html) {
    return dedent(html).replace(/^(?=.)/gm, "    ");
}

function readExampleTemplates(preview) {
    const back = preview.cloneNode(true);
    back.querySelectorAll(".mc-base-default").forEach(note => note.classList.remove("mc-base-default"));
    back.querySelectorAll(".mc-feedback-symbol, .mc-shortcut-badge, .mc-selection-count")
        .forEach(indicator => indicator.remove());
    const front = back.querySelector(".note.front");
    const fields = [];

    back.querySelectorAll("img[loading]").forEach(image => image.removeAttribute("loading"));
    back.querySelectorAll("[data-example-sound]").forEach(button => {
        button.replaceWith("[sound:" + button.dataset.exampleSound + "]");
    });
    back.querySelectorAll("[data-example-field], [data-hint-field]").forEach(element => {
        const hint = element.dataset.hintField;
        const name = hint ?? element.dataset.exampleField;
        const html = element.hasAttribute("data-example-html");
        const optional = Boolean(hint) || element.closest("[data-example-if]")?.dataset.exampleIf === name;
        const image = element.matches("img");
        element.removeAttribute("data-example-field");
        element.removeAttribute("data-example-html");

        const content = hint ? element.querySelector("[aria-controls] + span").textContent.trim()
            : image ? element.outerHTML
            : html ? dedent(element.innerHTML)
            : element.textContent.trim();
        fields.push({ name, html, optional, content });

        if (hint || image) {
            element.replaceWith(hint ? "{{hint:" + name + "}}" : "{{" + name + "}}");
        } else {
            element.textContent = "{{" + name + "}}";
        }
    });
    back.querySelectorAll("[data-example-if]").forEach(element => {
        const name = element.dataset.exampleIf;
        const indent = element.previousSibling?.textContent.match(/ *$/)[0] ?? "";
        element.removeAttribute("data-example-if");
        element.before("{{#" + name + "}}\n" + indent);
        element.after("\n" + indent + "{{/" + name + "}}");
    });

    const frontContent = templateContent(front.innerHTML);
    front.replaceWith("{{FrontSide}}");
    const divider = back.querySelector(".answer-divider");
    divider.removeAttribute("class");
    divider.id = "answer";
    // Vue can collapse whitespace between the preview's block elements.
    const backHtml = Array.from(back.childNodes, node => node.outerHTML ?? node.textContent.trim())
        .filter(Boolean).join("\n");
    return { fields, frontContent, backContent: templateContent(backHtml) };
}

function codeBlock(content, { highlight = true } = {}) {
    const pre = document.createElement("pre");
    const code = document.createElement("code");
    pre.tabIndex = 0;
    pre.toggleAttribute("data-plain-code", !highlight);
    pre.append(code);
    setCodeContent(code, content);
    return pre;
}

function setCodeContent(code, source) {
    code.textContent = source;
    const pre = code.closest("pre");
    if (!pre || pre.hasAttribute("data-plain-code") || typeof window.materialNotesCodeToHtml !== "function") return;
    codeHighlightObservers.get(pre)?.disconnect();
    const version = Number(pre.dataset.highlightVersion || 0) + 1;
    pre.dataset.highlightVersion = String(version);
    const theme = card.dataset.previewTheme === "dark" ? "github-dark" : "github-light";
    const highlight = () => window.materialNotesCodeToHtml(source, theme, "html").then(highlighted => {
            if (Number(pre.dataset.highlightVersion) !== version) return;
            const rendered = new DOMParser().parseFromString(highlighted, "text/html").querySelector("pre code");
            if (rendered) code.innerHTML = rendered.innerHTML;
        }).catch(() => {});
    if (typeof IntersectionObserver === "undefined") {
        highlight();
    } else {
        const observer = new IntersectionObserver(entries => {
            if (!entries.some(entry => entry.isIntersecting)) return;
            observer.disconnect();
            codeHighlightObservers.delete(pre);
            highlight();
        });
        codeHighlightObservers.set(pre, observer);
        observer.observe(pre);
    }
}

function copyAction(label, getText, failureMessage) {
    const controls = document.createElement("div");
    const button = document.createElement("button");
    const status = document.createElement("span");
    controls.className = "copy-controls";
    button.type = "button";
    button.textContent = label;
    status.setAttribute("role", "status");
    controls.append(button, status);

    let resetStatus;
    button.addEventListener("click", async () => {
        window.clearTimeout(resetStatus);
        status.textContent = "";
        try {
            await navigator.clipboard.writeText(getText());
            status.textContent = "Copied!";
            resetStatus = window.setTimeout(() => { status.textContent = ""; }, 2500);
        } catch {
            status.textContent = failureMessage;
        }
    });

    return { controls, button, status };
}

function renderTemplatePreview(panel, label, note, content) {
    const example = note.closest(".card-example");
    const pre = codeBlock("", { highlight: !example.classList.contains("multiple-choice-js-example") });
    const code = pre.firstElementChild;
    const { controls, button, status } = copyAction("Copy " + label.toLowerCase(), () => code.textContent,
        "Couldn’t copy the template.");
    panel.append(controls, pre);

    const directory = example.dataset.templateDirectory;
    if (!directory) {
        templatePreviews.set(note, { code, content });
        return;
    }

    const templateName = directory.split("/").pop();
    const localTemplate = window.materialNotesSources?.templates?.[templateName]?.[label.toLowerCase()];
    if (localTemplate) {
        templatePreviews.set(note, { code, content: localTemplate.trim(), raw: true });
        updateTemplatePreviews();
        return;
    }

    button.disabled = true;
    fetch(directory + "/" + label.toLowerCase() + ".html").then(async response => {
        if (!response.ok) throw new Error("Template unavailable");
        const template = (await response.text()).trim();
        templatePreviews.set(note, { code, content: template, raw: true });
        updateTemplatePreviews();
        button.disabled = false;
    }).catch(() => {
        status.textContent = "Couldn’t load the template.";
        pre.hidden = true;
    });
}

function renderExampleFields(panel, example, fields) {
    const list = document.createElement("dl");
    const multipleChoice = example.classList.contains("multiple-choice-js-example");
    const instructions = [];
    if (fields.some(({ optional }) => optional)) {
        instructions.push("Create every listed field. Fields marked Optional can be left blank when you add a note.");
    }
    if (fields.some(({ html }) => html)) {
        instructions.push("Paste HTML values into Anki’s field HTML editor.");
    }
    if (example.dataset.fieldsHelp) {
        instructions.push(example.dataset.fieldsHelp);
    }
    if (example.querySelector("[data-example-sound]")) {
        instructions.push("Replace each sample sound filename with the corresponding audio file in your Anki collection.");
    }
    instructions.forEach(instruction => {
        const description = document.createElement("p");
        description.textContent = instruction;
        panel.append(description);
    });

    const orderedFields = multipleChoice
        ? [...fields.filter(({ name }) => name === "Question"), ...fields.filter(({ name }) => name !== "Question")]
        : fields;
    orderedFields.forEach(({ name, html, optional, content }) => {
        const option = multipleChoice && /^Option [A-J]$/.test(name);
        if (option && name !== "Option A") return;

        const row = document.createElement("div");
        const term = document.createElement("dt");
        const fieldName = document.createElement("code");
        const format = document.createElement("span");
        const value = document.createElement("dd");
        if (option) {
            const optionalFields = document.createElement("span");
            row.dataset.optionFields = "";
            optionalFields.dataset.optionalOptionFields = "";
            optionalFields.textContent = " Fields from Option C onward can be left blank.";
            term.append(fieldName);
            value.append("Create one field per letter. Option A and Option B require values.", optionalFields);
            row.append(term, value);
            list.append(row);
            return;
        }
        fieldName.textContent = name;
        format.textContent = html ? "HTML" : "Text";
        if (optional) format.textContent += " · Optional";
        term.append(fieldName, format);
        if (html) {
            const { controls, button } = copyAction("Copy HTML", () => content,
                "Couldn’t copy. Select the code below to copy it manually.");
            button.setAttribute("aria-label", "Copy HTML for " + name);
            const sample = document.createElement("details");
            const summary = document.createElement("summary");
            summary.textContent = "View example HTML";
            sample.append(summary, controls, codeBlock(content));
            value.append(sample);
        } else {
            value.textContent = content;
        }
        row.append(term, value);
        list.append(row);
    });
    panel.append(list);
}

const stylesheetUrl = document.getElementById("card-styles").href;
const stylesheetText = window.materialNotesSources?.styles
    ? Promise.resolve(window.materialNotesSources.styles)
    : fetch(stylesheetUrl).then(response => {
        if (!response.ok) throw new Error("Couldn’t load the stylesheet.");
        return response.text();
    });

function renderStylePanel(panel) {
    const { controls, button, status } = copyAction("Copy style", () => css,
        "Couldn’t copy. Use Download CSS to get the stylesheet.");
    const download = document.createElement("a");
    download.href = stylesheetUrl;
    download.download = "styles.css";
    download.textContent = "Download CSS";
    controls.insertBefore(download, status);
    panel.classList.add("example-style");
    panel.append(controls);

    let css;
    button.disabled = true;
    stylesheetText.then(text => {
        css = text;
        button.disabled = false;
    }, () => {
        status.textContent = "Couldn’t load the stylesheet. Try Download CSS.";
    });
}

function setupTabIcon(pathData) {
    const namespace = "http://www.w3.org/2000/svg";
    const icon = document.createElementNS(namespace, "svg");
    const path = document.createElementNS(namespace, "path");
    icon.setAttribute("viewBox", "0 0 16 16");
    icon.setAttribute("aria-hidden", "true");
    path.setAttribute("d", pathData);
    icon.append(path);
    return icon;
}

const reviewWindowTemplate = document.getElementById("review-window-template");
examples.forEach(example => {
    const preview = example.querySelector(".note.back");
    const reviewWindow = reviewWindowTemplate.cloneNode(true);
    reviewWindow.removeAttribute("id");
    reviewWindow.hidden = false;
    reviewWindow.classList.toggle("nightMode", card.dataset.previewTheme === "dark");
    const reviewContent = reviewWindow.querySelector(".review-content");
    const showAnswerButton = reviewWindow.querySelector(".review-show-answer");
    const goodButton = reviewWindow.querySelector(".review-good");
    showAnswerButton.addEventListener("click", () => {
        setAnswerVisible(true);
        goodButton.focus();
    });
    reviewWindow.querySelectorAll(".review-ratings button").forEach(button => {
        button.addEventListener("click", () => {
            if (example.classList.contains("multiple-choice-js-example")) resetMultipleChoicePreview(example);
            setAnswerVisible(false);
            showAnswerButton.focus();
        });
    });
    preview.before(reviewWindow);
    reviewContent.append(preview);

    const { fields, frontContent, backContent } = readExampleTemplates(preview);
    const setup = example.querySelector(".example-setup");

    renderExampleFields(setup.querySelector(".example-fields"), example, fields);

    const styleCheckbox = setup.querySelector(".template-style-toggle input");
    styleCheckbox.checked = templateStyle === "tags";
    const styleTagCopy = setup.querySelector("[data-copy-style-tags]");
    styleTagCopy?.addEventListener("click", async () => {
        const status = setup.querySelector("[data-copy-style-status]");
        try {
            await navigator.clipboard.writeText(setup.querySelector("[data-style-tag-copy]").dataset.tags);
            status.textContent = "Copied!";
            window.setTimeout(() => { status.textContent = ""; }, 2500);
        } catch {
            status.textContent = "Couldn’t copy. Select the tags above to copy them manually.";
        }
    });
    styleCheckbox.addEventListener("change", () => {
        templateStyle = styleCheckbox.checked ? "tags" : "classes";
        savePreference(keys.templateStyle, templateStyle);
        updateTemplatePreviews();
    });

    const templateParts = setup.querySelector(".example-template-parts");
    const tabList = document.createElement("div");
    tabList.className = "example-setup-tabs";
    tabList.setAttribute("role", "tablist");
    tabList.setAttribute("aria-label", "Template parts");
    templateParts.append(tabList);

    const tabs = [
        ["Front", "M3 3.5h10a1 1 0 0 1 1 1v7a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1Zm2 3h6",
            panel => renderTemplatePreview(panel, "Front", preview.querySelector(".note.front"), frontContent)],
        ["Back", "M3 3.5h10a1 1 0 0 1 1 1v7a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1Zm2 6h6",
            panel => renderTemplatePreview(panel, "Back", preview, backContent)],
        ["Style", "M3 2.5h10v5H3zm2 5v1.25h6V7.5M7 8.75V13a1 1 0 0 0 2 0V8.75M6 2.5v2",
            renderStylePanel],
    ].map(([label, iconPath, renderPanel]) => {
        const tab = document.createElement("button");
        const panel = document.createElement("div");
        const id = example.id + "-setup-" + label.toLowerCase();

        tab.type = "button";
        tab.id = id + "-tab";
        tab.append(setupTabIcon(iconPath), label);
        tab.setAttribute("role", "tab");
        tab.setAttribute("aria-controls", id);
        tabList.append(tab);

        panel.id = id;
        panel.setAttribute("role", "tabpanel");
        panel.setAttribute("aria-labelledby", tab.id);
        renderPanel(panel);
        templateParts.append(panel);
        return { tab, panel };
    });

    function selectTab(selectedIndex) {
        tabs.forEach(({ tab, panel }, index) => {
            const selected = index === selectedIndex;
            tab.setAttribute("aria-selected", selected);
            tab.tabIndex = selected ? 0 : -1;
            panel.hidden = !selected;
        });
    }

    tabs.forEach(({ tab }, index) => {
        tab.addEventListener("click", () => selectTab(index));
        tab.addEventListener("keydown", event => {
            let nextIndex;
            switch (event.key) {
                case "ArrowRight": nextIndex = (index + 1) % tabs.length; break;
                case "ArrowLeft": nextIndex = (index - 1 + tabs.length) % tabs.length; break;
                case "Home": nextIndex = 0; break;
                case "End": nextIndex = tabs.length - 1; break;
                default: return;
            }
            event.preventDefault();
            selectTab(nextIndex);
            tabs[nextIndex].tab.focus();
        });
    });
    selectTab(0);
});
document.querySelectorAll(".multiple-choice-js-example").forEach(resetMultipleChoicePreview);
setAnswerVisible(showAnswer);
updateMultipleChoiceFields();
updateTemplatePreviews();
}
