# Cartes à choix multiple

Le type de note à choix multiple accepte les questions à une ou plusieurs bonnes réponses et utilise les styles de Material Notes. Il comprend des champs pour la question, 2 à 10 options, et les bonnes réponses. Les champs facultatifs comprennent une explication, une source et un en-tête (**Header**) centré au-dessus de la question. Choisissez une palette de couleur ou de pays et une finition de base, remplie, avec contour ou avec bandeau. Prévisualisez ensuite votre carte en mode clair ou sombre.

Choisissez l’apparence **Anki** pour utiliser le thème natif. Elle conserve les boutons radio et les cases à cocher d’Anki, centre la question et le retour, utilise un séparateur sur toute la largeur et limite le contenu des réponses à 500 px. Le mélange, les libellés, les couleurs, les symboles et les dispositions sur une ou deux colonnes restent disponibles.

## Fonctionnement de la carte

Anki affiche des boutons radio lorsqu’il y a une seule bonne réponse et des cases à cocher lorsqu’il y en a plusieurs. Vos choix restent visibles au verso. Le mode de retour détermine quels choix corrects, oubliés ou incorrects sont mis en évidence.

Les réponses proposées peuvent contenir des images. Cet exemple présente quatre panneaux de signalisation sur deux colonnes.

<img src="/screenshots/mc-image-options.png" alt="Carte en mode sombre demandant quel panneau signale une patrouille scolaire, avec quatre panneaux sur deux colonnes" width="444" />

## Mode de rappel actif

Essayez de retrouver la réponse de mémoire avant de retourner la carte. Le recto affiche la question et son en-tête facultatif. Le verso révèle les bonnes réponses ainsi que l’explication et la source si elles sont renseignées. Ajoutez `Material::note-recall-mode-2` pour activer ce mode sur une note ou `Material::note-recall-mode-1` pour le mode QCM habituel.

Dans la [démo interactive](./demos/multiple-choice), ouvrez **Réglages du choix multiple** et sélectionnez **Rappel** sous **Mode**.

## Disposition binaire et réglages de sélection

Utilisez **Binary** pour les questions vrai ou faux et oui ou non. Placez Vrai ou Oui dans l’option A et Faux ou Non dans l’option B.

![Disposition binaire pour une question vrai ou faux](/screenshots/mc-layout-binary.png)

Pour les questions à plusieurs bonnes réponses, vous pouvez afficher un compteur comme `(1/2)`, limiter le nombre de sélections ou activer les deux réglages. Configurez-les dans les valeurs par défaut du type de note ou pour chaque note.

![Compteur avec deux options sélectionnées et deux désactivées](/screenshots/mc-selection-count-limit.png)

## Ajouter des options de réponse

**Un même type de note peut servir à des questions comportant un nombre différent d’options.** Renseignez toujours **Option A** et **Option B**. Laissez vides les champs d’option inutilisés. Anki affiche un bloc conditionnel comme <code v-pre>{{#Option E}}…{{/Option E}}</code> seulement si le champ contient du texte. Une note à deux options affiche donc deux lignes, même si son type comporte dix champs d’option.

**Avec l’extension**, ouvrez **Outils → Material Notes…**, sélectionnez le type de note, puis cliquez sur **Edit settings…**. Augmentez **Number of options** et enregistrez. L’extension ajoute les champs et met à jour le modèle, jusqu’à dix options.

**Pour ajouter une option manuellement**, suivez ces étapes. L’exemple ajoute **Option E** à un type de note à quatre options.

1. Dans Anki Desktop, ouvrez une note de ce type, puis choisissez **Champs… → Ajouter**. Nommez le champ `Option E`.
2. Ouvrez **Cartes… → Modèle du recto** et ajoutez le bloc suivant après la dernière option, à l’intérieur de la liste `<ol>`.

   ```html
   {{#Option E}}<li data-choice="E">{{Option E}}</li>{{/Option E}}
   ```

3. Enregistrez le modèle. Renseignez **Option E** sur les notes qui en ont besoin. Pour en faire une bonne réponse, ajoutez `E` à **Correct Answers**, par exemple `A,E`. Prévisualisez une note à cinq options et une note à deux options.

Répétez ce bloc pour chaque nouveau champ. Utilisez une lettre unique et reportez-la dans `data-choice`. Au-delà de dix options, utilisez les lettres **K** à **Z** et saisissez-les dans **Correct Answers**. Les réponses numériques vont de **1 à 10**. Au-delà de **Z**, il faut modifier les scripts du recto et du verso.

Si vous ajoutez des options à un type de note géré par l’extension, gardez une copie de votre modèle personnalisé. Si vous acceptez le remplacement du modèle depuis l’extension, vous risquez de perdre les lignes ajoutées.

## Choisir les réglages par défaut

Lors de la création ou de la modification d’un type de note, vous pouvez définir les réglages suivants.

- Ordre fixe ou mélange des options.
- Mode de révision, dont Recall.
- Disposition sur une ou deux colonnes ou binaire.
- Compteur et limite de sélections.
- Libellés avec des lettres, des chiffres ou d’autres systèmes de numération.
- Mode de retour sur les réponses.
- Palette vert et rouge, bleu et orange ou monochrome.
- Symboles facultatifs ✓ et ✕ ou émojis 🥳 et 🤔.
- Son facultatif à l’affichage de la réponse.
- Vibration facultative au même rythme que le son, si l’appareil la prend en charge.

La palette monochrome distingue les bonnes réponses des erreurs par des contours continus et pointillés. Vous pouvez également choisir le bleu et l’orange. Les tags Anki permettent de modifier chacun de ces réglages pour une note donnée.

Consultez la [référence des tags du choix multiple](./multiple-choice-settings) pour connaître les valeurs acceptées, les réglages par défaut et des exemples. Les réglages sont enregistrés dans le modèle. Vous pouvez les modifier dans **Cartes… → Modèle du recto** sans l’extension.

## Utiliser la démo web sans l’extension

La [démo du choix multiple](/fr/demos/multiple-choice) permet de choisir les réglages par défaut et de copier les modèles et la feuille de style dans Anki. Les cartes copiées fonctionnent sans l’extension et acceptent toujours les réglages par note au moyen de tags.
