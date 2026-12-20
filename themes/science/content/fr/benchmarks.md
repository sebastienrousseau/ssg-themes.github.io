---
name: "Science"
short_name: "Science"
title: "Chronométrer chaque moteur aléatoire | Science"
description: "Comment chronométrer les moteurs Xoshiro256++, PCG et ChaCha20 de Science sur votre matériel, et pourquoi les tests statistiques comptent autant."
keywords: "mesures de performance, performances, vitesse du générateur"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Chronométrer les moteurs de Science"
lead: "Chaque moteur arbitre autrement entre vitesse, taille d'état et sécurité : mesurez-les sur le matériel visé."
nav_benchmarks: "true"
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
## Que tirent les bancs d'essai ?

Des entiers dans un intervalle, des flottants dans [0, 1) et des blocs
d'octets aléatoires, pour chaque moteur : Xoshiro256++, PCG32, PCG64 et
ChaCha20.

## Comment les lancer ?

```sh
cargo bench --all-features
```

`--all-features` compile les moteurs optionnels pour les comparer côte à
côte. Laissez la machine au repos pendant la mesure.

## Le moteur le plus rapide est-il le meilleur ?

Pas à lui seul. La suite de tests soumet la sortie de chaque moteur à des
batteries de tests statistiques reconnues, et un moteur qui en échoue une
n'est pas publié. Pour les secrets, seul ChaCha20 convient, quelle que soit
sa vitesse.

## Comment présenter les chiffres ?

Sous forme de tableau, avec la méthode à côté. Les chiffres ci-dessous sont
des données d'exemple qui montrent le format ; ce ne sont pas des mesures,
et seuls ceux de votre machine ont un sens.

| Générateur | Temps pour tirer 10⁸ doubles (ms, exemple) |
| :--- | ---: |
| Xoshiro256++ | 210 |
| PCG64 | 240 |
| PCG32 | 280 |
| ChaCha20 | 610 |

Indiquez ces quatre éléments avec chaque tableau :

- **Machine :** modèle de processeur, nombre de cœurs et mémoire.
- **Compilation :** `rustc --version` et le profil de compilation.
- **Commande :** la ligne `cargo bench` exacte, avec ses options.
- **Date :** le jour de la mesure, car les chaînes de compilation évoluent.
