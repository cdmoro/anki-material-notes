# Utiliser les tags de style

Material Notes utilise les tags Anki pour définir la couleur et la finition d’une note. Un même type de note peut contenir une note rose avec contour et une note bleue avec fond coloré. **Base** utilise la palette comme accent, **Filled** colore le fond et **Outlined** ajoute une bordure.

**Bandeau (Ribbon)** reprend la couleur de l’en-tête de Base dans une fine bande en haut de la carte, sur un fond neutre en mode clair et sombre. Les palettes de pays conservent leur bandeau aux couleurs du drapeau. Ribbon utilise la couleur de texte de la palette par défaut dans chaque mode et conserve les accents de la palette choisie. La palette par défaut propose les finitions Base, Remplie et Avec contour. Vous pouvez par exemple utiliser `Material::note-blue-ribbon`.

## Choisir comment appliquer les styles

| Application du style | Où choisir l’apparence | Portée |
| --- | --- | --- |
| **Fixed style** (par défaut) | Choisissez la palette et la finition à la création du type de note. | Toutes les notes du type utilisent les mêmes réglages. Les tags restent disponibles pour les organiser. |
| **Style using tags** | Ajoutez un tag de style à chaque note. | Les notes d’un même type peuvent avoir des styles différents. Toutes les cartes d’une note partagent ses tags. |

## Configurer le type de note

### Avec l’extension

1. Dans Anki sur ordinateur, ouvrez **Outils → Material Notes… → Create note type…**.
2. Choisissez un modèle, puis sélectionnez **Style using tags** sous **Style application**.
3. Saisissez un nom ou laissez le champ vide pour utiliser la suggestion, comme `Basic - Tags`. Sélectionnez **Create**.
4. Ouvrez **Ajouter** et sélectionnez votre nouveau type de note.

### Avec des modèles installés manuellement

Dans Anki sur ordinateur, ouvrez **Cartes…** pour votre type de note et collez la [feuille de style](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) dans **Style**. Ajoutez `{{Tags}}` aux classes de l’élément externe `.note` au recto et au verso. Si vous avez copié un modèle à style fixe depuis la démo, remplacez la classe de palette et de finition et conservez les autres classes de structure.

```html
<!-- Élément externe du recto -->
<div class="note front {{Tags}}">

<!-- Élément externe du verso -->
<div class="note back {{Tags}}">
```

Le [recto](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) et le [verso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) du modèle Basic comportent déjà `{{Tags}}`. Pour fixer le style manuellement, remplacez-le par une classe comme `note-pink-outlined` sur les deux faces.

## Ajouter, modifier ou supprimer un style

1. Lors de l’ajout d’une note, collez `Material::note-pink-outlined` dans **Tags**. Conservez vos tags d’organisation, comme `language::italian`.
2. Pour changer de style, ouvrez **Parcourir**, sélectionnez la note ou l’une de ses cartes et modifiez **Tags**. Retirez `Material::note-pink-outlined` et ajoutez `note-blue-filled`. Toutes les cartes de la note adoptent le fond bleu.
3. Pour revenir à l’apparence par défaut, retirez le tag de palette. La palette par défaut et la finition Base s’appliquent.

Si le type de note utilise **Style using tags**, sélectionnez-le dans **Outils → Material Notes…**, puis choisissez **Change style…** pour remplacer le tag de style de toutes ses notes ou de celles qui ont des cartes dans un paquet. L’extension conserve les autres tags. La modification s’applique à toutes les cartes de chaque note sélectionnée, y compris dans les autres paquets.

Respectez l’orthographe des tags ci-dessous. Le préfixe facultatif `Material::` regroupe ces tags sous **Material** dans Anki. `note-green-base` et `Material::note-green-base` donnent le même résultat.

Utilisez **un seul tag de palette et de finition par note**. Si plusieurs tags s’appliquent, la cascade CSS résout chaque propriété selon l’ordre des règles dans la feuille de style et peut combiner un fond coloré et un contour. L’ordre des tags dans Anki n’a pas d’effet. Ajoutez `note-centered` ou `Material::note-centered` pour centrer le contenu. Le modèle à choix multiple exclut les tags de réglage de ses classes CSS, ce qui permet de les associer aux tags de style. Évitez d’utiliser les classes du modèle, comme `front` et `back`, comme tags d’organisation.

Le [guide des réglages du choix multiple](./multiple-choice-settings) présente tous les tags de réglage et des exemples.

Les tags de style s’appliquent à toutes les cartes de la note, y compris les cartes directes et inversées. Pour donner des apparences différentes aux cartes d’une même note, utilisez des modèles de carte avec leurs propres classes fixes. Pour en savoir plus, consultez le [manuel Anki](https://docs.ankiweb.net/editing.html#using-tags).

## Tags de palette disponibles

Les alias de Base équivalent aux tags Base correspondants. Un tiret indique qu’aucun tag n’existe pour cette combinaison. En l’absence de tag de palette, l’apparence Base par défaut s’applique. Les palettes de pays ajoutent au recto une bande inspirée du drapeau. La palette inversée utilise le noir en mode clair et le blanc en mode sombre pour l’en-tête de Base et le bandeau de Ribbon.

<!-- BEGIN STYLE TAG CATALOG -->

| Palette | Base | Remplie | Avec contour | Bandeau | Alias de Base |
| --- | --- | --- | --- | --- | --- |
| Par défaut | — | `note-base-filled` | `note-base-outlined` | — | — |
| Bleu | `note-blue-base` | `note-blue-filled` | `note-blue-outlined` | `note-blue-ribbon` | `note-blue` |
| Marron | `note-brown-base` | `note-brown-filled` | `note-brown-outlined` | `note-brown-ribbon` | `note-brown` |
| Vert | `note-green-base` | `note-green-filled` | `note-green-outlined` | `note-green-ribbon` | `note-green` |
| Indigo | `note-indigo-base` | `note-indigo-filled` | `note-indigo-outlined` | `note-indigo-ribbon` | `note-indigo` |
| Inversée | `note-inverted-base` | `note-inverted-filled` | `note-inverted-outlined` | `note-inverted-ribbon` | `note-inverted` |
| Vert citron | `note-lime-base` | `note-lime-filled` | `note-lime-outlined` | `note-lime-ribbon` | `note-lime` |
| Orange | `note-orange-base` | `note-orange-filled` | `note-orange-outlined` | `note-orange-ribbon` | `note-orange` |
| Rose | `note-pink-base` | `note-pink-filled` | `note-pink-outlined` | `note-pink-ribbon` | `note-pink` |
| Violet | `note-purple-base` | `note-purple-filled` | `note-purple-outlined` | `note-purple-ribbon` | `note-purple` |
| Rouge | `note-red-base` | `note-red-filled` | `note-red-outlined` | `note-red-ribbon` | `note-red` |
| Bleu-vert | `note-teal-base` | `note-teal-filled` | `note-teal-outlined` | `note-teal-ribbon` | `note-teal` |
| Argentine | `note-flag-argentina-base` | `note-flag-argentina-filled` | `note-flag-argentina-outlined` | `note-flag-argentina-ribbon` | `note-flag-argentina` |
| Brésil | `note-flag-brazil-base` | `note-flag-brazil-filled` | `note-flag-brazil-outlined` | `note-flag-brazil-ribbon` | `note-flag-brazil` |
| Chine | `note-flag-china-base` | `note-flag-china-filled` | `note-flag-china-outlined` | `note-flag-china-ribbon` | `note-flag-china` |
| France | `note-flag-france-base` | `note-flag-france-filled` | `note-flag-france-outlined` | `note-flag-france-ribbon` | `note-flag-france` |
| Allemagne | `note-flag-germany-base` | `note-flag-germany-filled` | `note-flag-germany-outlined` | `note-flag-germany-ribbon` | `note-flag-germany` |
| Grèce | `note-flag-greece-base` | `note-flag-greece-filled` | `note-flag-greece-outlined` | `note-flag-greece-ribbon` | `note-flag-greece` |
| Italie | `note-flag-italy-base` | `note-flag-italy-filled` | `note-flag-italy-outlined` | `note-flag-italy-ribbon` | `note-flag-italy` |
| Japon | `note-flag-japan-base` | `note-flag-japan-filled` | `note-flag-japan-outlined` | `note-flag-japan-ribbon` | `note-flag-japan` |
| Mexique | `note-flag-mexico-base` | `note-flag-mexico-filled` | `note-flag-mexico-outlined` | `note-flag-mexico-ribbon` | `note-flag-mexico` |
| Royaume-Uni | `note-flag-uk-base` | `note-flag-uk-filled` | `note-flag-uk-outlined` | `note-flag-uk-ribbon` | `note-flag-uk` |
| États-Unis | `note-flag-usa-base` | `note-flag-usa-filled` | `note-flag-usa-outlined` | `note-flag-usa-ribbon` | `note-flag-usa` |

### Motifs

Les motifs utilisent le fond et le texte neutres de la palette par défaut. Ils sont disponibles en finition Bandeau (Ribbon).

| Motif | Bandeau |
| --- | --- |
| Bandes de signalisation | `note-pattern-caution-ribbon` |
| Drapeau à damier | `note-pattern-checkered-ribbon` |
| Couleurs olympiques | `note-pattern-olympic-ribbon` |
| Arc-en-ciel | `note-pattern-rainbow-ribbon` |
| Roulette | `note-pattern-roulette-ribbon` |
| Mire de télévision | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
