<template>
  <section class="card-example" id="symbols" aria-labelledby="symbols-title">
      <header class="example-intro">
          <h1 id="symbols-title">Symbols and characters</h1>
          <p>The <code>symbol</code> class enlarges the characters, and <code>subheader</code> shows the reading underneath. Use it to learn kanji, letters or other symbols.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
