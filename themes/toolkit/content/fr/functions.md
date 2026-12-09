---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Fonctions | Your Library"
description: "Les six modules de Your Library, ce que fait chacun et le type par lequel commencer."
keywords: "modules Your Library, fonctions utilitaires Rust, dates, hachage, journalisation, codes QR, nombres aléatoires"
eyebrow: "Fonctions"
headline: "Six modules, une tâche chacun"
lead: "Chaque module de Your Library fonctionne seul. Importez celui dont vous avez besoin et laissez le reste de côté."
lang_code: "FR"
locale_path: "/fr/"
label_skip: "Aller au contenu principal"
label_home: "Accueil Your Library"
label_menu: "Menu"
label_nav: "Principale"
label_langs: "Langue"
label_theme: "Thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
nav_home_label: "Accueil"
nav_functions_label: "Fonctions"
nav_qrcode_label: "Codes QR"
nav_about_label: "À propos"
foot_library: "Bibliothèque"
foot_docs: "Référence de l'API"
foot_project: "Projet"
foot_source: "Code source"
foot_releases: "Versions"
foot_readme: "README"
foot_site: "Ce site"
foot_site_source: "Code du site"
foot_sitemap: "Plan du site"
foot_licence: "Your Library est un logiciel libre sous licence MIT."
foot_built: "Réalisé avec"
cta_primary: "Parcourir les fonctions"
cta_secondary: "Référence de l’API"
cta_source: "Voir le code source"
cta_home: "Aller à l'accueil"
nav_functions: "true"
alt_en: "/functions/"
en_current: ""
alt_de: "/de/functions/"
de_current: ""
alt_es: "/es/functions/"
es_current: ""
alt_fr: "/fr/functions/"
fr_current: " aria-current=\"true\""
brand_name: "Your Library"
brand_word: "Your"
brand_word_accent: " Library"
software_name: "your-library"
software_language: "Rust"
software_platform: "Rust stable"
software_version: "1.0.0"
license_json: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
releases_url: "https://example.com/your-library/releases/"
readme_url: "https://example.com/your-library/readme/"
docs_url: "https://example.com/your-library/docs/"
package_url: "https://example.com/your-library/package/"
site_repo_url: "https://example.com/your-library/website/"
author_url: "https://example.com/"
author_same_as: "https://example.com/maintainers/"
copyright_years: "2026"
copyright_holder: "The maintainers"
copyright_url: "https://example.com/"
og_image_url: "https://cloudcdn.pro/stocks/images/circuit_board_cityscape-1200.webp"
og_image_width: "1200"
og_image_height: "742"
software_description: "Une bibliothèque Rust de petites fonctions utilitaires pour les dates, le hachage, la journalisation, les codes QR et les nombres aléatoires."
package_label: "Paquet"
---
## Modules

| Module | Ce qu’il fait | Commencer par |
| --- | --- | --- |
| `date` | Analyser, vérifier et formater dates et heures | `DateTime` |
| `hash` | Hacher et vérifier des mots de passe | `Hash` |
| `qr` | Codes QR en PNG ou SVG | `QrCode` |
| `log` | Journaux d’application dans plusieurs formats | `Logger` |
| `random` | Nombres pseudo-aléatoires rapides | `Random` |
| `common` | Constantes mathématiques et autres constantes communes | `constants` |

## Choisir les modules

Chaque module est une option de compilation. Désactivez les options par
défaut et listez celles que vous utilisez :

```toml
[dependencies]
your-library = { version = "1", default-features = false, features = ["date", "qr"] }
```

## Deux mises en garde

- **Nombres aléatoires.** Le module `random` est rapide mais pas sûr sur
  le plan cryptographique. Ne l’utilisez pas pour des clés, des jetons ou
  des mots de passe.
- **Hachage.** Stockez les mots de passe avec le hachage de mots de passe
  du module `hash` (par exemple Argon2), jamais avec un simple condensé
  rapide comme SHA-256.
