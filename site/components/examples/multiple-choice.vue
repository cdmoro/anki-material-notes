<template>
  <section class="card-example multiple-choice-js-example" id="multiple-choice" aria-labelledby="multiple-choice-title"
      data-template-directory="/models/multiple-choice"
      data-fields-help="Correct Answers accepts letters (A C) or numbers (1 3), separated by spaces, commas, or both; 1 refers to Option A. See the linked guide for per-note shuffle, layout, labels, and feedback tags.">
      <header class="example-intro">
          <h1 id="multiple-choice-title">Multiple Choice</h1>
          <p>The same Anki template supports one or several correct answers, based on the Correct Answers field.</p>
      </header>
      <slot />
      <details class="mc-preset-settings">
          <summary>Multiple choice settings</summary>
          <div class="mc-preset-content">
              <p class="mc-preset-description">Try the settings here. When you copy the templates, they include these defaults and the number of options you choose.</p>
              <div class="mc-preset-grid">
                  <div class="mc-preset-field">
                      <span id="mc-mode-label">Study mode</span>
                      <div class="demo-segmented" role="group" aria-labelledby="mc-mode-label">
                          <button type="button" class="demo-control-button" data-mc-mode="mcqs" aria-pressed="true">MCQs</button>
                          <button type="button" class="demo-control-button" data-mc-mode="recall" aria-pressed="false">Recall</button>
                      </div>
                  </div>
                  <label class="mc-preset-field">Number of options
                      <select data-mc-count-select aria-label="Number of options">
                          <option value="2">2</option><option value="3">3</option><option value="4" selected>4</option><option value="5">5</option><option value="6">6</option><option value="7">7</option><option value="8">8</option><option value="9">9</option><option value="10">10</option>
                      </select>
                  </label>
                  <label class="mc-preset-field">
                      <span>Shuffle answers</span>
                      <span class="mc-preset-switch">
                          <input type="checkbox" role="switch" data-mc-shuffle-toggle>
                      </span>
                  </label>
                  <label class="mc-preset-field">
                      <span>Limit selections</span>
                      <span class="mc-preset-switch">
                          <input type="checkbox" role="switch" data-mc-selection-setting="limitSelections">
                      </span>
                  </label>
                  <label class="mc-preset-field">
                      <span>Show selection count</span>
                      <span class="mc-preset-switch">
                          <input type="checkbox" role="switch" data-mc-selection-setting="showSelectionCount">
                      </span>
                  </label>
                  <label class="mc-preset-field">Option labels
                      <select data-mc-label-select aria-label="Option labels">
                          <option value="none">None</option>
                          <option value="upper-alpha">Letters (A, B, C)</option>
                          <option value="decimal">Numbers (1, 2, 3)</option>
                          <option value="arabic-indic">Arabic-Indic numerals (١، ٢، ٣)</option>
                          <option value="lower-roman">Roman numerals (i, ii, iii)</option>
                          <option value="lower-greek">Greek letters (α, β, γ)</option>
                          <option value="georgian">Georgian numerals (ა, ბ, გ)</option>
                          <option value="armenian">Armenian numerals (Ա, Բ, Գ)</option>
                          <option value="cjk-ideographic">Chinese, traditional informal (一、二、三)</option>
                          <option value="hebrew">Hebrew (א, ב, ג)</option>
                          <option value="japanese-informal">Japanese (一、二、三)</option>
                      </select>
                  </label>
                  <label class="mc-preset-field">Answer feedback
                      <select data-mc-feedback-select aria-label="Answer feedback">
                          <option value="correct-and-errors">Correct answers and wrong selections</option>
                          <option value="all">All correct and incorrect options</option>
                          <option value="mistakes">Missed correct answers and wrong selections</option>
                      </select>
                  </label>
                  <div class="mc-preset-field">
                      <span id="mc-feedback-palette-label">Feedback palette</span>
                      <div class="demo-segmented" role="group" aria-labelledby="mc-feedback-palette-label">
                          <button type="button" class="demo-control-button" data-mc-feedback-palette="green-red"
                              aria-pressed="true" aria-label="Green / red" title="Green / red">
                              <span class="feedback-palette-swatch" data-palette="green-red" aria-hidden="true"></span>
                          </button>
                          <button type="button" class="demo-control-button" data-mc-feedback-palette="blue-orange"
                              aria-pressed="false" aria-label="Blue / orange" title="Blue / orange">
                              <span class="feedback-palette-swatch" data-palette="blue-orange" aria-hidden="true"></span>
                          </button>
                          <button type="button" class="demo-control-button" data-mc-feedback-palette="monochrome"
                              aria-pressed="false" aria-label="Monochrome" title="Monochrome">
                              <span class="feedback-palette-swatch" data-palette="monochrome" aria-hidden="true"></span>
                          </button>
                      </div>
                  </div>
                  <div class="mc-preset-field">
                      <span id="mc-layout-label">Option layout</span>
                      <div class="demo-segmented" role="group" aria-labelledby="mc-layout-label">
                          <button type="button" class="demo-control-button demo-icon-button" data-mc-layout="1"
                              aria-pressed="true" aria-label="1 column" title="1 column">
                              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5h14v5H5zM5 14h14v5H5z" /></svg>
                          </button>
                          <button type="button" class="demo-control-button demo-icon-button" data-mc-layout="2"
                              aria-pressed="false" aria-label="2 columns" title="2 columns">
                              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h6v5H4zM14 5h6v5h-6zM4 14h6v5H4zM14 14h6v5h-6z" /></svg>
                          </button>
                          <button type="button" class="demo-control-button demo-icon-button" data-mc-layout="3"
                              aria-pressed="false" aria-label="Binary" title="Binary">
                              <span aria-hidden="true">✓ ✕</span>
                          </button>
                      </div>
                  </div>
                  <label class="mc-preset-field">Feedback symbols
                      <select data-mc-feedback-symbols-toggle aria-label="Feedback symbols">
                          <option value="none">None</option>
                          <option value="symbols">✓ and ✕</option>
                          <option value="emoji">Emoji 🥳 and 🤔</option>
                      </select>
                  </label>
                  <label class="mc-preset-field">
                      <span>Sound feedback</span>
                      <span class="mc-preset-switch">
                          <input type="checkbox" role="switch" data-mc-sound-feedback-toggle>
                      </span>
                  </label>
                  <label class="mc-preset-field">
                      <span>Vibration feedback</span>
                      <span class="mc-preset-switch">
                          <input type="checkbox" role="switch" data-mc-vibration-feedback-toggle>
                      </span>
                  </label>
              </div>
              <p class="mc-preset-description" data-mc-binary-help hidden>To preview Binary, choose Single.</p>
              <p class="mc-preset-guide"><a href="/multiple-choice-settings">See the full guide to per-note setting tags</a></p>
          </div>
      </details>
      <div class="note back choice-answer-card">
          <div class="note front question-card">
              <div class="body question front-content">
                  <div class="header" data-example-if="Header" data-example-field="Header"></div>
                  <div class="mc-question-content flex flex-col">
                      <div class="mc-question-field"><span data-example-field="Question"></span><span class="mc-selection-count" aria-live="polite" hidden></span></div>
                  </div>
              </div>
              <div class="body question-options">
                  <ol type="A"></ol>
              </div>
              <div class="body question-options" data-mc-recall-preview hidden>
                  <ol class="mc-recall-answers"></ol>
              </div>
          </div>
          <hr class="answer-divider">
          <div data-example-field="Correct Answers" hidden></div>
          <div class="body">
              <div class="question-results small" data-mc-feedback hidden></div>
              <div class="text-block question-explanation text-md" data-example-if="Explanation" data-example-field="Explanation"></div>
              <div class="text-block question-source small" data-example-if="Source" data-example-field="Source"></div>
          </div>
      </div>
      <slot name="setup" />
  </section>
</template>
