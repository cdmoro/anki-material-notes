# Cartões de múltipla escolha

O tipo de nota de múltipla escolha aceita perguntas com uma ou várias respostas corretas e usa os estilos do Material Notes. Ele inclui campos para a pergunta, de 2 a 10 opções, e as respostas corretas. Os campos opcionais incluem uma explicação, uma fonte e um cabeçalho (**Header**) centralizado acima da pergunta. Escolha uma paleta de cor ou de país e um acabamento base, preenchido, contornado ou com faixa. Veja como o cartão fica no modo claro ou escuro.

Escolha a aparência **Anki** para usar o tema nativo. Ele mantém os botões de opção e as caixas de seleção do Anki, centraliza a pergunta e o retorno, usa um separador de largura total e limita o conteúdo das respostas a 500 px. Você também pode embaralhar as opções, usar rótulos e escolher cores, símbolos e uma ou duas colunas.

## Como o cartão funciona

O Anki mostra botões de opção quando há uma única resposta correta e caixas de seleção quando há várias. As opções que você marcou continuam visíveis no verso. O modo de feedback determina quais acertos, omissões e erros são destacados.

As opções de resposta podem conter imagens. Este exemplo mostra quatro placas de trânsito em duas colunas.

<img src="/screenshots/mc-image-options.png" alt="Cartão em modo escuro que pergunta qual placa indica uma patrulha escolar, com quatro placas em duas colunas" width="444" />

## Modo de recordação ativa

Tente lembrar a resposta antes de virar o cartão. A frente mostra a pergunta e seu cabeçalho opcional. O verso revela as respostas corretas e exibe a explicação e a fonte quando preenchidas. Use `Material::note-recall-mode-2` para ativar o modo em uma nota ou `Material::note-recall-mode-1` para a revisão normal.

Na [demonstração interativa](./demos/multiple-choice), abra **Configurações de múltipla escolha** e selecione **Recordação** em **Modo**.

## Layout binário e controles de seleção

Use **Binary** em perguntas de verdadeiro ou falso e de sim ou não. Coloque Verdadeiro ou Sim na opção A e Falso ou Não na opção B.

![Layout binário para uma pergunta de verdadeiro ou falso](/screenshots/mc-layout-binary.png)

Em perguntas com várias respostas corretas, você pode exibir um contador como `(1/2)`, limitar o número de seleções ou ativar os dois controles. Configure-os nos padrões do tipo de nota ou por nota.

![Contador com duas opções selecionadas e duas desativadas](/screenshots/mc-selection-count-limit.png)

## Adicionar mais opções de resposta

**Um mesmo tipo de nota pode ter perguntas com diferentes números de opções.** Preencha sempre **Option A** e **Option B**. Deixe em branco os campos de opção que não usar. O Anki só mostra um bloco condicional como <code v-pre>{{#Option E}}…{{/Option E}}</code> quando o campo tem conteúdo. Uma nota com duas opções mostra duas linhas mesmo que seu tipo de nota tenha dez campos de opção.

**Pelo complemento**, abra **Ferramentas → Material Notes…**, selecione o tipo de nota e clique em **Edit settings…**. Aumente **Number of options** e salve. O complemento cria os campos e atualiza o modelo, até dez opções.

**Para adicionar uma opção manualmente**, siga estas etapas. O exemplo adiciona **Option E** a um tipo de nota com quatro opções.

1. No Anki Desktop, abra uma nota desse tipo e escolha **Campos… → Adicionar**. Dê ao campo o nome `Option E`.
2. Abra **Cartões… → Modelo da frente** e adicione o bloco abaixo após a última opção, dentro da lista `<ol>`.

   ```html
   {{#Option E}}<li data-choice="E">{{Option E}}</li>{{/Option E}}
   ```

3. Salve o modelo. Preencha **Option E** nas notas que precisam dela. Para marcá-la como correta, inclua `E` em **Correct Answers**, por exemplo `A,E`. Pré-visualize uma nota com cinco opções e outra com duas.

Repita o bloco para cada novo campo, usando uma letra diferente para cada opção e repetindo essa letra em `data-choice`. Para passar de dez opções, use as letras **K** a **Z** e indique essas respostas por letra em **Correct Answers**. As chaves numéricas aceitam apenas **1 a 10**. Identificadores após **Z** exigem alterações nos scripts da frente e do verso.

Se você adicionar opções a um tipo de nota gerenciado pelo complemento, guarde uma cópia do seu modelo personalizado. Aceitar a substituição do modelo pelo complemento pode sobrescrever as linhas adicionadas.

## Escolher os padrões

Ao criar ou editar um tipo de nota, defina estes ajustes.

- Ordem fixa ou embaralhamento das opções.
- Modo de revisão, incluindo Recall.
- Layout em uma ou duas colunas ou binário.
- Contador e limite de seleções.
- Rótulos com letras, números ou outros sistemas de numeração.
- Modo de feedback das respostas.
- Paleta verde e vermelha, azul e laranja ou monocromática.
- Símbolos opcionais ✓ e ✕ ou emojis 🥳 e 🤔.
- Som opcional ao revelar a resposta.
- Vibração opcional no mesmo ritmo do som, quando compatível com o dispositivo.

A paleta monocromática distingue acertos e erros com contornos contínuos e tracejados. Você também pode escolher azul e laranja. Todos esses ajustes podem ser alterados em uma nota individual usando tags do Anki.

Consulte a [referência de tags de múltipla escolha](./multiple-choice-settings) para ver os valores aceitos, os padrões e exemplos. Os padrões ficam no modelo e podem ser editados em **Cartões… → Modelo da frente** sem o complemento.

## Usar a demonstração web sem o complemento

A [demonstração de múltipla escolha](/pt/demos/multiple-choice) permite escolher as configurações padrão e copiar os modelos e a folha de estilos para o Anki. Os cartões copiados funcionam sem o complemento e continuam aceitando configurações por nota com tags.
