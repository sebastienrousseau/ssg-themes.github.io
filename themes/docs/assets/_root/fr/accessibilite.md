# Déclaration d'accessibilité

> Le thème respecte chaque critère AAA des WCAG 2.2 qu'un thème peut trancher seul. Un contrôle du dépôt vérifie chaque affirmation ci-dessous. Si un critère dépend de vos mots, la page le dit.

## Conformité

Le thème vise le **niveau AAA des WCAG 2.2**. Il respecte chaque critère AAA
qu'un thème peut trancher, et un contrôle automatique vérifie chacun.

Certains critères **n'ont pas de niveau AAA du tout**. La redistribution,
l'espacement du texte, la visibilité du focus et la langue des parties en
font partie. Pour eux, AA ou A *est* le sommet de l'échelle.

Le second tableau les range à part, pour qu'un « AA » ne passe pas pour une
lacune. Là où le thème pouvait dépasser le seuil, il le dépasse.

### Respectés au niveau AAA

| Critère | Mise en œuvre |
| --- | --- |
| 1.4.6 Contraste (amélioré) | Chaque paire de jetons de texte atteint au moins 7:1 dans les deux thèmes |
| 1.4.8 Présentation visuelle | Paragraphes limités à 70ch, sous les 80 caractères ; interligne 1,618, espacement des paragraphes supérieur à 1,5 fois cet interligne, texte jamais justifié, thème choisi par le lecteur |
| 1.4.9 Texte sous forme d'image (sans exception) | Il n'y en a aucune. Titres, libellés et contrôles sont du vrai texte |
| 2.1.3 Clavier (sans exception) | Chaque contrôle est un lien ou un bouton natif ; rien n'exige un pointeur |
| 2.2.3 Aucune limite de temps | Rien n'expire, ne défile ni ne se recharge |
| 2.3.2 Trois flashs | Rien ne clignote |
| 2.3.3 Animation à l'interaction | La seule animation, l'entrée des cartes, est coupée sous `prefers-reduced-motion` |
| 2.4.8 Localisation | Fil d'Ariane sur chaque page de documentation, et `aria-current` sur l'élément courant |
| 2.4.10 En-têtes de section | Chaque section est introduite par un vrai titre, dans l'ordre, sans niveau sauté |
| 2.4.12 Focus non masqué (amélioré) | Aucune partie d'un anneau de focus n'est couverte, vérifié à chaque arrêt de tabulation atteint par le contrôle |
| 2.4.13 Apparence du focus | Anneau de 3 px décalé de 2 px, au-dessus de 4,5:1 face au composant et à son fond |
| 2.5.5 Taille de la cible (amélioré) | Chaque lien, bouton et contrôle mesure au moins 44 sur 44 pixels |
| 2.5.6 Mécanismes de saisie simultanés | Clavier, pointeur et tactile fonctionnent ensemble ; aucun n'est désactivé |
| 3.2.5 Changement à la demande | Rien ne navigue, ne s'ouvre ni ne se recharge tout seul ; un résultat de recherche ne s'ouvre qu'avec Entrée ou un clic |

### Critères sans niveau AAA, respectés au plus haut niveau défini

| Critère | Niveau le plus élevé | Mise en œuvre |
| --- | --- | --- |
| 1.4.10 Redistribution | AA | Une seule colonne à 320 px et à 400 % de zoom, sans défilement horizontal |
| 1.4.11 Contraste des éléments non textuels | AA | **4,5:1** pour les anneaux de focus et les bordures, là où le critère demande 3:1 |
| 1.4.12 Espacement du texte | AA | Résiste à la redéfinition par le lecteur de l'interligne et des espacements |
| 2.4.7 Visibilité du focus | AA | Le focus est restylé, jamais supprimé |
| 2.4.11 Focus non masqué (minimum) | AA | Couvert par le niveau amélioré ci-dessus |
| 2.4.1 Contournement de blocs | A | Un lien d'évitement, et des repères sur chaque région |
| 3.1.2 Langue d'une partie | AA | Chaque lien de langue porte ses propres `lang` et `hreflang` |

Le champ de recherche est une liste déroulante combinée. Les lecteurs
d'écran entendent le nombre de résultats, `aria-activedescendant` signale le
résultat choisi, et chaque réponse cite ses sources par de simples liens.

Dans une navigation, `aria-current` signale la page en cours : la couleur
n'est jamais le seul repère (1.4.1 Utilisation de la couleur).

## Comment c'est mesuré

Personne ne juge ici le contraste à l'œil, ni rien d'autre. Deux
vérifications tournent sur le site construit, dans les deux modes :

- `make check-contrast` vérifie chaque paire de jetons, en clair et en sombre.
- `make check-aaa` vérifie le contraste rendu, les cibles, la redistribution et le focus dans un vrai navigateur.

`check-contrast` lit la feuille de style et calcule le rapport de chaque
paire que le thème affiche. `check-aaa` va plus loin. Un jeton peut réussir
seul, puis tomber sur un fond auquel personne ne l'a associé. La
vérification lit donc la couleur de chaque passage de texte, telle que le
navigateur l'a dessinée.

Elle mesure aussi chaque cible et redimensionne chaque page sur de
nombreuses largeurs, pour prouver que rien ne défile de côté. Puis elle
parcourt chaque page au clavier, sur plusieurs largeurs, et teste chaque
anneau de focus.

Le test du focus demande au navigateur ce qui se trouve au-dessus en chaque
point, au lieu de comparer des rectangles. Les deux méthodes se contredisent
: le lien d'évitement chevauche l'en-tête exprès, et reste bien visible
par-dessus. Seul le navigateur sait quel élément recevrait un clic.

Tout échec arrête la construction. Le message nomme la page, la largeur,
l'élément et la mesure manquée.

## Ce que le thème ne peut pas décider

Un thème peut garantir la présentation. Il ne peut pas garantir ce que les
WCAG demandent aux mots qu'il contient. Le prétendre serait justement le
genre de promesse creuse que cette page veut éviter.

- **3.1.5 Niveau de lecture (AAA)** dépend de votre prose, pas du gabarit.
- **2.4.9 Fonction du lien (lien seul, AAA)** dépend de vos intitulés. Les
  menus du thème nomment la page (« Configuration », pas « en savoir
  plus »). Votre contenu vous appartient.
- **3.1.3 Mots inhabituels** et **3.1.4 Abréviations (AAA)** demandent des
  glossaires et des développements. Seul un auteur peut les écrire.
- **1.2.x Alternatives aux médias** ne s'appliquent que si vous ajoutez de
  l'audio ou de la vidéo. Le thème n'en livre aucun.
- **Le texte alternatif des images** vous revient. Le logo du thème est
  décoratif et caché aux lecteurs d'écran, car le nom de la marque le suit
  en texte.

Si cette page ne cite pas un critère, tenez-le pour non vérifié, pas pour
respecté.
