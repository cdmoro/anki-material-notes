# Usar etiquetas de estilo

Material Notes usa etiquetas de Anki para definir el color y el acabado de una nota. En un mismo tipo de nota podés tener una nota rosa con contorno y otra azul con relleno. El acabado **Base** usa la paleta como acento, **Filled** tiñe el fondo y **Outlined** agrega un borde.

**Franja (Ribbon)** lleva el color del encabezado Base a una franja fina en la parte superior y usa un fondo neutro en los modos claro y oscuro. Las paletas de países conservan la franja de la bandera. Ribbon usa el color de texto de la paleta predeterminada en cada modo y conserva los acentos de la paleta elegida. La paleta predeterminada ofrece Base, Relleno y Contorno. Por ejemplo, usá `Material::note-blue-ribbon`.

## Elegir cómo aplicar los estilos

| Aplicación del estilo | Dónde elegir la apariencia | A qué se aplica |
| --- | --- | --- |
| **Fixed style** (predeterminado) | Elegí la paleta y el acabado al crear el tipo de nota. | Todas las notas de ese tipo usan los mismos ajustes. Podés seguir usando etiquetas para organizarlas. |
| **Style using tags** | Agregá una etiqueta de estilo a cada nota. | Las notas de un mismo tipo pueden verse distintas. Todas las tarjetas de una nota comparten sus etiquetas. |

## Configurar el tipo de nota

### Con el complemento

1. En Anki de escritorio, abrí **Herramientas → Material Notes… → Create note type…**.
2. Elegí una plantilla y seleccioná **Style using tags** en **Style application**.
3. Escribí un nombre o dejá el campo vacío para usar la sugerencia, por ejemplo `Basic - Tags`. Seleccioná **Create**.
4. Abrí **Añadir** y seleccioná el tipo de nota nuevo.

### Con plantillas instaladas manualmente

En Anki de escritorio, abrí **Tarjetas…** para tu tipo de nota y pegá la [hoja de estilos](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) en **Estilo**. Incluí `{{Tags}}` entre las clases del elemento exterior `.note` del anverso y del reverso. Si copiaste una plantilla de estilo fijo desde una demo, reemplazá la clase de paleta y acabado y conservá las demás clases de la estructura.

```html
<!-- Elemento exterior del anverso -->
<div class="note front {{Tags}}">

<!-- Elemento exterior del reverso -->
<div class="note back {{Tags}}">
```

El [anverso](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) y el [reverso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) de Basic ya incluyen `{{Tags}}`. Para fijar el estilo manualmente, reemplazalo por una clase como `note-pink-outlined` en ambas caras.

## Agregar, cambiar o quitar un estilo

1. Al agregar una nota, pegá `Material::note-pink-outlined` en **Etiquetas**. Conservá las etiquetas que usás para organizarte, como `language::italian`.
2. Para cambiar el estilo, abrí **Explorar**, seleccioná la nota o una de sus tarjetas y editá **Etiquetas**. Quitá `Material::note-pink-outlined` y agregá `note-blue-filled`. Todas las tarjetas de la nota pasan a usar el relleno azul.
3. Para volver a la apariencia predeterminada, quitá la etiqueta de paleta. Se aplican la paleta y el acabado básicos.

Si el tipo de nota usa **Style using tags**, seleccionalo en **Herramientas → Material Notes…** y elegí **Change style…** para reemplazar la etiqueta de estilo en todas sus notas o en las que tienen tarjetas en un mazo. El complemento conserva las demás etiquetas. El cambio alcanza a todas las tarjetas de cada nota seleccionada, incluso a las que están en otros mazos.

Escribí las etiquetas tal como aparecen abajo. El prefijo `Material::` es opcional y las agrupa bajo **Material** en Anki. `note-green-base` y `Material::note-green-base` dan el mismo resultado.

Usá **una sola etiqueta de paleta y acabado por nota**. Si coinciden varias, la cascada de CSS resuelve cada propiedad según el orden de las reglas en la hoja de estilos y puede combinar un relleno con un contorno. El orden de las etiquetas en Anki no influye. Podés sumar `note-centered` o `Material::note-centered` para centrar el contenido. La plantilla de opción múltiple excluye de sus clases CSS las etiquetas de configuración, que se pueden combinar con las de estilo. Evitá usar clases de plantilla como `front` o `back` como etiquetas de organización.

La [guía de ajustes de opción múltiple](./multiple-choice-settings) incluye todas las etiquetas de configuración y ejemplos.

Las etiquetas de estilo afectan a todas las tarjetas de una nota, incluidas las directas e inversas. Si necesitás que se vean distintas, usá plantillas de tarjeta con clases fijas propias. Encontrá más detalles en el [manual de Anki](https://docs.ankiweb.net/editing.html#using-tags).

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

Los patrones usan el fondo y el texto neutros de la paleta predeterminada y están disponibles como Franja (Ribbon).

| Patrón | Franja |
| --- | --- |
| Cinta de precaución | `note-pattern-caution-ribbon` |
| Bandera a cuadros | `note-pattern-checkered-ribbon` |
| Colores olímpicos | `note-pattern-olympic-ribbon` |
| Arcoíris | `note-pattern-rainbow-ribbon` |
| Ruleta | `note-pattern-roulette-ribbon` |
| Barras de TV | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
