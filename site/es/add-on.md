# Complemento Material Notes

Creá y administrá tipos de nota Basic y de opción múltiple interactiva en Anki Desktop. Podés cambiar estilos, ajustar los valores predeterminados y editar una selección desde **Browse**.

## Instalar

1. En Anki Desktop, abrí **Herramientas → Complementos → Obtener complementos…** e ingresá el código `960490398` de [AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Reiniciá Anki y abrí **Herramientas → Material Notes…**.

También podés descargar el archivo de las [versiones de GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest) y elegir **Instalar desde archivo…**.

![Ventana de Material Notes con los tipos de nota y sus mazos](/screenshots/addon-overview.png)

## Crear y configurar tipos de nota

Elegí **+ → Basic** para tarjetas de pregunta y respuesta o **+ → Multiple Choice** para preguntas interactivas. Podés configurar entre 2 y 10 campos de opciones y usar solo los que necesite cada pregunta, con un mínimo de dos.

En **Optional fields**, podés activar **Header** para Basic o **Header**, **Explanation** y **Source** para Multiple Choice. Estos campos vienen desactivados en los tipos nuevos. En Basic, **Header** aparece arriba de la pregunta en ambas direcciones. Para cambiar los campos más adelante, seleccioná el tipo y abrí **Settings…**. Al confirmar la eliminación de un campo se borra su contenido de todas las notas del tipo. Las actualizaciones de plantilla conservan los campos activados.

Al crear un tipo Basic, marcá **Generate reverse card** para repasar cada nota en ambas direcciones. Completá **Front** y **Back** una sola vez para generar dos tarjetas con el mismo estilo Material.

Para un tipo Material Basic existente con una sola plantilla, seleccionalo y elegí **Add reverse card…**. La confirmación indica cuántas tarjetas se generarán a partir de las notas con contenido en **Back**. Las tarjetas existentes conservan su progreso de estudio. Podés deshacer el cambio desde el menú **Editar** de Anki.

[Crear un tipo Basic reversible](/screenshots/addon-basic-reverse-create.png) · [Añadir una tarjeta inversa a un tipo existente](/screenshots/addon-basic-reverse-add.png)

![Diálogo para crear un tipo de nota de opción múltiple](/screenshots/addon-create.png)

En **Settings… → Multiple Choice defaults** podés configurar el modo de repaso, el diseño de una o dos columnas o binario, el contador y el límite de selecciones, el orden, los rótulos y la corrección. Consultá la [guía de ajustes](/es/multiple-choice-settings) para ver los valores disponibles.

![Ajustes del tipo de nota con el menú Upgrades y la pestaña de ajustes predeterminados de opción múltiple](/screenshots/addon-defaults.png)

## Aplicar estilos a notas existentes

Con **Dynamic styles (advanced)** podés usar distintos estilos en un mismo tipo de nota. Abrí **Apply style…**, elegí el tipo y aplicá la apariencia a un mazo o a todas sus notas existentes. **Current styles** muestra qué estilos se van a reemplazar. Consultá la [guía de etiquetas de estilo](/es/style-tags).

![Diálogo para aplicar estilos con un resumen de los estilos del mazo](/screenshots/addon-apply-style.png)

## Editar una selección en Browse

Hacé clic derecho sobre las notas seleccionadas y elegí **Apply Material style…** o **Edit Multiple Choice settings…**. Los ajustes actuales aparecen al lado de los valores predeterminados. Para volver al valor del tipo de nota en un ajuste, elegí **Use note type default**. Si la selección corresponde a un solo tipo administrado por el complemento, **Edit note type defaults…** abre su configuración compartida.

El menú **Recall mode → Enable, Disable** o **Reset to default** aplica el ajuste de Recall a las notas compatibles. Enable y Disable establecen una etiqueta propia de la nota; Reset la quita para que se use el valor predeterminado del tipo. Anki confirma cuántas notas se van a cambiar, cuenta cada nota una sola vez aunque tenga varias tarjetas y permite **Deshacer**.

![Ajustes de una nota de opción múltiple y valores predeterminados de su tipo](/screenshots/addon-selected-settings.png)

## Sugerir diseños para notas existentes

Seleccioná notas o tarjetas de Multiple Choice en **Explorar**, hacé clic derecho y elegí **Suggest layouts…**. Revisá los grupos sugeridos, usá los botones para seleccionar un grupo entero o marcá notas individuales en la columna **Apply**, y elegí **Apply suggestions**.

Las candidatas al diseño binario tienen dos opciones de texto breves y una respuesta correcta. Antes de aplicarlo, comprobá que ✓ para la opción A y ✕ para la B tengan sentido para la pregunta. Para dos columnas, cada opción puede tener como máximo cuatro palabras y 15 caracteres, incluidos los espacios, con un máximo de 11 caracteres por palabra. Si la opción combina un número separado y texto, como en una fecha, el límite es de nueve caracteres. El análisis incluye notas en Recall y omite las que ya tienen etiquetas de diseño.

![Layouts sugeridos con botones por grupo y el layout predeterminado de cada tipo de nota](/screenshots/addon-suggest-layouts.png)

El menú contextual también ofrece **Suggest layouts…** para analizar notas seleccionadas y proponer diseños binarios, de una o dos columnas, y tamaños de opción. **Convert to Material…** convierte notas estándar o Cloze seleccionadas y permite revisar cómo se asignan sus tarjetas a las plantillas Material.

En la lista de mazos, el menú de opciones incluye **Recall mode → Enable, Disable** o **Reset to default**. La operación abarca las notas compatibles de los submazos, ignora los otros tipos de nota y pide confirmar la cantidad afectada.

## Convertir notas existentes

En **Browse**, seleccioná notas de un mismo tipo estándar o Cloze y elegí **Convert to Material…**. Elegí un estilo y usá **Preview cards…** para revisar el frente y el reverso de cada tarjeta. Continuá al diálogo **Change Note Type** de Anki y revisá el mapeo de campos y tarjetas antes de confirmar. Las tarjetas asignadas a sus equivalentes conservan su historial de repaso.

Los tipos Basic estándar usan las plantillas de Material Basic, incluida la tarjeta invertida cuando corresponde. Los demás tipos estándar aparecen como **Custom** en **Tools → Material Notes…**. Material reconstruye cada tarjeta con el diseño Basic y coloca los campos de cada lado en el orden de la plantilla original. El reverso muestra el frente encima de los campos de respuesta. Si querés recuperar un diseño, estilo o JavaScript personalizado, agregalo desde **Cards…** en Anki. Consultá la [guía de estilos y clases de Material](/es/card-styling).

**Cloze** conserva los campos y los grupos de huecos originales. En **Preview cards…**, elegí un grupo como `c1` o `c2` para revisar el hueco y la respuesta revelada con el estilo Material.

Activá **Dynamic styles (advanced)** para aplicar la apariencia elegida mediante etiquetas. Al confirmar la conversión, estas reemplazan las etiquetas de apariencia Material que ya tengan las notas seleccionadas.

## Actualizar tipos de nota

En **Tools → Material Notes…**, seleccioná un tipo de nota y elegí **Upgrade**. Cuando haya varios tipos con actualizaciones pendientes, usá **Upgrade all…** debajo de la lista para actualizarlos juntos.

**Upgrade CSS only** actualiza las hojas de estilo que tengan una actualización disponible. Elegí **Upgrade templates and CSS** para incorporar las nuevas funciones de Multiple Choice. Esta opción puede reemplazar HTML, JavaScript y CSS personalizados. Las dos opciones conservan el contenido y las etiquetas. Después de cerrar Material Notes, podés deshacer toda la actualización desde el menú **Editar** de Anki.

En **Settings… → Upgrades**, elegí una preferencia para cada tipo de nota. **Templates and CSS** es la opción predeterminada para Basic y Multiple Choice. **CSS only** conserva las plantillas y reemplaza la hoja de estilos cuando hay una actualización de CSS. **Skip upgrades** omite el tipo en **Upgrade all…**. Todavía podés confirmar una actualización puntual con **Upgrade**.

En los tipos Custom, las actualizaciones renuevan el bloque de CSS de Material y conservan las plantillas y el resto de la hoja de estilos.

![Confirmación con las opciones de actualizar solo el CSS o actualizar todo](/screenshots/addon-upgrade.png)

[Probar la demo de opción múltiple](/es/demos/multiple-choice)
