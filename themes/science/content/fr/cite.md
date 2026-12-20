---
name: "Science"
short_name: "Science"
title: "Citer Science et refaire un résultat | Science"
description: "Comment citer Science dans un article avec BibTeX ou CITATION.cff, que noter pour que d'autres refassent vos calculs, et des exemples de travaux."
keywords: "citer un logiciel, bibtex, citation.cff, reproductibilité, logiciel de recherche"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "cite"
schema: "page"
changefreq: "monthly"
eyebrow: "Citer"
headline: "Citer Science et rendre vos résultats reproductibles"
lead: "Citer la version exacte utilisée crédite les mainteneurs et indique à vos lecteurs quels nombres attendre."
nav_cite: "true"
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

## Comment la citer ?

Citez la version utilisée. Cette entrée BibTeX correspond à la 1.1.0 :

```bibtex
@software{science_1_1_0,
  author  = {Example Co and contributors},
  title   = {Science: random sampling for scientific Rust},
  version = {1.1.0},
  year    = {2026},
  url     = {https://example.com/your-library/source/}
}
```

## Existe-t-il un fichier CITATION.cff ?

Oui, à la racine du dépôt : les hébergeurs de code qui lisent le format
Citation File Format proposent alors la référence directement.

```text
cff-version: 1.2.0
message: "If you use this software, please cite it as below."
title: "Science: random sampling for scientific Rust"
version: 1.1.0
authors:
  - name: "Example Co and contributors"
repository-code: "https://example.com/your-library/source/"
license: MIT
```

## Que noter pour qu'un résultat soit reproductible ?

- La version de Science, figée dans `Cargo.lock`.
- Chaque graine passée à `Random::from_u64_seed`.
- Les options de compilation de `Cargo.toml`, car certaines changent le
  moteur utilisé.
- La chaîne Rust, donnée par `rustc --version`.

La même graine donne la même suite sur chaque plateforme. Quand une version
modifie une suite à graine, le [journal des modifications](/fr/changelog/)
le signale, comme la 1.1.0 l'a fait pour les entiers bornés.

## Qui la cite ?

Ces références sont des exemples fictifs qui montrent le format. Un vrai site
liste les travaux qui citent la bibliothèque, avec un lien vers chacun.

1. Example, A. et Placeholder, B. (2026). *Intégration quasi-Monte-Carlo en
   Rust*. Sample Journal of Computation, 1(1).
2. Sample, C. (2026). *Simulation à graine fixe pour des modèles écologiques
   reproductibles*. Example Proceedings, 12.
3. Placeholder, D. et al. (2025). *Une étude bootstrap à graines fixes*.
   Sample Letters in Statistics, 4(2).
