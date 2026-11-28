<template>
  <div class="material-demo card" v-pre>

        <section class="hero" id="home" aria-labelledby="hero-title">
            <div class="hero-copy">
                <p class="eyebrow">A card styling toolkit for Anki</p>
                <h1 id="hero-title">Make your cards clearer, more personal, and easier to use.</h1>
                <p class="hero-lede">Build polished Basic cards or flexible multiple-choice questions with Material-inspired themes, accessible feedback, and settings you control.</p>
                <div class="hero-actions">
                    <a class="primary-action" href="#demos">Explore the demos</a>
                    <a class="secondary-action" href="https://github.com/cdmoro/anki-material-notes/releases">Get the add-on</a>
                </div>
                <p class="hero-note">Templates copied from the demo work independently of the add-on.</p>
            </div>
            <div class="hero-preview" aria-label="Preview of a styled multiple-choice card">
                <div class="hero-preview-top"><span>ANKI · REVIEW</span><span>● ● ●</span></div>
                <div class="hero-question">Which two planets are ice giants?</div>
                <div class="hero-choice is-correct"><span>✓</span> Uranus</div>
                <div class="hero-choice is-incorrect"><span>✕</span> Jupiter</div>
                <div class="hero-choice">Neptune</div>
                <div class="hero-choice">Saturn</div>
                <div class="hero-preview-bottom">Multiple choice · two columns · answer feedback</div>
            </div>
        </section>

        <section class="feature-strip" aria-label="Key features">
            <div><strong>2–10</strong><span>answer options</span></div>
            <div><strong>3</strong><span>feedback palettes</span></div>
            <div><strong>Light + dark</strong><span>card themes</span></div>
            <div><strong>Per note</strong><span>tag overrides</span></div>
        </section>

        <section class="section-heading" id="demos">
            <p class="eyebrow">Try it out</p>
            <h2>Explore the card demos</h2>
            <p>Change the theme, preview the answer side, then copy the templates and styling into Anki.</p>
        </section>

        <div class="settings note">
            <div class="form">
                <div class="input-group">
                    <label class="input-group-text" for="example">Example</label>
                    <select id="example" disabled>
                        <option value="base">Basic question and answer</option>
                        <option value="vocabulary-with-hints">Vocabulary with hints</option>
                        <option value="emoji-and-pills">Emoji and pills</option>
                        <option value="symbols">Symbols and characters</option>
                        <option value="audio-stacked">Audio below the prompt</option>
                        <option value="audio-inline">Audio beside the prompt</option>
                        <option value="image-only">Image-only prompt</option>
                        <option value="image-and-text">Image and text prompt</option>
                        <option value="grammar">Grammar and usage</option>
                        <option value="multiple-choice-2-single">Multiple Choice — Single</option>
                        <option value="multiple-choice-2">Multiple Choice — Multiple</option>
                    </select>
                </div>
                <div class="input-group">
                    <button id="theme-toggle" class="btn-icon" type="button" title="Theme: System. Switch to Light" aria-label="Theme: System. Switch to Light">
                        <svg data-theme-icon="system" width="15" height="15" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round">
                            <rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/>
                            <path d="M8 11.5v2m-3 0h6"/>
                        </svg>
                        <svg data-theme-icon="light" display="none" width="15" height="15" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round">
                            <circle cx="8" cy="8" r="3"/>
                            <path d="M8 1v2m0 10v2M1 8h2m10 0h2M3 3l1.5 1.5m7 7L13 13M3 13l1.5-1.5m7-7L13 3"/>
                        </svg>
                        <svg data-theme-icon="dark" display="none" width="15" height="15" viewBox="0 0 16 16" aria-hidden="true" fill="currentColor">
                            <path d="M14.5 10A6.7 6.7 0 0 1 6 1.5 6.7 6.7 0 1 0 14.5 10Z"/>
                        </svg>
                    </button>
                    <button id="side" class="btn-icon" type="button" title="Show answer" aria-label="Show answer" aria-pressed="false">
                        <svg aria-hidden="true" width="20" height="20" fill="currentColor" viewBox="0 0 56 56">
                            <path
                                d="M 13.7851 49.5742 L 42.2382 49.5742 C 47.1366 49.5742 49.5743 47.1367 49.5743 42.3086 L 49.5743 13.6914 C 49.5743 8.8633 47.1366 6.4258 42.2382 6.4258 L 13.7851 6.4258 C 8.9101 6.4258 6.4257 8.8398 6.4257 13.6914 L 6.4257 42.3086 C 6.4257 47.1602 8.9101 49.5742 13.7851 49.5742 Z M 42.1679 10.1992 C 44.4882 10.1992 45.8007 11.4414 45.8007 13.8789 L 45.8007 42.1211 C 45.8007 44.5586 44.4882 45.8008 42.1679 45.8008 L 28.0117 45.8008 L 28.0117 10.1992 Z">
                            </path>
                        </svg>
                    </button>
                    <button id="centered" class="btn-icon" type="button" title="Center answers" aria-label="Center answers" aria-pressed="false">
                        <svg width="15" height="15" fill="currentColor" viewBox="0 0 52 52" xml:space="preserve">
                            <path
                                d="M48,6.5C48,5.7,47.3,5,46.5,5h-41C4.7,5,4,5.7,4,6.5v3C4,10.3,4.7,11,5.5,11h41c0.8,0,1.5-0.7,1.5-1.5V6.5z">
                            </path>
                            <path
                                d="M42,18.5c0-0.8-0.7-1.5-1.5-1.5h-29c-0.8,0-1.5,0.7-1.5,1.5v3c0,0.8,0.7,1.5,1.5,1.5h29 c0.8,0,1.5-0.7,1.5-1.5V18.5z">
                            </path>
                            <path
                                d="M40,42.5c0-0.8-0.7-1.5-1.5-1.5h-25c-0.8,0-1.5,0.7-1.5,1.5v3c0,0.8,0.7,1.5,1.5,1.5h25 c0.8,0,1.5-0.7,1.5-1.5V42.5z">
                            </path>
                            <path
                                d="M48,30.5c0-0.8-0.7-1.5-1.5-1.5h-41C4.7,29,4,29.7,4,30.5v3C4,34.3,4.7,35,5.5,35h41c0.8,0,1.5-0.7,1.5-1.5 V30.5z">
                            </path>
                        </svg>
                    </button>
                </div>
                <div class="input-group">
                    <div class="input-group-text" title="Palette">
                        <svg width="15" height="15" fill="currentColor" viewBox="0 0 6.35 6.35" xml:space="preserve"
                            xmlns="http://www.w3.org/2000/svg">
                            <path
                                d="M 3.1386198 0 C 1.96063 0.0131561 0.86998164 0.67914416 0.32576823 1.7718815 C 0.099257624 2.2266879 0 2.6559276 0 3.1791341 C -3.1332837e-17 3.6997582 0.091449568 4.1011706 0.31667318 4.5657161 C 0.62429151 5.2002087 1.1107697 5.692941 1.74625 6.0143099 C 2.0877097 6.1869888 2.4058107 6.2840888 2.7938346 6.3342904 C 2.8958574 6.3474903 3.0579731 6.3522832 3.310599 6.3491732 C 3.6324036 6.3452152 3.6922096 6.3407956 3.7901562 6.3144466 C 3.9276579 6.2774578 4.0108146 6.2298139 4.0985612 6.1383333 C 4.2017328 6.0307674 4.2308529 5.9615263 4.2308529 5.817526 C 4.2308529 5.6707205 4.198202 5.5913192 4.062181 5.4082487 C 3.8935286 5.1812602 3.8651942 5.0848843 3.9307161 4.9510156 C 3.979007 4.8523487 4.0537826 4.7662727 4.1200586 4.7335612 C 4.1670488 4.7103678 4.2232778 4.7057393 4.5772917 4.6980078 C 4.9735991 4.6893494 4.9827742 4.6886862 5.1287826 4.645918 C 5.7265025 4.4708337 6.0925556 4.190132 6.2491276 3.786849 C 6.3254612 3.5902381 6.3503913 3.4371653 6.35 3.1650781 C 6.3494813 2.803269 6.3044043 2.5264924 6.1895964 2.1770247 C 5.8356427 1.0996197 4.9105128 0.28109918 3.7984245 0.061184896 C 3.5771601 0.017430123 3.3567661 -0.0024363148 3.1386198 0 z M 3.8025586 1.2501562 C 3.9427641 1.2495622 4.076153 1.3268579 4.1498242 1.4667839 C 4.1802922 1.5246527 4.1875631 1.5569195 4.1878581 1.643724 C 4.188171 1.7366098 4.1824983 1.7599883 4.1440365 1.8281055 C 4.0913535 1.9214743 4.0079321 1.9889706 3.9092187 2.0182747 C 3.8219819 2.0441727 3.7692038 2.0445499 3.6876302 2.0191016 C 3.5483807 1.9756692 3.4454918 1.8612191 3.4156055 1.7173112 C 3.3826507 1.5586403 3.4565375 1.3934607 3.5983333 1.3088607 C 3.663984 1.2696913 3.7340862 1.2504464 3.8025586 1.2501562 z M 2.5383464 1.2518099 C 2.6896081 1.2488252 2.8339076 1.3313267 2.9004948 1.4684375 C 2.9426105 1.5551462 2.9456511 1.7070629 2.9071094 1.7966862 C 2.8725994 1.8768829 2.7769786 1.9745796 2.7020573 2.0058724 C 2.6308186 2.0356274 2.5124014 2.0422092 2.4473958 2.0207552 C 2.2644863 1.9603899 2.157181 1.8211154 2.157181 1.643724 C 2.157181 1.476544 2.2768236 1.3138304 2.4333398 1.2683464 C 2.4681622 1.258227 2.5034397 1.2524987 2.5383464 1.2518099 z M 4.6980078 2.2754167 C 4.7585001 2.2734071 4.8208263 2.2858039 4.8807357 2.3151042 C 5.1717003 2.457408 5.1731931 2.8707308 4.8832161 3.0187305 C 4.8101732 3.0560154 4.6615157 3.0670998 4.589694 3.0402279 C 4.4124884 2.9739288 4.3219596 2.844269 4.3226302 2.6574089 C 4.3234035 2.4412283 4.5003998 2.2819813 4.6980078 2.2754167 z M 1.6230534 2.2778971 C 1.6298833 2.2776169 1.6367893 2.2778572 1.643724 2.2778971 C 1.8110517 2.278862 1.9584053 2.3838715 2.0100065 2.5391732 C 2.0383555 2.6244938 2.0307775 2.7603603 1.9942969 2.8326953 C 1.9599359 2.9008199 1.8770656 2.9849015 1.8099154 3.0195573 C 1.7389104 3.0562033 1.590156 3.0668965 1.5188737 3.0402279 C 1.3417605 2.9739634 1.2515113 2.8445406 1.2518099 2.6574089 C 1.2521445 2.448038 1.4113273 2.2865843 1.6230534 2.2778971 z ">
                            </path>
                        </svg>
                    </div>
                    <select id="color" aria-label="Card palette">
                        <option value="base">Default</option>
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
                <div class="input-group" role="group" aria-label="Card finish">
                    <button class="btn-icon" type="button" data-finish="base" title="Base" aria-label="Base" aria-pressed="true">
                        <svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true">
                            <rect x="2.5" y="4.5" width="15" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/>
                            <path d="M4.5 4.5h11a2 2 0 0 1 2 2V9h-15V6.5a2 2 0 0 1 2-2Z" fill="currentColor"/>
                        </svg>
                    </button>
                    <button class="btn-icon" type="button" data-finish="filled" title="Filled" aria-label="Filled" aria-pressed="false">
                        <svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true">
                            <rect x="2" y="4" width="16" height="12" rx="2.5" fill="currentColor"/>
                        </svg>
                    </button>
                    <button class="btn-icon" type="button" data-finish="outlined" title="Outlined" aria-label="Outlined" aria-pressed="false">
                        <svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true">
                            <rect x="2.5" y="4.5" width="15" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/>
                        </svg>
                    </button>
                </div>
            </div>
            <div class="footer">
                <a id="project-link" href="https://github.com/cdmoro/anki-material-notes" target="_blank" rel="noopener">Project</a> |
                Made by <a href="https://www.linkedin.com/in/cdbonadeo/" target="_blank" rel="noopener">@CarlosBonadeo</a>
            </div>
        </div>

        <template id="review-window-template">
            <div class="review-window">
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
        </template>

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
            data-template-directory="./models/multiple-choice-2"
            data-fields-help="Option A and Option B are required. Correct Answers accepts letters (A C) or numbers (1 3), separated by spaces, commas, or both; 1 refers to Option A. See the linked guide for per-note shuffle, layout, labels, and feedback tags.">
            <header class="example-intro">
                <h2 id="multiple-choice-2-title">Multiple Choice — Multiple</h2>
                <p>Choose your answers, then use Show Answer to see correct, incorrect, and missed choices.</p>
                <div class="mc2-preset-settings">
                    <h3>Preset default settings</h3>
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
                    <p class="mc2-preset-guide"><a href="https://github.com/cdmoro/anki-material-notes/blob/main/docs/multiple-choice-settings.md">See the full guide to per-note setting tags</a></p>
                </div>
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
            data-template-directory="./models/multiple-choice-2"
            data-fields-help="Option A and Option B are required. This example has one correct answer; enter its letter or number in Correct Answers. See the linked guide for per-note shuffle, layout, labels, and feedback tags.">
            <header class="example-intro">
                <h2 id="multiple-choice-2-single-title">Multiple Choice — Single</h2>
                <p>Choose one answer with a radio button, then use Show Answer to see which options were right or wrong.</p>
                <div class="mc2-preset-settings">
                    <h3>Preset default settings</h3>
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
                    <p class="mc2-preset-guide"><a href="https://github.com/cdmoro/anki-material-notes/blob/main/docs/multiple-choice-settings.md">See the full guide to per-note setting tags</a></p>
                </div>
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
</template>

<script setup>
import { onMounted } from 'vue'
import '../../src/styles/_page.css'
import '../../models/styles.css'

onMounted(() => {
  if (!document.getElementById('card-styles')) {
    const stylesheet = document.createElement('link')
    stylesheet.id = 'card-styles'
    stylesheet.rel = 'stylesheet'
    stylesheet.href = '/models/styles.css'
    document.head.append(stylesheet)
  }
  for (const src of ['/src/js/card-setup-sources.js', '/src/js/main.js', '/src/js/demo-guide.js']) {
    const script = document.createElement('script')
    script.async = false
    script.src = src
    document.body.append(script)
  }
})
</script>
