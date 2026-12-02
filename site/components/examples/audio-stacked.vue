<template>
  <section class="card-example" id="audio-stacked" aria-labelledby="audio-stacked-title">
      <header class="example-intro">
          <h1 id="audio-stacked-title">Audio below the prompt</h1>
          <p>The <code>flex-col</code> class stacks the replay control below the prompt. Use it to hear a full sentence before recalling the answer.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
