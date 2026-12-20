---
title: "Erreurs, relances et limites de débit de Smalt | Smalt"
description: "L’objet error de Smalt, chaque statut HTTP renvoyé par l’API, les relances sûres avec Idempotency-Key et les en-têtes de limite à lire avant un 429."
keywords: "erreurs smalt, codes de statut http, limites de débit, clé d’idempotence, relances"
layout: "doc"
language: "fr"
translation_key: "errors"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Guides"
headline: "Erreurs et limites de débit"
lead: "Comment une requête échoue, comment la relancer sans risque, et à quel rythme envoyer."
prev_href: "/fr/authentication/"
prev_label: "Authentification"
next_href: "/fr/playground/"
next_label: "Bac à sable"
toc_1: "L’objet error"
toc_1_id: "object"
toc_2: "Codes de statut"
toc_2_id: "status"
toc_3: "Relancer sans risque"
toc_3_id: "retries"
toc_4: "Limites de débit"
toc_4_id: "limits"
crumb_ld: "true"
crumb_home_path: "fr/"
crumb_parent_label: "Guides"
crumb_parent_url: "/fr/guides/"
crumb_parent_path: "fr/guides/"
edit_url: "https://example.com/source/edit/main/docs/fr/errors.md"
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
side_3_cur: ""
side_4_label: "Erreurs et limites de débit"
side_4_url: "/fr/errors/"
side_4_cur: " aria-current=\"page\""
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

Un document cassé n’est pas une erreur. Si Smalt a pu lire votre requête, le contrôle réussit avec `200` et signale les fautes dans la réponse. Les erreurs concernent les requêtes que Smalt n’a pas pu exécuter.

<h2 id="object">L’objet error</h2>

```json
{
  "error": {
    "type": "invalid_request",
    "code": "document_missing",
    "message": "Le corps de la requête n’a pas de champ document.",
    "doc_url": "https://example.com/errors/#document_missing"
  }
}
```

Basez votre logique sur `type` et `code`, stables au sein d’une version de l’API. Le `message` s’adresse aux personnes et peut être reformulé.

<h2 id="status">Codes de statut</h2>

| Statut | Type | Quand |
| :--- | :--- | :--- |
| `400` | `invalid_request` | Un champ manque, a le mauvais type, ou le JSON est illisible |
| `401` | `authentication` | La clé manque, est inconnue ou révoquée |
| `403` | `permission` | La clé n’a pas accès à cette ressource |
| `404` | `not_found` | Aucun contrôle ne porte cet identifiant, ou il a expiré |
| `409` | `idempotency` | Une Idempotency-Key a été réutilisée avec un autre corps |
| `413` | `too_large` | Le document dépasse 1 Mo |
| `429` | `rate_limit` | Trop de requêtes ; attendez la durée indiquée par `Retry-After` |
| `500`, `503` | `api` | Une panne côté Smalt ; relancez avec un délai croissant |

<h2 id="retries">Relancer sans risque</h2>

Envoyez une `Idempotency-Key` avec chaque `POST`. Si une coupure réseau masque la réponse, répétez la requête avec la même clé : Smalt renvoie le premier résultat au lieu d’effectuer un second contrôle. Les clés sont gardées 24 heures.

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Idempotency-Key: 5d0c2b1e-check-note-42" \
  -d '{"document": "<note/>"}'
```

Relancez les réponses `429`, `500` et `503` avec un délai exponentiel. Ne relancez pas les autres `4xx` : la même requête échouera de la même façon.

<h2 id="limits">Limites de débit</h2>

| Clé | Requêtes par seconde | Pointe |
| :--- | :--- | :--- |
| Test | 10 | 20 |
| Production | 100 | 200 |

Ces chiffres sont ceux de l’exemple ; un vrai service publie les siens. Chaque réponse indique la marge restante, dans les en-têtes du brouillon IETF `RateLimit` :

```http
RateLimit-Limit: 100
RateLimit-Remaining: 37
RateLimit-Reset: 2
```

Quand `RateLimit-Remaining` atteint zéro, la requête suivante reçoit `429` avec `Retry-After` en secondes. Le SDK Python patiente et relance pour vous, jusqu’à trois fois.
