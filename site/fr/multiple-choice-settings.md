# Réglages du choix multiple avec des tags

Configurez les cartes avec les tags Anki habituels, sans ajouter de champs aux notes. Ajoutez ou retirez les tags dans le champ **Tags**. Chaque famille accepte un tag valide par note.

| Réglage | Tags | Résultat |
| --- | --- | --- |
| Mélange | `note-shuffle-options-1`, `note-shuffle-options-2` | Conserver l’ordre ou mélanger les options. |
| Colonnes | `note-layout-1`, `note-layout-2` | Afficher une ou deux colonnes. |
| Libellés | `note-label-option-upper-alpha`, `note-label-option-decimal`, `note-label-option-none` | Lettres, nombres ou aucun libellé. |
| Numération géorgienne | `note-label-option-georgian` | ა, ბ, გ… |
| Numération arménienne | `note-label-option-armenian` | Ա, Բ, Գ… |
| Numération hébraïque | `note-label-option-hebrew` | <bdi dir="rtl">א, ב, ג…</bdi> |
| Numération japonaise | `note-label-option-japanese-informal` | 一、二、三… |
| Retour | `note-answer-feedback-1`, `-2`, `-3` | Réponses justes et erreurs, toutes les options ou bonnes réponses oubliées. |
| Palette | `note-feedback-palette-green-red`, `-blue-orange`, `-monochrome` | Couleurs des réponses. |
| Symboles | `note-feedback-symbols-1`, `-2`, `-3` | Aucun, ✓/✕ ou 🥳/🤔. |
| Son | `note-sound-feedback-1`, `-2` | Désactivé (par défaut) ou son synthétisé à l’affichage du verso. <FeedbackSoundPreview correct-label="Écouter le son de réussite" incorrect-label="Écouter le son d’erreur" /> |

Respectez l’orthographe exacte des tags. Plusieurs tags valides pour le même réglage rétablissent la valeur par défaut du type de note. Les tags d’apparence, comme `note-pink-outlined`, peuvent être combinés aux tags de configuration.

Le son est joué une fois si au moins une option est sélectionnée. La réponse est correcte uniquement si la sélection correspond exactement à toutes les bonnes réponses ; sans sélection, aucun son n’est joué. Web Audio API est utilisé et la lecture peut être bloquée par AnkiMobile, AnkiDroid ou le navigateur ; ces erreurs n’affectent pas la révision. Dans nos essais avec AnkiMobile, le son n’a été confirmé qu’avec le bouton de silencieux de l’iPhone désactivé. **Autoplay in Silent Mode** et **Always Duck Background** peuvent ne pas s’appliquer aux sons Web Audio ; leur activation n’a pas rétabli le son lors de nos essais. Consultez les [préférences d’AnkiMobile](https://docs.ankimobile.net/preferences.html).

Dans **Correct Answers**, saisissez des lettres (`A C` ou `A,C`) ou des nombres (`1 3`) ; le nombre 1 correspond à Option A. Consultez le guide des [choix multiples](/fr/multiple-choice) et les [démos](/fr/demos/).
