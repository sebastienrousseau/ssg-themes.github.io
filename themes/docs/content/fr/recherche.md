---
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/docs/fr/"
base_path: "/docs/"
home_rel: "fr/"
en_current: ""
fr_current: " aria-current=\"true\""
name: "Docs"
short_name: "Docs"
version_label: "v0.1.0"
author: "SSG Theme Suite"
label_version: "Notes de la version 0.1.0"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principale"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_docs_nav: "Sections de la documentation"
label_footer_nav: "Documentation"
label_project: "Projet"
label_crumbs: "Fil d'Ariane"
label_pager: "Page précédente et suivante"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_updated: "Mis à jour le"
label_edit: "Modifier cette page sur GitHub"
label_report: "Signaler un problème"
label_licence: "Licence"
label_security: "Sécurité"
label_copy: "Copier"
label_copied: "Copié"
label_copy_page: "Copier la page"
label_copy_page_title: "Copier cette page en Markdown"
label_view_md: "Voir en Markdown"
label_related: "Pages connexes"
label_ask: "Demander à la documentation"
label_search: "Chercher dans la documentation"
search_placeholder: "Chercher ou demander"
find_results: "Sections"
find_answer: "Réponse tirée de la documentation"
find_answer_note: "Citée depuis ces pages, pas générée. Rien ne quitte votre navigateur."
find_sources: "Sources"
find_none: "Aucune section ne correspond. Essayez moins de mots ou d'autres mots."
find_no_answer: "La documentation ne répond pas directement. Les sections les plus proches suivent."
find_count: "{n} sections trouvées"
find_hint: "Entrée pour ouvrir, Échap pour fermer"
find_loading: "Chargement de l'index"
nav_home: "Accueil"
nav_start: "Démarrer"
nav_guides: "Guides"
nav_concepts: "Concepts"
nav_ref: "Référence"
nav_changes: "Notes de version"
grp_start: "Démarrer"
grp_guides: "Guides"
grp_concepts: "Concepts"
grp_api: "Référence de l'API"
grp_sdks: "SDK et bibliothèques"
grp_apps: "Applications"
grp_ref: "Référence"
grp_changes: "Notes de version"
side_install: "Installer le thème"
side_quickstart: "Démarrage rapide de l'API"
side_config: "Configurer le thème"
side_auth: "Authentifier les requêtes"
side_search: "Recherche et réponses"
side_a11y: "Accessibilité"
side_api: "Points de terminaison"
side_sdks: "JavaScript et Python"
side_apps: "Bureau et ligne de commande"
side_ref: "Clés de front matter"
side_changes: "Historique des versions"
footer_note: "Docs est la marque d'exemple de ce thème. L'API, les bibliothèques et les applications documentées sont fictives ; les pages du thème décrivent le vrai thème."
copyright: "© 2026 SSG Theme Suite. Sous licence MIT ou Apache-2.0."
screenshot_alt: "Le thème Docs : une page d'accueil blanche et sereine avec une commande d'installation et des tuiles par sujet, et des pages avec un navigateur de sujets, une colonne de lecture et un sommaire."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
date: "2026-12-20"
date_label: "20 décembre 2026"
label_made_with: "Fait avec Static Site Generator"
slug_made_with: "fait-avec-static-site-generator/"
sample_badge: "Produit fictif"
slug_install: "installation"
slug_quickstart: "demarrage-rapide"
slug_config: "configuration"
slug_auth: "authentification"
slug_search: "recherche"
slug_a11y: "accessibilite"
slug_api: "api"
slug_sdks: "sdk"
slug_apps: "applications"
slug_ref: "reference"
slug_changes: "notes-de-version"
cur_install: ""
cur_quickstart: ""
cur_config: ""
cur_auth: ""
cur_search: " aria-current=\"page\""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Fonctionnement de la recherche et des réponses | Docs"
description: "Comment la recherche du thème Docs classe les sections par BM25, racines, synonymes et vecteurs de mots, et comment les réponses citent leurs sources."
keywords: "recherche sémantique documentation, demander à la documentation"
schema: "page"
changefreq: "weekly"
layout: "doc"
translation_key: "search"
headline: "Fonctionnement de la recherche et des réponses"
lead: "La recherche lit des questions en langage courant et classe les sections dans le navigateur. « Demander à la documentation » répond en citant ces sections, chacune avec sa source."
crumb: "Recherche et réponses"
group_label: "Concepts"
toc_1: "Ce que lit la recherche"
toc_1_id: "ce-que-lit-la-recherche"
toc_2: "Comment les résultats sont classés"
toc_2_id: "comment-les-resultats-sont-classes"
toc_3: "Comment répond « Demander à la documentation »"
toc_3_id: "comment-repond-demander-a-la-documentation"
toc_4: "Agents et copie en Markdown"
toc_4_id: "agents-et-copie-en-markdown"
toc_5: "Clavier"
toc_5_id: "clavier"
toc_6: "Questions"
toc_6_id: "questions"
faq_1_q: "La recherche envoie-t-elle ma requête quelque part ?"
faq_1_a: "Non. L'index est un fichier du même site, chargé à la première utilisation du champ de recherche, et la correspondance s'effectue dans le navigateur."
faq_2_q: "« Demander à la documentation » utilise-t-il un modèle de langage ?"
faq_2_a: "Non. Il choisit et cite des phrases de la documentation, avec la source de chacune. Il ne peut pas inventer une étape qu'aucune page ne décrit."
faq_3_q: "Quelle est la taille de l'index ?"
faq_3_a: "L'index français de cette démonstration pèse environ 75 Ko, 23 Ko compressé, et ne se charge qu'à la première utilisation du champ de recherche. Le script de construction affiche la taille de chaque index, pour que le coût reste visible à mesure que la documentation grandit."
faq_4_q: "Cela fonctionne-t-il sans JavaScript ?"
faq_4_a: "Les pages, la navigation, le sommaire et le code fonctionnent sans scripts. La recherche et les réponses demandent JavaScript : le champ de recherche est masqué quand les scripts sont désactivés."
prev_href: "/docs/fr/applications/"
prev_label: "Bureau et ligne de commande"
next_href: "/docs/fr/accessibilite/"
next_label: "Accessibilité"
md_url: "/docs/fr/recherche.md"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/recherche.md"
related_1_href: "/docs/fr/notes-de-version/"
related_1_label: "Historique des versions"
related_2_href: "/docs/fr/fait-avec-static-site-generator/"
related_2_label: "La chaîne d’outils sous la documentation Docs"
related_3_href: "/docs/fr/installation/"
related_3_label: "Installer le thème"
---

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

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Remarque</strong> Les réponses sont extraites, pas générées. Aucun modèle de langage ne tourne et rien n'est envoyé à un serveur : une réponse ne peut dire que ce qu'une page dit déjà. Quand aucune section ne correspond assez bien, le panneau le signale et liste les pages les plus proches.</p>
</div>

## Agents et copie en Markdown

Chaque page de documentation propose « Copier la page » et « Voir en Markdown », qui servent une copie Markdown simple de la page, écrite par le même script. La racine du site porte `llms.txt`, un court index de toutes les pages selon la proposition llms.txt, et `llms-full.txt` avec toutes les pages dans l'ordre de lecture, pour qu'un assistant lise toute la documentation en une requête.

## Clavier

| Touche | Action |
| --- | --- |
| `/` ou `Ctrl K` (`⌘ K` sur Mac) | Placer le curseur dans la recherche depuis n'importe où |
| `↑` et `↓` | Parcourir les résultats |
| `Entrée` | Ouvrir la section choisie |
| `Échap` | Fermer les résultats, puis quitter le champ |

<section class="faq" aria-labelledby="questions">
<h2 id="questions" class="faq-title">Questions</h2>
<div class="faq-list">
<details class="faq-item"><summary>La recherche envoie-t-elle ma requête quelque part ?</summary><div class="faq-answer"><p>Non. L'index est un fichier du même site, chargé à la première utilisation du champ de recherche, et la correspondance s'effectue dans le navigateur.</p></div></details>
<details class="faq-item"><summary>« Demander à la documentation » utilise-t-il un modèle de langage ?</summary><div class="faq-answer"><p>Non. Il choisit et cite des phrases de la documentation, avec la source de chacune. Il ne peut pas inventer une étape qu'aucune page ne décrit.</p></div></details>
<details class="faq-item"><summary>Quelle est la taille de l'index ?</summary><div class="faq-answer"><p>L'index français de cette démonstration pèse environ 75 Ko, 23 Ko compressé, et ne se charge qu'à la première utilisation du champ de recherche. Le script de construction affiche la taille de chaque index, pour que le coût reste visible à mesure que la documentation grandit.</p></div></details>
<details class="faq-item"><summary>Cela fonctionne-t-il sans JavaScript ?</summary><div class="faq-answer"><p>Les pages, la navigation, le sommaire et le code fonctionnent sans scripts. La recherche et les réponses demandent JavaScript : le champ de recherche est masqué quand les scripts sont désactivés.</p></div></details>
</div>
</section>
