import { createSingletonShorthands, createdBundledHighlighter } from 'shiki/core'
import { createJavaScriptRegexEngine } from 'shiki/engine/javascript'
import htmlLang from '@shikijs/langs/html'
import cssLang from '@shikijs/langs/css'
import githubLight from '@shikijs/themes/github-light'
import githubDark from '@shikijs/themes/github-dark'

const shiki = createSingletonShorthands(createdBundledHighlighter({
  langs: { html: () => htmlLang, css: () => cssLang },
  themes: { 'github-light': () => githubLight, 'github-dark': () => githubDark },
  engine: () => createJavaScriptRegexEngine(),
}))

export const highlightDemoCode = shiki.codeToHtml
