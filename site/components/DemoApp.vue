<template>
  <div class="demo-page" :data-default-example="example || undefined" :data-locale="locale" :lang="locale">
    <details class="demo-settings">
      <summary>Demo controls</summary>
    <div class="demo-controls" aria-label="Demo controls">
      <div class="demo-control-group" role="group" aria-label="Card appearance">
        <span class="demo-control-label">Card appearance</span>
        <div class="demo-control-buttons">
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Light" data-demo-theme="light" aria-pressed="true" />
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Dark" data-demo-theme="dark" aria-pressed="false" />
        </div>
      </div>
      <div class="demo-control-field">
        <label class="demo-control-label" for="color">Card palette</label>
        <select id="color" aria-label="Card palette">
            <option value="base">Default</option>
            <option value="anki">Anki</option>
            <optgroup label="Colors">
                <option value="inverted">Inverted</option>
                <option value="blue">Blue</option>
                <option value="purple">Purple</option>
                <option value="pink">Pink</option>
                <option value="teal">Teal</option>
                <option value="green">Green</option>
                <option value="orange">Orange</option>
                <option value="indigo">Indigo</option>
                <option value="brown">Brown</option>
                <option value="lime">Lime</option>
                <option value="red">Red</option>
            </optgroup>
            <optgroup label="Country palettes">
                <option value="flag-argentina">Argentina</option>
                <option value="flag-brazil">Brazil</option>
                <option value="flag-china">China</option>
                <option value="flag-france">France</option>
                <option value="flag-germany">Germany</option>
                <option value="flag-greece">Greece</option>
                <option value="flag-italy">Italy</option>
                <option value="flag-japan">Japan</option>
                <option value="flag-mexico">Mexico</option>
                <option value="flag-uk">United Kingdom</option>
                <option value="flag-usa">USA</option>
            </optgroup>
        </select>
      </div>
      <div class="demo-control-group" role="group" aria-label="Card finish">
        <span class="demo-control-label">Card finish</span>
        <div class="demo-control-buttons">
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Base" data-finish="base" aria-label="Base" aria-pressed="true" />
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Filled" data-finish="filled" aria-label="Filled" aria-pressed="false" />
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Outlined" data-finish="outlined" aria-label="Outlined" aria-pressed="false" />
        </div>
      </div>
      <div class="demo-control-group" role="group" aria-label="Preview controls">
        <span class="demo-control-label">Preview</span>
        <div class="demo-control-buttons">
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Show answer" id="side" aria-label="Show answer" aria-pressed="false" role="button" />
          <VPButton tag="button" class="demo-control-button" theme="alt" text="Center answers" id="centered" aria-label="Center answers" aria-pressed="false" role="button" />
        </div>
      </div>
    </div>
    </details>
    <div class="material-demo card" v-pre>
        <div id="review-window-template" class="review-window" hidden>
                <div class="review-titlebar" aria-hidden="true">
                    <span class="review-window-dots"><i></i><i></i><i></i></span>
                    <strong>Anki</strong>
                    <span></span>
                </div>
                <div class="review-toolbar" aria-hidden="true">
                    <span>Decks</span>
                    <span>Add</span>
                    <span>Browse</span>
                    <span>Stats</span>
                    <span>Sync</span>
                </div>
                <div class="review-content"></div>
                <div class="review-toolbar review-footer">
                    <button class="review-action review-show-answer" type="button">Show Answer</button>
                    <div class="review-ratings">
                        <button class="review-action" type="button">Again</button>
                        <button class="review-action" type="button">Hard</button>
                        <button class="review-action review-good" type="button">Good</button>
                        <button class="review-action" type="button">Easy</button>
                    </div>
                </div>
        </div>

        <section class="card-example" id="base" aria-labelledby="base-title">
            <header class="example-intro">
                <h2 id="base-title">Basic question and answer</h2>
                <p>A centered question on the front and a short answer on the back. Use it to recall facts or definitions.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body center front-content" data-example-field="Front">
                        What is the rarest M&amp;M color?
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body" data-example-field="Back">
                    Brown
                </div>
            </div>
        </section>

        <section class="card-example" id="vocabulary-with-hints" aria-labelledby="vocabulary-with-hints-title">
            <header class="example-intro">
                <h2 id="vocabulary-with-hints-title">Vocabulary with hints</h2>
                <p>A Greek word with a pronunciation hint on the front, plus a cover image, audio control and plural hint on the back. Use it to learn vocabulary with its different forms.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body center front-content">
                        <div class="header" data-example-field="Topic">Greek nouns</div>
                        <div data-example-field="Front">Νερό</div>
                        <div data-hint-field="Pronunciation">
                            <a class="hint" href="#pronunciation-hint" aria-controls="pronunciation-hint">Show Pronunciation</a>
                            <span id="pronunciation-hint" tabindex="-1" hidden>ne-RÓ</span>
                        </div>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="cover" data-example-field="Image" data-example-html>
                    <img src="https://picsum.photos/id/154/600/600" alt="" loading="lazy" />
                </div>
                <div class="body">
                    <div class="flex flex-row" data-example-field="Back" data-example-html>
                        Water
                        <a class="replay-button soundLink" href="#" title="Ankiweb replay button" data-example-sound="nero.mp3">
                            <svg class="playImage" viewBox="0 0 64 64" version="1.1">
                                <circle cx="32" cy="32" r="29"></circle>
                                <path d="M56.502,32.301l-37.502,20.101l0.329,-40.804l37.173,20.703Z"></path>
                            </svg>
                        </a>
                    </div>
                    <div data-hint-field="Variants">
                        <a class="hint" href="#variants-hint" aria-controls="variants-hint">Show Variants</a>
                        <span id="variants-hint" tabindex="-1" hidden>Plural: νερά</span>
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example" id="emoji-and-pills" aria-labelledby="emoji-and-pills-title">
            <header class="example-intro">
                <h2 id="emoji-and-pills-title">Emoji and pills</h2>
                <p>The <code>emoji</code> class adds a visual cue, and <code>pill</code> groups related words. Use it to build vocabulary around a topic.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body center front-content">
                        <div class="emoji" data-example-field="Emoji">🥣</div>
                        <div data-example-field="Front">Το πρωινό</div>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body">
                    <div class="text-block" data-example-field="Back">The breakfast</div>
                    <div class="text-block" data-example-if="RelatedWords">
                        <div class="subtitle">Related words</div>
                        <div data-example-field="RelatedWords" data-example-html>
                            <span class="pill">Γεύμα (lunch)</span>
                            <span class="pill">Το δείπνο (dinner)</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example" id="symbols" aria-labelledby="symbols-title">
            <header class="example-intro">
                <h2 id="symbols-title">Symbols and characters</h2>
                <p>The <code>symbol</code> class enlarges the characters, and <code>subheader</code> shows the reading underneath. Use it to learn kanji, letters or other symbols.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body center front-content">
                        <div class="symbol" data-example-field="Front">漢字</div>
                        <div class="subheader" data-example-field="Reading">[kaɲdʑi]</div>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body">
                    <div class="text-block flex flex-row" data-example-field="Back" data-example-html>
                        Kanji (漢字, pronounced [kaɲdʑi]) are the logographic Chinese characters taken from the
                        Chinese script, and used in the writing of Japanese.
                        <a href="#" class="replaybutton" title="Android replay button" data-example-sound="kanji.mp3">
                            <span>
                                <svg viewBox="0 0 32 32">
                                    <polygon points="11,25 25,16 11,7" />Replay
                                </svg>
                            </span>
                        </a>
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example" id="audio-stacked" aria-labelledby="audio-stacked-title">
            <header class="example-intro">
                <h2 id="audio-stacked-title">Audio below the prompt</h2>
                <p>The <code>flex-col</code> class stacks the replay control below the prompt. Use it to hear a full sentence before recalling the answer.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body center front-content">
                        <div class="flex flex-col" data-example-field="Front" data-example-html>
                            What is the rarest M&amp;M color?
                            <a class="replay-button soundLink" href="#" title="Ankiweb replay button" data-example-sound="rarest-color.mp3">
                                <svg class="playImage" viewBox="0 0 64 64" version="1.1">
                                    <circle cx="32" cy="32" r="29"></circle>
                                    <path d="M56.502,32.301l-37.502,20.101l0.329,-40.804l37.173,20.703Z"></path>
                                </svg>
                            </a>
                        </div>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body" data-example-field="Back">
                    Brown
                </div>
            </div>
        </section>

        <section class="card-example" id="audio-inline" aria-labelledby="audio-inline-title">
            <header class="example-intro">
                <h2 id="audio-inline-title">Audio beside the prompt</h2>
                <p>The <code>flex-row</code> class places the replay control beside the prompt. Use it to practise listening with short words or phrases.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body">
                        <div class="flex flex-row" data-example-field="Front" data-example-html>
                            What is the rarest M&amp;M color?
                            <a href="#" class="replaybutton" title="Android replay button" data-example-sound="rarest-color.mp3">
                                <span>
                                    <svg viewBox="0 0 32 32">
                                        <polygon points="11,25 25,16 11,7" />Replay
                                    </svg>
                                </span>
                            </a>
                        </div>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body" data-example-field="Back">
                    Brown
                </div>
            </div>
        </section>

        <section class="card-example" id="image-only" aria-labelledby="image-only-title">
            <header class="example-intro">
                <h2 id="image-only-title">Image-only prompt</h2>
                <p>The <code>cover</code> class displays a full-width photo as the prompt, with an identification and explanation on the back. Use it to recognise plants, animals or objects.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="cover" data-example-field="Front" data-example-html>
                        <img
                        src="https://thumb.wikimedia.org/wikipedia/commons/thumb/6/69/Equisetum_arvense_001.JPG/960px-Equisetum_arvense_001.JPG?utm_campaign=index&amp;utm_content=thumbnail&amp;utm_source=commons.wikimedia.org" alt="Horsetail plant" loading="lazy" />
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body">
                    <div class="text-block" data-example-field="Back" data-example-html>
                        Equisetaceae, sometimes called the horsetail family, is the only extant family of the order <a
                            href="https://en.wikipedia.org/wiki/Equisetales" target="_blank">Equisetales</a>, with one
                        surviving genus, Equisetum, which comprises about twenty species.
                    </div>
                    <div class="text-block" data-example-if="Explanation">
                        <div class="subtitle" data-example-field="ExplanationSubtitle">Evolution and systematics</div>
                        <div data-example-field="Explanation" data-example-html>
                        Equisetaceae is the only surviving family of the Equisetales, a group with many fossils of large
                        tree-like plants that possessed ribbed stems similar to modern horsetails. <em>Pseudobornia</em>
                        is the oldest known relative of <em>Equisetum</em>; it grew in the late Devonian, about 375
                        million years ago and is assigned to its own order.
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example" id="image-and-text" aria-labelledby="image-and-text-title">
            <header class="example-intro">
                <h2 id="image-and-text-title">Image and text prompt</h2>
                <p>A full-width <code>cover</code> photo above a written prompt. Use it to connect a word with its meaning through a visual cue.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="cover" data-example-field="ImagenFront" data-example-html>
                        <img src="https://picsum.photos/id/259/600/600" alt="" loading="lazy" />
                    </div>
                    <div class="body" data-example-field="Front">
                        Città
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body">
                    <div class="text-block" data-example-field="Back">
                        Town
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example" id="grammar" aria-labelledby="grammar-title">
            <header class="example-intro">
                <h2 id="grammar-title">Grammar and usage</h2>
                <p>A sample sentence with a replay control, plus formula pills, usage notes and a translation hint. Use it to learn a grammar pattern in context.</p>
            </header>
            <div class="note back">
                <div class="note front">
                    <div class="body flex flex-row" data-example-field="Front" data-example-html>
                        If you study, you'll pass the exam
                        <a href="#" class="replaybutton" data-example-sound="first-conditional.mp3">
                            <span>
                                <svg viewBox="0 0 32 32">
                                    <polygon points="11,25 25,16 11,7" />Replay
                                </svg>
                            </span>
                        </a>
                    </div>
                </div>
                <hr class="answer-divider">
                <div class="body">
                    <div class="text-block">
                        <div class="subtitle" data-example-field="Type">FIRST conditional</div>
                        <div class="text-block">
                            <div class="text-sm font-mono" data-example-field="Structure">[PRESENT SIMPLE] + [WILL/WON'T + VERB]</div>
                        </div>
                        <div class="text-block">
                            <div class="subtitle">Uses</div>
                            <div data-example-field="Uses">A possible situation in the future. Predicting a likely result in the future (if the condition happens).</div>
                        </div>
                    </div>
                    <div class="text-block">
                        <div data-hint-field="Translation">
                            <a class="hint" href="#translation-hint" aria-controls="translation-hint">Show Translation</a>
                            <span id="translation-hint" tabindex="-1" hidden>Si estudias, aprobarás el examen.</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="card-example multiple-choice-js-example" id="multiple-choice-2" aria-labelledby="multiple-choice-2-title"
            data-template-directory="/models/multiple-choice-2"
            data-fields-help="Option A and Option B are required. Correct Answers accepts letters (A C) or numbers (1 3), separated by spaces, commas, or both; 1 refers to Option A. See the linked guide for per-note shuffle, layout, labels, and feedback tags.">
            <header class="example-intro">
                <h2 id="multiple-choice-2-title">Multiple Choice — Multiple</h2>
                <p>Choose your answers, then use Show Answer to see correct, incorrect, and missed choices.</p>
                <details class="mc2-preset-settings">
                    <summary>Preset default settings</summary>
                    <label class="mc2-preset-field">Number of options
                        <select data-mc2-count-select aria-label="Number of options">
                            <option value="2">2</option><option value="3">3</option><option value="4" selected>4</option><option value="5">5</option><option value="6">6</option><option value="7">7</option><option value="8">8</option><option value="9">9</option><option value="10">10</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Shuffle by default
                        <select data-mc2-shuffle-select aria-label="Shuffle by default">
                            <option value="false">Keep listed order</option>
                            <option value="true">Shuffle answers</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Option labels
                    <select data-mc2-label-select aria-label="Option labels">
                        <option value="none">None</option>
                        <option value="upper-alpha">Letters (A, B, C)</option>
                        <option value="decimal">Numbers (1, 2, 3)</option>
                        <option value="arabic-indic">Arabic-Indic numerals (١، ٢، ٣)</option>
                        <option value="lower-roman">Roman numerals (i, ii, iii)</option>
                        <option value="lower-greek">Greek letters (α, β, γ)</option>
                        <option value="georgian">Georgian numerals</option>
                        <option value="armenian">Armenian numerals</option>
                        <option value="cjk-ideographic">Chinese, traditional informal (一、二、三)</option>
                        <option value="hebrew">Hebrew</option>
                        <option value="japanese-informal">Japanese</option>
                    </select>
                    </label>
                    <label class="mc2-preset-field">Answer feedback
                        <select data-mc2-feedback-select aria-label="Answer feedback">
                            <option value="correct-and-errors">Correct answers and wrong selections</option>
                            <option value="all">All correct and incorrect options</option>
                            <option value="mistakes">Missed correct answers and wrong selections</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Feedback palette
                        <select data-mc2-feedback-palette-select>
                            <option value="green-red">Green / red</option>
                            <option value="blue-orange">Blue / orange</option>
                            <option value="monochrome">Monochrome</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Option layout
                        <select data-mc2-layout-select aria-label="Option layout">
                            <option value="1">1 column</option>
                            <option value="2">2 columns</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Feedback symbols
                        <select data-mc2-feedback-symbols-toggle aria-label="Feedback symbols">
                            <option value="none">None</option>
                            <option value="symbols">✓ and ✕</option>
                            <option value="emoji">Emoji 🥳 and 🤔</option>
                        </select>
                    </label>
                    <p class="mc2-preset-guide"><a href="/multiple-choice-settings">See the full guide to per-note setting tags</a></p>
                </details>
            </header>
            <div class="note back choice-answer-card">
                <div class="note front question-card">
                    <div class="body question front-content" data-example-field="Question">Which planets in our solar system are classified as ice giants?</div>
                    <div class="body question-options">
                        <ol type="A">
                            <li data-choice="A" data-example-field="Option A">Neptune</li>
                            <li data-choice="B" data-example-field="Option B">Uranus</li>
                            <li data-choice="C" data-example-field="Option C" data-example-if="Option C">Saturn</li>
                            <li data-choice="D" data-example-field="Option D" data-example-if="Option D">Jupiter</li>
                        </ol>
                    </div>
                </div>
                <hr class="answer-divider">
                <div data-example-field="Correct Answers" hidden>A,B</div>
                <div class="body">
                    <div class="question-results small" data-mc2-feedback hidden></div>
                    <div class="text-block" data-example-if="Explanation">
                        <div class="subtitle text-sm">Explanation</div>
                        <div class="text-md" data-example-field="Explanation">Uranus and Neptune are ice giants. Jupiter and Saturn are gas giants.</div>
                    </div>
                    <div class="text-block question-source small" data-example-if="Source">Source: <span data-example-field="Source">Solar system quiz · Question 4</span></div>
                </div>
            </div>
        </section>
        <section class="card-example multiple-choice-js-example" id="multiple-choice-2-single" aria-labelledby="multiple-choice-2-single-title"
            data-template-directory="/models/multiple-choice-2"
            data-fields-help="Option A and Option B are required. This example has one correct answer; enter its letter or number in Correct Answers. See the linked guide for per-note shuffle, layout, labels, and feedback tags.">
            <header class="example-intro">
                <h2 id="multiple-choice-2-single-title">Multiple Choice — Single</h2>
                <p>Choose one answer with a radio button, then use Show Answer to see which options were right or wrong.</p>
                <details class="mc2-preset-settings">
                    <summary>Preset default settings</summary>
                    <label class="mc2-preset-field">Number of options
                        <select data-mc2-count-select aria-label="Number of options">
                            <option value="2">2</option><option value="3">3</option><option value="4" selected>4</option><option value="5">5</option><option value="6">6</option><option value="7">7</option><option value="8">8</option><option value="9">9</option><option value="10">10</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Shuffle by default
                        <select data-mc2-shuffle-select aria-label="Shuffle by default">
                            <option value="false">Keep listed order</option>
                            <option value="true">Shuffle answers</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Option labels
                    <select data-mc2-label-select aria-label="Option labels">
                        <option value="none">None</option>
                        <option value="upper-alpha">Letters (A, B, C)</option>
                        <option value="decimal">Numbers (1, 2, 3)</option>
                        <option value="arabic-indic">Arabic-Indic numerals (١، ٢، ٣)</option>
                        <option value="lower-roman">Roman numerals (i, ii, iii)</option>
                        <option value="lower-greek">Greek letters (α, β, γ)</option>
                        <option value="georgian">Georgian numerals</option>
                        <option value="armenian">Armenian numerals</option>
                        <option value="cjk-ideographic">Chinese, traditional informal (一、二、三)</option>
                        <option value="hebrew">Hebrew</option>
                        <option value="japanese-informal">Japanese</option>
                    </select>
                    </label>
                    <label class="mc2-preset-field">Answer feedback
                        <select data-mc2-feedback-select aria-label="Answer feedback">
                            <option value="correct-and-errors">Correct answers and wrong selections</option>
                            <option value="all">All correct and incorrect options</option>
                            <option value="mistakes">Missed correct answers and wrong selections</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Feedback palette
                        <select data-mc2-feedback-palette-select>
                            <option value="green-red">Green / red</option>
                            <option value="blue-orange">Blue / orange</option>
                            <option value="monochrome">Monochrome</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Option layout
                        <select data-mc2-layout-select aria-label="Option layout">
                            <option value="1">1 column</option>
                            <option value="2">2 columns</option>
                        </select>
                    </label>
                    <label class="mc2-preset-field">Feedback symbols
                        <select data-mc2-feedback-symbols-toggle aria-label="Feedback symbols">
                            <option value="none">None</option>
                            <option value="symbols">✓ and ✕</option>
                            <option value="emoji">Emoji 🥳 and 🤔</option>
                        </select>
                    </label>
                    <p class="mc2-preset-guide"><a href="/multiple-choice-settings">See the full guide to per-note setting tags</a></p>
                </details>
            </header>
            <div class="note back choice-answer-card">
                <div class="note front question-card">
                    <div class="body question front-content" data-example-field="Question">Which planet is known as the Red Planet?</div>
                    <div class="body question-options">
                        <ol type="A">
                            <li data-choice="A" data-example-field="Option A">Venus</li>
                            <li data-choice="B" data-example-field="Option B">Mars</li>
                            <li data-choice="C" data-example-field="Option C" data-example-if="Option C">Jupiter</li>
                            <li data-choice="D" data-example-field="Option D" data-example-if="Option D">Mercury</li>
                        </ol>
                    </div>
                </div>
                <hr class="answer-divider">
                <div data-example-field="Correct Answers" hidden>B</div>
                <div class="body">
                    <div class="question-results small" data-mc2-feedback hidden></div>
                    <div class="text-block" data-example-if="Explanation">
                        <div class="subtitle text-sm">Explanation</div>
                        <div class="text-md" data-example-field="Explanation">Iron minerals on Mars' surface give it a reddish appearance.</div>
                    </div>
                    <div class="text-block question-source small" data-example-if="Source">Source: <span data-example-field="Source">Solar system quiz · Question 1</span></div>
                </div>
            </div>
        </section>

        <section class="card-guide" id="card-guide" aria-labelledby="card-guide-title">
            <header class="example-intro">
                <h2 id="card-guide-title">Build your own card</h2>
                <p>Start with a Basic note type and add a little HTML to its fields. The stylesheet provides ready-made classes for images, text blocks, labels, symbols and layouts.</p>
                <p>Create a Basic note type with <strong>Front</strong> and <strong>Back</strong> fields, then use <strong>Cards…</strong> to copy the Basic Front, Back and Styling from the demo. Add the snippets below to a field with Anki’s HTML editor. Keep your regular text inside a <code>text-block</code> container.</p>
            </header>

            <div class="guide-examples">
                <article class="guide-example">
                    <h3>Text blocks and headings</h3>
                    <p>Group paragraphs and labels in a <code>text-block</code>. Use <code>subtitle</code>, <code>text-sm</code> or <code>text-md</code> for supporting text.</p>
                    <pre><code>&lt;div class="text-block"&gt;
  &lt;div class="subtitle"&gt;Topic&lt;/div&gt;
  &lt;div&gt;Write your main text here.&lt;/div&gt;
  &lt;div class="text-md"&gt;Add a short explanation.&lt;/div&gt;
&lt;/div&gt;</code></pre>
                    <button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>
                </article>

                <article class="guide-example">
                    <h3>Cover image</h3>
                    <p>Put an image in a <code>cover</code> container to show it edge to edge. Add the image to Anki’s collection and use its filename in <code>src</code>.</p>
                    <pre><code>&lt;div class="cover"&gt;
  &lt;img src="my-image.jpg" alt="Describe the image"&gt;
&lt;/div&gt;
&lt;div class="body"&gt;
  &lt;div class="text-block"&gt;What is shown?&lt;/div&gt;
&lt;/div&gt;</code></pre>
                    <button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>
                </article>

                <article class="guide-example">
                    <h3>Pills</h3>
                    <p>Use <code>pill</code> for compact labels, related words or categories.</p>
                    <pre><code>&lt;div class="text-block"&gt;
  &lt;div class="subtitle"&gt;Related words&lt;/div&gt;
  &lt;span class="pill"&gt;Lunch&lt;/span&gt;
  &lt;span class="pill"&gt;Dinner&lt;/span&gt;
&lt;/div&gt;</code></pre>
                    <button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>
                </article>

                <article class="guide-example">
                    <h3>Horizontal and vertical layouts</h3>
                    <p>Combine <code>flex</code> with <code>flex-row</code> or <code>flex-col</code>. This works well for placing audio beside a short prompt or below a sentence.</p>
                    <pre><code>&lt;div class="text-block flex flex-row"&gt;
  &lt;span&gt;γειά σου&lt;/span&gt;
  [sound:hello.mp3]
&lt;/div&gt;

&lt;div class="text-block flex flex-col"&gt;
  &lt;span&gt;A longer sentence to hear&lt;/span&gt;
  [sound:sentence.mp3]
&lt;/div&gt;</code></pre>
                    <button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>
                </article>

                <article class="guide-example">
                    <h3>Large symbols and emoji</h3>
                    <p><code>symbol</code> and <code>emoji</code> enlarge short content, useful for characters, scripts or a visual cue.</p>
                    <pre><code>&lt;div class="symbol"&gt;漢字&lt;/div&gt;
&lt;div class="subheader"&gt;kanji&lt;/div&gt;

&lt;div class="emoji"&gt;🥣&lt;/div&gt;
&lt;div class="text-block"&gt;Breakfast&lt;/div&gt;</code></pre>
                    <button class="guide-copy" type="button" data-copy-snippet>Copy HTML</button>
                </article>
            </div>

            <p class="guide-template-note"><strong>Need a new structure?</strong> Classes style content inside your fields. To add containers such as <code>cover</code>, <code>flex</code>, or <code>symbol</code> around a field, edit the Front or Back Template in Anki’s <strong>Cards…</strong> window. The demo’s example cards show these classes in context, and their Fields tabs include copyable field HTML.</p>
        </section>

  </div>
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted } from 'vue'
import { VPButton } from 'vitepress/theme'
import '../../src/styles/_page.css'
import '../../models/styles.css'

const props = defineProps({
  example: { type: String, default: '' },
  locale: { type: String, default: 'en' },
})

let navTitle
let navTitleLabel
let originalNavTitle

onMounted(async () => {
  window.materialNotesCodeToHtml = (...args) => import('./demo-highlighter.js').then(({ highlightDemoCode }) => highlightDemoCode(...args))
  const page = document.querySelector('.demo-page')
  const demo = page.querySelector('.material-demo')
  navTitle = document.querySelector('.VPNavBarTitle .title')
  navTitleLabel = navTitle?.querySelector('span')
  if (navTitleLabel) {
    originalNavTitle = navTitleLabel.textContent
    navTitleLabel.textContent = document.title.split(' | ')[0]
  }
  if (props.example) {
    demo.dataset.defaultExample = props.example
  }
  demo.dataset.locale = props.locale
  if (props.locale !== 'en') {
    page.querySelectorAll('a[href="/multiple-choice-settings"]').forEach(link => {
      link.setAttribute('href', `/${props.locale}/multiple-choice-settings`)
    })
  }
  const selectedExample = props.example ? page.querySelector(`#${CSS.escape(props.example)}`) : null
  const intro = selectedExample?.querySelector('.example-intro')
  const controls = page.querySelector('.demo-settings')
  const presetSettings = selectedExample?.querySelector('.mc2-preset-settings')
  if (intro && controls) {
    intro.insertAdjacentElement('afterend', controls)
    if (presetSettings) controls.insertAdjacentElement('afterend', presetSettings)
  }
  page.translateDemoTree?.(page.querySelector('.demo-controls'))
  if (!document.getElementById('card-styles')) {
    const stylesheet = document.createElement('link')
    stylesheet.id = 'card-styles'
    stylesheet.rel = 'stylesheet'
    stylesheet.href = '/models/styles.css'
    document.head.append(stylesheet)
  }
  for (const src of ['/src/js/card-setup-sources.js', '/src/js/main.js', '/src/js/demo-locales.js', '/src/js/demo-guide.js']) {
    await new Promise((resolve, reject) => {
      const script = document.createElement('script')
      script.async = false
      script.src = src
      script.onload = resolve
      script.onerror = () => reject(new Error(`Couldn’t load ${src}`))
      document.body.append(script)
    }).catch(error => {
      console.error('Material Notes demo failed to initialize:', error)
    })
  }
  const syncDemoOutline = () => {
    const outline = document.querySelector('.VPDocAsideOutline')
    const root = outline?.querySelector('.VPDocOutlineItem.root')
    if (!outline || !root || !selectedExample) return

    const headingIds = new Set(
      Array.from(selectedExample.querySelectorAll('h1[id], h2[id], h3[id]'), heading => heading.id),
    )
    const links = Array.from(root.querySelectorAll('.outline-link'))
    links.forEach(link => {
      const id = decodeURIComponent(new URL(link.href).hash.slice(1))
      const item = link.closest('li')
      if (item) item.hidden = !headingIds.has(id)
    })

    const setupHeading = selectedExample.querySelector('.example-setup h3[id]')
    if (setupHeading && headingIds.has(setupHeading.id) && !links.some(link => new URL(link.href).hash.slice(1) === setupHeading.id)) {
      const item = document.createElement('li')
      const link = document.createElement('a')
      link.className = 'outline-link'
      link.href = `#${CSS.escape(setupHeading.id)}`
      link.title = setupHeading.textContent
      link.textContent = setupHeading.textContent
      link.addEventListener('click', event => {
        event.preventDefault()
        setupHeading.scrollIntoView({ behavior: 'smooth' })
        setupHeading.focus({ preventScroll: true })
      })
      item.append(link)
      root.append(item)
    }

    const hasVisibleLinks = Array.from(root.querySelectorAll('.outline-link'))
      .some(link => !link.closest('li')?.hidden)
    const aside = outline.closest('.aside')
    if (aside) aside.hidden = !hasVisibleLinks
  }
  requestAnimationFrame(() => requestAnimationFrame(syncDemoOutline))
})

onBeforeUnmount(() => {
  if (navTitleLabel && originalNavTitle) navTitleLabel.textContent = originalNavTitle
})
</script>
