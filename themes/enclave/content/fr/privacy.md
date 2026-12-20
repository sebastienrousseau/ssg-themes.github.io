---
name: "Enclave"
short_name: "Enclave"
title: "Confidentialité du site et de vos clés | Enclave"
description: "Ce que le site d'Enclave conserve sur vous, ce que devient un message de contact, et pourquoi la bibliothèque n'envoie jamais de clés ni de secrets."
keywords: "confidentialité, politique de confidentialité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "privacy"
schema: "page"
changefreq: "monthly"
eyebrow: "Confidentialité"
headline: "Ce qu'Enclave voit, sur le site et dans votre programme"
lead: "Le site garde une préférence. La bibliothèque ne voit vos clés qu'en mémoire, et les efface quand elles sont libérées."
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
## Le site

Votre choix de thème clair, sombre ou système est gardé dans le stockage
local de votre navigateur. Aucun cookie, aucune mesure d'audience.

## L'hébergeur

Un hébergeur sert les fichiers statiques et traite les données de requête,
comme votre adresse IP.

## Un message de contact

Votre nom, votre adresse e-mail et votre message vont au service de
formulaires du site, et ne servent qu'à vous répondre.

## La bibliothèque

Enclave ne fait aucune requête réseau. Les clés et les secrets partagés
restent dans votre processus : les clés de décapsulation et les secrets
partagés sont écrasés à leur libération et s'affichent `[REDACTED]`, pour ne
pas finir par accident dans des journaux.
