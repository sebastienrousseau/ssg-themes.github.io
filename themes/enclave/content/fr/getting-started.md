---
name: "Enclave"
short_name: "Enclave"
title: "Un premier échange de clés ML-KEM en Rust | Enclave"
description: "Ajoutez Enclave à un projet Rust, générez une paire de clés ML-KEM-768, encapsulez un secret et vérifiez que les deux parties ont les mêmes 32 octets."
keywords: "démarrage, ML-KEM, rust, échange de clés"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Démarrage"
headline: "Votre premier échange de clés"
lead: "D'un projet vide à un secret partagé en quelques minutes."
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
## De quoi ai-je besoin ?

Une chaîne d'outils Rust stable récente et Cargo.

## Comment l'ajouter ?

```sh
cargo add your-library
```

## Comment s'accorder sur un secret partagé ?

```rust
use your_library::{KemCore, MlKem768};

fn main() -> Result<(), your_library::Error> {
    let mut rng = your_library::os_rng();
    let (dk, ek) = MlKem768::generate(&mut rng)?;
    let (ct, ss_sender) = ek.encapsulate(&mut rng)?;
    let ss_receiver = dk.decapsulate(&ct);
    assert_eq!(ss_sender, ss_receiver);
    Ok(())
}
```

Le destinataire garde `dk` et publie `ek`. L'expéditeur envoie `ct`, et les
deux côtés détiennent alors le même secret de 32 octets.

## Et ensuite ?

Le [guide de l'API](/fr/guide/) présente les types et les options de
compilation, et la [page sécurité](/fr/security/) ce contre quoi la
bibliothèque protège.
