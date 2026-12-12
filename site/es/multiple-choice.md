# Tarjetas de opción múltiple

El tipo de nota de opción múltiple admite preguntas con una o varias respuestas correctas y usa los estilos de Material Notes. Incluye campos para la pregunta, de 2 a 10 opciones, y las respuestas correctas. Los campos opcionales incluyen una explicación, una fuente y un **Header** centrado encima de la pregunta. Elegí una paleta de color o de país y un acabado básico, de relleno, de contorno o de franja. Podés previsualizar la tarjeta en modo claro u oscuro.

Elegí el tema **Anki** para usar la apariencia nativa. Mantiene los botones de opción y las casillas de Anki, centra la pregunta y la corrección, usa un separador de ancho completo y limita el contenido de las respuestas a 500 px. También podés mezclar las opciones, usar rótulos y elegir colores, símbolos y una o dos columnas.

## Cómo funciona la tarjeta

Anki muestra botones de opción cuando hay una sola respuesta correcta y casillas cuando hay varias. En el reverso se conservan tus selecciones. El modo de corrección determina qué aciertos, omisiones y errores se resaltan.

Las opciones de respuesta pueden contener imágenes. Este ejemplo muestra cuatro señales de tránsito en dos columnas.

<img src="/screenshots/mc-image-options.png" alt="Tarjeta en modo oscuro que pregunta qué señal indica un puesto de cruce escolar, con cuatro señales en dos columnas" width="444" />

## Modo de recuerdo activo

Intentá responder de memoria antes de dar vuelta la tarjeta. El frente muestra la pregunta y su encabezado opcional. El reverso revela las respuestas correctas junto con la explicación y la fuente, si están completas. Agregá `Material::note-recall-mode-2` para activarlo en una nota o `Material::note-recall-mode-1` para usar el repaso habitual.

En la [demo interactiva](./demos/multiple-choice), abrí **Ajustes de opción múltiple** y elegí **Recuerdo** en **Modo**.

## Diseño binario y controles de selección

Usá **Binary** para preguntas de verdadero o falso y de sí o no. Poné Verdadero o Sí en la opción A y Falso o No en la B.

![Diseño binario para una pregunta de verdadero o falso](/screenshots/mc-layout-binary.png)

En preguntas con varias respuestas correctas, podés mostrar un contador como `(1/2)`, limitar la cantidad de selecciones o activar ambas funciones. Configuralas en los valores predeterminados del tipo de nota o por nota.

![Contador con dos opciones seleccionadas y dos deshabilitadas](/screenshots/mc-selection-count-limit.png)

## Agregar más opciones de respuesta

**Un mismo tipo de nota puede tener preguntas con distinta cantidad de opciones.** Completá siempre **Option A** y **Option B**. Dejá vacíos los campos de opción que no uses. Anki solo muestra un bloque condicional como <code v-pre>{{#Option E}}…{{/Option E}}</code> cuando el campo tiene contenido. Así, una nota con dos opciones muestra dos filas aunque el tipo de nota tenga diez campos de opción.

**Con el complemento**, abrí **Herramientas → Material Notes…**, seleccioná el tipo de nota y elegí **Edit settings…**. Aumentá **Number of options** y guardá. El complemento agrega los campos y actualiza la plantilla, hasta diez opciones.

**Para agregar una opción a mano**, seguí estos pasos. El ejemplo agrega **Option E** a un tipo de nota con cuatro opciones.

1. En Anki Desktop, abrí una nota de ese tipo y elegí **Campos… → Añadir**. Llamá al campo `Option E`.
2. Abrí **Tarjetas… → Plantilla del anverso** y agregá este bloque después de la última opción, dentro de la lista `<ol>`.

   ```html
   {{#Option E}}<li data-choice="E">{{Option E}}</li>{{/Option E}}
   ```

3. Guardá la plantilla. Completá **Option E** en las notas que la necesiten. Para marcarla como correcta, incluí `E` en **Correct Answers**, por ejemplo `A,E`. Previsualizá una nota con cinco opciones y otra con dos.

Repetí el bloque para cada campo nuevo. Usá una letra distinta por campo y repetila en `data-choice`. Para superar las diez opciones, podés usar las letras **K** a **Z**. Indicá esas respuestas con letras en **Correct Answers**. Las claves numéricas admiten del **1 al 10** y los identificadores más allá de **Z** requieren cambios en los scripts de ambos lados.

Si ampliás un tipo de nota gestionado por el complemento, guardá una copia de tu plantilla personalizada. Si aceptás reemplazarla desde el complemento, podés perder las filas agregadas.

## Elegir los ajustes predeterminados

Al crear o editar un tipo de nota, podés configurar estos ajustes.

- Orden fijo o mezcla de las opciones.
- Modo de repaso, incluido Recall.
- Distribución en una o dos columnas o diseño binario.
- Contador y límite de selecciones.
- Rótulos con letras, números u otros sistemas de numeración.
- Modo de corrección de las respuestas.
- Paleta verde y roja, azul y naranja o monocromática.
- Símbolos opcionales ✓ y ✕ o emojis 🥳 y 🤔.
- Sonido opcional al revelar la respuesta.
- Vibración opcional con el mismo ritmo del sonido, si el dispositivo es compatible.

La paleta monocromática distingue aciertos y errores con contornos continuos y discontinuos. También podés elegir azul y naranja. Todos estos ajustes admiten etiquetas de Anki para cambiarlos en una nota individual.

Consultá la [referencia de etiquetas de opción múltiple](./multiple-choice-settings) para ver los valores admitidos, los ajustes predeterminados y ejemplos. Los ajustes se guardan en la plantilla y podés editarlos en **Tarjetas… → Plantilla del anverso** sin el complemento.

## Usar la demo web sin el complemento

La [demo de opción múltiple](/es/demos/multiple-choice) permite elegir ajustes predeterminados y copiar las plantillas y la hoja de estilos a Anki. Las tarjetas copiadas funcionan sin el complemento y siguen admitiendo ajustes por nota mediante etiquetas.
