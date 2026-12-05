import DefaultTheme from 'vitepress/theme'
import Layout from './Layout.vue'
import FeedbackSoundPreview from '../../components/FeedbackSoundPreview.vue'
import FeedbackVibrationPreview from '../../components/FeedbackVibrationPreview.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('FeedbackSoundPreview', FeedbackSoundPreview)
    app.component('FeedbackVibrationPreview', FeedbackVibrationPreview)
  },
}
