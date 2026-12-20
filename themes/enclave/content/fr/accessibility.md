---
name: "Enclave"
short_name: "Enclave"
title: "Accessibilité du site de cryptographie | Enclave"
description: "Comment le site d'Enclave est conçu et testé pour l'accessibilité, dont son tableau des paramètres et son exemple d'échange de clés."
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
headline: "L'accessibilité sur le site d'Enclave"
lead: "Une documentation de sécurité doit être lisible par tous ceux qui la déploient. Le site vise les WCAG 2.2 AA, avec un contraste AAA."
brand_name: "Enclave"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de cryptographie post-quantique qui implémente l'encapsulation de clé ML-KEM (FIPS 203)."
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
licence_note: "Enclave est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "ml-kem-key-encapsulation"
nav_feature_1_title: "ML-KEM"
nav_feature_1_desc: "Trois jeux de paramètres derrière un seul trait."
nav_feature_2_anchor: "known-answer-tests"
nav_feature_2_title: "Tests à réponse connue"
nav_feature_2_desc: "Vérifiée avec les vecteurs de test publiés."
nav_feature_3_anchor: "constant-time-arithmetic"
nav_feature_3_title: "Canaux auxiliaires temporels"
nav_feature_3_desc: "Ni branchement ni division sur les valeurs secrètes."
nav_feature_4_anchor: "webassembly-and-no-std"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "Des liaisons pour les navigateurs et JavaScript."
nav_start_desc: "Ajoutez la bibliothèque et faites un premier échange de clés."
nav_guide_desc: "Types, jeux de paramètres et options de compilation."
nav_migration_desc: "Passer d'une version de la bibliothèque à une autre."
nav_performance_desc: "Mesurer les temps sur votre matériel."
footer_feature_1_anchor: "ml-kem-key-encapsulation"
footer_feature_1_label: "ML-KEM"
footer_feature_2_anchor: "known-answer-tests"
footer_feature_2_label: "Tests à réponse connue"
footer_feature_3_anchor: "constant-time-arithmetic"
footer_feature_3_label: "Canaux auxiliaires temporels"
footer_feature_4_anchor: "no-unsafe-code"
footer_feature_4_label: "Aucun code unsafe"
footer_feature_5_anchor: "secrets-wiped-on-drop"
footer_feature_5_label: "Secrets effacés"
footer_feature_6_anchor: "webassembly-and-no-std"
footer_feature_6_label: "WebAssembly"
---
## La présentation du contenu

- Le tableau des jeux de paramètres du [guide de l'API](/fr/guide/), avec
  les tailles de clés et de chiffrés en octets, utilise des cellules
  d'en-tête : chaque taille est annoncée avec son jeu de paramètres et sa
  colonne.
- L'exemple d'échange de clés de la [page de démarrage](/fr/getting-started/)
  est du texte sélectionnable, pas une image : on peut le copier,
  l'agrandir ou le faire lire à voix haute.
- Le modèle de menace de la [page sécurité](/fr/security/) est rédigé en
  listes simples sous des titres en forme de questions, dans un ordre de
  titres strict.

## Le comportement des pages

- Un lien d'évitement passe le menu, et le menu s'ouvre au clavier ; ses
  liens fonctionnent sans JavaScript.
- Textes et commandes atteignent les rapports de contraste AAA en mode clair
  et sombre, et les cibles mesurent au moins 44 sur 44 pixels CSS.
- Les pages se réorganisent à 320 pixels CSS sans défilement horizontal.

## La vérification

La génération de la galerie de thèmes contrôle sur chaque page le
contraste, la taille des cibles, l'ordre des titres, les repères, la
réorganisation et les noms accessibles, et s'arrête au moindre échec.

## Signaler un obstacle

Écrivez par la [page contact](/fr/contact/) ou à hello@example.com, en
nommant la page et le problème. Vous recevrez une réponse.
