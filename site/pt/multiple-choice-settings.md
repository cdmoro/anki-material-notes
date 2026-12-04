# Configurações de múltipla escolha com tags

Use as tags do Anki para definir o embaralhamento, o layout, os rótulos e o feedback por nota. Adicione ou remova essas tags no campo **Tags**. Elas se aplicam a todos os cartões da nota.

Ao criar ou editar um tipo de nota de múltipla escolha, escolha a aparência **Anki** para usar a tipografia, o fundo, os botões de opção e as caixas de seleção nativos. O tema mantém a seleção de uma ou várias respostas, o embaralhamento, os rótulos, a explicação, a fonte, as paletas e os símbolos de feedback, além do layout em uma ou duas colunas. O separador ocupa toda a largura do cartão. As opções e o conteúdo abaixo delas ficam centralizados em até 500 px.

Os modelos leem <code v-pre>{{Tags}}</code> separadamente da classe `.note`. As tags de configuração funcionam mesmo quando você copia um modelo de estilo fixo da demonstração. Se <code v-pre>{{Tags}}</code> também estiver na lista de classes, o script remove as duplicatas antes de interpretar as tags.

## Tags disponíveis

Use no máximo uma tag válida de cada categoria por nota.

### Embaralhamento

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-shuffle-options-1` | Mantém a ordem original das opções. | A-B-C-D |
| `note-shuffle-options-2` | Embaralha as opções a cada apresentação. Se o cartão se repetir logo em seguida, evita a ordem anterior. O verso usa a mesma ordem que a frente. | C-D-B-A |

### Layout das opções

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-layout-1` | Exibe as opções em uma coluna. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Exibe as opções em duas colunas. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Rótulos das opções

| Tag | Descrição |
| --- | --- |
| `note-label-option-upper-alpha` | Letras maiúsculas (A, B, C…). |
| `note-label-option-decimal` | Números decimais (1, 2, 3…). |
| `note-label-option-arabic-indic` | Numerais arábico-índicos (١، ٢، ٣…). |
| `note-label-option-lower-roman` | Numerais romanos em minúsculas (i, ii, iii…). |
| `note-label-option-lower-greek` | Letras gregas minúsculas (α, β, γ…). |
| `note-label-option-georgian` | Numerais georgianos (ა, ბ, გ…). |
| `note-label-option-armenian` | Numerais armênios (Ա, Բ, Գ…). |
| `note-label-option-cjk-ideographic` | Numerais chineses tradicionais informais (一、二、三…). |
| `note-label-option-hebrew` | Numerais hebraicos (<bdi dir="rtl">א, ב, ג…</bdi>). |
| `note-label-option-japanese-informal` | Numerais japoneses (一、二、三…). |
| `note-label-option-none` | Sem rótulos. |

Os novos tipos de nota vêm sem rótulos por padrão. Adicione `note-label-option-upper-alpha` ou outra tag de rótulo para exibi-los, ou altere **Option labels** no complemento. Os tipos existentes mantêm a configuração salva. Para ocultar os rótulos de um tipo existente, escolha **None** em **Edit settings…**.

### Feedback das respostas

Cada prévia exibe quatro opções. **A** e **B** são corretas, e **C** e **D** são incorretas. Você marcou **A** e **C**. Círculos preenchidos representam opções marcadas, e círculos vazios representam opções sem marcação.

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-answer-feedback-1` | Destaca todas as opções corretas em verde e as incorretas marcadas em vermelho. **A** fica verde por ser correta. É o padrão para novos tipos de nota. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-2` | Destaca todas as opções corretas em verde e todas as incorretas em vermelho, independentemente da seleção. | <span class="feedback-preview" data-mode="2" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-3` | Destaca as corretas não marcadas em verde e as incorretas marcadas em vermelho. **A** fica neutra porque você a marcou corretamente. | <span class="feedback-preview" data-mode="3" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Paleta de feedback

As prévias usam o modo padrão com as mesmas opções e seleções acima.

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-feedback-palette-green-red` | Verde para opções corretas e vermelho para opções incorretas. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-blue-orange` | Azul para opções corretas e laranja para opções incorretas. | <span class="feedback-preview" data-mode="1" data-palette="blue-orange" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-monochrome` | Contorno contínuo para opções corretas e tracejado para opções incorretas. | <span class="feedback-preview" data-mode="1" data-palette="monochrome" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Símbolos de feedback

| Tag | Descrição |
| --- | --- |
| `note-feedback-symbols-1` | Oculta os símbolos (padrão). |
| `note-feedback-symbols-2` | Mostra ✓ e ✕ nas opções destacadas. |
| `note-feedback-symbols-3` | Mostra 🥳 nas corretas destacadas e 🤔 nas incorretas destacadas. |

### Som de resposta

| Tag | Descrição | Exemplo |
| --- | --- | --- |
| `note-sound-feedback-1` | Desativa o som de resposta (padrão). | Silêncio |
| `note-sound-feedback-2` | Reproduz um som sintetizado suave ao revelar um cartão respondido. | <FeedbackSoundPreview correct-label="Ouvir acerto" incorrect-label="Ouvir erro" /> |

Tags terminadas em `-1` selecionam explicitamente o primeiro comportamento para embaralhamento, layout, feedback, símbolos e som. Por exemplo, `note-layout-1` força uma coluna em um tipo de nota com padrão de duas colunas. As tags de rótulo usam nomes descritivos.

## Como funciona o feedback das respostas

O verso mantém suas escolhas visíveis com botões de opção ou caixas de seleção. O modo de feedback determina quais opções ganham destaque. A tabela usa a paleta padrão verde e vermelha.

| Opção no verso | Respostas corretas e escolhas incorretas | Todas as opções corretas e incorretas | Respostas corretas não escolhidas e escolhas incorretas |
| --- | --- | --- | --- |
| Correta e marcada | Verde | Verde | Neutra |
| Correta sem marcação | Verde | Verde | Verde |
| Incorreta e marcada | Vermelho | Vermelho | Vermelho |
| Incorreta sem marcação | Neutra | Vermelho | Neutra |

Se **A** e **C** forem corretas e você marcar **A** e **B**, o modo padrão exibe **A** em verde e **B** em vermelho, ambas marcadas. **C** fica verde com a caixa vazia e **D** fica sem destaque. As mesmas regras valem para cartões com uma única resposta correta.

O complemento usa esse modo para novos tipos de nota, a menos que você tenha salvo outra preferência. Tipos existentes mantêm seu ajuste ao atualizar os modelos. Você pode alterá-lo em **Edit settings…** ou usar uma tag para uma nota específica.

## Como funcionam as paletas e os símbolos

A paleta altera os destaques nos modos claro e escuro. Ela funciona com os três modos de feedback e com ambos os layouts.

| Paleta | Destaque de opção correta | Destaque de opção incorreta |
| --- | --- | --- |
| **Verde e vermelho** (padrão) | Fundo verde | Fundo vermelho |
| **Azul e laranja** | Fundo azul | Fundo laranja |
| **Monocromática** | Fundo cinza com contorno contínuo | Fundo cinza com contorno tracejado |

Azul e laranja podem ser mais fáceis de distinguir para pessoas com daltonismo vermelho-verde. Os contornos da paleta monocromática indicam o resultado em tons de cinza mesmo com os símbolos desativados. Opções neutras ficam sem contorno de feedback.

**Feedback symbols** usa **None** por padrão e funciona com qualquer paleta. Escolha **✓ e ✕** ou **🥳 e 🤔** para marcar as opções destacadas. O botão de opção ou a caixa de seleção continua indicando o que você marcou. Em uma coluna, o símbolo fica no fim da primeira linha e os dois lados reservam espaço para manter as quebras de linha. Em duas colunas, ele fica no canto superior oposto ao controle de seleção, com o conteúdo centralizado.

Defina esses padrões ao criar um tipo de nota ou em **Ferramentas → Material Notes… → Edit settings…**. A janela de criação lembra suas últimas escolhas. Para usar tags de configuração em tipos antigos gerenciados pelo complemento, atualize os modelos e os estilos pelo complemento. Se você instalou os modelos manualmente, copie os dois lados e a folha de estilos da demonstração. Os ajustes funcionam com estilo fixo ou por tags.

## Padrões e tags inválidas

Abra **Cartões… → Modelo da frente** para editar as configurações do tipo de nota. O objeto JSON no início vale para os dois lados. Use aspas duplas nos nomes das propriedades e nos valores de texto e omita a vírgula após a última propriedade. Você também pode usar **Ferramentas → Material Notes… → Edit settings…**.

| Propriedade | Padrão | Valores aceitos |
| --- | --- | --- |
| `shuffleOptions` | `false` | `true` embaralha as opções e `false` mantém a ordem da lista. |
| `optionLabels` | `"none"` | Use o sufixo de uma tag `note-label-option-…`, como `"upper-alpha"` para letras ou `"decimal"` para números. |
| `optionLayout` | `1` | `1` ou `2` colunas. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2` ou `3` (ou `"correct-and-errors"`, `"all"` ou `"mistakes"`), de acordo com as tags de feedback 1, 2 e 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2` ou `3` (ou `"green-red"`, `"blue-orange"` ou `"monochrome"`), de acordo com a paleta. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"` ou `"emoji"`. O valor booleano antigo `showFeedbackSymbols` ainda funciona em modelos existentes. |
| `soundFeedback` | `0` | `0` (desativado) ou `1` (ativado). |

Ao copiar o modelo da frente, a demonstração preenche esse objeto a partir do painel **Configurações de múltipla escolha**. Cada tag válida substitui individualmente o padrão da configuração correspondente.

O som usa a API Web Audio e toca uma vez ao mostrar o verso se houver alguma opção marcada. A seleção precisa coincidir exatamente com as respostas corretas. Uma correspondência parcial conta como erro e, sem seleção, o cartão fica em silêncio. Se o cliente bloquear o áudio sintetizado, a revisão pode continuar.

Nos nossos testes com AnkiMobile, o som só foi confirmado com o interruptor de silêncio do iPhone desligado. **Autoplay in Silent Mode** e **Always Duck Background** podem não se aplicar a sons Web Audio; ativá-los não fez o som tocar nos nossos testes. Consulte as [preferências do AnkiMobile](https://docs.ankimobile.net/preferences.html).

Quando um valor estiver ausente ou for incompatível, o cartão usará o padrão da tabela para esse ajuste. Por exemplo, `"optionLayout": 3` volta para uma coluna. Se houver erro de sintaxe no JSON, todos os padrões da tabela serão usados. As tags válidas continuam tendo prioridade.

Escreva as tags exatamente como mostrado acima. Valores incompatíveis como `note-layout-3` e `note-answer-feedback-234523` são ignorados. Se uma nota tiver várias tags válidas para o mesmo ajuste, será usado o padrão do tipo de nota. A ordem das tags não afeta o resultado, e tags válidas de outras categorias continuam funcionando.

Os cartões reservam os prefixos `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-` e `note-sound-feedback-`. O modelo exclui essas tags das classes CSS mesmo quando o valor está incorreto. Você pode combiná-las com tags de estilo como `note-pink-outlined` e `note-centered` e usar o prefixo opcional `Material::`.

## Exemplos

| Tags na nota | Resultado |
| --- | --- |
| *(sem tags de configuração)* | Usa os padrões do tipo de nota. |
| `note-shuffle-options-2 note-layout-2` | Embaralha as opções em duas colunas. Os rótulos e o feedback seguem os padrões do tipo de nota. |
| `note-label-option-none note-answer-feedback-3` | Oculta os rótulos e destaca acertos não marcados e escolhas incorretas. |
| `note-pink-outlined note-centered note-layout-1` | Aplica o contorno rosa, centraliza o conteúdo e exibe uma coluna. |
| `note-feedback-palette-blue-orange note-feedback-symbols-2` | Usa destaques em azul e laranja com símbolos no verso. |
| `note-sound-feedback-2` | Reproduz o som sintetizado ao revelar a resposta. |
| `Material::note-feedback-palette-monochrome note-feedback-symbols-1` | Exibe contornos contínuos e tracejados com os símbolos ocultos. |
| `note-layout-1 note-layout-2` | Usa o layout padrão do tipo de nota porque há duas tags válidas para esse ajuste. |

Tags pertencem à nota e se aplicam a todos os seus cartões, inclusive os diretos e inversos. Para configurar cartões individualmente, use notas ou modelos diferentes.

## Campos de múltipla escolha

As tags substituem os campos antigos `Shuffle Options` e `Option Layout`. O conteúdo usa os campos abaixo.

- `Question`
- `Option A` e `Option B` (obrigatórios), com opções adicionais até `Option J`.
- `Correct Answers` (necessário para corrigir as respostas).
- `Explanation` e `Source` (opcionais).

Em **Correct Answers**, informe letras (`A C` ou `A,C`) ou números das opções (`1 3`), separados por espaços, vírgulas ou ambos. O número 1 corresponde a Option A. Ao embaralhar as opções, a correspondência com os campos originais é mantida mesmo que campos opcionais estejam vazios.
