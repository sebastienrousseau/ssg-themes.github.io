---
name: "Keystone"
short_name: "Keystone"
title: "Guide de migration vers la version majeure | Keystone"
description: "Passez à la nouvelle version majeure de la bibliothèque d'exemple Keystone : exports nommés au lieu d'un export par défaut, promesses et Node.js 22."
keywords: "guide de migration, mise à jour, changements incompatibles"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer depuis la version majeure précédente"
lead: "Ce qui a changé, et la modification que chaque changement demande."
nav_migration: "true"
brand_name: "Keystone"
brand_word: "keystone"
app_id: "app"
app_name: "Keystone"
app_os: "Node.js 22 or newer, modern browsers"
app_language: "JavaScript"
app_version: "1.0.0"
app_license_url: "https://opensource.org/licenses/MIT"
app_license_url_alt: "https://www.apache.org/licenses/LICENSE-2.0"
repo_url: "https://example.com/source/"
download_url: "https://example.com/package/"
docs_url: "https://example.com/docs/"
package_url: "https://example.com/package/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
nav_feature_1_path: "features/#es-modules"
nav_feature_2_path: "features/#typescript-types"
nav_feature_3_path: "features/#zero-dependencies"
nav_feature_4_path: "features/#runs-everywhere"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "migration/"
nav_doc_4_path: "changelog/"
footer_feature_1_path: "features/#es-modules"
footer_feature_2_path: "features/#typescript-types"
footer_feature_3_path: "features/#zero-dependencies"
footer_feature_4_path: "features/#runs-everywhere"
footer_feature_5_path: "features/#small-bundle"
footer_feature_6_path: "features/#tested"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "migration/"
app_description: "Une bibliothèque JavaScript d'exemple avec modules ES, types TypeScript et aucune dépendance d'exécution, pour Node.js et le navigateur."
repo_label: "Code source"
docs_label: "Documentation en ligne"
package_label: "Registre de paquets"
nav_feature_1_title: "Modules ES"
nav_feature_1_desc: "N'importez que ce que vous utilisez."
nav_feature_2_title: "Types TypeScript"
nav_feature_2_desc: "Les déclarations sont livrées dans le paquet."
nav_feature_3_title: "Aucune dépendance"
nav_feature_3_desc: "Rien d'autre à installer ni à auditer."
nav_feature_4_title: "Partout"
nav_feature_4_desc: "Node.js, navigateurs et workers."
nav_doc_1_title: "Premiers pas"
nav_doc_1_desc: "Installer et faire un premier appel."
nav_doc_2_title: "Référence de l'API"
nav_doc_2_desc: "Chaque export et option."
nav_doc_3_title: "Migration"
nav_doc_3_desc: "Passer depuis la version majeure précédente."
nav_doc_4_title: "Journal des modifications"
nav_doc_4_desc: "Les changements des dernières versions."
footer_feature_1_label: "Modules ES"
footer_feature_2_label: "Types TypeScript"
footer_feature_3_label: "Aucune dépendance"
footer_feature_4_label: "Partout"
footer_feature_5_label: "Paquet léger"
footer_feature_6_label: "Testée"
footer_doc_1_label: "Référence de l'API"
footer_doc_2_label: "Migration"
footer_tagline: "Contenu d'exemple du thème Keystone."
---
## Export par défaut retiré

```js
// Avant
import lib from 'your-library';
lib.parse(input);

// Après
import { parse } from 'your-library';
parse(input);
```

## Les callbacks remplacés par des promesses

Chaque fonction asynchrone renvoie maintenant une promesse ; utilisez
`await`.

## Node.js minimum relevé

La bibliothèque demande Node.js 22 ou plus récent.
