# Ajustes de opción múltiple con etiquetas

Los ajustes por nota te permiten usar un solo tipo de opción múltiple y elegir el comportamiento que necesita cada pregunta: mezclar o mantener el orden de las opciones, usar una o dos columnas, mostrar rótulos y elegir la corrección. Por ejemplo, podés usar dos columnas normalmente y una para una pregunta larga; o mezclar casi todas las preguntas, pero mantener en orden las parejas o secuencias. No hace falta crear un tipo de nota distinto para cada combinación.

Agregá una etiqueta de configuración en el campo **Etiquetas (Tags)** de la nota. El ajuste se aplica a todas las tarjetas de esa nota; las notas sin esa etiqueta conservan el valor predeterminado del tipo. También podés cambiar el orden, los rótulos y la corrección sin agregar campos ni editar la plantilla.

**Note settings…** en el complemento define los valores predeterminados para todas las notas del tipo. Una etiqueta de configuración cambia ese comportamiento solo para la nota que la tiene. Sin esa etiqueta, la nota conserva el valor predeterminado.

Al crear o editar un tipo de nota de opción múltiple, elegí **Anki** para usar su tipografía, fondo, botones de opción y casillas nativos. El tema conserva la selección de una o varias respuestas, la mezcla, los rótulos, la explicación, la fuente, las paletas y los símbolos de corrección, y la distribución en una o dos columnas. El separador ocupa todo el ancho de la tarjeta. Las opciones y el contenido que les sigue se centran dentro de un ancho máximo de 500 px.

## Inicio rápido: cambiar la distribución de una nota

En este ejemplo, la mayoría de las preguntas usa dos columnas y una pregunta se muestra en una sola.

Primero, configurá el valor predeterminado del tipo de nota en **2 columns**, desde **Herramientas → Material Notes… → Note settings… → Option layout**.

1. En Anki, abrí **Añadir** y elegí tu tipo de nota de opción múltiple. Completá la pregunta y las respuestas como siempre.
2. En el campo **Etiquetas (Tags)** del editor, agregá `note-layout-1`.
3. Seleccioná **Añadir**. Esta pregunta usa una columna; las demás conservan las dos columnas predeterminadas del tipo.
4. Para deshacer el cambio, abrí **Explorar**, seleccioná la nota y quitá `note-layout-1` del campo **Etiquetas (Tags)**. La nota vuelve a la distribución predeterminada.

Estas capturas muestran el resultado en la tarjeta. La etiqueta se agrega en **Etiquetas (Tags)**, como explicamos arriba.

| Una columna | Dos columnas |
| --- | --- |
| ![Tarjeta de opción múltiple con una columna](/screenshots/mc-feedback-green-red.png) | ![Tarjeta de opción múltiple con dos columnas](/screenshots/mc-layout-two-columns.png) |

En las secciones siguientes están las demás etiquetas. Usá como máximo una etiqueta válida por categoría en cada nota. Podés combinar categorías, por ejemplo `note-layout-1` y `note-label-option-upper-alpha`. También podés combinar etiquetas de configuración con etiquetas visuales como `note-pink-outlined`.

En Anki Desktop, seleccioná notas o tarjetas en **Browse**, hacé clic derecho y elegí **Edit Multiple Choice settings…**. Cada control muestra el ajuste actual junto al valor predeterminado del tipo de nota. Elegí **Note type default** para volver a ese valor. Cuando las notas seleccionadas tienen ajustes distintos, **Keep each note’s current setting** conserva esas diferencias. Si la selección corresponde a un solo tipo de nota administrado por el complemento, **Edit note type defaults…** abre los ajustes predeterminados de todo el tipo.

## Sugerir distribuciones para las notas seleccionadas

En Anki Desktop, seleccioná tarjetas o notas en **Browse**, hacé clic derecho y elegí **Suggest layouts…**. El complemento sugiere **Binary** cuando hay dos opciones de texto de hasta 12 caracteres cada una y una respuesta correcta. Sugiere **2 columns** cuando cada opción tiene como máximo cuatro palabras y 15 caracteres, incluidos los espacios, con un máximo de 11 caracteres por palabra. Si la opción combina un número separado y texto, como en una fecha, el límite es de nueve caracteres. Se sugiere **1 column** cuando las opciones no encajan en los diseños compactos. Si encajan en ambos, tiene prioridad Binary.

Las sugerencias aparecen desmarcadas. **Note type default** muestra el layout predeterminado del tipo de nota de cada fila. Aplicar una sugerencia agrega una etiqueta que tiene prioridad sobre ese valor. Revisá las opciones y usá las casillas de **Apply** para marcar notas o grupos enteros, o seleccioná los grupos con los botones de arriba. Hacé clic en **Apply suggestions** para confirmar. **Option size** muestra el tamaño sugerido para las respuestas. Las notas que ya usan dos columnas pueden recibir solo una sugerencia de tamaño. Se respetan las etiquetas de layout y tamaño existentes. Las notas en modo Recall pueden recibir una etiqueta de distribución, que se aplica cuando vuelven a MCQs. Para agregar Binary a un tipo de nota anterior, usá **Upgrade note…**.

## Repasar con atajos de teclado

En Anki Desktop o en la demo web, mantené presionada **Alt** (**Opción ⌥** en Mac) en el frente de la tarjeta para ver el número de cada respuesta. Sin soltar la tecla, presioná **1–9** para seleccionar por posición o **0** para la décima opción. Los números siguen el orden visible aunque las opciones estén mezcladas. Si hay varias respuestas correctas, repetí el atajo para desmarcar una opción.

Al soltar **Alt** u **Opción**, se ocultan las insignias. En Anki Desktop, después podés usar tus atajos habituales para mostrar la respuesta y calificar la tarjeta.

![Tarjeta de opción múltiple en dos columnas con los atajos del 1 al 4 visibles](/screenshots/mc-keyboard-shortcuts.jpg)

## Etiquetas disponibles

Usá como máximo una etiqueta válida por ajuste en cada nota.

### Modo de estudio (Study mode)

| Etiqueta | Descripción |
| --- | --- |
| `note-recall-mode-1` | Usa la revisión habitual de Multiple Choice (predeterminado). |
| `note-recall-mode-2` | Oculta las opciones en el frente y revela las respuestas correctas en el reverso. |

Study mode permite elegir **MCQs** o **Recall**. Recall sirve para intentar recordar la respuesta antes de revelarla. El reverso también muestra **Explanation** y **Source** si están completos. Elegí **Study mode → Recall** en **Note settings…** para establecerlo como predeterminado del tipo de nota. Para una nota individual, elegí **Note type default**, **MCQs** o **Recall** en **Edit Multiple Choice settings…**. En Browse, seleccioná notas o tarjetas Multiple Choice, hacé clic derecho y elegí **Study mode → MCQs**, **Recall** o **Reset to note type default** para cambiar la selección en lote. En la lista de mazos, abrí el menú de opciones de un mazo para aplicar las mismas acciones a sus notas compatibles, incluidas las de sus submazos. Anki pide confirmar la cantidad de notas afectadas. Ambos menús ignoran los otros tipos de nota, cuentan una sola vez las notas con varias tarjetas y admiten **Deshacer** de Anki. Para tipos de nota existentes, usá **Upgrade note…** para actualizar las plantillas y el CSS.

### Límite y contador de selecciones

| Etiqueta | Descripción |
| --- | --- |
| `note-limit-selections-1` | Permite seleccionar cualquier cantidad de opciones (predeterminado). |
| `note-limit-selections-2` | Deshabilita las opciones sin marcar al alcanzar la cantidad de respuestas correctas. Desmarcá una para volver a habilitarlas. |
| `note-show-selection-count-1` | Oculta el contador de selecciones (predeterminado). |
| `note-show-selection-count-2` | Agrega al final de la pregunta un contador que se actualiza al seleccionar opciones, por ejemplo `(0/2)`. |

Configurá **Limit selections** y **Show selection count** por separado en **Note settings…**. Ambos se aplican solo al frente de las tarjetas de opción múltiple con más de una respuesta correcta. Si activás solo el contador, puede mostrar `(3/2)`.

### Orden de las opciones

| Etiqueta | Descripción | Resultado |
| --- | --- | --- |
| `note-shuffle-options-1` | Mantiene el orden original de las opciones. | <ol class="shuffle-preview" role="list"><li>A</li><li>B</li><li>C</li><li>D</li></ol> |
| `note-shuffle-options-2` | Mezcla el orden en cada presentación. Si la tarjeta se repite enseguida, evita el orden anterior. El reverso conserva el orden del anverso. | <ol class="shuffle-preview" role="list"><li>C</li><li>D</li><li>B</li><li>A</li></ol> |

### Distribución de opciones

| Etiqueta | Descripción | Resultado |
| --- | --- | --- |
| `note-layout-1` | Muestra las opciones en una columna. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Muestra las opciones en dos columnas. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-3` | Muestra ✓ y ✕ lado a lado. | <span class="feedback-preview feedback-preview-layout-2 feedback-preview-binary" aria-hidden="true"><i>✓</i><i data-correct>✕</i></span> |

El diseño **Binary** (`note-layout-3`) se aplica a tarjetas con exactamente dos opciones y una respuesta correcta. Cargá la respuesta afirmativa (Verdadero o Sí) en Option A y la negativa (Falso o No) en Option B. Las opciones mantienen ese orden aunque esté activada la mezcla. El texto de cada opción sirve como etiqueta accesible y la paleta de corrección indica el resultado. Las demás tarjetas usan una columna. Con Recall activado, el anverso oculta ambos botones y el reverso muestra el texto de la respuesta correcta.

### Tamaño de las opciones

En tarjetas de dos columnas, estos tags agrandan las respuestas en ambas caras.

- `note-option-size-1` · Estándar
- `note-option-size-2` · Extra grande (+35%). Decimales y horas. También opciones de hasta cuatro letras, porcentajes, fracciones e importes cuando superan los límites de XXL.
- `note-option-size-3` · XXL (+50%). Enteros de hasta tres cifras, números de cuatro cifras como los años, opciones de hasta tres letras, porcentajes de hasta cuatro caracteres sin contar el espacio antes de `%` (`0,8 %`, `12%`), fracciones de hasta tres caracteres (`1/2`, `¾`) o importes enteros de hasta dos cifras (`£5`, `£12`).

Cada opción admite hasta seis caracteres, incluidos los espacios. Los decimales, porcentajes e importes admiten coma o punto. Todos los importes de la nota deben usar el mismo símbolo, antes o después del número (`£12.50`, `12,50€`). Se aceptan fracciones con barra o en un solo carácter (`1/2`, `¾`) y horas de 24 horas con minutos (`9:30`, `14:45`).

### Rótulos de opciones

| Etiqueta | Descripción |
| --- | --- |
| `note-label-option-upper-alpha` | Letras mayúsculas (A, B, C…). |
| `note-label-option-decimal` | Números decimales (1, 2, 3…). |
| `note-label-option-arabic-indic` | Números arábigo-índicos (١، ٢، ٣…). |
| `note-label-option-lower-roman` | Números romanos en minúscula (i, ii, iii…). |
| `note-label-option-lower-greek` | Letras griegas minúsculas (α, β, γ…). |
| `note-label-option-georgian` | Números georgianos (ა, ბ, გ…). |
| `note-label-option-armenian` | Números armenios (Ա, Բ, Գ…). |
| `note-label-option-cjk-ideographic` | Números chinos tradicionales informales (一、二、三…). |
| `note-label-option-hebrew` | Números hebreos (<bdi dir="rtl">א, ב, ג…</bdi>). |
| `note-label-option-japanese-informal` | Números japoneses (一、二、三…). |
| `note-label-option-none` | Sin rótulos. |

Los tipos de nota nuevos ocultan los rótulos por defecto. Agregá `note-label-option-upper-alpha` u otra etiqueta de rótulo para mostrarlos, o cambiá **Option labels** en el complemento. Los tipos existentes conservan el valor guardado. Elegí **None** en **Edit settings…** para ocultar sus rótulos.

![Opciones de opción múltiple con rótulos de letras](/screenshots/mc-labels-letters.jpg)

### Corrección de las respuestas

Las vistas previas muestran cuatro opciones. **A** y **B** son correctas, y **C** y **D** son incorrectas. Marcaste **A** y **C**. Los círculos llenos representan las opciones marcadas y los vacíos, las que dejaste sin marcar.

![Corrección de respuestas con verde para aciertos y rojo para errores](/screenshots/mc-feedback-green-red.png)

| Etiqueta | Descripción | Resultado |
| --- | --- | --- |
| `note-answer-feedback-1` | Resalta todas las respuestas correctas en verde y los errores que marcaste en rojo. **A** queda en verde porque es correcta. Es el modo predeterminado para tipos de nota nuevos. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-2` | Resalta todas las correctas en verde y todas las incorrectas en rojo, con independencia de tu selección. | <span class="feedback-preview" data-mode="2" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-3` | Resalta las correctas que omitiste en verde y los errores que marcaste en rojo. **A** queda neutra porque la marcaste correctamente. | <span class="feedback-preview" data-mode="3" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Paleta de corrección

Las vistas previas usan el modo predeterminado y la misma selección de arriba.

| Etiqueta | Descripción | Resultado |
| --- | --- | --- |
| `note-feedback-palette-green-red` | Verde para las opciones correctas y rojo para las incorrectas. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-blue-orange` | Azul para las opciones correctas y naranja para las incorrectas. | <span class="feedback-preview" data-mode="1" data-palette="blue-orange" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-monochrome` | Contorno continuo para las opciones correctas y discontinuo para las incorrectas. | <span class="feedback-preview" data-mode="1" data-palette="monochrome" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Símbolos de corrección

| Etiqueta | Descripción |
| --- | --- |
| `note-feedback-symbols-1` | Oculta los símbolos (predeterminado). |
| `note-feedback-symbols-2` | Muestra ✓ y ✕ en las opciones resaltadas. |
| `note-feedback-symbols-3` | Muestra 🥳 en las correctas resaltadas y 🤔 en las incorrectas resaltadas. |

### Sonido de respuesta

| Etiqueta | Descripción | Ejemplo |
| --- | --- | --- |
| `note-sound-feedback-1` | Desactiva el sonido (predeterminado). | Silencio |
| `note-sound-feedback-2` | Reproduce un tono sintetizado suave al revelar una tarjeta respondida. | <FeedbackSoundPreview correct-label="Oír acierto" incorrect-label="Oír error" /> |

### Vibración de respuesta

| Etiqueta | Descripción |
| --- | --- |
| `note-vibration-feedback-1` | Desactiva la vibración (predeterminado). |
| `note-vibration-feedback-2` | Vibra al revelar una tarjeta respondida, si el dispositivo lo admite. | <FeedbackVibrationPreview correct-label="Probar acierto" incorrect-label="Probar error" unsupported-label="La vibración no está disponible en este navegador o app" /> |

La vibración usa dos pulsos con la misma pausa de 105 ms y las mismas duraciones de 70 ms y 175 ms que las notas del sonido. Un acierto usa un pulso corto y otro largo; un error o acierto parcial, uno largo y otro corto.

::: warning Compatibilidad con iPhone y iPad
Safari en iOS, incluida la vista web de AnkiMobile, no ofrece `navigator.vibrate()`, así que este ajuste no tiene efecto en iPhone o iPad. Los demás clientes sin API de vibración también lo ignoran.
:::

Las etiquetas terminadas en `-1` eligen explícitamente el primer comportamiento para Recall, el orden, la distribución, la corrección, los símbolos, el sonido y la vibración. Por ejemplo, `note-layout-1` fuerza una columna en un tipo de nota configurado con dos. Las etiquetas de rótulo usan nombres descriptivos.

## Cómo se corrigen las respuestas

El reverso mantiene visibles tus selecciones con botones de opción o casillas. El modo de corrección determina qué opciones se resaltan. La tabla usa la paleta predeterminada verde y roja.

| Opción en el reverso | Respuestas correctas y selecciones incorrectas | Todas las opciones correctas e incorrectas | Aciertos omitidos y selecciones incorrectas |
| --- | --- | --- | --- |
| Correcta y marcada | Verde | Verde | Neutra |
| Correcta sin marcar | Verde | Verde | Verde |
| Incorrecta y marcada | Rojo | Rojo | Rojo |
| Incorrecta sin marcar | Neutra | Rojo | Neutra |

Si **A** y **C** son correctas y marcás **A** y **B**, el modo predeterminado muestra **A** en verde y **B** en rojo, ambas con la casilla marcada. **C** queda en verde con la casilla vacía y **D** queda sin resaltar. Las mismas reglas se aplican a las tarjetas de respuesta única.

El complemento usa este modo para los tipos de nota nuevos, salvo que hayas guardado otra preferencia de creación. Los tipos existentes conservan el ajuste al actualizar las plantillas. Podés cambiarlo en **Edit settings…** o usar una etiqueta para una nota individual.

## Cómo funcionan las paletas y los símbolos

La paleta de corrección cambia el resaltado en los modos claro y oscuro. Funciona con los tres modos de corrección y con ambas distribuciones.

| Paleta | Opción correcta resaltada | Opción incorrecta resaltada |
| --- | --- | --- |
| **Verde y rojo** (predeterminada) | Fondo verde | Fondo rojo |
| **Azul y naranja** | Fondo azul | Fondo naranja |
| **Monocromática** | Fondo gris con contorno continuo | Fondo gris con contorno discontinuo |

El azul y el naranja pueden ser más fáciles de distinguir para personas con daltonismo rojo-verde. Los contornos de la paleta monocromática comunican el resultado en escala de grises, incluso con los símbolos desactivados. Las opciones neutras quedan sin contorno de corrección.

**Feedback symbols** usa **None** por defecto y funciona con cualquier paleta. Elegí **✓ y ✕** o los emojis **🥳 y 🤔** para marcar las opciones resaltadas. El botón de opción o la casilla sigue indicando qué seleccionaste. En una columna, el símbolo se ubica al final de la primera línea y se reserva espacio en ambas caras para mantener los saltos de línea. En dos columnas, va en la esquina superior opuesta al control de selección, con el contenido centrado.

Configurá estos valores al crear el tipo de nota o desde **Herramientas → Material Notes… → Edit settings…**. El diálogo de creación recuerda tu última selección. Para usar etiquetas de configuración en tipos gestionados antiguos, actualizá primero sus plantillas y estilos desde el complemento. Si los instalaste manualmente, copiá ambas caras y la hoja de estilos desde la demo. Los ajustes funcionan con estilo fijo o por etiquetas.

## Valores predeterminados y etiquetas no válidas

Abrí **Tarjetas… → Plantilla del anverso** para editar los ajustes del tipo de nota. El objeto JSON del principio se aplica a ambas caras. Escribí las propiedades y los valores de texto entre comillas dobles y omití la coma después de la última propiedad. También podés cambiar estos valores en **Herramientas → Material Notes… → Edit settings…**.

| Propiedad | Valor predeterminado | Valores admitidos |
| --- | --- | --- |
| `recallMode` | `false` | `false` muestra las opciones y `true` activa Recall. |
| `shuffleOptions` | `false` | `true` mezcla las opciones y `false` mantiene su orden. |
| `limitSelections` | `false` | `true` limita las selecciones a la cantidad de respuestas correctas. |
| `showSelectionCount` | `false` | `true` muestra el contador de selecciones. |
| `optionLabels` | `"none"` | Usá el sufijo de una etiqueta `note-label-option-…`, como `"upper-alpha"` para letras o `"decimal"` para números. |
| `optionLayout` | `1` | `1` para una columna, `2` para dos columnas o `3` para Binary. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2` o `3` (o `"correct-and-errors"`, `"all"` o `"mistakes"`), según las etiquetas de corrección 1, 2 y 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2` o `3` (o `"green-red"`, `"blue-orange"` o `"monochrome"`), según la paleta. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"` o `"emoji"`. Las plantillas existentes también admiten el valor booleano anterior `showFeedbackSymbols`. |
| `soundFeedback` | `0` | `0` (desactivado) o `1` (activado). |
| `vibrationFeedback` | `0` | `0` (desactivado) o `1` (activado, si es compatible). |

Cuando copiás la plantilla del anverso, la demo rellena este objeto según su panel **Ajustes de opción múltiple**. Cada etiqueta válida reemplaza por separado el valor predeterminado del ajuste correspondiente.

El sonido usa la API Web Audio y se reproduce una vez al mostrar el reverso si marcaste al menos una opción. La vibración sigue el ritmo de las dos notas y se activa una vez bajo las mismas condiciones, si el cliente la admite. La selección debe coincidir exactamente con todas las respuestas correctas. Las coincidencias parciales cuentan como error y, si no marcaste ninguna opción, la tarjeta queda en silencio. Si el cliente bloquea el audio o la vibración, podés seguir repasando.

En nuestras pruebas con AnkiMobile, el tono solo se confirmó con el interruptor de silencio del iPhone apagado. **Autoplay in Silent Mode** y **Always Duck Background** podrían no aplicarse a tonos Web Audio; activarlos no hizo que sonara en nuestras pruebas. Consulta las [preferencias de AnkiMobile](https://docs.ankimobile.net/preferences.html).

Si falta un valor o es incompatible, se usa el predeterminado de la tabla para ese ajuste. Por ejemplo, `"optionLayout": 4` vuelve a una columna. Si el objeto JSON tiene un error de sintaxis, se usan todos los valores de la tabla. Las etiquetas válidas siguen teniendo prioridad.

Escribí las etiquetas exactamente como aparecen arriba. Las etiquetas con valores no admitidos, como `note-layout-4` y `note-answer-feedback-234523`, se ignoran. Si hay varias etiquetas válidas para un mismo ajuste, se usa el valor del tipo de nota. El orden de las etiquetas no influye y los ajustes de otras familias se aplican normalmente.

Las tarjetas reservan los prefijos `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-`, `note-sound-feedback-`, `note-limit-selections-`, `note-show-selection-count-`, `note-vibration-feedback-` y `note-recall-mode-`. La plantilla excluye estas etiquetas de las clases CSS incluso si su valor es incorrecto. Podés combinarlas con etiquetas de estilo como `note-pink-outlined` y `note-centered` y agregarles el prefijo opcional `Material::`.

## Ejemplos

| Etiquetas de la nota | Resultado |
| --- | --- |
| *(sin etiquetas de configuración)* | Usa los ajustes del tipo de nota. |
| `note-shuffle-options-2 note-layout-2` | Mezcla las opciones en dos columnas. Los rótulos y la corrección siguen los ajustes del tipo de nota. |
| `note-label-option-none note-answer-feedback-3` | Oculta los rótulos y resalta los aciertos omitidos y las selecciones incorrectas. |
| `note-pink-outlined note-centered note-layout-1` | Aplica el contorno rosa, centra el contenido y muestra una columna. |
| `note-feedback-palette-blue-orange note-feedback-symbols-2` | Resalta en azul y naranja y muestra símbolos en el reverso. |
| `note-sound-feedback-2` | Reproduce el sonido sintetizado al revelar la respuesta. |
| `note-vibration-feedback-2` | Activa la vibración al revelar la respuesta, si el dispositivo lo admite. |
| `Material::note-feedback-palette-monochrome note-feedback-symbols-1` | Muestra contornos continuos y discontinuos con los símbolos ocultos. |
| `note-layout-1 note-layout-2` | Usa la distribución del tipo de nota porque hay dos etiquetas válidas para ese ajuste. |

Las etiquetas pertenecen a la nota y se aplican a todas sus tarjetas, incluidas las directas e inversas. Para configurar las tarjetas por separado, usá notas o plantillas distintas.

## Campos de opción múltiple

Las etiquetas sustituyen los antiguos campos `Shuffle Options` y `Option Layout`. El contenido usa estos campos.

- `Question`
- `Header` (opcional).
- `Option A` y `Option B` (obligatorios), con opciones adicionales hasta `Option J`.
- `Correct Answers` (necesario para corregir las respuestas).
- `Explanation` y `Source` (opcionales).

Usá **Header** para mostrar una línea centrada encima de la pregunta, por ejemplo **History of the UK** o **Test 1 · 4/24**. Dejalo vacío para conservar el espaciado original. El encabezado aparece en ambos lados, también en modo Recall. Activá **Header**, **Explanation** y **Source** por separado en **Optional fields** al crear el tipo o más adelante en **Settings…**. En los tipos nuevos estos campos vienen desactivados. Las actualizaciones de plantilla usan los campos que ya están activados. Si copiás las plantillas a mano, creá el campo `Header` antes de pegar la plantilla del frente.

En **Correct Answers**, ingresá letras (`A C` o `A,C`) o números de opción (`1 3`), separados por espacios, comas o ambos. El número 1 corresponde a Option A. Al mezclar las opciones, se conserva la correspondencia con los campos originales aunque hayas dejado campos opcionales vacíos.
