# Module Material Notes

Créez et gérez des types de note Basic et des cartes interactives à choix multiple dans Anki Desktop. Le module permet de modifier les styles, les réglages par défaut et une sélection de notes dans **Browse**.

## Installer le module

1. Téléchargez `material-notes.ankiaddon` depuis les [versions GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest).
2. Dans Anki Desktop, ouvrez **Outils → Extensions → Installer depuis un fichier…**, puis sélectionnez le fichier.
3. Redémarrez Anki et ouvrez **Outils → Material Notes…**.

![Fenêtre Material Notes avec les types de note et leurs paquets](/screenshots/addon-overview.png)

## Créer et configurer un type de note

Choisissez **New… → Basic** pour les cartes question-réponse ou **New… → Multiple Choice** pour les cartes interactives. Vous pouvez prévoir de 2 à 10 champs de réponse et remplir uniquement ceux dont chaque question a besoin, avec un minimum de deux.

![Boîte de dialogue de création d’un type de note à choix multiple](/screenshots/addon-create.png)

Dans **Settings… → Multiple Choice defaults**, réglez le mélange, le nombre de colonnes, les libellés et le retour sur les réponses. Consultez le [guide des réglages](/fr/multiple-choice-settings) pour connaître toutes les options.

![Onglet des réglages par défaut des cartes à choix multiple](/screenshots/addon-defaults.png)

## Appliquer un style à des notes existantes

Activez **Dynamic styles (advanced)** pour varier l’apparence au sein d’un même type de note. Cliquez sur **Apply style…**, choisissez le type, puis appliquez le style à un paquet ou à toutes les notes existantes de ce type. **Current styles** liste les styles qui seront remplacés. Consultez le [guide des tags de style](/fr/style-tags).

![Boîte de dialogue d’application d’un style avec un aperçu des styles actuels](/screenshots/addon-apply-style.png)

## Modifier une sélection dans Browse

Faites un clic droit sur les notes sélectionnées et choisissez **Apply Material style…** ou **Edit Multiple Choice settings…**. Les réglages actuels s’affichent à côté des valeurs par défaut. Choisissez **Use note type default** pour revenir à la valeur du type de note. Si la sélection correspond à un seul type géré par le module, **Edit note type defaults…** ouvre les réglages partagés.

![Réglages d’une note à choix multiple à côté des valeurs par défaut de son type](/screenshots/addon-selected-settings.png)

## Convertir des notes Basic

Dans **Browse**, sélectionnez des notes d’un même type avec les champs `Front` et `Back`, puis choisissez **Convert to Material Basic…**. Choisissez un style et continuez. Le module crée ou réutilise le type de destination et ouvre **Change Note Type** dans Anki avec ce type déjà sélectionné. Material Basic génère une seule carte. Pour les notes avec une carte inversée, vérifiez la carte et la correspondance des champs à conserver avant de confirmer.

![Fenêtre de conversion de trois notes avec carte inversée vers le style Blue Outlined](/screenshots/addon-convert-basic.png)

## Mettre à jour un type de note

Lorsqu’une mise à jour est disponible, sélectionnez le type et cliquez sur **Upgrade**. **Upgrade CSS only** met à jour la feuille de style lorsqu’une mise à jour CSS est disponible. **Upgrade all** peut également remplacer le HTML et le JavaScript personnalisés. Les deux options préservent le contenu et les tags des notes. Après avoir fermé Material Notes, vous pouvez annuler la mise à jour depuis le menu **Édition** d’Anki.

![Confirmation avec les options de mise à jour du CSS et de mise à jour complète](/screenshots/addon-upgrade.png)

[Essayer la démo de choix multiple](/fr/demos/multiple-choice)
