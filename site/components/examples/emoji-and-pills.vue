<template>
  <section class="card-example" id="emoji-and-pills" aria-labelledby="emoji-and-pills-title">
      <header class="example-intro">
          <h1 id="emoji-and-pills-title">Emoji and pills</h1>
          <p>The <code>emoji</code> class adds a visual cue, and <code>pill</code> groups related words. Use it to build vocabulary around a topic.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
