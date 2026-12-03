<template>
  <section class="card-example" id="image-and-text" aria-labelledby="image-and-text-title">
      <header class="example-intro">
          <h1 id="image-and-text-title">Image and text prompt</h1>
          <p>A full-width <code>cover</code> photo above a written prompt. Use it to connect a word with its meaning through a visual cue.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
