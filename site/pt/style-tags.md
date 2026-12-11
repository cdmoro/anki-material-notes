# Usar tags de estilo

Escolha uma aparência para todo o tipo de nota ou use tags do Anki para escolhê-la nota por nota. Não é preciso já conhecer tags: o complemento mostra qual copiar, e o Anki aplica a aparência aos cartões da nota.

As tags de estilo definem a cor e o acabamento. **Base** usa a paleta como destaque, **Filled** colore o fundo e **Outlined** adiciona uma borda.

**Faixa (Ribbon)** leva a cor do cabeçalho de Base para uma faixa fina no topo e usa um fundo neutro nos modos claro e escuro. As paletas de países mantêm a faixa da bandeira. Ribbon usa a cor do texto da paleta padrão em cada modo e mantém os destaques da paleta escolhida. A paleta padrão oferece os acabamentos Base, Preenchido e Contornado. Por exemplo, use `Material::note-blue-ribbon`.

## Escolher como aplicar os estilos

| Aplicação do estilo | Onde escolher a aparência | A que se aplica |
| --- | --- | --- |
| **Fixed style** (padrão) | Escolha uma paleta e um acabamento ao criar o tipo de nota. | Todas as notas desse tipo usam a mesma aparência. |
| **Dynamic styles (advanced)** | Escolha a aparência no complemento e copie a tag sugerida para o campo **Tags** de cada nota que quiser personalizar. | Notas do mesmo tipo podem ter aparências diferentes. Todos os cartões de uma nota compartilham suas tags. |

## Configurar o tipo de nota

### Com o complemento

1. No Anki para computador, abra **Ferramentas → Material Notes…** e selecione **+**.
2. Escolha um modelo, uma paleta, um acabamento e o alinhamento central.
3. Marque **Dynamic styles (advanced)**. O complemento mostra a tag da aparência escolhida. Selecione **Copy tags**.
4. Digite um nome ou mantenha a sugestão, como `Material (Basic - Tags)`, e selecione **Create**.

## Aplicar um estilo a uma nota

1. Abra **Adicionar** e escolha o novo tipo de nota. Preencha os campos normalmente.
2. No campo **Tags** do editor, cole a tag copiada. Por exemplo, `Material::note-pink-outlined` aplica a paleta rosa com contorno. Você pode manter suas outras tags no mesmo campo.
3. Selecione **Adicionar**. A tag pertence à nota e se aplica a todos os cartões criados a partir dela.

Se você escolher a aparência Base padrão, não será preciso adicionar uma tag de estilo. Uma nota sem tag de paleta já usa essa aparência.

## Alterar ou remover um estilo

1. Abra **Navegar**, selecione a nota e localize o campo **Tags** no editor.
2. Para mudar a aparência, substitua a tag de estilo atual pela nova, por exemplo, troque `Material::note-pink-outlined` por `Material::note-blue-filled`. Mantenha suas tags de organização.
3. Para voltar à aparência padrão, remova a tag de estilo. Com os estilos dinâmicos ativados, uma nota sem tag de estilo usa a aparência Base padrão. A aparência escolhida no complemento é uma sugestão, não um estilo fixo de reserva.

A alteração afeta todos os cartões da nota, inclusive cartões diretos e inversos. Para aparências diferentes, use notas ou modelos de cartão separados.

Para mudar o estilo de uma seleção, selecione notas ou cartões em **Browse**, clique com o botão direito e escolha **Apply Material style…**. A janela informa quantas notas aceitam tags de estilo Material e quantas serão ignoradas.

No Anki Desktop, abra **Ferramentas → Material Notes…** e clique em **Apply style…** abaixo da lista de tipos de nota. Em **Note type**, selecione um tipo que use **Dynamic styles (advanced)**. Escolha a aparência e selecione todas as notas desse tipo ou somente as que têm cartões em um baralho. A janela mostra os estilos atuais e quantas notas usam cada um. As notas centralizadas são contadas separadamente. Clique em **Apply style** para substituir as tags de estilo e preservar as demais.

Para obter um resultado previsível, use **uma tag de paleta e acabamento por nota**. Várias tags podem combinar seus efeitos; a ordem delas no Anki não decide qual prevalece. Você pode adicionar a tag opcional `note-centered` junto com uma tag de estilo.

## Avançado: configurar modelos manualmente

No Anki para computador, abra **Cartões…** para o tipo de nota e cole a [folha de estilos](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) em **Estilo**. Inclua `{{Tags}}` nas classes do elemento externo `.note` na frente e no verso. Se você copiou um modelo de estilo fixo de uma demonstração, substitua a classe da paleta e do acabamento e mantenha as demais classes estruturais.

```html
<!-- Elemento externo da frente -->
<div class="note front {{Tags}}">

<!-- Elemento externo do verso -->
<div class="note back {{Tags}}">
```

A [frente](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) e o [verso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) de Basic já incluem `{{Tags}}`. Para definir manualmente um estilo fixo, substitua-o por uma classe como `note-pink-outlined` nos dois lados.

Escreva as tags como aparecem abaixo. O prefixo opcional `Material::` agrupa as tags sob **Material** no Anki. `note-green-base` e `Material::note-green-base` dão o mesmo resultado.

O [guia de configurações de múltipla escolha](./multiple-choice-settings) contém todas as tags de configuração e exemplos.

Para saber mais sobre tags do Anki, consulte o [manual do Anki](https://docs.ankiweb.net/editing.html#using-tags).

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
| Amarelo | `note-yellow-base` | `note-yellow-filled` | `note-yellow-outlined` | `note-yellow-ribbon` | `note-yellow` |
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

As faixas de países e padrões têm 8 px de altura. As faixas de cor sólida têm 4 px. Os padrões oferecem o acabamento Base com fundo colorido no cabeçalho da pergunta e o acabamento Faixa (Ribbon) com fundo neutro nos modos claro e escuro.

| Padrão | Base | Faixa |
| --- | --- | --- |
| Faixas de precaução | `note-pattern-caution-base` | `note-pattern-caution-ribbon` |
| Bandeira quadriculada | `note-pattern-checkered-base` | `note-pattern-checkered-ribbon` |
| Cores olímpicas | `note-pattern-olympic-base` | `note-pattern-olympic-ribbon` |
| Arco-íris | `note-pattern-rainbow-base` | `note-pattern-rainbow-ribbon` |
| Roleta | `note-pattern-roulette-base` | `note-pattern-roulette-ribbon` |
| Barras de TV | `note-pattern-tv-bars-base` | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
