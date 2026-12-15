# Configurações de múltipla escolha com tags

As configurações por nota permitem manter um único tipo de múltipla escolha e escolher o comportamento adequado para cada pergunta: embaralhar ou manter a ordem das opções, usar uma ou duas colunas, mostrar rótulos ou escolher o feedback. Por exemplo, use duas colunas normalmente e uma para uma pergunta longa; ou embaralhe a maioria, mas mantenha pares e sequências na ordem. Não é necessário criar um tipo diferente para cada combinação.

Adicione uma tag de configuração no campo **Tags** da nota. A configuração vale para todos os cartões dela; notas sem essa tag mantêm o padrão do tipo. As tags mudam essas configurações sem adicionar campos nem editar o modelo.

**Note settings…** no complemento define os padrões para todas as notas desse tipo. Uma tag de configuração muda esse comportamento apenas na nota que a contém. Sem a tag, a nota mantém o padrão do tipo.

Ao criar ou editar um tipo de nota de múltipla escolha, escolha a aparência **Anki** para usar a tipografia, o fundo, os botões de opção e as caixas de seleção nativos. O tema mantém a seleção de uma ou várias respostas, o embaralhamento, os rótulos, a explicação, a fonte, as paletas e os símbolos de feedback, além do layout em uma ou duas colunas. O separador ocupa toda a largura do cartão. As opções e o conteúdo abaixo delas ficam centralizados em até 500 px.

## Início rápido: mudar o layout de uma nota

Este exemplo mantém duas colunas para a maioria das perguntas e usa uma coluna para uma delas.

Primeiro, defina o layout padrão do tipo como **2 columns** em **Ferramentas → Material Notes… → Note settings… → Option layout**.

1. No Anki, abra **Adicionar** e escolha seu tipo de nota de múltipla escolha. Preencha a pergunta e as respostas como de costume.
2. No campo **Tags** do editor, adicione `note-layout-1`.
3. Selecione **Adicionar**. Esta pergunta usa uma coluna; as outras mantêm as duas colunas padrão.
4. Para desfazer, abra **Navegar**, selecione a nota e remova `note-layout-1` do campo **Tags**. A nota volta ao layout padrão.

Estas capturas mostram o resultado no cartão. A tag é adicionada ao campo **Tags**, como explicado acima.

| Uma coluna | Duas colunas |
| --- | --- |
| ![Cartão de múltipla escolha em uma coluna](/screenshots/mc-feedback-green-red.png) | ![Cartão de múltipla escolha em duas colunas](/screenshots/mc-layout-two-columns.png) |

As seções abaixo listam as outras tags. Use no máximo uma tag válida por categoria em cada nota. Você pode combinar categorias, como `note-layout-1` e `note-label-option-upper-alpha`, e também combinar tags de configuração com tags visuais, como `note-pink-outlined`.

No Anki Desktop, selecione notas ou cartões em **Browse**, clique com o botão direito e escolha **Edit Multiple Choice settings…**. Cada controle mostra a configuração atual ao lado do padrão do tipo de nota. Escolha **Note type default** para voltar a esse padrão. Se as notas selecionadas tiverem configurações diferentes, **Keep each note’s current setting** preserva essas diferenças. Se a seleção corresponder a um único tipo de nota gerenciado pelo complemento, **Edit note type defaults…** abre as configurações padrão desse tipo.

## Sugerir layouts para as notas selecionadas

No Anki Desktop, selecione cartões ou notas em **Browse**, clique com o botão direito e escolha **Suggest layouts…**. O complemento sugere **Binary** quando há duas opções de até 12 caracteres cada e uma resposta correta. Sugere **2 columns** quando cada opção tem até quatro palavras e 15 caracteres, incluindo os espaços, com até 11 caracteres por palavra. Opções que combinam um número separado e texto, como datas, têm limite de nove caracteres. **1 column** é sugerido quando nenhuma disposição compacta é adequada. Binary tem prioridade quando os dois layouts compactos são adequados.

As sugestões começam desmarcadas. **Note type default** mostra o layout padrão do tipo de nota de cada linha. Aplicar uma sugestão adiciona uma tag que tem prioridade sobre esse padrão. Confira as opções e use as caixas **Apply** para marcar notas ou grupos inteiros, ou selecione os grupos com os botões acima da lista. Clique em **Apply suggestions** para confirmar. **Option size** mostra o tamanho sugerido. Notas que já usam duas colunas podem receber apenas uma sugestão de tamanho. As tags de layout e tamanho existentes são respeitadas. Notas no modo Recall podem receber uma tag de layout, que entra em vigor quando elas voltam ao modo MCQs. Para adicionar Binary a um tipo de nota antigo, use **Upgrade note…**.

## Revisar com atalhos de teclado

No Anki para computador ou na demonstração web, segure **Alt** (**Option ⌥** no Mac) na frente do cartão para ver o número de cada opção. Mantendo a tecla pressionada, use **1 a 9** para selecionar pela posição ou **0** para a décima opção. Os números seguem a ordem visível mesmo quando as opções são embaralhadas. Se houver várias respostas corretas, pressione o mesmo atalho para desmarcar uma opção.

Solte **Alt** ou **Option** para ocultar os números. No Anki para computador, você pode então usar os atalhos habituais para mostrar a resposta e avaliar o cartão.

![Cartão de múltipla escolha em duas colunas com os atalhos de 1 a 4 visíveis](/screenshots/mc-keyboard-shortcuts.jpg)

## Tags disponíveis

Use no máximo uma tag válida de cada categoria por nota.

### Modo de estudo (Study mode)

| Tag | Descrição |
| --- | --- |
| `note-recall-mode-1` | Usa a revisão normal de múltipla escolha (padrão). |
| `note-recall-mode-2` | Oculta as opções na frente e revela as respostas corretas no verso. |

Study mode permite escolher **MCQs** ou **Recall**. Recall ajuda a tentar lembrar a resposta antes de revelá-la. O verso também mostra **Explanation** e **Source** quando preenchidos. Escolha **Study mode → Recall** em **Note settings…** para defini-lo como padrão do tipo de nota. Para uma nota individual, escolha **Note type default**, **MCQs** ou **Recall** em **Edit Multiple Choice settings…**. No Browse, selecione notas ou cartões de múltipla escolha, clique com o botão direito e escolha **Study mode → MCQs**, **Recall** ou **Reset to note type default** para alterar a seleção em lote. Na lista de baralhos, abra o menu de opções de um baralho para aplicar as mesmas ações às notas compatíveis dele e dos subbaralhos. O Anki pede confirmação com a quantidade de notas afetadas. Os dois menus ignoram outros tipos de nota, contam uma só vez as notas com vários cartões e são compatíveis com **Desfazer** do Anki. Para tipos de nota existentes, use **Upgrade note…** para atualizar os modelos e o CSS.

### Limite e contador de seleções

| Tag | Descrição |
| --- | --- |
| `note-limit-selections-1` | Permite selecionar qualquer quantidade de opções (padrão). |
| `note-limit-selections-2` | Desabilita as opções não marcadas ao atingir a quantidade de respostas corretas. Desmarque uma opção para habilitar as demais. |
| `note-show-selection-count-1` | Oculta o contador de seleções (padrão). |
| `note-show-selection-count-2` | Mostra um contador como `(0/2)` no fim da pergunta e o atualiza conforme as seleções mudam. |

Configure **Limit selections** e **Show selection count** separadamente em **Note settings…**. Os dois controles se aplicam apenas à frente dos cartões de múltipla escolha com mais de uma resposta correta. Com apenas o contador ativo, é possível ver `(3/2)`.

### Embaralhamento

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-shuffle-options-1` | Mantém a ordem original das opções. | <ol class="shuffle-preview" role="list"><li>A</li><li>B</li><li>C</li><li>D</li></ol> |
| `note-shuffle-options-2` | Embaralha as opções a cada apresentação. Se o cartão se repetir logo em seguida, evita a ordem anterior. O verso usa a mesma ordem que a frente. | <ol class="shuffle-preview" role="list"><li>C</li><li>D</li><li>B</li><li>A</li></ol> |

### Layout das opções

| Tag | Descrição | Resultado |
| --- | --- | --- |
| `note-layout-1` | Exibe as opções em uma coluna. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Exibe as opções em duas colunas. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-3` | Mostra ✓ e ✕ lado a lado. | <span class="feedback-preview feedback-preview-layout-2 feedback-preview-binary" aria-hidden="true"><i>✓</i><i data-correct>✕</i></span> |

O layout **Binary** (`note-layout-3`) se aplica a cartões com exatamente duas opções e uma resposta correta. Preencha Option A com a resposta afirmativa (Verdadeiro ou Sim) e Option B com a negativa (Falso ou Não). As opções mantêm essa ordem mesmo quando o embaralhamento está ativo. O texto de cada opção serve como rótulo acessível e a paleta de feedback indica o resultado. Os demais cartões usam uma coluna. Com Recall ativo, a frente oculta os dois botões e o verso mostra o texto da resposta correta.

### Tamanho das opções

Nos cartões de duas colunas, essas tags ampliam as opções na frente e no verso.

- `note-option-size-1` · Padrão
- `note-option-size-2` · Extra grande (+35%). Decimais e horários. Também opções de até quatro letras, porcentagens, frações e valores monetários quando excedem os limites de XXL.
- `note-option-size-3` · XXL (+50%). Inteiros de até três dígitos, números de quatro dígitos como anos, opções de até três letras, porcentagens de até quatro caracteres sem contar o espaço antes de `%` (`0,8%`, `12%`), frações de até três caracteres (`1/2`, `¾`) ou valores monetários inteiros de até dois dígitos (`£5`, `£12`).

Cada opção pode ter até seis caracteres, incluindo espaços. Decimais, porcentagens e valores monetários aceitam vírgula ou ponto. Todos os valores da nota usam o mesmo símbolo antes ou depois do número (`£12.50`, `12,50€`). A sugestão aceita frações com barra ou em um só caractere (`1/2`, `¾`) e horários de 24 horas com minutos (`9:30`, `14:45`).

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

![Opções de múltipla escolha com rótulos de letras](/screenshots/mc-labels-letters.jpg)

### Feedback das respostas

Cada prévia exibe quatro opções. **A** e **B** são corretas, e **C** e **D** são incorretas. Você marcou **A** e **C**. Círculos preenchidos representam opções marcadas, e círculos vazios representam opções sem marcação.

![Feedback verde para a resposta correta e vermelho para a incorreta](/screenshots/mc-feedback-green-red.png)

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

### Vibração da resposta

| Tag | Descrição |
| --- | --- |
| `note-vibration-feedback-1` | Desativa a vibração (padrão). |
| `note-vibration-feedback-2` | Vibra ao revelar o verso de um cartão respondido, se o dispositivo for compatível. | <FeedbackVibrationPreview correct-label="Testar acerto" incorrect-label="Testar erro" unsupported-label="Vibração indisponível neste navegador ou app" /> |

A vibração segue o ritmo das duas notas, com o mesmo intervalo de 105 ms e as mesmas durações de 70 e 175 ms. Uma resposta correta produz um pulso curto e depois um longo; uma resposta incorreta ou parcial produz um longo e depois um curto.

::: warning Compatibilidade com iPhone e iPad
O Safari no iOS, inclusive a visualização web usada pelo AnkiMobile, não oferece `navigator.vibrate()`, então essa configuração não funciona no iPhone ou iPad. Outros clientes sem API de vibração também a ignoram.
:::

Tags terminadas em `-1` selecionam explicitamente o primeiro comportamento para recordação ativa, embaralhamento, layout, feedback, símbolos, som e vibração. Por exemplo, `note-layout-1` força uma coluna em um tipo de nota com padrão de duas colunas. As tags de rótulo usam nomes descritivos.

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
| `recallMode` | `false` | `false` mostra as opções e `true` ativa o Recall. |
| `shuffleOptions` | `false` | `true` embaralha as opções e `false` mantém a ordem da lista. |
| `limitSelections` | `false` | `true` limita as seleções à quantidade de respostas corretas. |
| `showSelectionCount` | `false` | `true` exibe o contador de seleções. |
| `optionLabels` | `"none"` | Use o sufixo de uma tag `note-label-option-…`, como `"upper-alpha"` para letras ou `"decimal"` para números. |
| `optionLayout` | `1` | `1` para uma coluna, `2` para duas colunas ou `3` para Binary. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2` ou `3` (ou `"correct-and-errors"`, `"all"` ou `"mistakes"`), de acordo com as tags de feedback 1, 2 e 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2` ou `3` (ou `"green-red"`, `"blue-orange"` ou `"monochrome"`), de acordo com a paleta. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"` ou `"emoji"`. O valor booleano antigo `showFeedbackSymbols` ainda funciona em modelos existentes. |
| `soundFeedback` | `0` | `0` (desativado) ou `1` (ativado). |
| `vibrationFeedback` | `0` | `0` (desativado) ou `1` (ativado, quando compatível). |

Ao copiar o modelo da frente, a demonstração preenche esse objeto a partir do painel **Configurações de múltipla escolha**. Cada tag válida substitui individualmente o padrão da configuração correspondente.

O som usa a API Web Audio e toca uma vez ao mostrar o verso se houver alguma opção marcada. A vibração segue o mesmo ritmo de dois pulsos, com intervalo de 105 ms e durações de 70 e 175 ms. Ela ocorre uma vez nas mesmas condições, quando o dispositivo for compatível. A seleção precisa coincidir exatamente com as respostas corretas. Uma correspondência parcial conta como erro e, sem seleção, o cartão fica em silêncio e não vibra. Se o cliente bloquear o áudio ou a vibração, a revisão pode continuar.

Nos nossos testes com AnkiMobile, o som só foi confirmado com o interruptor de silêncio do iPhone desligado. **Autoplay in Silent Mode** e **Always Duck Background** podem não se aplicar a sons Web Audio; ativá-los não fez o som tocar nos nossos testes. Consulte as [preferências do AnkiMobile](https://docs.ankimobile.net/preferences.html).

Quando um valor estiver ausente ou for incompatível, o cartão usará o padrão da tabela para esse ajuste. Por exemplo, `"optionLayout": 4` volta para uma coluna. Se houver erro de sintaxe no JSON, todos os padrões da tabela serão usados. As tags válidas continuam tendo prioridade.

Escreva as tags exatamente como mostrado acima. Valores incompatíveis como `note-layout-4` e `note-answer-feedback-234523` são ignorados. Se uma nota tiver várias tags válidas para o mesmo ajuste, será usado o padrão do tipo de nota. A ordem das tags não afeta o resultado, e tags válidas de outras categorias continuam funcionando.

Os cartões reservam os prefixos `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-`, `note-sound-feedback-`, `note-limit-selections-`, `note-show-selection-count-`, `note-vibration-feedback-` e `note-recall-mode-`. O modelo exclui essas tags das classes CSS mesmo quando o valor está incorreto. Você pode combiná-las com tags de estilo como `note-pink-outlined` e `note-centered` e usar o prefixo opcional `Material::`.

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

## Usar a demonstração web sem o complemento

A [demonstração de múltipla escolha](/pt/demos/multiple-choice) permite escolher as configurações padrão e copiar modelos independentes e a folha de estilos para o Anki. Os cartões copiados funcionam sem o complemento e continuam aceitando configurações por nota com tags.

## Campos de múltipla escolha

As tags substituem os campos antigos `Shuffle Options` e `Option Layout`. O conteúdo usa os campos abaixo.

- `Question`
- `Header` (opcional).
- `Option A` e `Option B` (obrigatórios), com opções adicionais até `Option J`.
- `Correct Answers` (necessário para corrigir as respostas).
- `Explanation` e `Source` (opcionais).

Use **Header** para exibir uma linha centralizada acima da pergunta, como **History of the UK** ou **Test 1 · 4/24**. Deixe o campo vazio para manter o espaçamento original. O cabeçalho aparece nos dois lados, inclusive no modo Recall. Ative **Header**, **Explanation** e **Source** individualmente em **Optional fields** ao criar o tipo ou depois em **Settings…**. Esses campos começam desativados nos tipos novos e as atualizações dos modelos preservam os campos já ativados. Se você copiar os modelos manualmente, crie o campo `Header` antes de colar o modelo da frente.

Em **Correct Answers**, informe letras (`A C` ou `A,C`) ou números das opções (`1 3`), separados por espaços, vírgulas ou ambos. O número 1 corresponde a Option A. Ao embaralhar as opções, a correspondência com os campos originais é mantida mesmo que campos opcionais estejam vazios.
