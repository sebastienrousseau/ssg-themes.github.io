# Fonctionnement de la recherche et des réponses

> La recherche lit des questions en langage courant et classe les sections dans le navigateur. « Demander à la documentation » répond en citant ces sections, chacune avec sa source.

## Ce que lit la recherche

La recherche couvre chaque section titrée de chaque page dans la langue du lecteur. Le script de construction du thème découpe chaque page à ses titres `##` et `###` : un résultat ouvre la section qui répond à la question, pas seulement la page qui la contient. L'index est un fichier JSON statique servi avec le site ; aucune requête ne quitte le navigateur.

## Comment les résultats sont classés

Chaque section reçoit un score BM25, la fonction de classement dont partent la plupart des moteurs de recherche ; une correspondance dans un titre de page ou de section compte davantage qu'une correspondance dans le texte. Avant le calcul, la requête passe par quatre étapes :

1. **Les mots sont ramenés à leur racine**, si bien que « authentifier », « authentifiée » et « authentification » se rejoignent.
2. **Les mots courants sont écartés**, pour que « comment est-ce que je » n'écrase pas les mots qui comptent.
3. **Des synonymes sont ajoutés** à partir d'un court vocabulaire de développeur : une question sur les jetons trouve aussi la page sur les clés, et une question sur la mise en place trouve le guide d'installation.
4. **Des mots proches sont ajoutés** à partir de vecteurs de mots que le script apprend sur vos propres pages : les mots qui reviennent dans les mêmes sections finissent voisins, et les plus proches voisins de chaque mot rejoignent la requête avec un poids moindre.

Un mot mal orthographié qui ne correspond à rien est rapproché du mot le plus proche de l'index par triplets de lettres communs : un mot tapé avec une lettre en moins ou inversée trouve toujours la page qui l'écrit correctement.

## Comment répond « Demander à la documentation »

Tapez une question, ou choisissez « Demander à la documentation », et le panneau compose une réponse à partir de la documentation elle-même. Il prend les sections les mieux classées, choisit les phrases qui partagent le plus de sens avec la question et les affiche avec un lien numéroté vers chaque section source.

**Remarque:** Les réponses sont extraites, pas générées. Aucun modèle de langage ne tourne et rien n'est envoyé à un serveur : une réponse ne peut dire que ce qu'une page dit déjà. Quand aucune section ne correspond assez bien, le panneau le signale et liste les pages les plus proches.

## Agents et copie en Markdown

Chaque page de documentation propose « Copier la page » et « Voir en Markdown », qui servent une copie Markdown simple de la page, écrite par le même script. La racine du site porte `llms.txt`, un court index de toutes les pages selon la proposition llms.txt, et `llms-full.txt` avec toutes les pages dans l'ordre de lecture, pour qu'un assistant lise toute la documentation en une requête.

## Clavier

| Touche | Action |
| --- | --- |
| `/` ou `Ctrl K` (`⌘ K` sur Mac) | Placer le curseur dans la recherche depuis n'importe où |
| `↑` et `↓` | Parcourir les résultats |
| `Entrée` | Ouvrir la section choisie |
| `Échap` | Fermer les résultats, puis quitter le champ |

## Questions

### La recherche envoie-t-elle ma requête quelque part ?

Non. L'index est un fichier du même site, chargé à la première utilisation du champ de recherche, et la correspondance s'effectue dans le navigateur.

### « Demander à la documentation » utilise-t-il un modèle de langage ?

Non. Il choisit et cite des phrases de la documentation, avec la source de chacune. Il ne peut pas inventer une étape qu'aucune page ne décrit.

### Quelle est la taille de l'index ?

L'index français de cette démonstration pèse environ 75 Ko, 23 Ko compressé, et ne se charge qu'à la première utilisation du champ de recherche. Le script de construction affiche la taille de chaque index, pour que le coût reste visible à mesure que la documentation grandit.

### Cela fonctionne-t-il sans JavaScript ?

Les pages, la navigation, le sommaire et le code fonctionnent sans scripts. La recherche et les réponses demandent JavaScript : le champ de recherche est masqué quand les scripts sont désactivés.
