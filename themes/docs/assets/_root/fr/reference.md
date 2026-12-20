# Clés de front matter

> Chaque clé que lisent les gabarits et chaque balisage qui devient un composant, pour vérifier une nouvelle page avec une seule liste.

## Clés communes à toutes les pages

L'en-tête, le pied de page et l'en-tête HTML les lisent : chaque page les définit. `content/content.schema.toml` les marque obligatoires, et `ssg` nomme celle qui manque lors de la construction.

| Clé | Ce qu'elle contrôle |
| --- | --- |
| `title`, `description` | Le titre de la page et sa méta-description |
| `name`, `version_label` | La marque à côté du logo, et la pastille de version qui mène aux notes de version |
| `locale_path`, `base_path` | Les racines des liens pour cette langue et pour les fichiers partagés |
| `nav_start` à `nav_changes`, avec les clés `slug_` | Les cinq libellés de la navigation principale et leur destination |
| `search_placeholder`, `label_search` et les autres clés `find_` | Le champ de recherche et chaque message de son panneau de résultats |
| `label_copy`, `label_copied` | Le bouton de copie du code et sa confirmation |
| `translation_key` | Associe une page à ses traductions pour `hreflang` |

## Clés des pages de documentation

Les pages qui utilisent `layout: "doc"` ajoutent celles-ci.

| Clé | Ce qu'elle contrôle |
| --- | --- |
| `crumb`, `crumb_parent`, `crumb_parent_href` | Le fil d'Ariane et ses données `BreadcrumbList` |
| `toc_1` à `toc_6`, avec `_id` | La liste « Sur cette page » ; une entrée absente est omise |
| `cur_install` et les autres clés `cur_` | Le lien de navigation latérale qui porte `aria-current` |
| `prev_href`, `next_href` et leurs libellés | Les liens nommés vers la page précédente et la suivante |
| `md_url` | La copie Markdown derrière « Copier la page » et « Voir en Markdown » |
| `related_1_href` à `related_3_href`, avec libellés | Les pages connexes, écrites par le script de construction |
| `faq_1_q` à `faq_4_a` | Les paires question-réponse, publiées aussi en données `FAQPage` |
| `date`, `date_label`, `edit_href` | La date de mise à jour et le lien « Modifier cette page » |

## Clés de la page d'accueil

La page d'accueil utilise `layout: "index"`.

| Clé | Ce qu'elle contrôle |
| --- | --- |
| `headline`, `lead`, `hero_meta` | Le titre d'accueil, sa promesse en une phrase et la ligne des prérequis |
| `con_tab_1` à `con_tab_3`, `con_code_N`, `con_response` | La console de requête à côté du titre |
| `t1_h` à `t6_h`, avec `_kind` et `_body` | Les six cartes d'entrée |
| `ask_h`, `ask_q`, `ask_a_N` | Le bandeau « Demander à la documentation » et sa réponse d'exemple |
| `task_1` à `task_4`, avec `_href` | Les liens des tâches fréquentes |

## Classes de contenu

Du HTML simple dans le Markdown devient un composant du thème :

| Balisage | Devient |
| --- | --- |
| `div.tabs[data-tabs]` avec des enfants `.tab-panel` | Des onglets de code avec un seul bouton de copie |
| `div.callout.callout-note`, `callout-caution`, `callout-sample` | Des encadrés de remarque, de mise en garde et de contenu fictif |
| `section.endpoint` avec `.endpoint-doc` et `.endpoint-code` | Un point de terminaison sur deux colonnes, paramètres à côté de la requête et de la réponse |
| `span.method.method-get` et `put`, `post`, `delete` | Un badge de méthode HTTP |
| `dl.params` | Une liste de paramètres avec types et mentions obligatoires |
