# Module Material Notes

Créez et gérez des types de note Basic et des cartes interactives à choix multiple dans Anki Desktop. Le module permet de modifier les styles, les réglages par défaut et une sélection de notes dans **Browse**.

## Installer le module

1. Dans Anki Desktop, ouvrez **Outils → Extensions → Acquérir des extensions…** et saisissez le code `960490398` d’[AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Redémarrez Anki et ouvrez **Outils → Material Notes…**.

Vous pouvez aussi télécharger le fichier depuis les [versions GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest) et choisir **Installer depuis un fichier…**.

![Fenêtre Material Notes avec les types de note et leurs paquets](/screenshots/addon-overview.png)

## Créer et configurer un type de note

Choisissez **New… → Basic** pour les cartes question-réponse ou **New… → Multiple Choice** pour les cartes interactives. Vous pouvez prévoir de 2 à 10 champs de réponse et remplir uniquement ceux dont chaque question a besoin, avec un minimum de deux.

Lors de la création d’un type Basic, cochez **Generate reverse card** pour réviser chaque note dans les deux sens. Renseignez **Front** et **Back** une seule fois pour générer deux cartes qui partagent le même style Material.

Pour un type Material Basic existant avec un seul modèle de carte, sélectionnez-le et cliquez sur **Add reverse card…**. La confirmation indique combien de cartes seront générées à partir des notes dont le champ **Back** est rempli. Les cartes existantes conservent leur progression. Vous pouvez annuler la modification depuis le menu **Édition** d’Anki.

[Créer un type Basic réversible](/screenshots/addon-basic-reverse-create.png) · [Ajouter une carte inverse à un type existant](/screenshots/addon-basic-reverse-add.png)

![Boîte de dialogue de création d’un type de note à choix multiple](/screenshots/addon-create.png)

Dans **Settings… → Multiple Choice defaults**, réglez le mode de révision, la disposition sur une ou deux colonnes ou binaire, le compteur et la limite, le mélange, les libellés et la correction. Consultez le [guide des réglages](/fr/multiple-choice-settings) pour connaître les valeurs disponibles.

![Onglet des réglages par défaut des cartes à choix multiple](/screenshots/addon-defaults.png)

## Appliquer un style à des notes existantes

Activez **Dynamic styles (advanced)** pour varier l’apparence au sein d’un même type de note. Cliquez sur **Apply style…**, choisissez le type, puis appliquez le style à un paquet ou à toutes les notes existantes de ce type. **Current styles** liste les styles qui seront remplacés. Consultez le [guide des tags de style](/fr/style-tags).

![Boîte de dialogue d’application d’un style avec un aperçu des styles actuels](/screenshots/addon-apply-style.png)

## Modifier une sélection dans Browse

Faites un clic droit sur les notes sélectionnées et choisissez **Apply Material style…** ou **Edit Multiple Choice settings…**. Les réglages actuels s’affichent à côté des valeurs par défaut. Choisissez **Use note type default** pour revenir à la valeur du type de note. Si la sélection correspond à un seul type géré par le module, **Edit note type defaults…** ouvre les réglages partagés.

![Réglages d’une note à choix multiple à côté des valeurs par défaut de son type](/screenshots/addon-selected-settings.png)

## Suggérer des dispositions pour les notes existantes

Sélectionnez des notes ou des cartes de Multiple Choice dans le **Navigateur**, faites un clic droit et choisissez **Suggest layouts…**. Vérifiez les groupes suggérés, utilisez les boutons pour sélectionner un groupe entier ou cochez des notes dans la colonne **Apply**, puis choisissez **Apply layouts**.

Les candidates à la disposition binaire ont deux choix courts et une seule bonne réponse. Avant d’appliquer la disposition, vérifiez que ✓ pour l’option A et ✕ pour l’option B conviennent à la question. Pour deux colonnes, chaque choix peut contenir au plus quatre mots et 15 caractères, espaces compris, avec au plus 11 caractères par mot. Un choix qui combine un nombre isolé et du texte, comme une date, est limité à neuf caractères. L’analyse inclut les notes en mode Recall et ignore celles qui ont déjà des tags de disposition.

![Suggestions avec boutons de groupe et disposition par défaut de chaque type de note](/screenshots/addon-suggest-layouts.png)

## Convertir des notes Basic

Dans **Browse**, sélectionnez des notes d’un même type avec les champs `Front` et `Back`, puis choisissez **Convert to Material Basic…**. Choisissez un style et continuez. Le module crée ou réutilise le type de destination et ouvre **Change Note Type** dans Anki avec ce type déjà sélectionné. Material Basic génère une seule carte. Pour les notes avec une carte inversée, vérifiez la carte et la correspondance des champs à conserver avant de confirmer.

![Fenêtre de conversion de trois notes avec carte inversée vers le style Blue Outlined](/screenshots/addon-convert-basic.png)

## Mettre à jour les types de notes

Dans **Tools → Material Notes…**, sélectionnez un type de note et cliquez sur **Upgrade**. Si plusieurs types ont des mises à jour en attente, utilisez **Upgrade all…** sous la liste pour les mettre à jour ensemble.

**Upgrade CSS only** actualise les feuilles de style pour lesquelles une mise à jour est disponible. Choisissez **Upgrade templates and CSS** pour installer les nouvelles fonctionnalités de Multiple Choice. Cette option peut remplacer le HTML, le JavaScript et le CSS personnalisés. Les deux options préservent le contenu et les tags des notes. Après avoir fermé Material Notes, vous pouvez annuler toute la mise à jour depuis le menu **Édition** d’Anki.

![Confirmation avec les options de mise à jour du CSS et de mise à jour complète](/screenshots/addon-upgrade.png)

[Essayer la démo de choix multiple](/fr/demos/multiple-choice)
