import DefaultTheme from 'vitepress/theme'
import FeedbackSoundPreview from '../../components/FeedbackSoundPreview.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('FeedbackSoundPreview', FeedbackSoundPreview)
  },
}
