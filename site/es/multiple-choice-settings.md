# Ajustes de opción múltiple

Configura las tarjetas con etiquetas de Anki, sin añadir campos a tus notas. Añade o quita estas etiquetas en el campo **Tags** de Anki. Cada familia de ajustes admite una etiqueta válida por nota.

| Ajuste | Etiquetas | Resultado |
| --- | --- | --- |
| Mezcla | `note-shuffle-options-1`, `note-shuffle-options-2` | Mantener el orden o mezclar las opciones. |
| Columnas | `note-layout-1`, `note-layout-2` | Una o dos columnas. |
| Rótulos | `note-label-option-upper-alpha`, `note-label-option-decimal`, `note-label-option-none` | Letras, números o sin rótulos. |
| Rótulos georgianos | `note-label-option-georgian` | ა, ბ, გ… |
| Rótulos armenios | `note-label-option-armenian` | Ա, Բ, Գ… |
| Rótulos hebreos | `note-label-option-hebrew` | <bdi dir="rtl">א, ב, ג…</bdi> |
| Rótulos japoneses | `note-label-option-japanese-informal` | 一、二、三… |
| Comentarios | `note-answer-feedback-1`, `-2`, `-3` | Aciertos/errores, todas las opciones o respuestas omitidas. |
| Paleta | `note-feedback-palette-green-red`, `-blue-orange`, `-monochrome` | Colores de respuesta. |
| Símbolos | `note-feedback-symbols-1`, `-2`, `-3` | Ninguno, ✓/✕ o 🥳/🤔. |
| Sonido | `note-sound-feedback-1`, `-2` | Desactivado (predeterminado) o feedback sonoro sintetizado al mostrar el reverso. <FeedbackSoundPreview correct-label="Oír acierto" incorrect-label="Oír error" /> |

Las etiquetas deben escribirse exactamente. Si hay más de una etiqueta válida para el mismo ajuste, se usan los valores predeterminados del tipo de nota. Las etiquetas de apariencia, como `note-pink-outlined`, pueden combinarse con las de configuración.

El sonido se reproduce una vez si hay alguna opción seleccionada. La respuesta solo es correcta si la selección coincide exactamente con todas las opciones correctas; sin selección no hay sonido. Usa Web Audio API y puede estar bloqueado por AnkiMobile, AnkiDroid o el navegador; esos errores no afectan la revisión. En nuestras pruebas con AnkiMobile, el tono solo se confirmó con el interruptor de silencio del iPhone apagado. **Autoplay in Silent Mode** y **Always Duck Background** podrían no aplicarse a tonos Web Audio; activarlos no hizo que sonara en nuestras pruebas. Consulta las [preferencias de AnkiMobile](https://docs.ankimobile.net/preferences.html).

En [Opción múltiple](/es/multiple-choice) encontrarás más información sobre los campos y las demos.
