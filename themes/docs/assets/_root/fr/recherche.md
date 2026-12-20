# Fonctionnement de la recherche et des réponses

> La recherche lit des questions en langage courant et classe les sections dans le navigateur. « Demander à la documentation » répond en citant ces sections, chacune avec sa source.

## Ce que lit la recherche

La recherche couvre chaque section titrée de chaque page, dans la langue du
lecteur. Le script de construction du thème découpe chaque page à ses titres
`##` et `###`. Un résultat ouvre ainsi la section qui répond à la question,
pas seulement la page qui la contient. L'index est un fichier JSON statique
servi avec le site, et aucune requête ne quitte le navigateur.

## Comment les résultats sont classés

Chaque section reçoit un score BM25, la méthode de classement de départ de
la plupart des moteurs de recherche. Un mot trouvé dans un titre de page ou
de section pèse plus qu'un mot trouvé dans le texte. Avant le calcul, la
requête passe par quatre étapes :

1. **Racines :** la recherche ramène chaque mot à sa racine. « authentifier »,
   « authentifiée » et « authentification » se rejoignent.
2. **Mots courants :** elle écarte des mots comme « comment est-ce que je »,
   pour qu'ils n'écrasent pas ceux qui comptent.
3. **Synonymes :** elle ajoute des mots tirés d'un court vocabulaire de
   développeur. Une question sur les jetons trouve aussi la page sur les
   clés. Une question sur la mise en place trouve le guide d'installation.
4. **Mots proches :** le script apprend des vecteurs de mots sur vos propres
   pages. Les mots qui partagent souvent une section deviennent voisins. Les
   plus proches voisins de chaque mot rejoignent la requête, avec un poids
   moindre.

Un mot mal orthographié peut ne rien trouver. La recherche choisit alors le
mot de l'index le plus proche, d'après les triplets de lettres qu'ils
partagent. Un mot avec une lettre en moins ou inversée trouve donc la page
qui l'écrit bien.

## Comment répond « Demander à la documentation »

Tapez une question, ou choisissez « Demander à la documentation ». Le
panneau construit alors une réponse à partir de la documentation elle-même.
Il prend les meilleures sections et choisit les phrases les plus proches de
la question par le sens. Il les affiche avec un lien numéroté vers chaque
section source.

**Remarque:** Le panneau cite les réponses ; il ne les rédige pas. Aucun modèle de langage ne tourne et rien ne part vers un serveur : une réponse ne peut dire que ce qu'une page dit déjà. Quand aucune section ne correspond assez bien, le panneau le dit et liste les pages les plus proches.

## Agents et copie en Markdown

Chaque page de documentation propose « Copier la page » et « Voir en
Markdown ». Les deux servent une copie Markdown simple de la page, écrite
par le même script.

La racine du site porte `llms.txt`, un court index de toutes les pages
selon la proposition llms.txt. Elle porte aussi `llms-full.txt`, avec toutes
les pages dans l'ordre de lecture. Un assistant peut ainsi lire toute la
documentation en une seule requête.

## Clavier

| Touche | Action |
| --- | --- |
| `/` ou `Ctrl K` (`⌘ K` sur Mac) | Placer le curseur dans la recherche depuis n'importe où |
| `↑` et `↓` | Parcourir les résultats |
| `Entrée` | Ouvrir la section choisie |
| `Échap` | Fermer les résultats, puis quitter le champ |

## Questions

### La recherche envoie-t-elle ma requête quelque part ?

Non. L'index est un fichier du même site. Le navigateur le charge la première fois que vous utilisez le champ de recherche, puis fait lui-même la correspondance.

### « Demander à la documentation » utilise-t-il un modèle de langage ?

Non. Il choisit et cite des phrases de la documentation, avec la source de chacune. Il ne peut pas inventer une étape qu'aucune page ne décrit.

### Quelle est la taille de l'index ?

L'index français de cette démonstration pèse environ 75 Ko, 23 Ko compressé, et ne se charge qu'à la première utilisation du champ de recherche. Le script de construction affiche la taille de chaque index, pour que le coût reste visible à mesure que la documentation grandit.

### Cela fonctionne-t-il sans JavaScript ?

Les pages, la navigation, le sommaire et le code fonctionnent sans scripts. La recherche et les réponses demandent JavaScript : le thème masque donc le champ de recherche quand les scripts sont coupés.
