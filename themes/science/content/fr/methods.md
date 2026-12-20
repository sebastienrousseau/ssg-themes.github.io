---
name: "Science"
short_name: "Science"
title: "Les méthodes et leurs mathématiques | Science"
description: "Les algorithmes de Science écrits en MathML : Xoshiro256++, entiers sans biais, flottants, tirages normaux et exponentiels, points quasi aléatoires."
keywords: "algorithmes, xoshiro256++, box-muller, quasi-monte-carlo, mathml"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "methods"
schema: "page"
changefreq: "monthly"
eyebrow: "Méthodes"
headline: "Les méthodes derrière chaque tirage"
lead: "Chaque nombre renvoyé par Science vient d'une méthode publiée. Cette page énonce chacune, avec son équation et sa source."
nav_methods: "true"
brand_name: "Science"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque d'échantillonnage aléatoire pour le calcul scientifique en Rust : générateurs à graine, lois de probabilité, suites quasi aléatoires et un moteur sûr en option."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Science est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_science: "true"
version_label: "v1.1.0"
label_methods: "Méthodes"
label_examples: "Exemples"
label_benchmarks: "Mesures"
label_cite: "Citer"
label_research: "Recherche"
label_copy: "Copier"
label_copied: "Copié"
nav_feature_1_anchor: "un-generateur-par-defaut-rapide"
nav_feature_1_title: "Un défaut rapide"
nav_feature_1_desc: "Un petit état, amorcé par le système d'exploitation."
nav_feature_2_anchor: "choisir-un-moteur"
nav_feature_2_title: "Plusieurs moteurs"
nav_feature_2_desc: "Rapide, compact ou cryptographiquement sûr."
nav_feature_3_anchor: "suites-reproductibles"
nav_feature_3_title: "Suites reproductibles"
nav_feature_3_desc: "Graines, instantanés et flux séparés."
nav_feature_4_anchor: "no-std-et-webassembly"
nav_feature_4_title: "no_std et WebAssembly"
nav_feature_4_desc: "Compilations embarquées et wasm32 vérifiées en CI."
nav_start_desc: "Ajoutez la bibliothèque et tirez un premier nombre."
nav_guide_desc: "Méthodes, moteurs et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de nombres aléatoires."
nav_performance_desc: "Chronométrer chaque moteur sur votre matériel."
footer_feature_1_anchor: "un-generateur-par-defaut-rapide"
footer_feature_1_label: "Générateur par défaut"
footer_feature_2_anchor: "choisir-un-moteur"
footer_feature_2_label: "Moteurs"
footer_feature_3_anchor: "lois-de-probabilite"
footer_feature_3_label: "Lois de probabilité"
footer_feature_4_anchor: "suites-reproductibles"
footer_feature_4_label: "Suites reproductibles"
footer_feature_5_anchor: "suites-quasi-aleatoires"
footer_feature_5_label: "Suites quasi aléatoires"
footer_feature_6_anchor: "no-std-et-webassembly"
footer_feature_6_label: "no_std et WebAssembly"
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Science"
label_theme: "Thème"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_features: "Fonctionnalités"
label_features_menu: "Menu Fonctionnalités"
label_docs: "Documentation"
label_docs_menu: "Menu Documentation"
label_security: "Sécurité"
label_faqs: "FAQ"
label_migrate: "Migrer"
label_project: "Projet"
label_site: "Site"
label_getting_started: "Premiers pas"
label_api_guide: "Guide de l'API"
label_migration: "Migration"
label_performance: "Performances"
label_about: "À propos"
label_changelog: "Journal des modifications"
label_contributing: "Contribuer"
label_contact: "Contact"
label_accessibility: "Accessibilité"
label_privacy: "Confidentialité"
label_terms: "Conditions d'utilisation"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_built_with: "Réalisé avec"
label_and: "et"
label_form_name: "Votre nom"
label_form_email: "Adresse e-mail"
label_form_email_hint: "Utilisée uniquement pour vous répondre."
label_form_message: "Votre message"
label_form_send: "Envoyer le message"
label_home_page: "Retour à l'accueil"
label_start: "Démarrer"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
label_platforms: "Plateformes et cibles"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ''
fr_current: ' aria-current="true"'
---

<h2 id="le-generateur-par-defaut">Le générateur par défaut</h2>

`Random::new()` utilise Xoshiro256++, qui conserve quatre mots de 64 bits,
s₀ à s₃, et renvoie leur somme brouillée avant chaque mise à jour :

<div class="sci-equation"><math display="block"><mtext>out</mtext><mo>=</mo><mtext>rotl</mtext><mo>(</mo><msub><mi>s</mi><mn>0</mn></msub><mo>+</mo><msub><mi>s</mi><mn>3</mn></msub><mo>,</mo><mn>23</mn><mo>)</mo><mo>+</mo><msub><mi>s</mi><mn>0</mn></msub></math><span class="sci-eqno">(1)</span></div>

Sa période est 2²⁵⁶ − 1. Il réussit les batteries de tests statistiques
usuelles, mais n'est pas cryptographiquement sûr : assez de sorties révèlent
son état.

<h2 id="entiers-sans-biais">Des entiers sans biais</h2>

Prendre un tirage *x* de 64 bits modulo *n* favorise les petites valeurs dès
que *n* ne divise pas 2⁶⁴. Science rejette tout tirage supérieur ou égal au
plus grand multiple de *n*, si bien que chaque valeur de [0, *n*) est
équiprobable :

<div class="sci-equation"><math display="block"><mi>x</mi><mo>&lt;</mo><msup><mn>2</mn><mn>64</mn></msup><mo>−</mo><mo>(</mo><msup><mn>2</mn><mn>64</mn></msup><mo lspace="0.3em" rspace="0.3em">mod</mo><mi>n</mi><mo>)</mo></math><span class="sci-eqno">(2)</span></div>

<h2 id="nombres-flottants">Les nombres flottants</h2>

Un double offre 53 bits de précision. Science garde les 53 bits de poids fort
d'un tirage et les met à l'échelle : le résultat tombe dans [0, 1) sur une
grille régulière de pas 2⁻⁵³ :

<div class="sci-equation"><math display="block"><mi>u</mi><mo>=</mo><mo>⌊</mo><mi>x</mi><mo>/</mo><msup><mn>2</mn><mn>11</mn></msup><mo>⌋</mo><mo>·</mo><msup><mn>2</mn><mrow><mo>−</mo><mn>53</mn></mrow></msup></math><span class="sci-eqno">(3)</span></div>

<h2 id="lois-de-probabilite">Les lois de probabilité</h2>

Les tirages normaux appliquent la transformation de Box et Muller à deux
tirages uniformes *u*₁ et *u*₂ :

<div class="sci-equation"><math display="block"><mi>z</mi><mo>=</mo><msqrt><mo>−</mo><mn>2</mn><mi>ln</mi><msub><mi>u</mi><mn>1</mn></msub></msqrt><mi>cos</mi><mo>(</mo><mn>2</mn><mi>π</mi><msub><mi>u</mi><mn>2</mn></msub><mo>)</mo></math><span class="sci-eqno">(4)</span></div>

Les tirages exponentiels de paramètre λ inversent la fonction de
répartition :

<div class="sci-equation"><math display="block"><mi>x</mi><mo>=</mo><mo>−</mo><mfrac><mrow><mi>ln</mi><mo>(</mo><mn>1</mn><mo>−</mo><mi>u</mi><mo>)</mo></mrow><mi>λ</mi></mfrac></math><span class="sci-eqno">(5)</span></div>

<h2 id="suites-quasi-aleatoires">Les suites quasi aléatoires</h2>

La suite de Van der Corput en base *b* renverse les chiffres *d*ₖ de *n*
autour de la virgule. Les points de Halton prennent une base première
différente par dimension ; ceux de Sobol utilisent des nombres directeurs.

<div class="sci-equation"><math display="block"><msub><mi>φ</mi><mi>b</mi></msub><mo>(</mo><mi>n</mi><mo>)</mo><mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mi>K</mi></munderover><msub><mi>d</mi><mi>k</mi></msub><msup><mi>b</mi><mrow><mo>−</mo><mi>k</mi><mo>−</mo><mn>1</mn></mrow></msup></math><span class="sci-eqno">(6)</span></div>

<h2 id="erreur-de-monte-carlo">L'erreur de Monte-Carlo</h2>

Avec *N* points aléatoires, l'erreur d'une estimation de Monte-Carlo décroît
comme

<div class="sci-equation"><math display="block"><mi>ε</mi><mo>=</mo><mi>O</mi><mo>(</mo><msup><mi>N</mi><mrow><mo>−</mo><mn>1</mn><mo>/</mo><mn>2</mn></mrow></msup><mo>)</mo></math><span class="sci-eqno">(7)</span></div>

quelle que soit la dimension. Pour une fonction à variation bornée,
l'inégalité de Koksma et Hlawka borne l'erreur de *N* points à faible
discrépance en dimension *d* par

<div class="sci-equation"><math display="block"><mi>ε</mi><mo>=</mo><mi>O</mi><mo>(</mo><msup><mrow><mo>(</mo><mi>log</mi><mi>N</mi><mo>)</mo></mrow><mi>d</mi></msup><mo>/</mo><mi>N</mi><mo>)</mo></math><span class="sci-eqno">(8)</span></div>

ce qui est plus petit pour une dimension modérée et un grand *N*. La
[page des exemples](/fr/examples/#estimer-pi) compare les deux sur une même
intégrale.

## Sources

1. Blackman, D. et Vigna, S. (2021). Scrambled linear pseudorandom number
   generators. *ACM Transactions on Mathematical Software*, 47(4).
2. Box, G. E. P. et Muller, M. E. (1958). A note on the generation of
   random normal deviates. *Annals of Mathematical Statistics*, 29(2).
3. Halton, J. H. (1960). On the efficiency of certain quasi-random
   sequences of points in evaluating multi-dimensional integrals.
   *Numerische Mathematik*, 2.
4. Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo
   Methods*. SIAM.
