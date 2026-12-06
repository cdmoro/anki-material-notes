# Complemento Material Notes

Creá y administrá tipos de nota Basic y de opción múltiple interactiva en Anki Desktop. Podés cambiar estilos, ajustar los valores predeterminados y editar una selección desde **Browse**.

## Instalar

1. Descargá `material-notes.ankiaddon` desde [GitHub Releases](https://github.com/cdmoro/anki-material-notes/releases/latest).
2. En Anki Desktop, abrí **Herramientas → Complementos → Instalar desde archivo…** y elegí el archivo.
3. Reiniciá Anki y abrí **Herramientas → Material Notes…**.

![Ventana de Material Notes con los tipos de nota y sus mazos](/screenshots/addon-overview.png)

## Crear y configurar tipos de nota

Elegí **New… → Basic** para tarjetas de pregunta y respuesta o **New… → Multiple Choice** para preguntas interactivas. Podés configurar entre 2 y 10 campos de opciones y usar solo los que necesite cada pregunta, con un mínimo de dos.

![Diálogo para crear un tipo de nota de opción múltiple](/screenshots/addon-create.png)

En **Settings… → Multiple Choice defaults** podés cambiar la mezcla de opciones, el número de columnas, las etiquetas y el feedback. Consultá la [guía de ajustes](/es/multiple-choice-settings) para ver todos los valores disponibles.

![Pestaña de ajustes predeterminados de opción múltiple](/screenshots/addon-defaults.png)

## Aplicar estilos a notas existentes

Con **Dynamic styles (advanced)** podés usar distintos estilos en un mismo tipo de nota. Abrí **Apply style…**, elegí el tipo y aplicá la apariencia a un mazo o a todas sus notas existentes. **Current styles** muestra qué estilos se van a reemplazar. Consultá la [guía de etiquetas de estilo](/es/style-tags).

![Diálogo para aplicar estilos con un resumen de los estilos del mazo](/screenshots/addon-apply-style.png)

## Editar una selección en Browse

Hacé clic derecho sobre las notas seleccionadas y elegí **Apply Material style…** o **Edit Multiple Choice settings…**. Los ajustes actuales aparecen al lado de los valores predeterminados. Para volver al valor del tipo de nota en un ajuste, elegí **Use note type default**. Si la selección corresponde a un solo tipo administrado por el complemento, **Edit note type defaults…** abre su configuración compartida.

![Ajustes de una nota de opción múltiple y valores predeterminados de su tipo](/screenshots/addon-selected-settings.png)

## Convertir notas Basic

Seleccioná notas de un solo tipo con los campos `Front` y `Back` en **Browse** y elegí **Convert to Material Basic…**. Elegí un estilo y continuá. El complemento crea o reutiliza el tipo de destino y abre **Change Note Type** de Anki con ese destino seleccionado. Material Basic genera una tarjeta. Si las notas tienen una tarjeta invertida, revisá qué tarjeta y qué asignación de campos querés conservar antes de confirmar.

![Diálogo para convertir tres notas con tarjeta invertida al estilo Blue Outlined](/screenshots/addon-convert-basic.png)

## Actualizar un tipo de nota

Cuando haya una actualización disponible, seleccioná el tipo y pulsá **Upgrade**. **Upgrade CSS only** actualiza la hoja de estilos cuando hay una versión disponible. **Upgrade all** también puede reemplazar HTML y JavaScript personalizados. Las dos opciones conservan el contenido y las etiquetas. Después de cerrar Material Notes, podés deshacer la actualización desde el menú **Editar** de Anki.

![Confirmación con las opciones de actualizar solo el CSS o actualizar todo](/screenshots/addon-upgrade.png)

[Probar la demo de opción múltiple](/es/demos/multiple-choice)
