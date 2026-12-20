---
title: "Installer Document et modifier un fichier | Document"
description: "Ajoutez la bibliothèque Document ou son outil en ligne de commande, renommez un élément d’un fichier d’exemple, puis découvrez les limites par défaut."
keywords: "installer document, première modification, limites d’entrée"
layout: "doc"
language: "fr"
translation_key: "getting-started"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Premiers pas avec Document"
lead: "Installez la bibliothèque, analysez un fichier, modifiez un élément et réécrivez-le."
prev_href: "/fr/"
prev_label: "Accueil"
next_href: "/fr/formats/"
next_label: "Formats"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "Votre première modification"
toc_2_id: "first"
toc_3: "Limites"
toc_3_id: "limits"
name: "Document"
short_name: "Document"
author: "Mainteneurs de Document"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/fr/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: ""
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "Page d’accueil du thème Document, avec ses onglets de code et son tableau comparatif"
org_type: "Organization"
org_name: "Mainteneurs de Document"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Document"
software_description: "Une bibliothèque d’exemple fictive qui analyse, modifie et réécrit des documents balisés en conservant leur mise en forme, avec un langage de requête, un outil en ligne de commande et une version pour le navigateur."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Document CLI"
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
footer_note: "Document est une bibliothèque d’édition fictive qui sert à présenter ce thème. Le contenu d’exemple est publié sous licence MIT."
side_1_cur: " aria-current=\"page\""
side_2_cur: ""
side_3_cur: ""
---

<h2 id="install">Installation</h2>

Ajoutez Document à un projet Rust :

```toml
[dependencies]
document = "1.0"
```

Ou installez l’outil en ligne de commande pour modifier des fichiers depuis un terminal :

```bash
cargo install document-cli
```

<h2 id="first">Votre première modification</h2>

Analysez une chaîne, renommez un élément et écrivez le résultat. Tout ce que vous n’avez pas touché, de l’ordre des attributs aux guillemets, ressort tel quel :

```rust
let mut doc = document::parse("<note><to>Ada</to></note>")?;
doc.rename("/note/to", "recipient")?;
println!("{}", doc.write());
```

<h2 id="limits">Limites</h2>

Les valeurs par défaut conviennent aux entrées non fiables. Ne relevez une limite que pour des fichiers que vous produisez vous-même.

| Limite | Par défaut | Ce qu’elle protège |
| :--- | :--- | :--- |
| Profondeur | 256 | La pile, contre les imbrications profondes |
| Taille | 64 Mo | La mémoire, contre les fichiers démesurés |
| Entités | Désactivées | La mémoire, contre l’expansion d’entités |
