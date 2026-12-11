# Utiliser les tags de style

Choisissez une apparence pour tout un type de note ou utilisez des tags Anki pour la choisir note par note. Vous n’avez pas besoin de connaître les tags : l’extension vous indique lequel copier, puis Anki l’applique aux cartes de la note.

Les tags de style définissent la couleur et la finition. **Base** utilise la palette comme accent, **Filled** colore le fond et **Outlined** ajoute une bordure.

**Bandeau (Ribbon)** reprend la couleur de l’en-tête de Base dans une fine bande en haut de la carte, sur un fond neutre en mode clair et sombre. Les palettes de pays conservent leur bandeau aux couleurs du drapeau. Ribbon utilise la couleur de texte de la palette par défaut dans chaque mode et conserve les accents de la palette choisie. La palette par défaut propose les finitions Base, Remplie et Avec contour. Vous pouvez par exemple utiliser `Material::note-blue-ribbon`.

## Choisir comment appliquer les styles

| Application du style | Où choisir l’apparence | Portée |
| --- | --- | --- |
| **Fixed style** (par défaut) | Choisissez une palette et une finition à la création du type de note. | Toutes les notes du type ont la même apparence. |
| **Dynamic styles (advanced)** | Choisissez l’apparence dans l’extension, puis copiez le tag proposé dans le champ **Tags** de chaque note à personnaliser. | Les notes d’un même type peuvent avoir des styles différents. Toutes les cartes d’une note partagent ses tags. |

## Configurer le type de note

### Avec l’extension

1. Dans Anki sur ordinateur, ouvrez **Outils → Material Notes…**, puis sélectionnez **+**.
2. Choisissez un modèle, une palette, une finition et le centrage.
3. Cochez **Dynamic styles (advanced)**. L’extension affiche le tag correspondant à l’apparence choisie. Sélectionnez **Copy tags**.
4. Saisissez un nom ou gardez la suggestion, par exemple `Material (Basic - Tags)`, puis sélectionnez **Create**.

## Appliquer un style à une note

1. Ouvrez **Ajouter** et choisissez le nouveau type de note. Remplissez les champs comme d’habitude.
2. Dans le champ **Tags** de l’éditeur, collez le tag copié. Par exemple, `Material::note-pink-outlined` applique la palette rose avec un contour. Vous pouvez garder vos autres tags dans le même champ.
3. Sélectionnez **Ajouter**. Le tag appartient à la note et s’applique donc à toutes ses cartes.

Si vous choisissez l’apparence Base par défaut, aucun tag de style n’est nécessaire. Une note sans tag de palette utilise déjà cette apparence.

## Modifier ou supprimer un style

1. Ouvrez **Parcourir**, sélectionnez la note, puis repérez son champ **Tags** dans l’éditeur.
2. Pour changer l’apparence, remplacez le tag de style actuel par le nouveau, par exemple `Material::note-pink-outlined` par `Material::note-blue-filled`. Gardez vos tags d’organisation.
3. Pour revenir à l’apparence par défaut, supprimez le tag de style. Avec les styles dynamiques, une note sans tag de style utilise l’apparence Base par défaut. L’apparence choisie dans l’extension est une suggestion, pas un style de secours fixe.

La modification touche toutes les cartes de la note, y compris les cartes recto-verso. Pour des apparences différentes, utilisez des notes ou des modèles de carte distincts.

Pour changer le style d’une sélection, sélectionnez des notes ou des cartes dans **Browse**, faites un clic droit et choisissez **Apply Material style…**. La fenêtre indique combien de notes acceptent les tags de style Material et combien seront ignorées.

Dans Anki Desktop, ouvrez **Outils → Material Notes…** et cliquez sur **Apply style…** sous la liste des types de note. Dans **Note type**, sélectionnez un type qui utilise **Dynamic styles (advanced)**. Choisissez une apparence, puis sélectionnez toutes les notes de ce type ou uniquement celles qui ont des cartes dans un paquet. La fenêtre indique les styles actuels et le nombre de notes qui utilisent chacun. Les notes centrées sont comptées séparément. Cliquez sur **Apply style** pour remplacer les tags de style et conserver les autres.

Pour un résultat prévisible, utilisez **un seul tag de palette et de finition par note**. Plusieurs tags peuvent combiner leurs effets ; leur ordre dans Anki ne détermine pas celui qui l’emporte. Vous pouvez ajouter le tag facultatif `note-centered` à un tag de style.

## Avancé : configurer les modèles manuellement

Dans Anki sur ordinateur, ouvrez **Cartes…** pour votre type de note et collez la [feuille de style](https://github.com/cdmoro/anki-material-notes/blob/main/models/styles.css) dans **Style**. Ajoutez `{{Tags}}` aux classes de l’élément externe `.note` au recto et au verso. Si vous avez copié un modèle à style fixe depuis la démo, remplacez la classe de palette et de finition et conservez les autres classes de structure.

```html
<!-- Élément externe du recto -->
<div class="note front {{Tags}}">

<!-- Élément externe du verso -->
<div class="note back {{Tags}}">
```

Le [recto](https://github.com/cdmoro/anki-material-notes/blob/main/models/front.html) et le [verso](https://github.com/cdmoro/anki-material-notes/blob/main/models/back.html) du modèle Basic comportent déjà `{{Tags}}`. Pour fixer le style manuellement, remplacez-le par une classe comme `note-pink-outlined` sur les deux faces.

Respectez l’orthographe des tags ci-dessous. Le préfixe facultatif `Material::` regroupe ces tags sous **Material** dans Anki. `note-green-base` et `Material::note-green-base` donnent le même résultat.

Le [guide des réglages du choix multiple](./multiple-choice-settings) présente tous les tags de réglage et des exemples.

Pour en savoir plus sur les tags Anki, consultez le [manuel Anki](https://docs.ankiweb.net/editing.html#using-tags).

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
| Jaune | `note-yellow-base` | `note-yellow-filled` | `note-yellow-outlined` | `note-yellow-ribbon` | `note-yellow` |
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

Les bandeaux de pays et de motifs mesurent 8 px de haut. Les bandeaux unis mesurent 4 px. Les motifs proposent la finition Base avec un fond teinté dans l’en-tête de la question et la finition Bandeau (Ribbon) avec un fond neutre, en mode clair et sombre.

| Motif | Base | Bandeau |
| --- | --- | --- |
| Bandes de signalisation | `note-pattern-caution-base` | `note-pattern-caution-ribbon` |
| Drapeau à damier | `note-pattern-checkered-base` | `note-pattern-checkered-ribbon` |
| Couleurs olympiques | `note-pattern-olympic-base` | `note-pattern-olympic-ribbon` |
| Arc-en-ciel | `note-pattern-rainbow-base` | `note-pattern-rainbow-ribbon` |
| Roulette | `note-pattern-roulette-base` | `note-pattern-roulette-ribbon` |
| Mire de télévision | `note-pattern-tv-bars-base` | `note-pattern-tv-bars-ribbon` |

<!-- END STYLE TAG CATALOG -->
