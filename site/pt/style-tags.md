# Usar tags de estilo

O Material Notes usa tags do Anki para definir a cor e o acabamento de uma nota. Um mesmo tipo pode ter uma nota rosa contornada e outra azul preenchida. **Base** usa a paleta como destaque, **Filled** colore o fundo e **Outlined** adiciona uma borda.

**Faixa (Ribbon)** leva a cor do cabeçalho de Base para uma faixa fina no topo e usa um fundo neutro nos modos claro e escuro. As paletas de países mantêm a faixa da bandeira. Ribbon usa a cor do texto da paleta padrão em cada modo e mantém os destaques da paleta escolhida. A paleta padrão oferece os acabamentos Base, Preenchido e Contornado. Por exemplo, use `Material::note-blue-ribbon`.

## Escolher como aplicar os estilos

| Aplicação do estilo | Onde escolher a aparência | A que se aplica |
| --- | --- | --- |
| **Fixed style** (padrão) | Escolha a paleta e o acabamento ao criar o tipo de nota. | Todas as notas desse tipo usam as mesmas configurações. Você ainda pode usar tags para organizá-las. |
| **Style using tags** | Adicione uma tag de estilo a cada nota. | As notas de um mesmo tipo podem ter estilos diferentes. Os cartões de uma nota compartilham suas tags. |

## Configurar o tipo de nota

### Com o complemento

1. No Anki para computador, abra **Ferramentas → Material Notes… → Create note type…**.
2. Escolha um modelo e selecione **Style using tags** em **Style application**.
3. Digite um nome ou deixe o campo vazio para usar a sugestão, como `Basic - Tags`. Selecione **Create**.
4. Abra **Adicionar** e selecione o novo tipo de nota.

### Com modelos instalados manualmente

No Anki para computador, abra **Cartões…** para o tipo de nota e cole a [folha de estilos](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) em **Estilo**. Inclua `{{Tags}}` nas classes do elemento externo `.note` na frente e no verso. Se você copiou um modelo de estilo fixo de uma demonstração, substitua a classe da paleta e do acabamento e mantenha as demais classes estruturais.

```html
<!-- Elemento externo da frente -->
<div class="note front {{Tags}}">

<!-- Elemento externo do verso -->
<div class="note back {{Tags}}">
```

A [frente](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) e o [verso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) de Basic já incluem `{{Tags}}`. Para definir manualmente um estilo fixo, substitua-o por uma classe como `note-pink-outlined` nos dois lados.

## Adicionar, alterar ou remover um estilo

1. Ao adicionar uma nota, cole `Material::note-pink-outlined` em **Tags**. Mantenha suas tags de organização, como `language::italian`.
2. Para mudar o estilo, abra **Navegar**, selecione a nota ou um de seus cartões e edite **Tags**. Remova `Material::note-pink-outlined` e adicione `note-blue-filled`. Todos os cartões da nota passam a usar o preenchimento azul.
3. Para voltar à aparência padrão, remova a tag de paleta. A paleta padrão e o acabamento Base serão usados.

Se o tipo de nota usa **Style using tags**, selecione-o em **Ferramentas → Material Notes…** e escolha **Change style…** para substituir a tag de estilo de todas as notas desse tipo ou das que têm cartões em um baralho. O complemento mantém as demais tags. A alteração abrange todos os cartões de cada nota selecionada, inclusive em outros baralhos.

Escreva as tags como aparecem abaixo. O prefixo opcional `Material::` agrupa as tags sob **Material** no Anki. `note-green-base` e `Material::note-green-base` dão o mesmo resultado.

Use **uma única tag de paleta e acabamento por nota**. Quando mais de uma se aplica, a cascata de CSS resolve cada propriedade pela ordem das regras na folha de estilos e pode combinar preenchimento com contorno. A ordem das tags no Anki não interfere. Adicione `note-centered` ou `Material::note-centered` para centralizar o conteúdo. O modelo de múltipla escolha exclui as tags de configuração de suas classes CSS, permitindo combiná-las com as tags de estilo. Evite usar classes do modelo como `front` ou `back` para organizar notas.

O [guia de configurações de múltipla escolha](./multiple-choice-settings) contém todas as tags de configuração e exemplos.

Tags de estilo afetam todos os cartões da nota, inclusive os cartões diretos e inversos. Para dar aparências diferentes a cartões da mesma nota, use modelos de cartão com classes fixas próprias. Saiba mais no [manual do Anki](https://docs.ankiweb.net/editing.html#using-tags).

## Tags de paleta disponíveis

Os aliases de Base equivalem às tags Base correspondentes. Um traço indica que a combinação não tem tag. Sem uma tag de paleta, é usada a aparência Base padrão. Paletas de países acrescentam à frente uma faixa inspirada na bandeira. A paleta invertida usa preto no modo claro e branco no modo escuro para o cabeçalho de Base e a faixa de Ribbon.

<!-- BEGIN STYLE TAG CATALOG -->

| Paleta | Base | Preenchido | Contornado | Faixa | Alias de Base |
| --- | --- | --- | --- | --- | --- |
| Padrão | — | `note-base-filled` | `note-base-outlined` | — | — |
| Azul | `note-blue-base` | `note-blue-filled` | `note-blue-outlined` | `note-blue-ribbon` | `note-blue` |
| Marrom | `note-brown-base` | `note-brown-filled` | `note-brown-outlined` | `note-brown-ribbon` | `note-brown` |
| Verde | `note-green-base` | `note-green-filled` | `note-green-outlined` | `note-green-ribbon` | `note-green` |
| Índigo | `note-indigo-base` | `note-indigo-filled` | `note-indigo-outlined` | `note-indigo-ribbon` | `note-indigo` |
| Invertida | `note-inverted-base` | `note-inverted-filled` | `note-inverted-outlined` | `note-inverted-ribbon` | `note-inverted` |
| Verde-limão | `note-lime-base` | `note-lime-filled` | `note-lime-outlined` | `note-lime-ribbon` | `note-lime` |
| Laranja | `note-orange-base` | `note-orange-filled` | `note-orange-outlined` | `note-orange-ribbon` | `note-orange` |
| Rosa | `note-pink-base` | `note-pink-filled` | `note-pink-outlined` | `note-pink-ribbon` | `note-pink` |
| Roxo | `note-purple-base` | `note-purple-filled` | `note-purple-outlined` | `note-purple-ribbon` | `note-purple` |
| Vermelho | `note-red-base` | `note-red-filled` | `note-red-outlined` | `note-red-ribbon` | `note-red` |
| Verde-azulado | `note-teal-base` | `note-teal-filled` | `note-teal-outlined` | `note-teal-ribbon` | `note-teal` |
| Argentina | `note-flag-argentina-base` | `note-flag-argentina-filled` | `note-flag-argentina-outlined` | `note-flag-argentina-ribbon` | `note-flag-argentina` |
| Brasil | `note-flag-brazil-base` | `note-flag-brazil-filled` | `note-flag-brazil-outlined` | `note-flag-brazil-ribbon` | `note-flag-brazil` |
| China | `note-flag-china-base` | `note-flag-china-filled` | `note-flag-china-outlined` | `note-flag-china-ribbon` | `note-flag-china` |
| França | `note-flag-france-base` | `note-flag-france-filled` | `note-flag-france-outlined` | `note-flag-france-ribbon` | `note-flag-france` |
| Alemanha | `note-flag-germany-base` | `note-flag-germany-filled` | `note-flag-germany-outlined` | `note-flag-germany-ribbon` | `note-flag-germany` |
| Grécia | `note-flag-greece-base` | `note-flag-greece-filled` | `note-flag-greece-outlined` | `note-flag-greece-ribbon` | `note-flag-greece` |
| Itália | `note-flag-italy-base` | `note-flag-italy-filled` | `note-flag-italy-outlined` | `note-flag-italy-ribbon` | `note-flag-italy` |
| Japão | `note-flag-japan-base` | `note-flag-japan-filled` | `note-flag-japan-outlined` | `note-flag-japan-ribbon` | `note-flag-japan` |
| México | `note-flag-mexico-base` | `note-flag-mexico-filled` | `note-flag-mexico-outlined` | `note-flag-mexico-ribbon` | `note-flag-mexico` |
| Reino Unido | `note-flag-uk-base` | `note-flag-uk-filled` | `note-flag-uk-outlined` | `note-flag-uk-ribbon` | `note-flag-uk` |
| EUA | `note-flag-usa-base` | `note-flag-usa-filled` | `note-flag-usa-outlined` | `note-flag-usa-ribbon` | `note-flag-usa` |

### Padrões

Os padrões usam o fundo e o texto neutros da paleta padrão e estão disponíveis no acabamento Faixa (Ribbon).

| Padrão | Faixa |
| --- | --- |
| Faixas de precaução | `note-pattern-caution-ribbon` |
| Bandeira quadriculada | `note-pattern-checkered-ribbon` |
| Cores olímpicas | `note-pattern-olympic-ribbon` |
| Arco-íris | `note-pattern-rainbow-ribbon` |
| Roleta | `note-pattern-roulette-ribbon` |
| Barras de TV | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
