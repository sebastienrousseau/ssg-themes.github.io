---
name: "Your library"
short_name: "Your library"
title: "Déclaration d'accessibilité | Your library"
description: "Comment ce site est conçu et vérifié pour l'accessibilité, et comment signaler un obstacle."
keywords: "accessibilité, wcag, déclaration d'accessibilité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibilité"
headline: "Déclaration d'accessibilité"
lead: "Ce site vise le niveau AA des WCAG 2.2, et le niveau AAA pour le contraste."
brand_name: "Your library"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de nombres aléatoires : un générateur par défaut rapide, des moteurs optionnels dont un cryptographiquement sûr, des lois de probabilité et des suites quasi aléatoires."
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
licence_note: "Your library est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "a-fast-default-generator"
nav_feature_1_title: "Un défaut rapide"
nav_feature_1_desc: "Un petit état, amorcé par le système d'exploitation."
nav_feature_2_anchor: "choosing-a-backend"
nav_feature_2_title: "Plusieurs moteurs"
nav_feature_2_desc: "Rapide, compact ou cryptographiquement sûr."
nav_feature_3_anchor: "reproducible-sequences"
nav_feature_3_title: "Suites reproductibles"
nav_feature_3_desc: "Graines, instantanés et flux séparés."
nav_feature_4_anchor: "no-std-and-webassembly"
nav_feature_4_title: "no_std et WebAssembly"
nav_feature_4_desc: "Compilations embarquées et wasm32 vérifiées en CI."
nav_start_desc: "Ajoutez la bibliothèque et tirez un premier nombre."
nav_guide_desc: "Méthodes, moteurs et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de nombres aléatoires."
nav_performance_desc: "Chronométrer chaque moteur sur votre matériel."
footer_feature_1_anchor: "a-fast-default-generator"
footer_feature_1_label: "Générateur par défaut"
footer_feature_2_anchor: "choosing-a-backend"
footer_feature_2_label: "Moteurs"
footer_feature_3_anchor: "distributions"
footer_feature_3_label: "Lois de probabilité"
footer_feature_4_anchor: "reproducible-sequences"
footer_feature_4_label: "Suites reproductibles"
footer_feature_5_anchor: "quasi-random-sequences"
footer_feature_5_label: "Suites quasi aléatoires"
footer_feature_6_anchor: "no-std-and-webassembly"
footer_feature_6_label: "no_std et WebAssembly"
---
## Comment le site est-il conçu pour l'accessibilité ?

- Chaque page a un lien d'évitement, un seul repère principal et une
  hiérarchie de titres logique.
- Le menu et ses panneaux sont des boutons utilisables au clavier, et les
  liens qu'ils contiennent fonctionnent sans JavaScript.
- Les textes et les commandes respectent les rapports de contraste AAA en
  mode clair comme en mode sombre.
- Les cibles tactiles mesurent au moins 44 sur 44 pixels CSS.
- La mise en page s'adapte jusqu'à 320 pixels CSS sans défilement
  horizontal.

## Comment est-ce vérifié ?

Chaque génération lance des contrôles d'accessibilité automatiques sur
toutes les pages, et l'audit du générateur signale tout problème trouvé.

## Comment signaler un obstacle ?

Utilisez la [page contact](/fr/contact/) ou écrivez à hello@example.com.
Indiquez la page et ce qui vous a gêné ; vous recevrez une réponse.
