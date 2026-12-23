---
name: "Science"
short_name: "Science"
title: "Questions sur le hasard en Rust | Science"
description: "Réponses courtes sur Science : sécurité, mêmes nombres à chaque exécution, builds no_std, choix d'un moteur et licence."
keywords: "faq, nombres aléatoires, reproductible, no_std"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions sur Science"
lead: "Des réponses courtes sur la sécurité, les tirages reproductibles, no_std, le choix du moteur et la licence. Les autres pages donnent le détail."
nav_faqs: "true"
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

<section class="faq" aria-labelledby="faq-heading">
<h2 id="faq-heading" class="faq-title">Utiliser Science</h2>
<div class="faq-list">
<details class="faq-item"><summary>Qu'est-ce que Science ?</summary><div class="faq-answer"><p>Une bibliothèque libre de nombres aléatoires pour Rust. Elle offre un générateur rapide par défaut, des moteurs en option, des lois de probabilité et des suites quasi aléatoires.</p></div></details>
<details class="faq-item"><summary>Est-elle cryptographiquement sûre ?</summary><div class="faq-answer"><p>Le générateur par défaut ne l'est pas. Activez l'option crypto et utilisez Random::new_secure() pour les secrets.</p></div></details>
<details class="faq-item"><summary>Puis-je obtenir les mêmes nombres à chaque exécution ?</summary><div class="faq-answer"><p>Oui. Amorcez vous-même le générateur avec from_u64_seed : la suite est la même à chaque exécution et sur chaque plateforme.</p></div></details>
<details class="faq-item"><summary>Fonctionne-t-elle sans la bibliothèque standard ?</summary><div class="faq-answer"><p>Oui. Sans les fonctionnalités par défaut, le cœur se compile pour les cibles embarquées et wasm32 sans allocateur.</p></div></details>
<details class="faq-item"><summary>Quel moteur choisir ?</summary><div class="faq-answer"><p>Le moteur par défaut pour les simulations, les jeux et les tests ; PCG quand la mémoire est comptée ; ChaCha20 pour tout ce qui est secret.</p></div></details>
<details class="faq-item"><summary>Combien coûte-t-elle, et sous quelle licence ?</summary><div class="faq-answer"><p>Rien. Science est un logiciel libre sous licence MIT.</p></div></details>
</div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que Science ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Une bibliothèque libre de nombres aléatoires pour Rust. Elle offre un générateur rapide par défaut, des moteurs en option, des lois de probabilité et des suites quasi aléatoires."
      }
    },
    {
      "@type": "Question",
      "name": "Est-elle cryptographiquement sûre ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Le générateur par défaut ne l'est pas. Activez l'option crypto et utilisez Random::new_secure() pour les secrets."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je obtenir les mêmes nombres à chaque exécution ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Amorcez vous-même le générateur avec from_u64_seed : la suite est la même à chaque exécution et sur chaque plateforme."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-elle sans la bibliothèque standard ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Sans les fonctionnalités par défaut, le cœur se compile pour les cibles embarquées et wasm32 sans allocateur."
      }
    },
    {
      "@type": "Question",
      "name": "Quel moteur choisir ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Le moteur par défaut pour les simulations, les jeux et les tests ; PCG quand la mémoire est comptée ; ChaCha20 pour tout ce qui est secret."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-elle, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. Science est un logiciel libre sous licence MIT."
      }
    }
  ]
}
</script>
