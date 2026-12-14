# Module Material Notes

Créez et gérez des types de note Basic et des cartes interactives à choix multiple dans Anki Desktop. Le module permet de modifier les styles, les réglages par défaut et une sélection de notes dans **Browse**.

## Installer le module

1. Dans Anki Desktop, ouvrez **Outils → Extensions → Acquérir des extensions…** et saisissez le code `960490398` d’[AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Redémarrez Anki et ouvrez **Outils → Material Notes…**.

Vous pouvez aussi télécharger le fichier depuis les [versions GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest) et choisir **Installer depuis un fichier…**.

![Fenêtre Material Notes avec les types de note et leurs paquets](/screenshots/addon-overview.png)

## Créer et configurer un type de note

Choisissez **+ → Basic** pour les cartes question-réponse ou **+ → Multiple Choice** pour les cartes interactives. Vous pouvez prévoir de 2 à 10 champs de réponse et remplir uniquement ceux dont chaque question a besoin, avec un minimum de deux.

Dans **Optional fields**, choisissez **Header** pour Basic ou **Header**, **Explanation** et **Source** pour Multiple Choice. Ces champs sont désactivés pour les nouveaux types. Dans Basic, **Header** apparaît au-dessus de la question dans les deux sens. Pour modifier les champs plus tard, sélectionnez le type et ouvrez **Settings…**. Après confirmation, la suppression d’un champ efface son contenu dans toutes les notes de ce type. Les mises à jour des modèles conservent les champs activés.

Lors de la création d’un type Basic, cochez **Generate reverse card** pour réviser chaque note dans les deux sens. Renseignez **Front** et **Back** une seule fois pour générer deux cartes qui partagent le même style Material.

Pour un type Material Basic existant avec un seul modèle de carte, sélectionnez-le et cliquez sur **Add reverse card…**. La confirmation indique combien de cartes seront générées à partir des notes dont le champ **Back** est rempli. Les cartes existantes conservent leur progression. Vous pouvez annuler la modification depuis le menu **Édition** d’Anki.

[Créer un type Basic réversible](/screenshots/addon-basic-reverse-create.png) · [Ajouter une carte inverse à un type existant](/screenshots/addon-basic-reverse-add.png)

![Boîte de dialogue de création d’un type de note à choix multiple](/screenshots/addon-create.png)

Dans **Settings… → Multiple Choice defaults**, réglez le mode de révision, la disposition sur une ou deux colonnes ou binaire, le compteur et la limite, le mélange, les libellés et la correction. Consultez le [guide des réglages](/fr/multiple-choice-settings) pour connaître les valeurs disponibles.

![Réglages du type de note avec le menu Upgrades et l’onglet des réglages par défaut des cartes à choix multiple](/screenshots/addon-defaults.png)

## Appliquer un style à des notes existantes

Activez **Dynamic styles (advanced)** pour varier l’apparence au sein d’un même type de note. Cliquez sur **Apply style…**, choisissez le type, puis appliquez le style à un paquet ou à toutes les notes existantes de ce type. **Current styles** liste les styles qui seront remplacés. Consultez le [guide des tags de style](/fr/style-tags).

![Boîte de dialogue d’application d’un style avec un aperçu des styles actuels](/screenshots/addon-apply-style.png)

## Modifier une sélection dans Browse

Faites un clic droit sur les notes sélectionnées et choisissez **Apply Material style…** ou **Edit Multiple Choice settings…**. Les réglages actuels s’affichent à côté des valeurs par défaut. Choisissez **Use note type default** pour revenir à la valeur du type de note. Si la sélection correspond à un seul type géré par le module, **Edit note type defaults…** ouvre les réglages partagés.

Le menu **Recall mode → Enable, Disable** ou **Reset to default** applique le réglage Recall aux notes compatibles. Enable et Disable définissent une exception sur la note ; Reset la supprime pour rétablir la valeur par défaut du type de note. Anki demande de confirmer le nombre de notes concernées, compte chaque note une seule fois même si elle possède plusieurs cartes et prend en charge **Annuler**.

![Réglages d’une note à choix multiple à côté des valeurs par défaut de son type](/screenshots/addon-selected-settings.png)

## Suggérer des dispositions pour les notes existantes

Sélectionnez des notes ou des cartes de Multiple Choice dans le **Navigateur**, faites un clic droit et choisissez **Suggest layouts…**. Vérifiez les groupes suggérés, utilisez les boutons pour sélectionner un groupe entier ou cochez des notes dans la colonne **Apply**, puis choisissez **Apply suggestions**.

Les candidates à la disposition binaire ont deux choix courts et une seule bonne réponse. Avant d’appliquer la disposition, vérifiez que ✓ pour l’option A et ✕ pour l’option B conviennent à la question. Pour deux colonnes, chaque choix peut contenir au plus quatre mots et 15 caractères, espaces compris, avec au plus 11 caractères par mot. Un choix qui combine un nombre isolé et du texte, comme une date, est limité à neuf caractères. L’analyse inclut les notes en mode Recall et ignore celles qui ont déjà des tags de disposition.

![Suggestions avec boutons de groupe et disposition par défaut de chaque type de note](/screenshots/addon-suggest-layouts.png)

Le menu contextuel propose aussi **Suggest layouts…** pour analyser les notes sélectionnées et suggérer les modes binaire, une ou deux colonnes et la taille des options. **Convert to Material…** convertit des notes standard ou Cloze sélectionnées et permet de vérifier leur correspondance avec les modèles Material.

Dans la liste des paquets, le menu d’options propose **Recall mode → Enable, Disable** ou **Reset to default**. L’opération inclut les notes compatibles des sous-paquets, ignore les autres types et demande de confirmer le nombre de notes concernées.

## Convertir des notes existantes

Dans **Browse**, sélectionnez des notes d’un même type standard ou Cloze et choisissez **Convert to Material…**. Choisissez un style et utilisez **Preview cards…** pour vérifier le recto et le verso de chaque carte. Dans **Change Note Type**, vérifiez la correspondance des champs et des cartes avant de confirmer. Les cartes associées à leurs équivalents conservent leur historique de révision.

Les types Basic standard utilisent les modèles Material Basic, avec la carte inversée le cas échéant. Les autres types standard apparaissent sous **Custom** dans **Tools → Material Notes…**. Material reconstruit chaque carte avec la mise en page Basic et conserve l’ordre des champs de chaque côté du modèle d’origine. Le verso affiche le recto au-dessus des champs de réponse. Recréez toute mise en page, tout style ou tout script personnalisé dans l’éditeur **Cards…** d’Anki. Consultez le [guide des styles et classes Material](/fr/card-styling).

**Cloze** conserve les champs et les groupes de textes à trous d’origine. Dans **Preview cards…**, choisissez un groupe comme `c1` ou `c2` pour vérifier le texte masqué et la réponse révélée avec le style Material.

Activez **Dynamic styles (advanced)** pour appliquer l’apparence choisie sous forme d’étiquettes. À la confirmation, elles remplacent les étiquettes d’apparence Material déjà présentes sur les notes sélectionnées.

## Mettre à jour les types de notes

Dans **Tools → Material Notes…**, sélectionnez un type de note et cliquez sur **Upgrade**. Si plusieurs types ont des mises à jour en attente, utilisez **Upgrade all…** sous la liste pour les mettre à jour ensemble.

**Upgrade CSS only** actualise les feuilles de style pour lesquelles une mise à jour est disponible. Choisissez **Upgrade templates and CSS** pour installer les nouvelles fonctionnalités de Multiple Choice. Cette option peut remplacer le HTML, le JavaScript et le CSS personnalisés. Les deux options préservent le contenu et les tags des notes. Après avoir fermé Material Notes, vous pouvez annuler toute la mise à jour depuis le menu **Édition** d’Anki.

Dans **Settings… → Upgrades**, choisissez une préférence pour chaque type de note. **Templates and CSS** est l’option par défaut pour Basic et Multiple Choice. **CSS only** conserve les modèles de cartes et remplace la feuille de style quand une mise à jour CSS est disponible. **Skip upgrades** exclut le type de **Upgrade all…**. Vous pouvez toujours confirmer une mise à jour individuelle avec **Upgrade**.

Pour les types Custom, les mises à jour actualisent le bloc CSS de Material et préservent les modèles de cartes ainsi que le reste de la feuille de style.

![Confirmation avec les options de mise à jour du CSS et de mise à jour complète](/screenshots/addon-upgrade.png)

[Essayer la démo de choix multiple](/fr/demos/multiple-choice)
