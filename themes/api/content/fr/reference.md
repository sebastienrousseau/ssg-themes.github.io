---
title: "Référence de l’API : tous les points d’accès | Smalt"
description: "Chaque point d’accès de Smalt avec sa méthode, son chemin, ses paramètres, une requête cURL et le JSON renvoyé : créer, relire, lister, supprimer."
keywords: "référence api smalt, points d’accès, paramètres, réponses json"
layout: "doc"
language: "fr"
translation_key: "reference"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Référence"
headline: "Référence de l’API"
lead: "Cinq points d’accès sous https://api.example.com/v1, tous en JSON sur HTTPS."
prev_href: "/fr/formats/"
prev_label: "Concepts"
next_href: "/fr/changelog/"
next_label: "Nouveautés"
crumb_ld: "true"
crumb_home_path: "fr/"
edit_url: "https://example.com/source/edit/main/docs/fr/reference.md"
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
nav_2_cur: ""
nav_3_label: "Concepts"
nav_3_url: "/fr/formats/"
nav_3_cur: ""
nav_4_label: "Référence"
nav_4_url: "/fr/reference/"
nav_4_cur: " aria-current=\"page\""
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
side_4_cur: ""
side_5_label: "Bac à sable"
side_5_url: "/fr/playground/"
side_5_cur: ""
side_6_label: "Concepts"
side_6_url: "/fr/formats/"
side_6_cur: ""
side_7_label: "Référence de l’API"
side_7_url: "/fr/reference/"
side_7_cur: " aria-current=\"page\""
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

Authentifiez chaque requête avec une [clé Bearer](/fr/authentication/). Les erreurs partagent [une même forme](/fr/errors/).

<ul class="endpoint-index">
<li><a href="#create-check"><span class="method method-post">POST</span> <code>/v1/checks</code></a></li>
<li><a href="#retrieve-check"><span class="method method-get">GET</span> <code>/v1/checks/{id}</code></a></li>
<li><a href="#list-checks"><span class="method method-get">GET</span> <code>/v1/checks</code></a></li>
<li><a href="#delete-check"><span class="method method-delete">DELETE</span> <code>/v1/checks/{id}</code></a></li>
<li><a href="#list-fault-codes"><span class="method method-get">GET</span> <code>/v1/fault-codes</code></a></li>
</ul>

<section class="endpoint" aria-labelledby="create-check">
<div class="endpoint-doc">

<h2 id="create-check">Créer un contrôle</h2>

<p class="endpoint-line"><span class="method method-post">POST</span> <code>/v1/checks</code></p>

Contrôle un document et conserve le résultat. Renvoie `200` avec le contrôle, que le document soit bien formé ou non.

<h3>Paramètres du corps</h3>
<dl class="params">
<div><dt><code>document</code> <span class="param-type">string</span> <span class="param-req">requis</span></dt><dd>Le balisage à contrôler, jusqu’à 1 Mo.</dd></div>
<div><dt><code>format</code> <span class="param-type">string</span></dt><dd><code>xml</code>, <code>feed</code> ou <code>svg</code>. Par défaut, <code>xml</code>.</dd></div>
<div><dt><code>max_depth</code> <span class="param-type">integer</span></dt><dd>Profondeur d’imbrication maximale avant l’arrêt du contrôle. Par défaut, 256.</dd></div>
<div><dt><code>metadata</code> <span class="param-type">object</span></dt><dd>Jusqu’à 20 paires de chaînes conservées avec le contrôle et renvoyées avec lui.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Requête</p>

```bash
curl https://api.example.com/v1/checks \
  -H "Authorization: Bearer $SMALT_API_KEY" \
  -H "Idempotency-Key: 8f14e45f-note" \
  -d '{"document": "<note><to>Ada</to></note>"}'
```

<p class="code-cap">Réponse</p>

```json
{
  "id": "chk_9Lp4Rz",
  "object": "check",
  "ok": true,
  "format": "xml",
  "root": "note",
  "elements": 2,
  "faults": [],
  "created": "2026-12-20T09:14:03Z"
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="retrieve-check">
<div class="endpoint-doc">

<h2 id="retrieve-check">Relire un contrôle</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/checks/{id}</code></p>

Renvoie un contrôle conservé. Les contrôles de test expirent après 24 heures, ceux de production après 30 jours.

<h3>Paramètres de chemin</h3>
<dl class="params">
<div><dt><code>id</code> <span class="param-type">string</span> <span class="param-req">requis</span></dt><dd>L’identifiant renvoyé à la création du contrôle.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Requête</p>

```bash
curl https://api.example.com/v1/checks/chk_7Qm2vX \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Réponse</p>

```json
{
  "id": "chk_7Qm2vX",
  "object": "check",
  "ok": false,
  "format": "xml",
  "faults": [
    {
      "code": "mismatch",
      "line": 1,
      "column": 14,
      "message": "</note> ne ferme pas <to>"
    }
  ],
  "created": "2026-12-20T09:12:41Z"
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="list-checks">
<div class="endpoint-doc">

<h2 id="list-checks">Lister les contrôles</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/checks</code></p>

Renvoie les contrôles du plus récent au plus ancien, une page à la fois.

<h3>Paramètres de requête</h3>
<dl class="params">
<div><dt><code>limit</code> <span class="param-type">integer</span></dt><dd>Nombre de contrôles à renvoyer, de 1 à 100. Par défaut, 20.</dd></div>
<div><dt><code>starting_after</code> <span class="param-type">string</span></dt><dd>Un identifiant de contrôle ; la page commence juste après. Prenez le dernier identifiant de la page précédente.</dd></div>
<div><dt><code>ok</code> <span class="param-type">boolean</span></dt><dd>Seulement les contrôles bien formés (<code>true</code>) ou fautifs (<code>false</code>).</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Requête</p>

```bash
curl "https://api.example.com/v1/checks?limit=2&ok=false" \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Réponse</p>

```json
{
  "object": "list",
  "data": [
    { "id": "chk_7Qm2vX", "ok": false },
    { "id": "chk_3Hd8Kw", "ok": false }
  ],
  "has_more": true
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="delete-check">
<div class="endpoint-doc">

<h2 id="delete-check">Supprimer un contrôle</h2>

<p class="endpoint-line"><span class="method method-delete">DELETE</span> <code>/v1/checks/{id}</code></p>

Supprime un contrôle conservé et le document qu’il contient. Impossible d’annuler.

<h3>Paramètres de chemin</h3>
<dl class="params">
<div><dt><code>id</code> <span class="param-type">string</span> <span class="param-req">requis</span></dt><dd>L’identifiant du contrôle à supprimer.</dd></div>
</dl>

</div>
<div class="endpoint-code">

<p class="code-cap">Requête</p>

```bash
curl -X DELETE https://api.example.com/v1/checks/chk_7Qm2vX \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Réponse</p>

```json
{
  "id": "chk_7Qm2vX",
  "object": "check",
  "deleted": true
}
```

</div>
</section>

<section class="endpoint" aria-labelledby="list-fault-codes">
<div class="endpoint-doc">

<h2 id="list-fault-codes">Lister les codes d’erreur</h2>

<p class="endpoint-line"><span class="method method-get">GET</span> <code>/v1/fault-codes</code></p>

Renvoie chaque code d’erreur avec une description d’une ligne, pour qu’un client affiche ses propres messages. Aucun paramètre.



</div>
<div class="endpoint-code">

<p class="code-cap">Requête</p>

```bash
curl https://api.example.com/v1/fault-codes \
  -H "Authorization: Bearer $SMALT_API_KEY"
```

<p class="code-cap">Réponse</p>

```json
{
  "object": "list",
  "data": [
    { "code": "unclosed", "summary": "Un élément n’est jamais fermé" },
    { "code": "mismatch", "summary": "Une balise fermante ne correspond pas" }
  ],
  "has_more": false
}
```

</div>
</section>
