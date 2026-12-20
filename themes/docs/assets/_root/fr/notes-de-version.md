# Ce qui a changé, version après version

> Chaque version du thème, de la plus récente à la plus ancienne, en Ajouté, Modifié, Corrigé et Retiré.

## À paraître

### Ajouté

- Une recherche en langage courant. Elle classe les sections par BM25 et tient compte des racines, des synonymes et des fautes de frappe. Elle ajoute des vecteurs de mots appris sur vos pages à la construction. C'est le seul champ de recherche du site.
- « Demander à la documentation » : des réponses citées à partir des meilleures sections, chaque phrase avec sa source. Ni modèle de langage, ni requête réseau.
- « Copier la page » et « Voir en Markdown » sur chaque page de documentation, avec `llms.txt` et `llms-full.txt` à la racine du site.
- Des pages connexes en bas de chaque page, choisies par le script de construction d'après le vocabulaire commun.
- Des mises en page pour la référence d'API, les SDK et les applications. Chaque point de terminaison porte un badge de méthode, avec ses paramètres à côté de la requête et de la réponse. S'y ajoutent des onglets de code par langage et des encadrés de contenu fictif.
- Des données `FAQPage` pour les sections de questions, `TechArticle` sur chaque page de documentation et `SoftwareApplication` sur la page d'accueil.

### Modifié

- La navigation latérale suit Diataxis en quatre groupes : Démarrer, Guides, Concepts et Référence.
- Une mise en page plus sereine. L'accueil est blanc, avec des tuiles par sujet. Un navigateur de sujets longe une seule colonne de lecture, et le code suit le mode clair ou sombre.
- Le texte utilise la police d'interface du système et le code sa police à chasse fixe : le site ne télécharge aucune police.
- Espacements, typographie et largeurs découlent du nombre d'or ; l'en-tête, la page et le pied de page partagent une même largeur.
- La palette est d'un gris neutre avec un seul accent violet. Chaque paire reste vérifiée au niveau WCAG AAA dans les deux thèmes de couleur.

### Corrigé

- Choisir « Chercher dans la documentation » sur la page d'accueil ouvrait une seconde barre de recherche au lieu de chercher. Il n'y a plus qu'un champ de recherche, dans l'en-tête, sur chaque page.

### Retiré

- Le widget de recherche du générateur, remplacé par la recherche du thème.

## Version 0.1.0

Publiée le 30 août 2026.

- Première version : navigation latérale, sommaire de page, fil d'Ariane et liens nommés vers la page précédente et la suivante.
- Thèmes de couleur clair et sombre, chaque paire de jetons vérifiée au niveau WCAG AAA par `scripts/contrast.py`.
- Cibles d'au moins 44 pixels sur 44, contenu en anglais et en français, et contrat de front matter typé.

## À propos de ce format

Les entrées se rangent en Ajouté, Modifié, Corrigé et Retiré, selon [Keep a Changelog 1.1.0](https://keepachangelog.com/fr/1.1.0/). « À paraître » rassemble les changements fusionnés depuis la dernière version.
