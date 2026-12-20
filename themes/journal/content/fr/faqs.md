---
name: "Journal"
short_name: "Journal"
title: "Questions sur la journalisation structurée | Journal"
description: "Réponses courtes sur Journal : enregistrements perdus lors d'un plantage, destinations, appels existants, agents IA et licence."
keywords: "faq, journalisation structurée, mcp"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions sur Journal"
lead: "Les réponses courtes d'abord ; les autres pages donnent le détail."
nav_faqs: "true"
brand_name: "Journal"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de journalisation structurée : les enregistrements passent à un fil d'arrière-plan par un tampon circulaire et sont écrits dans le format choisi."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
manual_url: "https://example.com/your-library/manual/"
manual_label: "Manuel"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Journal est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "journalisation-hors-du-fil-appelant"
nav_feature_1_title: "Journalisation hors du fil"
nav_feature_1_desc: "Un tampon circulaire côté appelant, le formatage en arrière-plan."
nav_feature_2_anchor: "formats-de-sortie-structures"
nav_feature_2_title: "Formats de sortie"
nav_feature_2_desc: "JSON, logfmt, OTLP et d'autres, par enregistrement."
nav_feature_3_anchor: "masquage"
nav_feature_3_title: "Masquage"
nav_feature_3_desc: "Jetons et e-mails masqués avant l'écriture."
nav_feature_4_anchor: "des-journaux-pour-les-agents-ia-via-mcp"
nav_feature_4_title: "Serveur MCP"
nav_feature_4_desc: "Les fichiers journaux comme outils pour les agents IA."
nav_start_desc: "Ajoutez la bibliothèque et écrivez un premier enregistrement."
nav_guide_desc: "Enregistrements, niveaux, formats et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de journalisation."
nav_performance_desc: "Ce que coûte un appel de journalisation à l'appelant."
footer_feature_1_anchor: "journalisation-hors-du-fil-appelant"
footer_feature_1_label: "Journalisation hors du fil"
footer_feature_2_anchor: "formats-de-sortie-structures"
footer_feature_2_label: "Formats de sortie"
footer_feature_3_anchor: "journaux-natifs-du-systeme"
footer_feature_3_label: "Journaux du système"
footer_feature_4_anchor: "masquage"
footer_feature_4_label: "Masquage"
footer_feature_5_anchor: "export-opentelemetry"
footer_feature_5_label: "Export OpenTelemetry"
footer_feature_6_anchor: "des-journaux-pour-les-agents-ia-via-mcp"
footer_feature_6_label: "Serveur MCP"
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Journal"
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
label_see_features: "Voir les fonctionnalités"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
label_platforms: "Plateformes et cibles"
---
## Qu'est-ce que Journal ?

Une bibliothèque libre de journalisation structurée pour Rust, qui formate et écrit les enregistrements dans un fil d'arrière-plan.

## Un plantage peut-il perdre des enregistrements ?

Les enregistrements encore dans le tampon lorsque le processus s'interrompt brutalement sont perdus. Libérer le garde renvoyé par init les vide lors d'une sortie normale.

## Où vont mes enregistrements ?

Au journal unifié sur macOS, à journald sur Linux et sur la sortie standard ailleurs, sauf si vous choisissez une autre destination.

## Puis-je garder mes appels de journalisation existants ?

Oui. Des passerelles transmettent les appels faits avec les façades de journalisation courantes, si bien que le code existant continue de fonctionner.

## Un agent IA peut-il lire mes journaux ?

Oui, grâce au serveur MCP, qui expose les fichiers journaux comme outils sur stdio ou HTTP.

## Combien coûte-t-elle, et sous quelle licence ?

Rien. Journal est un logiciel libre sous licence MIT.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que Journal ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Une bibliothèque libre de journalisation structurée pour Rust, qui formate et écrit les enregistrements dans un fil d'arrière-plan."
      }
    },
    {
      "@type": "Question",
      "name": "Un plantage peut-il perdre des enregistrements ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Les enregistrements encore dans le tampon lorsque le processus s'interrompt brutalement sont perdus. Libérer le garde renvoyé par init les vide lors d'une sortie normale."
      }
    },
    {
      "@type": "Question",
      "name": "Où vont mes enregistrements ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Au journal unifié sur macOS, à journald sur Linux et sur la sortie standard ailleurs, sauf si vous choisissez une autre destination."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je garder mes appels de journalisation existants ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Des passerelles transmettent les appels faits avec les façades de journalisation courantes, si bien que le code existant continue de fonctionner."
      }
    },
    {
      "@type": "Question",
      "name": "Un agent IA peut-il lire mes journaux ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui, grâce au serveur MCP, qui expose les fichiers journaux comme outils sur stdio ou HTTP."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-elle, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. Journal est un logiciel libre sous licence MIT."
      }
    }
  ]
}
</script>
