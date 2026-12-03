<template>
  <section class="card-example" id="audio-inline" aria-labelledby="audio-inline-title">
      <header class="example-intro">
          <h1 id="audio-inline-title">Audio beside the prompt</h1>
          <p>The <code>flex-row</code> class places the replay control beside the prompt. Use it to practise listening with short words or phrases.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
