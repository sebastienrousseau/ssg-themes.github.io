---
name: "Fleet"
short_name: "Fleet"
title: "Cas d'usage pour gérer de nombreux dépôts | Fleet"
description: "Quatre tâches que l'outil d'exemple fait bien, et celles pour lesquelles il n'est pas fait."
keywords: "gérer de nombreux dépôts, espace de travail pour agent, changer d'hébergeur git, synchronisation git planifiée"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "use-cases"
schema: "page"
changefreq: "monthly"
eyebrow: "Cas d'usage"
headline: "Quatre tâches que l'outil fait bien"
lead: "Et, à la fin, celles pour lesquelles il n'est pas fait."
nav_use_cases: "true"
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
<h2 id="many-repositories">Vous avez des centaines de dépôts</h2>

Un seul `fleet sync` clone ce qui manque, met à jour ce qui est en retard
et laisse le reste tranquille.

<h2 id="coding-agents">Votre agent a besoin de tout l'espace de travail</h2>

Le [serveur MCP](/fr/mcp-server/) permet à un agent de chercher dans tous les
clones avant d'ouvrir un fichier.

<h2 id="moving-hosts">Vous changez d'hébergeur Git</h2>

Clonez depuis un hébergeur et [répliquez](/fr/features/#mirroring) vers un
autre, avec un essai à blanc d'abord.

<h2 id="unattended-syncs">Votre synchronisation tourne pendant la nuit</h2>

Chaque appel Git tourne sans invite : une tâche planifiée échoue
proprement et son code de sortie dit pourquoi.

## Quand n'est-il pas l'outil adapté ?

Pour un monodépôt, ou pour modifier du code dans plusieurs dépôts en un
seul commit, prenez un outil fait pour cela.
