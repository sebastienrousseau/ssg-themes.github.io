---
name: "Enclave"
short_name: "Enclave"
title: "Questions sur l'échange de clés post-quantique | Enclave"
description: "Réponses courtes sur Enclave : choix d'un jeu de paramètres ML-KEM, statut FIPS 140-3, builds no_std, usage depuis JavaScript et licence."
keywords: "faq, ML-KEM, no_std, WebAssembly"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions sur Enclave"
lead: "Les réponses courtes d'abord ; les autres pages donnent le détail."
nav_faqs: "true"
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
## Qu'est-ce qu'Enclave ?

Une bibliothèque Rust libre qui implémente ML-KEM, le mécanisme d'encapsulation de clé post-quantique normalisé par FIPS 203, avec les jeux de paramètres ML-KEM-512, ML-KEM-768 et ML-KEM-1024.

## Quel jeu de paramètres choisir ?

ML-KEM-768, catégorie de sécurité 3, est le choix par défaut. ML-KEM-512 a des clés plus petites en catégorie 1, et ML-KEM-1024 atteint la catégorie 5. Les trois partagent la même API.

## Est-elle validée FIPS 140-3 ?

Non. Réussir les vecteurs de test de FIPS 203 n'est pas une validation FIPS 140-3, qui porte sur un module cryptographique complet.

## Fonctionne-t-elle sans la bibliothèque standard ?

Oui. Sans les fonctionnalités par défaut, le cœur se compile pour les cibles no_std qui fournissent alloc. Vous fournissez votre propre générateur aléatoire.

## Puis-je l'utiliser depuis JavaScript ?

Oui, grâce à la crate de liaisons WebAssembly, qui encapsule ML-KEM-768.

## Combien coûte-t-elle, et sous quelle licence ?

Rien. Enclave est un logiciel libre sous licence MIT.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce qu'Enclave ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Une bibliothèque Rust libre qui implémente ML-KEM, le mécanisme d'encapsulation de clé post-quantique normalisé par FIPS 203, avec les jeux de paramètres ML-KEM-512, ML-KEM-768 et ML-KEM-1024."
      }
    },
    {
      "@type": "Question",
      "name": "Quel jeu de paramètres choisir ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ML-KEM-768, catégorie de sécurité 3, est le choix par défaut. ML-KEM-512 a des clés plus petites en catégorie 1, et ML-KEM-1024 atteint la catégorie 5. Les trois partagent la même API."
      }
    },
    {
      "@type": "Question",
      "name": "Est-elle validée FIPS 140-3 ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. Réussir les vecteurs de test de FIPS 203 n'est pas une validation FIPS 140-3, qui porte sur un module cryptographique complet."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-elle sans la bibliothèque standard ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Sans les fonctionnalités par défaut, le cœur se compile pour les cibles no_std qui fournissent alloc. Vous fournissez votre propre générateur aléatoire."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je l'utiliser depuis JavaScript ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui, grâce à la crate de liaisons WebAssembly, qui encapsule ML-KEM-768."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-elle, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. Enclave est un logiciel libre sous licence MIT."
      }
    }
  ]
}
</script>
