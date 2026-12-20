---
name: "Belvedere"
author: "SSG Theme Suite"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-dashboard"
theme_colour: "#3b2fb8"
brand_mark: "B"
base_path: "/dashboard/"
date: "2026-10-14"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
brand_tagline: "Parc MCP · exemple"
footer_note: "Belvedere est une entreprise fictive. Noms, hôtes et chiffres de ces pages sont des données d’exemple."
locale_path: "/dashboard/fr/"
en_current: ""
fr_current: ' aria-current="true"'
label_skip: "Aller au contenu principal"
label_home: "Vue d’ensemble de Belvedere"
label_menu: "Menu"
label_nav: "Espace de travail"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_search: "Rechercher dans l’espace"
search_placeholder: "Constats, serveurs…"
label_sample: "Données d’exemple"
label_account: "Compte"
account_name: "Opérateur d’exemple"
account_email: "operateur@example.com"
label_demo_content: "Données d’exemple partout."
label_footer_nav: "Pages de l’espace"
label_breadcrumb: "Fil d’Ariane"
slug_made_with: "fait-avec-static-site-generator"
foot_made_with: "Fait avec Static Site Generator"
crumb_root: "Belvedere · parc MCP"
nav_group_monitor: "Surveiller"
nav_group_configure: "Configurer"
nav_group_help: "Aide"
nav_overview: "Vue d’ensemble"
nav_findings: "Constats"
nav_findings_count: "7"
nav_findings_count_label: "7 ouverts"
nav_servers: "Serveurs"
nav_servers_count: "5"
nav_servers_count_label: "5 serveurs"
nav_settings: "Paramètres"
nav_about: "À propos du thème"
nav_contact: "Signaler un problème"
slug_findings: "constats"
slug_servers: "serveurs"
slug_settings: "parametres"
slug_about: "a-propos"
slug_contact: "contact"
snapshot_title: "Instantané hors ligne"
snapshot_time: "14 oct. 2026, 09:00 UTC"
snapshot_note: "Une capture en lecture seule. Rien n’est en direct sur ces pages."
label_shortcuts: "Raccourcis clavier"
keys_title: "Raccourcis clavier"
keys_close: "Fermer"
keys_search: "Ouvrir la recherche"
keys_focus: "Rechercher depuis n’importe où"
keys_go: "Aller à Vue d’ensemble, Constats, Serveurs ou Paramètres"
keys_rows: "Passer d’une ligne de tableau à l’autre"
keys_open: "Ouvrir la ligne active"
keys_escape: "Fermer un volet ou une boîte de dialogue"
keys_help: "Afficher cette liste"
keys_toggle: "Raccourcis à une touche"
keys_toggle_hint: "Désactivez-les s’ils gênent votre lecteur d’écran ou la saisie vocale."
drawer_close: "Fermer le détail"
title: "Paramètres de l’espace et jetons d’accès | Belvedere"
description: "Une page de paramètres d’exemple pour l’espace Belvedere : rangées groupées, interrupteurs de notification, jetons d’accès et zone sensible."
keywords: "page de paramètres, formulaire de réglages, jetons d’accès, thème d’administration"
crumb: "Paramètres"
headline: "Paramètres"
lead: "Des rangées groupées à la manière des Réglages Système de macOS : une décision par rangée, expliquée en une ligne."
layout: "app"
translation_key: "settings"
current_settings: "true"
---
<div class="cc-settings cc-span-12">
<nav class="cc-subnav" aria-label="Sections des paramètres"><ul><li><a href="#general">Général</a></li><li><a href="#notifications">Notifications</a></li><li><a href="#jetons">Jetons d’accès</a></li><li><a href="#zone-sensible">Zone sensible</a></li></ul></nav>
<form class="cc-settings-form" action="https://example.com/your-form-endpoint" method="post">
<section class="cc-group" id="general" aria-labelledby="general-h"><h2 id="general-h">Général</h2><p class="cc-group-note">Comment cet espace se nomme et affiche l’heure.</p>
<div class="cc-rows">
<div class="cc-row"><label for="s-name">Nom de l’espace</label><input id="s-name" name="workspace" type="text" value="Belvedere" autocomplete="organization"/></div>
<div class="cc-row"><label for="s-tz">Fuseau horaire</label><select id="s-tz" name="timezone"><option selected>UTC</option><option>Europe/London</option><option>Europe/Paris</option><option>America/New_York</option></select></div>
<div class="cc-row"><label for="s-range">Période par défaut</label><select id="s-range" name="range"><option>7 derniers jours</option><option selected>14 derniers jours</option><option>30 derniers jours</option></select></div>
</div></section>
<section class="cc-group" id="notifications" aria-labelledby="notifications-h"><h2 id="notifications-h">Notifications</h2><p class="cc-group-note">Où partent les alertes. Les constats critiques arrivent toujours à l’adresse d’astreinte.</p>
<div class="cc-rows">
<div class="cc-row"><label class="cc-switch" for="n-critical"><span class="cc-switch-text"><b>Constats critiques</b><span>Écrire à l’adresse d’astreinte dès qu’un constat s’ouvre.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-critical" name="notify_critical" checked/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label class="cc-switch" for="n-stale"><span class="cc-switch-text"><b>Preuves périmées</b><span>Prévenir quand la preuve d’un serveur dépasse 30 jours.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-stale" name="notify_stale" checked/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label class="cc-switch" for="n-digest"><span class="cc-switch-text"><b>Synthèse hebdomadaire</b><span>Un résumé le lundi des scores et des constats ouverts.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-digest" name="notify_digest"/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label for="s-oncall">Adresse d’astreinte</label><input id="s-oncall" name="oncall" type="email" value="oncall@example.com" autocomplete="email"/></div>
</div></section>
<section class="cc-group" id="jetons" aria-labelledby="jetons-h"><h2 id="jetons-h">Jetons d’accès</h2><p class="cc-group-note">Les jetons qu’utilise le contrôle nocturne pour lire chaque serveur. Valeurs d’exemple.</p>
<div class="cc-table" role="region" aria-labelledby="jetons-h" tabindex="0"><table class="cc-grid"><thead><tr><th scope="col">Nom</th><th scope="col">Portée</th><th scope="col">Dernier usage</th><th scope="col">Expire le</th><th scope="col">Action</th></tr></thead><tbody><tr><td class="cc-mono">nightly-check</td><td>lecture</td><td>14 oct. 2026</td><td>31 mars 2027</td><td><button class="button button-quiet" type="submit" name="revoke" value="nightly-check">Révoquer<span class="visually-hidden"> nightly-check</span></button></td></tr><tr><td class="cc-mono">evidence-upload</td><td>écriture : preuves</td><td>14 oct. 2026</td><td>31 janv. 2027</td><td><button class="button button-quiet" type="submit" name="revoke" value="evidence-upload">Révoquer<span class="visually-hidden"> evidence-upload</span></button></td></tr><tr><td class="cc-mono">ci-reader</td><td>lecture</td><td>2 sept. 2026</td><td>30 nov. 2026</td><td><button class="button button-quiet" type="submit" name="revoke" value="ci-reader">Révoquer<span class="visually-hidden"> ci-reader</span></button></td></tr></tbody></table></div>
</section>
<section class="cc-group cc-group-danger" id="zone-sensible" aria-labelledby="zone-sensible-h"><h2 id="zone-sensible-h">Zone sensible</h2>
<div class="cc-rows"><div class="cc-row cc-row-danger"><p>Supprimer l’espace efface ses preuves, ses scores et ses constats. C’est irréversible.</p><button class="button button-danger" type="submit" name="action" value="delete">Supprimer l’espace</button></div></div>
</section>
<div class="cc-savebar"><p>Formulaire d’exemple : il n’envoie rien tant que form_action n’est pas défini.</p><button class="button button-primary" type="submit" name="action" value="save">Enregistrer</button></div>
</form>
</div>
