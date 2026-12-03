<template>
  <section class="card-example" id="grammar" aria-labelledby="grammar-title">
      <header class="example-intro">
          <h1 id="grammar-title">Grammar and usage</h1>
          <p>A sample sentence with a replay control, plus formula pills, usage notes and a translation hint. Use it to learn a grammar pattern in context.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
