---
title: "S’authentifier avec les clés d’API de Smalt | Smalt"
description: "Le fonctionnement des clés de Smalt : préfixes de test et de production, en-tête Bearer, clés hors du navigateur, renouvellement et réponses 401 et 403."
keywords: "clé d’api smalt, jeton bearer, authentification, renouvellement de clé"
layout: "doc"
language: "fr"
translation_key: "authentication"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Guides"
headline: "Authentification"
lead: "Chaque requête porte une clé secrète dans son en-tête Authorization."
prev_href: "/fr/guides/"
prev_label: "Guides"
next_href: "/fr/errors/"
next_label: "Erreurs et limites de débit"
toc_1: "Clés de test et de production"
toc_1_id: "keys"
toc_2: "Envoyer la clé"
toc_2_id: "header"
toc_3: "Renouveler une clé"
toc_3_id: "rotate"
toc_4: "Quand une clé échoue"
toc_4_id: "failures"
crumb_ld: "true"
crumb_home_path: "fr/"
crumb_parent_label: "Guides"
crumb_parent_url: "/fr/guides/"
crumb_parent_path: "fr/guides/"
edit_url: "https://example.com/source/edit/main/docs/fr/authentication.md"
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
og_image_alt: "Accueil du thème API : un bandeau bleu nuit avec une première requête cURL et sa réponse JSON"
org_type: "Organization"
org_name: "Mainteneurs de Smalt"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "SDK Python de Smalt"
software_description: "La bibliothèque cliente de Smalt, une API HTTP d’exemple fictive qui contrôle les documents balisés et renvoie chaque erreur avec sa ligne, sa colonne et un code stable."
software_language: "Python"
software_platforms: "Python 3.10+"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.4.0"
app_name: ""
app_path: ""
app_os: ""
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
label_copy_code: "Copier"
label_updated: "Dernière mise à jour :"
label_edit: "Modifier cette page"
label_report: "Signaler un problème"
report_url: "https://example.com/source/issues/new"
doc_badge_label: "Version de l’API"
doc_badge: "2026-11-01"
label_llms_title: "Index de la documentation pour les agents IA"
llms_url: "/llms.txt"
nav_home: "Accueil"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/getting-started/"
nav_1_cur: ""
nav_2_label: "Guides"
nav_2_url: "/fr/guides/"
nav_2_cur: " aria-current=\"page\""
nav_3_label: "Concepts"
nav_3_url: "/fr/formats/"
nav_3_cur: ""
nav_4_label: "Référence"
nav_4_url: "/fr/reference/"
nav_4_cur: ""
nav_5_label: "Nouveautés"
nav_5_url: "/fr/changelog/"
nav_5_cur: ""
nav_cta_label: "Obtenir une clé"
nav_cta_url: "/fr/getting-started/#key"
side_1_label: "Démarrage rapide"
side_1_url: "/fr/getting-started/"
side_1_cur: ""
side_2_label: "Guides"
side_2_url: "/fr/guides/"
side_2_cur: ""
side_3_label: "Authentification"
side_3_url: "/fr/authentication/"
side_3_cur: " aria-current=\"page\""
side_4_label: "Erreurs et limites de débit"
side_4_url: "/fr/errors/"
side_4_cur: ""
side_5_label: "Bac à sable"
side_5_url: "/fr/playground/"
side_5_cur: ""
side_6_label: "Concepts"
side_6_url: "/fr/formats/"
side_6_cur: ""
side_7_label: "Référence de l’API"
side_7_url: "/fr/reference/"
side_7_cur: ""
side_8_label: "Nouveautés"
side_8_url: "/fr/changelog/"
side_8_cur: ""
side_9_label: "État du service"
side_9_url: "/fr/status/"
side_9_cur: ""
foot_1_label: "Démarrage rapide"
foot_1_url: "/fr/getting-started/"
foot_2_label: "Guides"
foot_2_url: "/fr/guides/"
foot_3_label: "Concepts"
foot_3_url: "/fr/formats/"
foot_4_label: "Référence de l’API"
foot_4_url: "/fr/reference/"
foot_5_label: "Nouveautés"
foot_5_url: "/fr/changelog/"
fc2_h: "Ressources"
fc2_1_label: "État du service"
fc2_1_url: "/fr/status/"
fc2_2_label: "Bac à sable"
fc2_2_url: "/fr/playground/"
fc2_3_label: "Erreurs et limites"
fc2_3_url: "/fr/errors/"
fc3_h: "Mentions légales"
fc3_1_label: "Licence"
fc3_1_url: "/fr/licence/"
fc3_2_label: "Politique de sécurité"
fc3_2_url: "/.well-known/security.txt"
footer_note: "Smalt est une API HTTP fictive qui sert à présenter ce thème : aucune requête de ces pages n’atteint un vrai service. Le contenu d’exemple est publié sous licence MIT."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

<h2 id="keys">Clés de test et de production</h2>

| Préfixe | Usage | Facturée |
| :--- | :--- | :--- |
| `smalt_test_` | Développement, intégration continue et préproduction | Non |
| `smalt_live_` | Trafic de production | Oui |

Les deux types de clé effectuent les mêmes contrôles et renvoient les mêmes réponses. Les contrôles faits avec une clé de test sont supprimés au bout de 24 heures ; ceux d’une clé de production sont conservés 30 jours, sauf si vous les [supprimez](/fr/reference/#delete-check).

<h2 id="header">Envoyer la clé</h2>

Passez la clé comme jeton Bearer. Les requêtes en HTTP simple sont refusées, pas redirigées.

```bash
curl https://api.example.com/v1/fault-codes \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

Le SDK lit `SMALT_API_KEY` dans l’environnement, ou reçoit la clé en argument :

```python
client = smalt.Client(api_key=os.environ["SMALT_API_KEY"])
```

Une clé est un secret. Appelez Smalt depuis votre serveur ou votre tâche d’intégration continue, jamais depuis du code exécuté dans le navigateur d’un lecteur, et gardez vos clés hors du contrôle de version.

<h2 id="rotate">Renouveler une clé</h2>

1. Créez une deuxième clé à côté de celle que vous remplacez.
2. Déployez la nouvelle clé et repérez les requêtes qui utilisent encore l’ancienne.
3. Révoquez l’ancienne clé. Les requêtes qui l’envoient encore reçoivent `401`.

Deux clés peuvent être actives en même temps : un renouvellement ne coupe rien.

<h2 id="failures">Quand une clé échoue</h2>

| Statut | Code d’erreur | Signification |
| :--- | :--- | :--- |
| `401` | `key_missing` | Aucun en-tête Authorization n’a été envoyé |
| `401` | `key_invalid` | La clé est inconnue ou a été révoquée |
| `403` | `key_mode` | Une clé de test a voulu lire un contrôle fait avec une clé de production, ou l’inverse |

Toutes les erreurs ont la même forme ; voir [erreurs et limites de débit](/fr/errors/).
