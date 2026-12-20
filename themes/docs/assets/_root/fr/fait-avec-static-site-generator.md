# La chaîne d’outils sous la documentation Docs

> Une courte référence sur la chaîne d’outils sous cette documentation : ce qui la compile, ce qui la met en forme et où vit chaque projet.

## Étape de construction

| Entrée | Sortie |
| --- | --- |
| Pages Markdown avec en-tête | Un fichier HTML par page, en anglais et en français |
| Gabarits du thème | Navigation latérale, colonne de sommaire, onglets de code |
| Configuration du site | Plan du site, flux et alternatives hreflang |

[Static Site Generator](https://static-site-generator.com/) réalise tout ce tableau en une seule commande
et n’écrit que des fichiers statiques. Signalez un problème ou lisez le code
dans le [dépôt static-site-generator](https://github.com/sebastienrousseau/static-site-generator).

## Feuille de style

Encadrés, blocs de code, tableaux et grille à trois colonnes reposent sur
[Skeletonic](https://skeletonic.com/). Le thème Docs charge d’abord Skeletonic, puis son propre
`styles.css`, si bien qu’un site peut changer l’apparence de Docs sans
toucher à la base.

## À l’exécution

Aucun code serveur. La recherche, « Demander à la documentation », les
boutons de copie et les onglets de code sont de petits scripts servis
depuis la même origine ; l'index de recherche est un fichier statique que
le script du thème écrit à côté des pages. Les pages restent lisibles sans
JavaScript.

Docs est un produit d’exemple. Comparez d’autres mises en page dans la
[galerie des thèmes SSG](https://themes.static-site-generator.com/).
