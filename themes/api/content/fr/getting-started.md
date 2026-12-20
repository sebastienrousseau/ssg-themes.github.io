---
title: "Installer Smalt et contrôler un fichier | Smalt"
description: "Ajoutez Smalt à un projet ou installez son outil en ligne de commande, contrôlez un fichier d’exemple, lisez le rapport et découvrez les limites par défaut."
keywords: "installer smalt, contrôler un fichier, rapport d’erreurs"
layout: "doc"
language: "fr"
translation_key: "getting-started"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Démarrage rapide avec Smalt"
lead: "Installez le contrôleur, lancez-le sur un fichier et lisez ce qu’il signale."
prev_href: "/fr/"
prev_label: "Accueil"
next_href: "/fr/formats/"
next_label: "Formats"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "Contrôler un fichier"
toc_2_id: "first"
toc_3: "Limites"
toc_3_id: "limits"
name: "Smalt"
short_name: "Smalt"
author: "Mainteneurs de Smalt"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/fr/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: "/assets/logo.svg"
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "Page d’accueil du thème API, avec son bandeau bleu nuit et ses ondes bleues"
org_type: "Organization"
org_name: "Mainteneurs de Smalt"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Smalt"
software_description: "Une bibliothèque d’exemple fictive qui contrôle les documents balisés avant leur entrée dans une chaîne de traitement et signale chaque erreur avec sa ligne et sa colonne, depuis le code, un terminal ou le navigateur."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Smalt CLI"
app_path: "fr/getting-started/"
app_os: "Linux, macOS, Windows"
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/"
lang_1_current: ""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/"
lang_2_current: " aria-current=\"true\""
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème de couleur"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Sections de la documentation"
label_crumbs: "Fil d’Ariane"
label_pager: "Page"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_copy_md: "Copier en Markdown"
label_copy_md_title: "Copier cette page en Markdown"
label_copied: "Copié"
label_llms_title: "Index de la documentation pour les agents IA"
llms_url: "/llms.txt"
nav_home: "Accueil"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/getting-started/"
nav_2_label: "Bac à sable"
nav_2_url: "/fr/playground/"
nav_3_label: "Formats"
nav_3_url: "/fr/formats/"
nav_4_label: ""
nav_4_url: ""
nav_cta_label: "Code source"
nav_cta_url: "https://example.com/source/"
side_1_label: "Premiers pas"
side_1_url: "/fr/getting-started/"
side_2_label: "Formats"
side_2_url: "/fr/formats/"
side_3_label: "Bac à sable"
side_3_url: "/fr/playground/"
foot_1_label: "Premiers pas"
foot_1_url: "/fr/getting-started/"
foot_2_label: "Formats"
foot_2_url: "/fr/formats/"
foot_3_label: "Bac à sable"
foot_3_url: "/fr/playground/"
foot_4_label: "Licence"
foot_4_url: "/fr/licence/"
footer_note: "Smalt est une bibliothèque de contrôle fictive qui sert à présenter ce thème. Le contenu d’exemple est publié sous licence MIT."
side_1_cur: " aria-current=\"page\""
side_2_cur: ""
side_3_cur: ""
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

<h2 id="install">Installation</h2>

Ajoutez Smalt à un projet Rust :

```toml
[dependencies]
smalt = "1.0"
```

Ou installez l’outil en ligne de commande pour contrôler des fichiers dans un terminal ou une tâche de CI :

```bash
cargo install smalt-cli
```

<h2 id="first">Contrôler un fichier</h2>

Donnez à Smalt un document qui contient une erreur. Ici, l’élément `to` n’est jamais fermé :

```rust
let report = smalt::check("<note><to>Ada</note>");
for fault in report.faults() {
    println!("{}", fault);
}
```

Chaque erreur s’affiche sous la forme `ligne:colonne code message` : la sortie désigne directement la balise fautive. Commencez par un fichier assez court pour être lu d’un coup d’œil, puis passez aux fichiers que votre chaîne reçoit vraiment.

<h2 id="limits">Limites</h2>

Les valeurs par défaut sont pensées pour des fichiers que vous n’avez pas écrits. Ne levez une limite que pour une entrée de confiance.

| Limite | Par défaut | Ce qu’elle protège |
| :--- | :--- | :--- |
| Profondeur | 256 | La pile, contre les imbrications profondes |
| Taille | 64 Mo | La mémoire, contre les fichiers démesurés |
| Entités | Désactivées | La mémoire, contre l’expansion d’entités |
