<template>
  <section class="card-example" id="image-only" aria-labelledby="image-only-title">
      <header class="example-intro">
          <h1 id="image-only-title">Image-only prompt</h1>
          <p>The <code>cover</code> class displays a full-width photo as the prompt, with an identification and explanation on the back. Use it to recognise plants, animals or objects.</p>
      </header>
      <slot />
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
      <slot name="setup" />
  </section>
</template>
