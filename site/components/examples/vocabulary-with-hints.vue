<template>
  <section class="card-example" id="vocabulary-with-hints" aria-labelledby="vocabulary-with-hints-title">
      <header class="example-intro">
          <h1 id="vocabulary-with-hints-title">Vocabulary with hints</h1>
          <p>A Greek word with a pronunciation hint on the front, plus a cover image, audio control and plural hint on the back. Use it to learn vocabulary with its different forms.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
