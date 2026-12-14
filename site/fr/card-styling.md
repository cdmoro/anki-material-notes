<script setup>
import CardStylingExample from '../components/CardStylingExample.vue'
</script>

# Mettre en forme une carte de base

Commencez par le type de note **Basic** de l’extension, qui crée les champs **Front** et **Back**. Créez autant de types de notes et de notes que nécessaire. Copiez les modèles du recto et du verso ainsi que la feuille de style commune depuis la [démo de la carte de base](./demos/basic) ou utilisez les fichiers du dépôt.

Ajoutez les classes ci-dessous au contenu des champs dans l’éditeur HTML d’Anki. Chaque exemple montre le code à insérer dans un champ et propose un bouton pour le copier.

## Blocs de texte et titres

Placez le texte dans un élément de classe `text-block`. Ajoutez `subtitle` pour un petit titre et utilisez `text-sm`, `text-md`, `text-lg`, `text-xl`, `text-xxl` ou `text-base` pour régler la taille du texte complémentaire.

```html card-preview
<div class="text-block">
  <div class="subtitle">Sujet</div>
  <div>Écrivez votre texte principal ici.</div>
  <div class="text-md">Ajoutez une courte explication.</div>
</div>
```

Utilisez `header` pour placer un petit titre en italique au-dessus du texte principal. Collez cet exemple dans l’éditeur HTML du champ **Front** d’une note Basic. La classe fonctionne avec tous les types de notes qui utilisent les styles Material partagés.

```html card-preview
<div class="header">Histoire du Royaume-Uni</div>
<div class="text-block">Quand a eu lieu la bataille d’Hastings ?</div>
```

## Pastilles

Utilisez `pill` pour afficher des libellés courts, des mots associés ou des catégories.

```html card-preview
<div class="text-block">
  <div class="subtitle">Mots associés</div>
  <span class="pill">Déjeuner</span>
  <span class="pill">Dîner</span>
</div>
```

## Images de couverture

Ajoutez l’image à la collection Anki, puis indiquez son nom de fichier comme source. Un conteneur `cover` affiche l’image bord à bord. Cette structure se place généralement dans le modèle, autour du champ d’image. Vous pouvez aussi saisir directement le HTML de l’image dans un champ.

```html card-preview cover
<div class="cover">{{Image}}</div>
<div class="body">
  <div class="text-block">Que voit-on sur l’image ?</div>
</div>
```

## Dispositions horizontale et verticale

Combinez `flex` avec `flex-row` ou `flex-col` pour placer l’audio à côté d’une question courte ou sous une phrase plus longue.

```html card-preview pair
<div class="text-block flex flex-row">
  <span>γειά σου</span>
  {{Audio}}
</div>

<div class="text-block flex flex-col">
  <span>Une phrase plus longue à écouter</span>
  {{Audio}}
</div>
```

## Grands symboles et émojis

Les classes `symbol` et `emoji` agrandissent les contenus courts, comme un caractère, un signe d’écriture ou un indice visuel.

```html card-preview pair
<div class="symbol">漢字</div>
<div class="subheader">kanji</div>

<div class="emoji">🥣</div>
<div class="text-block">Petit-déjeuner</div>
```

## Où ajouter le HTML

Pour modifier le contenu d’un champ, ouvrez son éditeur HTML lors de l’ajout de la note. Pour modifier la structure autour des champs, ouvrez **Cartes…** et éditez le modèle du recto ou du verso. Dans la démo, l’onglet **Champs** fournit des exemples à copier. Les onglets **Recto**, **Verso** et **Style** contiennent les modèles et la feuille de style correspondants.

Consultez le [guide des tags de style](./style-tags) pour appliquer une palette ou une finition à chaque note.

<div class="home-actions"><a class="home-primary" href="/fr/demos/">Ouvrir les démos interactives</a></div>
