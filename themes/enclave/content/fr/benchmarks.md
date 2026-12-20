---
name: "Enclave"
short_name: "Enclave"
title: "Mesurer ML-KEM et tester le temps constant | Enclave"
description: "Comment chronométrer la génération de clés, l'encapsulation et la décapsulation ML-KEM d'Enclave sur votre matériel, et le test de temps constant."
keywords: "mesures de performance, performances, temps constant"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Vitesse et fuites temporelles dans Enclave"
lead: "Deux questions de temps : la vitesse de chaque opération sur votre machine, et ce que sa durée pourrait révéler."
nav_docs: "true"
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
## Quelles opérations sont mesurées ?

La génération de clés, l'encapsulation et la décapsulation, pour
ML-KEM-512, ML-KEM-768 et ML-KEM-1024.

## Lancer les bancs d'essai

```sh
cargo bench
```

Les résultats sont écrits dans un rapport HTML. Désactivez la variation de
fréquence du processeur et fermez les autres programmes, sinon la variance
masquera les vraies différences.

## Tester les fuites temporelles

Un test statistique distinct décapsule des chiffrés valides et des chiffrés
altérés, puis compare les deux distributions de durées. Si elles diffèrent,
le test échoue, car un attaquant pourrait distinguer les deux cas.

## Pourquoi aucun chiffre ici ?

La vitesse dépend du processeur et du compilateur. Publiez les chiffres du
matériel sur lequel vous déployez, pas ceux d'un autre.
