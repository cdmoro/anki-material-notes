# Configurações de múltipla escolha com tags

Configure os cartões com tags comuns do Anki, sem adicionar campos às notas. Adicione ou remova as tags no campo **Tags**. Cada família aceita uma tag válida por nota.

| Configuração | Tags | Resultado |
| --- | --- | --- |
| Embaralhamento | `note-shuffle-options-1`, `note-shuffle-options-2` | Manter a ordem ou embaralhar as opções. |
| Colunas | `note-layout-1`, `note-layout-2` | Exibir uma ou duas colunas. |
| Rótulos | `note-label-option-upper-alpha`, `note-label-option-decimal`, `note-label-option-none` | Letras, números ou sem rótulos. |
| Numeração georgiana | `note-label-option-georgian` | ა, ბ, გ… |
| Numeração armênia | `note-label-option-armenian` | Ա, Բ, Գ… |
| Numeração hebraica | `note-label-option-hebrew` | <bdi dir="rtl">א, ב, ג…</bdi> |
| Numeração japonesa | `note-label-option-japanese-informal` | 一、二、三… |
| Feedback | `note-answer-feedback-1`, `-2`, `-3` | Acertos e erros, todas as opções ou acertos não selecionados. |
| Paleta | `note-feedback-palette-green-red`, `-blue-orange`, `-monochrome` | Cores das respostas. |
| Símbolos | `note-feedback-symbols-1`, `-2`, `-3` | Nenhum, ✓/✕ ou 🥳/🤔. |
| Som | `note-sound-feedback-1`, `-2` | Desativado (padrão) ou feedback sonoro sintetizado ao mostrar o verso. <FeedbackSoundPreview correct-label="Ouvir acerto" incorrect-label="Ouvir erro" /> |

Escreva as tags exatamente como mostradas. Se houver mais de uma tag válida para a mesma configuração, será usado o padrão do tipo de nota. Tags visuais, como `note-pink-outlined`, podem ser combinadas com tags de configuração.

O som toca uma vez se houver alguma opção selecionada. A resposta só é correta quando a seleção coincide exatamente com todas as opções corretas; sem seleção, não há som. Usa Web Audio API e pode ser bloqueado pelo AnkiMobile, AnkiDroid ou navegador; esses erros não afetam a revisão. Nos nossos testes com AnkiMobile, o som só foi confirmado com o interruptor de silêncio do iPhone desligado. **Autoplay in Silent Mode** e **Always Duck Background** podem não se aplicar a sons Web Audio; ativá-los não fez o som tocar nos nossos testes. Consulte as [preferências do AnkiMobile](https://docs.ankimobile.net/preferences.html).

Em **Correct Answers**, informe letras (`A C` ou `A,C`) ou números (`1 3`); o número 1 corresponde a Option A. Consulte o guia de [múltipla escolha](/pt/multiple-choice) e as [demonstrações](/pt/demos/).
