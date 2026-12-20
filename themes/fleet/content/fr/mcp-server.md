---
name: "Fleet"
short_name: "Fleet"
title: "Serveur MCP en lecture seule pour agents | Fleet"
description: "Le serveur MCP de l'outil d'exemple : vos clones locaux, servis en lecture seule aux agents de code."
keywords: "serveur mcp, agent de code, dépôts locaux, lecture seule"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "mcp-server"
schema: "page"
changefreq: "monthly"
eyebrow: "Serveur MCP"
headline: "Votre espace de travail local, servi aux agents de code"
lead: "fleet mcp donne à un agent tous les clones de la machine à chercher et lire, sans rien écrire sauf si vous l'autorisez."
brand_name: "Fleet"
brand_word: "Fleet"
app_id: "app"
app_name: "fleet"
app_alternate_name: "Fleet"
app_os: "macOS, Linux, Windows"
app_language: "Go"
app_license_url: "https://opensource.org/licenses/MIT"
repo_url: "https://example.com/source/"
download_url: "https://example.com/download/"
docs_url: "https://example.com/docs/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
form_origin: "https://example.com"
nav_feature_1_path: "features/#organised-layout"
nav_feature_2_path: "features/#smart-syncing"
nav_feature_3_path: "features/#mirroring"
nav_feature_4_path: "mcp-server/"
nav_use_case_1_path: "use-cases/#many-repositories"
nav_use_case_2_path: "use-cases/#coding-agents"
nav_use_case_3_path: "use-cases/#moving-hosts"
nav_use_case_4_path: "use-cases/#unattended-syncs"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "examples/"
nav_doc_4_path: "architecture/"
footer_feature_1_path: "features/#organised-layout"
footer_feature_2_path: "features/#smart-syncing"
footer_feature_3_path: "features/#exec-mode"
footer_feature_4_path: "features/#mirroring"
footer_feature_5_path: "mcp-server/"
footer_feature_6_path: "features/#symbol-lookup"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "examples/"
footer_doc_3_path: "architecture/"
footer_doc_4_path: "benchmarks/"
app_description: "Un outil en ligne de commande et un serveur MCP qui clonent les dépôts de plusieurs hébergeurs Git dans une arborescence locale ordonnée et les gardent à jour."
repo_label: "Code source"
docs_label: "Manuel"
nav_feature_1_title: "Arborescence ordonnée"
nav_feature_1_desc: "Chaque clone à un chemin prévisible."
nav_feature_2_title: "Synchronisation intelligente"
nav_feature_2_desc: "Saute le pull quand rien n'a changé."
nav_feature_3_title: "Réplication"
nav_feature_3_desc: "Poussez l'arborescence vers d'autres hébergeurs."
nav_feature_4_title: "Serveur MCP"
nav_feature_4_desc: "Vos clones locaux, en lecture seule, pour les agents."
nav_use_case_1_title: "Des centaines de dépôts"
nav_use_case_1_desc: "Une commande pour tous vos clones."
nav_use_case_2_title: "Agents de code"
nav_use_case_2_desc: "Cherchez dans le code de tous les dépôts."
nav_use_case_3_title: "Changer d'hébergeur"
nav_use_case_3_desc: "Gardez un miroir où il le faut."
nav_use_case_4_title: "Synchronisations sans surveillance"
nav_use_case_4_desc: "Des tâches planifiées qui ne bloquent jamais."
nav_doc_1_title: "Premiers pas"
nav_doc_1_desc: "Installer, puis cloner et ranger."
nav_doc_2_title: "Référence des commandes"
nav_doc_2_desc: "Chaque sous-commande et ses options."
nav_doc_3_title: "Exemples"
nav_doc_3_desc: "Des commandes à copier."
nav_doc_4_title: "Fonctionnement"
nav_doc_4_desc: "Une exécution, étape par étape."
footer_feature_1_label: "Arborescence ordonnée"
footer_feature_2_label: "Synchronisation intelligente"
footer_feature_3_label: "Mode exec"
footer_feature_4_label: "Réplication"
footer_feature_5_label: "Serveur MCP"
footer_feature_6_label: "Recherche de symboles"
footer_doc_1_label: "Référence des commandes"
footer_doc_2_label: "Exemples"
footer_doc_3_label: "Fonctionnement"
footer_doc_4_label: "Performances"
footer_tagline: "Contenu d'exemple du thème Fleet."
---
## Le démarrer

```bash
fleet mcp
```

Indiquez cette commande à votre client MCP. Il parle MCP sur l'entrée et
la sortie standard.

## Ce qu'il sait faire

| Outil | Accès |
| :--- | :--- |
| `list_repositories` | lecture |
| `find_symbol` | lecture |
| `search_text` | lecture |
| `read_file` | lecture |
| `sync_repository` | écriture, sur option |

## Ce qu'il ne fera pas

Il ne fait aucun appel réseau dans son mode par défaut en lecture seule,
et son outil de suppression refuse tout clone contenant du travail non
publié.
