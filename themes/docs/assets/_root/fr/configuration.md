# Configurer le thème

> Libellés, langues, couleurs et proportions se règlent chacun à un seul endroit : un changement ne demande jamais de toucher aux gabarits.

## Front matter

Aucun gabarit ne contient de phrase écrite en dur. Les libellés de navigation, le texte des boutons, le fil d'Ariane, les messages de la recherche et même le mot « Copier » sur les blocs de code sont des clés de front matter : traduire le thème ne demande jamais de modifier du HTML.

```yaml
nav_start: "Démarrer"
label_toc: "Sur cette page"
search_placeholder: "Chercher ou poser une question"
```

**Attention:** Une clé dont chaque page a besoin est marquée obligatoire dans `content/content.schema.toml`, et `ssg` la nomme si elle manque. Toute autre clé omise s'affiche vide au lieu de revenir à l'anglais : vérifiez les nouvelles pages avec la [référence du front matter](/docs/fr/reference/).

## Navigation latérale

La navigation latérale suit le découpage Diataxis : Démarrer, Guides, Concepts, puis les espaces de référence pour l'API, les SDK et bibliothèques, et les applications. Chaque lien a une clé `cur_` ; la page qu'il désigne lui donne la valeur ` aria-current="page"`, ce qui met le lien en évidence et indique aux lecteurs d'écran où ils se trouvent.

## Ajouter une langue

Déclarez la langue dans `ssg.toml` :

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Ajoutez ensuite `content/de/` avec un fichier par page. Les pages qui partagent une `translation_key` sont des traductions l'une de l'autre, et c'est ainsi que sont produites les alternatives `hreflang`. La recherche construit un index par langue : un lecteur germanophone cherche dans les pages allemandes.

## Jetons de couleur

La couleur est déclarée une seule fois, en propriétés personnalisées, et nulle part ailleurs :

```css
--ink: #1d1d1f;      /* texte courant    */
--ink-soft: #3a3a3c; /* texte secondaire */
--accent: #4a2fbd;   /* liens, boutons   */
--surface: #f5f5f7;  /* tuiles et code   */
```

Chaque paire est vérifiée en intégration continue : un jeton qui échoue au contraste fait échouer la construction. Les seuils sont détaillés dans [Accessibilité](/docs/fr/accessibilite/).

## Proportions

Espacements, typographie et largeurs découlent du nombre d'or, 1,618. Les pas d'espacement valent 0,382, 0,618, 1, 1,618, 2,618, 4,236 et 6,854 rem ; les tailles de texte se multiplient par la racine carrée de 1,618 ; la largeur de page est la mesure de lecture multipliée par 1,618. Changez `--measure` et le reste de la mise en page suit.
