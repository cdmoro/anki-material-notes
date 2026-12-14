<script setup>
import CardStylingExample from '../components/CardStylingExample.vue'
</script>

# Estilo de um cartão básico

Comece pelo tipo de nota **Basic** do complemento, que cria os campos **Front** e **Back**. Crie quantos tipos de nota e notas precisar. Copie os modelos da frente e do verso e a folha de estilos compartilhada da [demonstração do cartão básico](./demos/basic) ou use os arquivos do repositório.

Adicione as classes abaixo ao conteúdo dos campos pelo editor de HTML do Anki. Cada exemplo mostra o que vai dentro de um campo e inclui um botão para copiar o código.

## Blocos de texto e títulos

Envolva o texto em um elemento com a classe `text-block`. Adicione `subtitle` para um título curto e use `text-sm`, `text-md`, `text-lg`, `text-xl`, `text-xxl` ou `text-base` para ajustar o tamanho do texto complementar.

```html card-preview
<div class="text-block">
  <div class="subtitle">Tema</div>
  <div>Escreva o texto principal aqui.</div>
  <div class="text-md">Adicione uma breve explicação.</div>
</div>
```

Use `header` para colocar um título curto em itálico acima do texto principal. Cole este exemplo no editor de HTML do campo **Front** de uma nota Basic. A classe funciona com qualquer tipo de nota que use os estilos compartilhados do Material.

```html card-preview
<div class="header">História do Reino Unido</div>
<div class="text-block">Quando ocorreu a batalha de Hastings?</div>
```

## Etiquetas compactas

Use `pill` para etiquetas curtas, palavras relacionadas ou categorias.

```html card-preview
<div class="text-block">
  <div class="subtitle">Palavras relacionadas</div>
  <span class="pill">Almoço</span>
  <span class="pill">Jantar</span>
</div>
```

## Imagens de capa

Adicione a imagem à coleção do Anki e use o nome do arquivo como origem. Um contêiner `cover` exibe a imagem de uma borda à outra. Normalmente essa estrutura fica no modelo, ao redor do campo de imagem. Você também pode inserir o HTML da imagem diretamente em um campo.

```html card-preview cover
<div class="cover">{{Image}}</div>
<div class="body">
  <div class="text-block">O que aparece na imagem?</div>
</div>
```

## Layouts horizontal e vertical

Combine `flex` com `flex-row` ou `flex-col` para colocar o áudio ao lado de uma pergunta curta ou abaixo de uma frase mais longa.

```html card-preview pair
<div class="text-block flex flex-row">
  <span>γειά σου</span>
  {{Audio}}
</div>

<div class="text-block flex flex-col">
  <span>Uma frase mais longa para ouvir</span>
  {{Audio}}
</div>
```

## Símbolos grandes e emojis

As classes `symbol` e `emoji` ampliam conteúdos curtos, como um caractere, um sinal de escrita ou uma pista visual.

```html card-preview pair
<div class="symbol">漢字</div>
<div class="subheader">kanji</div>

<div class="emoji">🥣</div>
<div class="text-block">Café da manhã</div>
```

## Onde adicionar o HTML

Para editar o conteúdo de um campo, abra seu editor de HTML ao adicionar a nota. Para mudar a estrutura ao redor dos campos, abra **Cartões…** e edite o modelo da frente ou do verso. Na demonstração, a aba **Campos** oferece exemplos para copiar. As abas **Frente**, **Verso** e **Estilo** contêm os modelos e a folha de estilos correspondentes.

Consulte o [guia de tags de estilo](./style-tags) para definir uma paleta ou um acabamento por nota.

<div class="home-actions"><a class="home-primary" href="/pt/demos/">Abrir as demonstrações interativas</a></div>
