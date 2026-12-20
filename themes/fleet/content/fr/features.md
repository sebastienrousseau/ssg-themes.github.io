---
name: "Fleet"
short_name: "Fleet"
title: "Fonctionnalités : arborescence, synchro, exec | Fleet"
description: "Ce que fait l'outil d'exemple : une arborescence ordonnée, une synchronisation intelligente, le mode exec, la réplication et la recherche de symboles."
keywords: "arborescence git ordonnée, synchronisation intelligente, git exec sur tous les dépôts, réplication, recherche de symboles"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Cinq choses que l'outil fait pour vos dépôts"
lead: "Chaque section explique la fonctionnalité, la commande qui la lance et ses limites. Le serveur MCP a sa propre page."
nav_features: "true"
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
<h2 id="organised-layout">Arborescence ordonnée</h2>

`fleet clone` place chaque dépôt sous `Public/`, `Private/` ou `Forks/`,
puis sous son langage principal : un dépôt est toujours au même chemin.

<h2 id="smart-syncing">Synchronisation intelligente</h2>

Un petit fichier dans chaque clone garde le dernier push signalé par
l'hébergeur. Quand rien de nouveau n'a été poussé, `fleet sync` évite le
pull.

<h2 id="exec-mode">Mode exec</h2>

`fleet exec -- git status` lance une commande dans chaque clone, en
parallèle, filtrés avec `--lang` ou `--visibility`.

<h2 id="mirroring">Réplication</h2>

`fleet mirror` pousse l'arborescence vers un autre hébergeur Git, en
gardant la visibilité de chaque dépôt. Il ne force jamais une branche.

<h2 id="symbol-lookup">Recherche de symboles inter-dépôts</h2>

`fleet find` cherche dans un index local des déclarations de tous les
clones, et le même index sert le [serveur MCP](/fr/mcp-server/).
