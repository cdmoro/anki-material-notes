<template>
  <section class="card-example" id="base" aria-labelledby="base-title">
      <header class="example-intro">
          <h1 id="base-title">Basic question and answer</h1>
          <p>A centered question on the front and a short answer on the back. Use it to recall facts or definitions.</p>
      </header>
      <slot />
      <div class="note back">
          <div class="note front">
              <div class="body center front-content flex flex-col" data-example-field="Front">
                  What is the rarest M&amp;M color?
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
