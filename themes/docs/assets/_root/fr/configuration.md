# Configurer le thème

> Libellés, langues, couleurs et proportions se règlent chacun à un seul endroit : un changement ne demande jamais de toucher aux gabarits.

## Front matter

Aucun gabarit ne contient de phrase écrite en dur. Les libellés de navigation, le texte des boutons, le fil d'Ariane et les messages de la recherche sont des clés de front matter. Le mot « Copier » des blocs de code aussi. Traduire le thème ne demande jamais de toucher au HTML.

```yaml
nav_start: "Démarrer"
label_toc: "Sur cette page"
search_placeholder: "Chercher ou poser une question"
```

**Attention:** `content/content.schema.toml` marque comme obligatoire chaque clé dont toute page a besoin, et `ssg` la nomme si elle manque. Toute autre clé omise s'affiche vide au lieu de revenir à l'anglais : vérifiez les nouvelles pages avec la [référence du front matter](/docs/fr/reference/).

## Navigation latérale

La navigation latérale suit le découpage Diataxis : Démarrer, Guides, Concepts, puis les espaces de référence pour l'API, les SDK et bibliothèques, et les applications. Chaque lien a une clé `cur_`. La page qu'il désigne lui donne la valeur ` aria-current="page"`. Le lien ressort alors, et les lecteurs d'écran savent où ils se trouvent.

## Ajouter une langue

Déclarez la langue dans `ssg.toml` :

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Ajoutez ensuite `content/de/` avec un fichier par page. Les pages qui partagent une `translation_key` sont des traductions l'une de l'autre. La construction s'en sert pour écrire les liens `hreflang`. La recherche construit un index par langue : un lecteur germanophone cherche dans les pages allemandes.

## Jetons de couleur

Le thème déclare chaque couleur une seule fois, en propriété personnalisée, et ne la répète nulle part :

```css
--ink: #1d1d1f;      /* texte courant    */
--ink-soft: #3a3a3c; /* texte secondaire */
--accent: #4a2fbd;   /* liens, boutons   */
--surface: #f5f5f7;  /* tuiles et code   */
```

L'intégration continue vérifie chaque paire : un jeton qui échoue au contraste fait échouer la construction. La page [Accessibilité](/docs/fr/accessibilite/) détaille les seuils.

## Proportions

Espacements, typographie et largeurs découlent du nombre d'or, 1,618.

Les pas d'espacement valent 0,382, 0,618, 1, 1,618, 2,618, 4,236 et 6,854 rem. Les tailles de texte se multiplient par la racine carrée de 1,618. La largeur de page est la mesure de lecture multipliée par 1,618. Changez `--measure` et le reste de la mise en page suit.
