# Usar etiquetas de estilo

Los estilos dinámicos te permiten usar un solo tipo de nota y darle una apariencia distinta a cada nota. Por ejemplo, podés usar el mismo tipo Basic para crear tarjetas rosas con contorno y azules con relleno, sin crear un tipo de nota para cada estilo. Todas las tarjetas de una nota comparten sus etiquetas y su apariencia.

No hace falta que ya sepas usar etiquetas de Anki: el complemento te muestra cuál copiar y Anki la aplica a las tarjetas de esa nota. Si querés que todas las notas del tipo se vean igual, también podés elegir un estilo fijo.

Las etiquetas de estilo definen el color y el acabado. **Base** usa la paleta como acento, **Filled** tiñe el fondo y **Outlined** agrega un borde.

**Franja (Ribbon)** lleva el color del encabezado Base a una franja fina en la parte superior y usa un fondo neutro en los modos claro y oscuro. Las paletas de países conservan la franja de la bandera. Ribbon usa el color de texto de la paleta predeterminada en cada modo y conserva los acentos de la paleta elegida. La paleta predeterminada ofrece Base, Relleno y Contorno. Por ejemplo, usá `Material::note-blue-ribbon`.

## Elegir cómo aplicar los estilos

| Aplicación del estilo | Dónde elegir la apariencia | A qué se aplica |
| --- | --- | --- |
| **Fixed style** (predeterminado) | Elegí una paleta y un acabado al crear el tipo de nota. | Todas las notas de ese tipo usan la misma apariencia. |
| **Dynamic styles (advanced)** | Elegí la apariencia en el complemento y copiá la etiqueta sugerida al campo **Etiquetas (Tags)** de cada nota que quieras personalizar. | Las notas de un mismo tipo pueden verse distintas. Todas las tarjetas de una nota comparten sus etiquetas. |

## Configurar el tipo de nota

### Con el complemento

1. En Anki de escritorio, abrí **Herramientas → Material Notes…** y seleccioná **+** encima de la lista de tipos de nota.
2. Elegí una plantilla, la paleta, el acabado y el centrado.
3. Activá **Dynamic styles (advanced)**. El complemento muestra la etiqueta correspondiente a la apariencia elegida. Seleccioná **Copy tags**.
4. Escribí un nombre o dejá el campo vacío para usar la sugerencia, por ejemplo `Material (Basic - Tags)`, y seleccioná **Create**.

## Aplicar un estilo a una nota

1. En Anki, abrí **Añadir** y seleccioná el tipo de nota nuevo. Completá los campos como siempre.
2. En el campo **Etiquetas (Tags)** del editor, pegá la etiqueta que copiaste. Por ejemplo, `Material::note-pink-outlined` aplica la paleta rosa con contorno. Podés conservar las demás etiquetas de organización en el mismo campo.
3. Seleccioná **Añadir**. La etiqueta pertenece a la nota, así que todas las tarjetas que se generen desde ella usarán ese estilo.

Si elegiste la apariencia Base predeterminada, no hace falta agregar una etiqueta de estilo. Una nota sin etiqueta de paleta ya usa esa apariencia.

## Cambiar o quitar un estilo

1. Abrí **Explorar** y seleccioná la nota. En el editor de notas, buscá el campo **Etiquetas (Tags)**.
2. Para cambiar la apariencia, quitá la etiqueta de estilo actual y agregá la nueva. Por ejemplo, reemplazá `Material::note-pink-outlined` por `Material::note-blue-filled`. Conservá las etiquetas que usás para organizarte.
3. Para volver a la apariencia predeterminada, quitá la etiqueta de estilo. Con los estilos dinámicos activados, una nota sin etiqueta de estilo usa la apariencia Base predeterminada. La apariencia elegida en el complemento es una sugerencia para copiar, no un estilo fijo de respaldo.

El cambio alcanza a todas las tarjetas de esa nota, incluso a las directas e inversas. Si querés que las tarjetas se vean distintas, usá notas o plantillas de tarjeta separadas.

Para cambiar el estilo de una selección, seleccioná notas o tarjetas en **Browse**, hacé clic derecho y elegí **Apply Material style…**. El diálogo indica cuántas notas admiten tags de estilo de Material y cuántas se omitirán.

En Anki Desktop, abrí **Herramientas → Material Notes…** y elegí **Apply style…** debajo de la lista de tipos de nota. En **Note type**, seleccioná un tipo que use **Dynamic styles (advanced)**. Elegí la apariencia y el alcance, que puede ser todas las notas de ese tipo o solo las que tienen tarjetas en un mazo. El diálogo muestra los estilos actuales y cuántas notas usan cada uno. Las notas centradas se cuentan aparte. Pulsá **Apply style** para reemplazar las etiquetas de estilo y conservar las demás.

Para que el resultado sea predecible, usá **una sola etiqueta de paleta y acabado por nota**. Si agregás más de una, CSS puede combinar sus efectos; el orden de las etiquetas en Anki no decide cuál gana. Podés sumar la etiqueta opcional `note-centered` junto con una etiqueta de estilo.

## Avanzado: configurar plantillas manualmente

En Anki de escritorio, abrí **Tarjetas…** para tu tipo de nota y pegá la [hoja de estilos](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) en **Estilo**. Incluí `{{Tags}}` entre las clases del elemento exterior `.note` del anverso y del reverso. Si copiaste una plantilla de estilo fijo desde una demo, reemplazá la clase de paleta y acabado y conservá las demás clases de la estructura.

```html
<!-- Elemento exterior del anverso -->
<div class="note front {{Tags}}">

<!-- Elemento exterior del reverso -->
<div class="note back {{Tags}}">
```

El [anverso](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) y el [reverso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) de Basic ya incluyen `{{Tags}}`. Para fijar el estilo manualmente, reemplazalo por una clase como `note-pink-outlined` en ambas caras.

Para elegir el estilo, usá la clase fija o `{{Tags}}`. Combinarlos no garantiza que una etiqueta sobrescriba la clase fija: CSS resuelve las reglas por especificidad y por el orden de la hoja de estilos, no según cuándo se agregó la etiqueta en Anki.

Escribí las etiquetas tal como aparecen abajo. El prefijo `Material::` es opcional y las agrupa bajo **Material** en Anki. `note-green-base` y `Material::note-green-base` dan el mismo resultado.

La [guía de ajustes de opción múltiple](./multiple-choice-settings) incluye todas las etiquetas de configuración y ejemplos.

Para saber más sobre las etiquetas de Anki, consultá el [manual de Anki](https://docs.ankiweb.net/editing.html#using-tags).

## Etiquetas de paleta disponibles

Los alias de Base equivalen a las etiquetas Base correspondientes. El guion indica que no existe una etiqueta para esa combinación. Si no hay una etiqueta de paleta, se aplica el estilo básico predeterminado. Las paletas de países agregan al anverso una franja inspirada en la bandera. La paleta invertida usa negro en modo claro y blanco en modo oscuro para el encabezado de Base y para la franja de Ribbon.

<!-- BEGIN STYLE TAG CATALOG -->

| Paleta | Base | Relleno | Contorno | Franja | Alias de Base |
| --- | --- | --- | --- | --- | --- |
| Predeterminada | — | `note-base-filled` | `note-base-outlined` | — | — |
| Azul | `note-blue-base` | `note-blue-filled` | `note-blue-outlined` | `note-blue-ribbon` | `note-blue` |
| Marrón | `note-brown-base` | `note-brown-filled` | `note-brown-outlined` | `note-brown-ribbon` | `note-brown` |
| Verde | `note-green-base` | `note-green-filled` | `note-green-outlined` | `note-green-ribbon` | `note-green` |
| Índigo | `note-indigo-base` | `note-indigo-filled` | `note-indigo-outlined` | `note-indigo-ribbon` | `note-indigo` |
| Invertida | `note-inverted-base` | `note-inverted-filled` | `note-inverted-outlined` | `note-inverted-ribbon` | `note-inverted` |
| Lima | `note-lime-base` | `note-lime-filled` | `note-lime-outlined` | `note-lime-ribbon` | `note-lime` |
| Naranja | `note-orange-base` | `note-orange-filled` | `note-orange-outlined` | `note-orange-ribbon` | `note-orange` |
| Rosa | `note-pink-base` | `note-pink-filled` | `note-pink-outlined` | `note-pink-ribbon` | `note-pink` |
| Morado | `note-purple-base` | `note-purple-filled` | `note-purple-outlined` | `note-purple-ribbon` | `note-purple` |
| Rojo | `note-red-base` | `note-red-filled` | `note-red-outlined` | `note-red-ribbon` | `note-red` |
| Verde azulado | `note-teal-base` | `note-teal-filled` | `note-teal-outlined` | `note-teal-ribbon` | `note-teal` |
| Amarillo | `note-yellow-base` | `note-yellow-filled` | `note-yellow-outlined` | `note-yellow-ribbon` | `note-yellow` |
| Argentina | `note-flag-argentina-base` | `note-flag-argentina-filled` | `note-flag-argentina-outlined` | `note-flag-argentina-ribbon` | `note-flag-argentina` |
| Brasil | `note-flag-brazil-base` | `note-flag-brazil-filled` | `note-flag-brazil-outlined` | `note-flag-brazil-ribbon` | `note-flag-brazil` |
| China | `note-flag-china-base` | `note-flag-china-filled` | `note-flag-china-outlined` | `note-flag-china-ribbon` | `note-flag-china` |
| Francia | `note-flag-france-base` | `note-flag-france-filled` | `note-flag-france-outlined` | `note-flag-france-ribbon` | `note-flag-france` |
| Alemania | `note-flag-germany-base` | `note-flag-germany-filled` | `note-flag-germany-outlined` | `note-flag-germany-ribbon` | `note-flag-germany` |
| Grecia | `note-flag-greece-base` | `note-flag-greece-filled` | `note-flag-greece-outlined` | `note-flag-greece-ribbon` | `note-flag-greece` |
| Italia | `note-flag-italy-base` | `note-flag-italy-filled` | `note-flag-italy-outlined` | `note-flag-italy-ribbon` | `note-flag-italy` |
| Japón | `note-flag-japan-base` | `note-flag-japan-filled` | `note-flag-japan-outlined` | `note-flag-japan-ribbon` | `note-flag-japan` |
| México | `note-flag-mexico-base` | `note-flag-mexico-filled` | `note-flag-mexico-outlined` | `note-flag-mexico-ribbon` | `note-flag-mexico` |
| Reino Unido | `note-flag-uk-base` | `note-flag-uk-filled` | `note-flag-uk-outlined` | `note-flag-uk-ribbon` | `note-flag-uk` |
| Estados Unidos | `note-flag-usa-base` | `note-flag-usa-filled` | `note-flag-usa-outlined` | `note-flag-usa-ribbon` | `note-flag-usa` |

### Patrones

Las franjas de países y patrones miden 8 px de alto. Las franjas de color sólido miden 4 px. Los patrones ofrecen Base con un fondo teñido solo en el encabezado de la pregunta y Franja (Ribbon) con un fondo neutro en los modos claro y oscuro.

| Patrón | Base | Franja |
| --- | --- | --- |
| Cinta de precaución | `note-pattern-caution-base` | `note-pattern-caution-ribbon` |
| Bandera a cuadros | `note-pattern-checkered-base` | `note-pattern-checkered-ribbon` |
| Colores olímpicos | `note-pattern-olympic-base` | `note-pattern-olympic-ribbon` |
| Arcoíris | `note-pattern-rainbow-base` | `note-pattern-rainbow-ribbon` |
| Ruleta | `note-pattern-roulette-base` | `note-pattern-roulette-ribbon` |
| Barras de TV | `note-pattern-tv-bars-base` | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
