---
name: "Entropy"
short_name: "Entropy"
title: "Accessibilité du site de nombres aléatoires | Entropy"
description: "Comment le site d'Entropy est conçu et testé pour l'accessibilité, des tableaux de moteurs au menu, et comment nous signaler un obstacle."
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
headline: "Lire le site d'Entropy sans obstacle"
lead: "Chaque page vise le niveau AA des WCAG 2.2, et les couleurs atteignent le contraste AAA en mode clair comme en mode sombre."
brand_name: "Entropy"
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
licence_note: "Entropy est un logiciel libre sous licence MIT."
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
## Ce qui est prévu

- La comparaison des moteurs de la [page fonctionnalités](/fr/features/) et
  le tableau des constructeurs du [guide de l'API](/fr/documentation/)
  utilisent des cellules d'en-tête : les aides techniques lisent chaque
  valeur avec le nom de sa colonne.
- L'exemple du lancer de dé de la [page de démarrage](/fr/getting-started/)
  est du texte dans un bloc de code, que l'on peut sélectionner, copier et
  agrandir.
- Au clavier, le lien d'évitement mène droit au contenu, le menu s'ouvre
  sans souris, et ses liens marchent même sans JavaScript.
- Les titres suivent un ordre strict, dans un seul repère principal par
  page.
- Les couleurs respectent les rapports de contraste AAA dans les deux modes,
  et les cibles tactiles mesurent au moins 44 sur 44 pixels CSS.
- À 320 pixels CSS de large, le contenu passe sur une colonne sans
  défilement horizontal.

## Comment le savons-nous ?

La génération de la galerie de thèmes teste chaque page : contraste, taille
des cibles, ordre des titres, repères, réorganisation et noms accessibles.
Un seul échec fait échouer la génération.

## Signalez-nous un obstacle

Passez par la [page contact](/fr/contact/) ou écrivez à hello@example.com,
avec l'adresse de la page et ce qui n'a pas fonctionné. Quelqu'un vous
répondra.
