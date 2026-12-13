<script setup>
import CardStylingExample from '../components/CardStylingExample.vue'
</script>

# Estilos para una tarjeta básica

Empezá con el tipo de nota **Basic** del complemento, que crea los campos **Front** y **Back**. Podés crear todos los tipos de nota y las notas que necesites. Copiá las plantillas del anverso y el reverso y la hoja de estilos compartida desde la [demo de tarjeta básica](./demos/basic) o usá los archivos del repositorio.

Agregá las clases de abajo al contenido de los campos desde el editor HTML de Anki. Cada ejemplo muestra lo que va dentro de un campo y tiene un botón para copiar el código.

## Bloques de texto y encabezados

Envolvé el texto en un elemento con la clase `text-block`. Agregá `subtitle` para un encabezado breve y usá `text-sm`, `text-md`, `text-lg`, `text-xl`, `text-xxl` o `text-base` para ajustar el tamaño del texto complementario.

```html card-preview
<div class="text-block">
  <div class="subtitle">Tema</div>
  <div>Escribí el texto principal acá.</div>
  <div class="text-md">Agregá una explicación breve.</div>
</div>
```

Usá `header` para mostrar un encabezado breve en cursiva encima del texto principal. Pegá este ejemplo en el editor HTML del campo **Front** de una nota Basic. La clase funciona con cualquier tipo de nota que use los estilos compartidos de Material.

```html card-preview
<div class="header">Historia del Reino Unido</div>
<div class="text-block">¿Cuándo fue la batalla de Hastings?</div>
```

## Etiquetas compactas

Usá `pill` para etiquetas cortas, palabras relacionadas o categorías.

```html card-preview
<div class="text-block">
  <div class="subtitle">Palabras relacionadas</div>
  <span class="pill">Almuerzo</span>
  <span class="pill">Cena</span>
</div>
```

## Imágenes de portada

Agregá la imagen a la colección de Anki y usá su nombre de archivo como origen. Un contenedor `cover` muestra la imagen de borde a borde. Lo habitual es colocar esta estructura en la plantilla, alrededor del campo de imagen. También podés escribir el HTML de la imagen directamente en un campo.

```html card-preview cover
<div class="cover">{{Image}}</div>
<div class="body">
  <div class="text-block">¿Qué se ve en la imagen?</div>
</div>
```

## Distribución horizontal y vertical

Combiná `flex` con `flex-row` o `flex-col` para ubicar el audio junto a una pregunta breve o debajo de una frase más larga.

```html card-preview pair
<div class="text-block flex flex-row">
  <span>γειά σου</span>
  {{Audio}}
</div>

<div class="text-block flex flex-col">
  <span>Una frase más larga para escuchar</span>
  {{Audio}}
</div>
```

## Símbolos grandes y emojis

Las clases `symbol` y `emoji` agrandan contenido breve, como un carácter, un signo de escritura o una pista visual.

```html card-preview pair
<div class="symbol">漢字</div>
<div class="subheader">kanji</div>

<div class="emoji">🥣</div>
<div class="text-block">Desayuno</div>
```

## Dónde agregar el HTML

Para editar el contenido de un campo, abrí su editor HTML mientras agregás la nota. Para cambiar la estructura que rodea los campos, abrí **Tarjetas…** y editá la plantilla del anverso o del reverso. En la demo, la pestaña **Campos** ofrece ejemplos para copiar. **Anverso**, **Reverso** y **Estilo** contienen las plantillas y la hoja de estilos correspondientes.

Consultá la [guía de etiquetas de estilo](./style-tags) para aplicar una paleta o un acabado por nota.

<div class="home-actions"><a class="home-primary" href="/es/demos/">Abrir las demos interactivas</a></div>
