# Réglages du choix multiple avec des tags

Les réglages par note vous permettent de garder un seul type à choix multiple tout en choisissant le comportement adapté à chaque question : mélanger les options ou conserver leur ordre, afficher une ou deux colonnes, ajouter des libellés ou choisir le retour sur les réponses. Par exemple, utilisez deux colonnes en général et une seule pour une question longue ; ou mélangez la plupart des questions, mais gardez les paires et séquences dans l’ordre. Il n’est pas nécessaire de créer un type différent pour chaque combinaison.

Ajoutez un tag de réglage dans le champ **Tags** de la note. Le réglage s’applique à toutes les cartes de cette note ; celles sans tag conservent la valeur par défaut du type. Les tags permettent de modifier ces réglages sans ajouter de champs ni éditer le modèle.

**Note settings…** dans l’extension définit les valeurs par défaut pour toutes les notes du type. Un tag de réglage ne modifie que la note qui le porte. Sans ce tag, la note conserve la valeur par défaut.

Lors de la création ou de la modification d’un type de note à choix multiple, choisissez **Anki** pour utiliser la typographie, le fond, les boutons radio et les cases à cocher natifs. Ce thème conserve la sélection d’une ou plusieurs réponses, le mélange, les libellés, l’explication, la source, les palettes et symboles de retour, ainsi que la disposition sur une ou deux colonnes. Le séparateur occupe toute la largeur de la carte. Les options et le contenu qui les suit sont centrés sur 500 px au maximum.

## Démarrage rapide : changer la disposition d’une note

Cet exemple conserve deux colonnes pour la plupart des questions et affiche une seule colonne pour une question.

Commencez par régler la disposition par défaut du type sur **2 columns** dans **Outils → Material Notes… → Note settings… → Option layout**.

1. Dans Anki, ouvrez **Ajouter** et choisissez votre type de note à choix multiple. Remplissez les champs comme d’habitude.
2. Dans le champ **Tags** de l’éditeur, ajoutez `note-layout-1`.
3. Sélectionnez **Ajouter**. Cette question s’affiche sur une colonne ; les autres gardent les deux colonnes par défaut.
4. Pour annuler, ouvrez **Parcourir**, sélectionnez la note et retirez `note-layout-1` du champ **Tags**. La disposition par défaut est rétablie.

Ces captures montrent le résultat sur la carte. Le tag s’ajoute dans le champ **Tags**, comme indiqué ci-dessus.

| Une colonne | Deux colonnes |
| --- | --- |
| ![Carte à choix multiple sur une colonne](/screenshots/mc-feedback-green-red.png) | ![Carte à choix multiple sur deux colonnes](/screenshots/mc-layout-two-columns.png) |

Les sections suivantes répertorient les autres tags. Utilisez au maximum un tag valide par catégorie pour chaque note. Vous pouvez combiner plusieurs catégories, par exemple `note-layout-1` et `note-label-option-upper-alpha`, ainsi que des tags visuels comme `note-pink-outlined`.

Dans Anki Desktop, sélectionnez des notes ou des cartes dans **Browse**, faites un clic droit et choisissez **Edit Multiple Choice settings…**. Chaque réglage s’affiche à côté de la valeur par défaut du type de note. Choisissez **Note type default** pour revenir à cette valeur. Si les notes sélectionnées ont des réglages différents, **Keep each note’s current setting** conserve ces différences. Si la sélection correspond à un seul type de note géré par l’extension, **Edit note type defaults…** ouvre les réglages par défaut de ce type.

## Suggérer des dispositions pour les notes sélectionnées

Dans Anki Desktop, sélectionnez des cartes ou des notes dans **Browse**, faites un clic droit et choisissez **Suggest layouts…**. L’extension suggère **Binary** pour deux choix de 12 caractères maximum chacun et une seule bonne réponse. Elle suggère **2 columns** si chaque choix contient au plus quatre mots et 15 caractères, espaces compris, avec au plus 11 caractères par mot. Un choix qui combine un nombre isolé et du texte, comme une date, est limité à neuf caractères. **1 column** est suggéré si aucune disposition compacte ne convient. Binary est prioritaire si les deux dispositions compactes conviennent.

Les suggestions sont décochées au départ. **Note type default** affiche la disposition par défaut du type de note de chaque ligne. Appliquer une suggestion ajoute un tag prioritaire sur cette disposition. Vérifiez les choix, puis utilisez les cases **Apply** pour cocher des notes ou des groupes entiers, ou sélectionnez les groupes avec les boutons au-dessus de la liste. Cliquez sur **Apply suggestions** pour confirmer. **Option size** affiche la taille de texte suggérée. Les notes déjà en deux colonnes peuvent recevoir une suggestion de taille seule. Les tags de disposition et de taille existants sont conservés. Les notes en mode Recall peuvent recevoir un tag de disposition, qui prend effet à leur retour en mode MCQs. Pour ajouter Binary à un ancien type de note, utilisez **Upgrade note…**.

## Réviser avec les raccourcis clavier

Dans Anki sur ordinateur ou dans la démo web, maintenez **Alt** (**Option ⌥** sur Mac) au recto de la carte pour afficher le numéro de chaque option. Tout en maintenant la touche, appuyez sur **1 à 9** pour sélectionner une option selon sa position, ou sur **0** pour la dixième. Les numéros suivent l’ordre d’affichage même si les options sont mélangées. Si plusieurs réponses sont correctes, utilisez le même raccourci pour désélectionner une option.

Relâchez **Alt** ou **Option** pour masquer les numéros. Dans Anki sur ordinateur, vous pouvez ensuite utiliser vos raccourcis habituels pour afficher la réponse et évaluer la carte.

![Carte à choix multiple sur deux colonnes avec les raccourcis 1 à 4 visibles](/screenshots/mc-keyboard-shortcuts.jpg)

## Tags disponibles

Utilisez au maximum un tag valide par catégorie pour chaque note.

### Mode d’étude (Study mode)

| Tag | Description |
| --- | --- |
| `note-recall-mode-1` | Utilise la révision habituelle des QCM (par défaut). |
| `note-recall-mode-2` | Masque les options au recto et révèle les bonnes réponses au verso. |

Study mode permet de choisir **MCQs** ou **Recall**. Recall permet d’essayer de retrouver la réponse avant de l’afficher. Le verso affiche aussi **Explanation** et **Source** si ces champs sont renseignés. Choisissez **Study mode → Recall** dans **Note settings…** pour en faire le réglage par défaut du type de note. Pour une note, choisissez **Note type default**, **MCQs** ou **Recall** dans **Edit Multiple Choice settings…**. Dans Browse, sélectionnez des notes ou des cartes à choix multiple, faites un clic droit, puis choisissez **Study mode → MCQs**, **Recall** ou **Reset to note type default** pour modifier la sélection en bloc. Dans la liste des paquets, ouvrez le menu d’un paquet pour appliquer les mêmes actions aux notes compatibles de ce paquet et de ses sous-paquets. Anki demande de confirmer le nombre de notes concernées. Les deux menus ignorent les autres types de notes, ne comptent qu’une fois les notes ayant plusieurs cartes et prennent en charge **Annuler** dans Anki. Pour les types de notes existants, utilisez **Upgrade note…** pour mettre à jour les modèles et le CSS.

### Limite et compteur de sélections

| Tag | Description |
| --- | --- |
| `note-limit-selections-1` | Autorise un nombre quelconque de sélections (par défaut). |
| `note-limit-selections-2` | Désactive les options non cochées lorsque le nombre de sélections atteint celui des bonnes réponses. Décochez une option pour réactiver les autres. |
| `note-show-selection-count-1` | Masque le compteur de sélections (par défaut). |
| `note-show-selection-count-2` | Ajoute à la fin de la question un compteur comme `(0/2)` qui se met à jour à chaque sélection. |

Réglez **Limit selections** et **Show selection count** indépendamment dans **Note settings…**. Ces deux réglages s’appliquent uniquement au recto des QCM comportant plusieurs bonnes réponses. Si seul le compteur est activé, il peut afficher `(3/2)`.

### Mélange des options

| Tag | Description | Résultat |
| --- | --- | --- |
| `note-shuffle-options-1` | Conserve l’ordre d’origine des options. | <ol class="shuffle-preview" role="list"><li>A</li><li>B</li><li>C</li><li>D</li></ol> |
| `note-shuffle-options-2` | Mélange les options à chaque présentation. Si la carte revient immédiatement, l’ordre précédent est évité. Le verso reprend l’ordre du recto. | <ol class="shuffle-preview" role="list"><li>C</li><li>D</li><li>B</li><li>A</li></ol> |

### Disposition des options

| Tag | Description | Résultat |
| --- | --- | --- |
| `note-layout-1` | Affiche les options sur une colonne. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-2` | Affiche les options sur deux colonnes. | <span class="feedback-preview feedback-preview-layout-2" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-layout-3` | Affiche ✓ et ✕ côte à côte. | <span class="feedback-preview feedback-preview-layout-2 feedback-preview-binary" aria-hidden="true"><i>✓</i><i data-correct>✕</i></span> |

La disposition **Binary** (`note-layout-3`) s’applique aux cartes qui ont exactement deux options et une seule bonne réponse. Saisissez la réponse affirmative (Vrai ou Oui) dans Option A et la réponse négative (Faux ou Non) dans Option B. Les options restent dans cet ordre même lorsque le mélange est activé. Le texte de chaque option sert de libellé accessible et la palette de retour indique le résultat. Les autres cartes s’affichent sur une colonne. Lorsque Recall est activé, le recto masque les deux boutons et le verso affiche le texte de la bonne réponse.

### Taille des choix

Sur les cartes à deux colonnes, ces tags agrandissent les choix au recto et au verso.

- `note-option-size-1` · Standard
- `note-option-size-2` · Très grande (+35 %). Décimaux et heures. Aussi les choix de quatre lettres maximum, les pourcentages, les fractions et les montants qui dépassent les limites de la taille XXL.
- `note-option-size-3` · XXL (+50 %). Entiers de trois chiffres maximum, nombres à quatre chiffres comme les années, choix de trois lettres maximum, pourcentages de quatre caractères maximum sans compter l’espace avant `%` (`0,8 %`, `12 %`), fractions de trois caractères maximum (`1/2`, `¾`) ou montants entiers de deux chiffres maximum (`£5`, `£12`).

Chaque choix peut comporter jusqu’à six caractères, espaces compris. Les décimaux, pourcentages et montants acceptent la virgule ou le point. Tous les montants d’une note utilisent le même symbole, avant ou après le nombre (`£12.50`, `12,50€`). Les fractions avec une barre ou en un seul caractère (`1/2`, `¾`) et les heures au format 24 heures avec minutes (`9:30`, `14:45`) sont prises en charge.

### Libellés des options

| Tag | Description |
| --- | --- |
| `note-label-option-upper-alpha` | Lettres majuscules (A, B, C…). |
| `note-label-option-decimal` | Nombres décimaux (1, 2, 3…). |
| `note-label-option-arabic-indic` | Chiffres arabo-indiens (١، ٢، ٣…). |
| `note-label-option-lower-roman` | Chiffres romains en minuscules (i, ii, iii…). |
| `note-label-option-lower-greek` | Lettres grecques minuscules (α, β, γ…). |
| `note-label-option-georgian` | Chiffres géorgiens (ა, ბ, გ…). |
| `note-label-option-armenian` | Chiffres arméniens (Ա, Բ, Գ…). |
| `note-label-option-cjk-ideographic` | Chiffres chinois traditionnels informels (一、二、三…). |
| `note-label-option-hebrew` | Chiffres hébraïques (<bdi dir="rtl">א, ב, ג…</bdi>). |
| `note-label-option-japanese-informal` | Chiffres japonais (一、二、三…). |
| `note-label-option-none` | Aucun libellé. |

Les nouveaux types de notes masquent les libellés par défaut. Ajoutez `note-label-option-upper-alpha` ou un autre tag de libellé pour les afficher, ou modifiez **Option labels** dans l’extension. Les types existants conservent le réglage enregistré. Choisissez **None** dans **Edit settings…** pour masquer leurs libellés.

![Options à choix multiple avec des libellés alphabétiques](/screenshots/mc-labels-letters.jpg)

### Retour sur les réponses

Chaque aperçu montre quatre options. **A** et **B** sont correctes, et **C** et **D** sont incorrectes. Vous avez sélectionné **A** et **C**. Les cercles pleins indiquent les options sélectionnées et les cercles vides, les options laissées de côté.

![Retour vert pour la bonne réponse et rouge pour la réponse incorrecte](/screenshots/mc-feedback-green-red.png)

| Tag | Description | Résultat |
| --- | --- | --- |
| `note-answer-feedback-1` | Met toutes les bonnes réponses en vert et les erreurs sélectionnées en rouge. **A** est en vert, car c’est une bonne réponse. Ce mode s’applique par défaut aux nouveaux types de notes. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-2` | Met toutes les bonnes réponses en vert et toutes les mauvaises réponses en rouge, quelle que soit la sélection. | <span class="feedback-preview" data-mode="2" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-answer-feedback-3` | Met les bonnes réponses oubliées en vert et les erreurs sélectionnées en rouge. **A** reste neutre, car vous l’avez sélectionnée à juste titre. | <span class="feedback-preview" data-mode="3" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Palette de retour

Les aperçus reprennent le mode par défaut et les mêmes options et sélections que ci-dessus.

| Tag | Description | Résultat |
| --- | --- | --- |
| `note-feedback-palette-green-red` | Vert pour les bonnes réponses et rouge pour les mauvaises. | <span class="feedback-preview" data-mode="1" data-palette="green-red" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-blue-orange` | Bleu pour les bonnes réponses et orange pour les mauvaises. | <span class="feedback-preview" data-mode="1" data-palette="blue-orange" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |
| `note-feedback-palette-monochrome` | Contour continu pour les bonnes réponses et discontinu pour les mauvaises. | <span class="feedback-preview" data-mode="1" data-palette="monochrome" aria-hidden="true"><i data-selected="true"></i><i data-selected="false"></i><i data-selected="true"></i><i data-selected="false"></i></span> |

### Symboles de retour

| Tag | Description |
| --- | --- |
| `note-feedback-symbols-1` | Masque les symboles (par défaut). |
| `note-feedback-symbols-2` | Affiche ✓ et ✕ sur les options mises en évidence. |
| `note-feedback-symbols-3` | Affiche 🥳 sur les bonnes réponses mises en évidence et 🤔 sur les mauvaises mises en évidence. |

### Son de réponse

| Tag | Description | Exemple |
| --- | --- | --- |
| `note-sound-feedback-1` | Désactive le son de réponse (par défaut). | Silence |
| `note-sound-feedback-2` | Joue un bref son de synthèse à l’affichage du verso d’une carte à laquelle vous avez répondu. | <FeedbackSoundPreview correct-label="Écouter le son de réussite" incorrect-label="Écouter le son d’erreur" /> |

### Vibration de réponse

| Tag | Description |
| --- | --- |
| `note-vibration-feedback-1` | Désactive la vibration (par défaut). |
| `note-vibration-feedback-2` | Fait vibrer l’appareil à l’affichage du verso si celui-ci prend en charge cette fonction. | <FeedbackVibrationPreview correct-label="Tester la bonne réponse" incorrect-label="Tester la mauvaise réponse" unsupported-label="Vibration indisponible dans ce navigateur ou cette app" /> |

La vibration suit le rythme des deux notes, avec la même pause de 105 ms et les mêmes durées de 70 et 175 ms. Une réponse exacte produit une impulsion courte puis longue ; une réponse incorrecte ou partielle produit une impulsion longue puis courte.

::: warning Compatibilité avec iPhone et iPad
Safari sur iOS, y compris la vue web utilisée par AnkiMobile, ne fournit pas `navigator.vibrate()` : ce réglage n’a donc aucun effet sur iPhone ou iPad. Les autres clients sans API de vibration l’ignorent aussi.
:::

Les tags qui se terminent par `-1` sélectionnent explicitement le premier comportement pour le rappel, le mélange, la disposition, le retour, les symboles, le son et la vibration. Par exemple, `note-layout-1` impose une colonne à un type de note réglé sur deux colonnes. Les tags de libellé portent des noms descriptifs.

## Fonctionnement du retour sur les réponses

Vos choix restent visibles au verso grâce aux boutons radio ou aux cases à cocher. Le mode de retour détermine les options mises en évidence. Le tableau utilise la palette vert et rouge par défaut.

| Option au verso | Bonnes réponses et choix incorrects | Toutes les options correctes et incorrectes | Bonnes réponses oubliées et choix incorrects |
| --- | --- | --- | --- |
| Correcte et sélectionnée | Vert | Vert | Neutre |
| Correcte et non sélectionnée | Vert | Vert | Vert |
| Incorrecte et sélectionnée | Rouge | Rouge | Rouge |
| Incorrecte et non sélectionnée | Neutre | Rouge | Neutre |

Si **A** et **C** sont correctes et que vous sélectionnez **A** et **B**, le mode par défaut affiche **A** en vert et **B** en rouge, toutes deux cochées. **C** s’affiche en vert avec la case vide et **D** reste neutre. Les mêmes règles s’appliquent aux cartes à réponse unique.

L’extension utilise ce mode pour les nouveaux types de notes, sauf si vous avez enregistré une autre préférence de création. Les types existants conservent leur réglage lors de la mise à jour des modèles. Vous pouvez le modifier via **Edit settings…** ou le remplacer sur une note précise avec un tag.

## Fonctionnement des palettes et des symboles

La palette modifie la mise en évidence en mode clair et sombre. Elle fonctionne avec les trois modes de retour et les deux dispositions.

| Palette | Mise en évidence d’une bonne réponse | Mise en évidence d’une mauvaise réponse |
| --- | --- | --- |
| **Vert et rouge** (par défaut) | Fond vert | Fond rouge |
| **Bleu et orange** | Fond bleu | Fond orange |
| **Monochrome** | Fond gris à contour continu | Fond gris à contour discontinu |

Le bleu et l’orange peuvent être plus faciles à distinguer en cas de daltonisme rouge-vert. Les contours de la palette monochrome indiquent le résultat en niveaux de gris, même lorsque les symboles sont désactivés. Les options neutres n’ont pas de contour de retour.

**Feedback symbols** est réglé sur **None** par défaut et fonctionne avec toutes les palettes. Choisissez **✓ et ✕** ou les émojis **🥳 et 🤔** pour marquer les options mises en évidence. Le bouton radio ou la case à cocher indique toujours votre sélection. Sur une colonne, le symbole se place en fin de première ligne et les deux faces lui réservent de la place pour conserver les retours à la ligne. Sur deux colonnes, il apparaît dans le coin supérieur opposé au contrôle de sélection, avec le contenu centré.

Définissez ces réglages à la création d’un type de note ou via **Outils → Material Notes… → Edit settings…**. La fenêtre de création mémorise vos derniers choix. Pour utiliser les tags de réglage sur un ancien type géré par l’extension, mettez d’abord à jour ses modèles et sa feuille de style depuis l’extension. Si vous les avez installés manuellement, copiez les deux faces et la feuille de style depuis la démo. Les réglages fonctionnent avec un style fixe ou un style par tags.

## Réglages par défaut et tags invalides

Ouvrez **Cartes… → Modèle du recto** pour modifier les réglages du type de note. L’objet JSON placé en haut s’applique aux deux faces. Placez les noms de propriétés et les valeurs textuelles entre guillemets doubles et omettez la virgule après la dernière propriété. Vous pouvez aussi passer par **Outils → Material Notes… → Edit settings…**.

| Propriété | Valeur par défaut | Valeurs acceptées |
| --- | --- | --- |
| `recallMode` | `false` | `false` affiche les options et `true` active Recall. |
| `shuffleOptions` | `false` | `true` mélange les options et `false` conserve leur ordre. |
| `limitSelections` | `false` | `true` limite les sélections au nombre de bonnes réponses. |
| `showSelectionCount` | `false` | `true` affiche le compteur de sélections. |
| `optionLabels` | `"none"` | Utilisez le suffixe d’un tag `note-label-option-…`, par exemple `"upper-alpha"` pour les lettres ou `"decimal"` pour les chiffres. |
| `optionLayout` | `1` | `1` pour une colonne, `2` pour deux colonnes ou `3` pour Binary. |
| `answerFeedback` | `"correct-and-errors"` | `1`, `2` ou `3` (ou `"correct-and-errors"`, `"all"` ou `"mistakes"`), selon les tags de retour 1, 2 et 3. |
| `feedbackPalette` | `"green-red"` | `1`, `2` ou `3` (ou `"green-red"`, `"blue-orange"` ou `"monochrome"`), selon la palette. |
| `feedbackSymbols` | `"none"` | `"none"`, `"symbols"` ou `"emoji"`. L’ancienne valeur booléenne `showFeedbackSymbols` reste prise en charge sur les modèles existants. |
| `soundFeedback` | `0` | `0` (désactivé) ou `1` (activé). |
| `vibrationFeedback` | `0` | `0` (désactivé) ou `1` (activé si l’appareil le prend en charge). |

Lorsque vous copiez le modèle du recto, la démo remplit cet objet à partir du panneau **Réglages du choix multiple**. Chaque tag valide remplace indépendamment la valeur par défaut du réglage correspondant.

Le son utilise l’API Web Audio et se joue une fois à l’affichage du verso quand au moins une option est sélectionnée. La vibration suit le même rythme de deux impulsions, avec une pause de 105 ms et des durées de 70 et 175 ms. Elle se déclenche une fois dans les mêmes conditions si l’appareil la prend en charge. Votre sélection doit correspondre exactement aux bonnes réponses. Une réponse partielle compte comme une erreur. Sans sélection, la carte reste silencieuse et ne vibre pas. Si le client bloque le son ou la vibration, la révision peut se poursuivre.

Dans nos essais avec AnkiMobile, le son n’a été confirmé qu’avec le bouton de silencieux de l’iPhone désactivé. **Autoplay in Silent Mode** et **Always Duck Background** peuvent ne pas s’appliquer aux sons Web Audio ; leur activation n’a pas rétabli le son lors de nos essais. Consultez les [préférences d’AnkiMobile](https://docs.ankimobile.net/preferences.html).

Si une valeur est manquante ou non prise en charge, la carte utilise la valeur par défaut du tableau pour ce réglage. Par exemple, `"optionLayout": 4` rétablit une colonne. Si l’objet JSON contient une erreur de syntaxe, toutes les valeurs du tableau s’appliquent. Les tags valides gardent la priorité.

Respectez l’orthographe exacte des tags ci-dessus. Les valeurs non prises en charge, comme `note-layout-4` et `note-answer-feedback-234523`, sont ignorées. Plusieurs tags valides pour un même réglage rétablissent la valeur du type de note. L’ordre des tags n’a pas d’effet et les tags valides des autres catégories restent actifs.

Les cartes réservent les préfixes `note-shuffle-options-`, `note-layout-`, `note-label-option-`, `note-answer-feedback-`, `note-feedback-palette-`, `note-feedback-symbols-`, `note-sound-feedback-`, `note-limit-selections-`, `note-show-selection-count-`, `note-vibration-feedback-` et `note-recall-mode-`. Le modèle exclut ces tags des classes CSS, même si la valeur est incorrecte. Vous pouvez les associer à des tags de style comme `note-pink-outlined` et `note-centered` et utiliser le préfixe facultatif `Material::`.

## Exemples

| Tags de la note | Résultat |
| --- | --- |
| *(aucun tag de réglage)* | Utilise les réglages du type de note. |
| `note-shuffle-options-2 note-layout-2` | Mélange les options et les affiche sur deux colonnes. Les libellés et le retour suivent les réglages du type de note. |
| `note-label-option-none note-answer-feedback-3` | Masque les libellés et met en évidence les bonnes réponses oubliées et les choix incorrects. |
| `note-pink-outlined note-centered note-layout-1` | Applique un contour rose, centre le contenu et affiche une colonne. |
| `note-feedback-palette-blue-orange note-feedback-symbols-2` | Utilise les couleurs bleu et orange avec des symboles au verso. |
| `note-sound-feedback-2` | Joue un son de synthèse à l’affichage de la réponse. |
| `Material::note-feedback-palette-monochrome note-feedback-symbols-1` | Affiche des contours continus et discontinus avec les symboles masqués. |
| `note-layout-1 note-layout-2` | Utilise la disposition par défaut, car deux tags de disposition sont valides. |

Les tags appartiennent à la note et s’appliquent à toutes ses cartes, y compris les cartes directes et inversées. Pour régler ces cartes séparément, utilisez des notes ou des modèles distincts.

## Utiliser la démo web sans l’extension

La [démo du choix multiple](/fr/demos/multiple-choice) permet de choisir les réglages par défaut et de copier les modèles autonomes et la feuille de style dans Anki. Les cartes copiées fonctionnent sans l’extension et acceptent toujours les réglages par note au moyen de tags.

## Champs du choix multiple

Les tags remplacent les anciens champs `Shuffle Options` et `Option Layout`. Les champs ci-dessous contiennent les données de la carte.

- `Question`
- `Header` (facultatif).
- `Option A` et `Option B` (obligatoires), avec des options supplémentaires jusqu’à `Option J`.
- `Correct Answers` (nécessaire pour corriger les réponses).
- `Explanation` et `Source` (facultatifs).

Utilisez **Header** pour afficher une ligne centrée au-dessus de la question, par exemple **History of the UK** ou **Test 1 · 4/24**. Laissez le champ vide pour conserver l’espacement d’origine. L’en-tête apparaît sur les deux faces, y compris en mode Recall. Activez **Header**, **Explanation** et **Source** individuellement dans **Optional fields** lors de la création du type ou dans **Settings…**. Ces champs sont désactivés pour les nouveaux types. Les mises à jour des modèles utilisent les champs déjà activés. Si vous copiez les modèles à la main, créez le champ `Header` avant de coller le modèle du recto.

Dans **Correct Answers**, saisissez des lettres (`A C` ou `A,C`) ou des numéros d’option (`1 3`), séparés par des espaces, des virgules ou les deux. Le numéro 1 correspond à Option A. Le mélange conserve la correspondance avec les champs d’origine, même si des champs facultatifs sont vides.
