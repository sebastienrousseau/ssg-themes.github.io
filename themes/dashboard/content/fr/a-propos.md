---
name: "Dashboard"
author: "SSG Theme Suite"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-dashboard"
theme_colour: "#3b2fb8"
base_path: "/dashboard/"
date: "2026-10-14"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
brand_tagline: "Parc MCP · exemple"
footer_note: "Dashboard est une entreprise fictive. Noms, hôtes et chiffres de ces pages sont des données d’exemple."
locale_path: "/dashboard/fr/"
en_current: ""
fr_current: ' aria-current="true"'
label_skip: "Aller au contenu principal"
label_home: "Vue d’ensemble de Dashboard"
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
crumb_root: "Dashboard · parc MCP"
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
title: "À propos du thème Dashboard et de ses panneaux | Dashboard"
description: "À quoi sert le thème Dashboard, ses pages et panneaux, l’origine des données d’exemple, et les règles de clavier et d’accessibilité qu’il respecte."
keywords: "thème tableau de bord, modèle d’administration, tableau de bord statique, thème SSG"
layout: "page"
translation_key: "about"
current_about: "true"
crumb: "À propos du thème"
headline: "À propos du thème Dashboard"
lead: "Dashboard est un thème d’administration et d’exploitation que vous publiez en pages statiques. Il a l’allure d’une console et se lit comme un rapport."
faq_title: "Questions sur Dashboard"
faq_q1: "Les données de ces pages sont-elles réelles ?"
faq_a1: "Non. C’est le parc MCP d’une entreprise inventée : trois agents, cinq serveurs et deux semaines de trafic fictif. Remplacez-les par les vôtres avant de publier."
faq_q2: "D’où une page tire-t-elle ses chiffres ?"
faq_a2: "De son propre fichier, à la construction. Les chiffres clés et l’anneau d’état sont des champs d’en-tête. Graphiques, tableaux et tiroirs sont du HTML dans le corps Markdown. Il n’y a ni base de données, ni chargement dans le navigateur."
faq_q3: "Le tableau de bord se met-il à jour tout seul ?"
faq_a3: "Non. C’est un site statique : reconstruisez-le pour afficher de nouveaux chiffres. Le formulaire des paramètres n’envoie rien tant que vous ne lui donnez pas de point d’accès."
faq_q4: "Fonctionne-t-il sans JavaScript ?"
faq_a4: "Les pages, les graphiques et les tableaux, oui. Le tri, le filtrage et le tiroir demandent JavaScript ; sans lui, les tableaux restent lisibles dans leur ordre d’écriture."
faq_q5: "Puis-je l’utiliser au clavier ?"
faq_a5: "Oui. Appuyez sur <kbd>?</kbd> sur n’importe quelle page pour voir les raccourcis. <kbd>/</kbd> lance la recherche, <kbd>G</kbd> suivi d’une lettre change de page et <kbd>Échap</kbd> ferme le tiroir."
---
## À quoi sert Dashboard

Dashboard présente un rapport d’état, de sécurité ou d’exploitation comme
la console d’un produit. Une barre latérale range les pages en trois
groupes : Surveiller, Configurer et Aide. Une barre du haut réunit la
recherche, le badge d’exemple, la langue, le mode de couleur et le compte.

Chaque page s’ouvre sur son titre et une ligne sur la question qu’elle
traite. Les panneaux suivent, du plus urgent au moins urgent.

## Des données d’exemple : un parc MCP inventé

La démonstration montre le parc MCP de Dashboard, une entreprise fictive.
On y trouve trois agents, cinq serveurs sur des domaines d’exemple et huit
constats. S’y ajoutent deux semaines de trafic inventé.

Tous les chiffres sont des exemples. Remplacez-les par les vôtres avant de
publier.

## Les quatre pages

- **Vue d’ensemble.** D’abord une alerte critique et quatre chiffres clés avec leur courbe. Puis un anneau d’état relie les agents et les serveurs. Suivent deux graphiques, les constats ouverts, l’activité récente et les appels par serveur.
- **Constats.** Un tableau à trier sur chaque colonne et à filtrer par texte ou par sévérité. Un état vide s’affiche quand rien ne correspond. Un volet détaille les étapes de chaque constat.
- **Serveurs.** Un tableau des serveurs à trier, avec 30 jours de contrôles nocturnes pour chacun. Un état d’erreur signale le serveur dont la preuve s’est arrêtée.
- **Paramètres.** Des rangées de formulaire groupées, des interrupteurs, un tableau de jetons d’accès et une zone sensible.

## D’où viennent les données

Il n’y a pas de base de données, et le navigateur ne charge rien. La
construction écrit chaque page une fois, à partir de son propre fichier.

- L’anneau, les listes et les chiffres clés de la vue d’ensemble sont des champs d’en-tête comme `server_1_name`, `server_1_sev` et `kpi_1_value`. Une courbe est un tracé SVG dans `kpi_1_line` et `kpi_1_area`, sur une grille de 100 sur 32.
- Les graphiques, les tableaux et les volets sont du HTML dans le corps Markdown.
- Un tableau marqué `data-cc-sortable` reçoit des boutons de tri. Un `data-value` sur une cellule fixe sa clé de tri.
- Un lien marqué `data-cc-drawer` ouvre l’`article` correspondant dans le volet.
- Chaque graphique porte une description en texte. Celui des appels cache aussi un tableau de données derrière un bouton.

## États des panneaux : chargement, vide et erreur

Un panneau peut être en chargement, vide ou en erreur. Le thème dessine
les trois de la même façon, en clair comme en sombre. Chacun porte un titre
qui dit ce qui se passe, et au plus une action suivante.

<div class="cc-states">
<figure class="cc-state-demo"><div class="cc-state cc-state-loading" aria-busy="true"><p class="cc-state-title">Chargement des serveurs</p><span class="visually-hidden">Chargement des données d’exemple.</span><span class="cc-skel" aria-hidden="true"></span><span class="cc-skel" aria-hidden="true"></span><span class="cc-skel cc-skel-short" aria-hidden="true"></span></div><figcaption>Chargement</figcaption></figure>
<figure class="cc-state-demo"><div class="cc-state cc-state-empty"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16v12H4zM4 7l3-3h10l3 3M9 12h6"/></svg><p class="cc-state-title">Aucune preuve déposée</p><p>Déposez une capture de n’importe quel serveur pour le noter.</p><a class="button button-secondary" href="../serveurs/">Ouvrir la page des serveurs</a></div><figcaption>Vide</figcaption></figure>
<figure class="cc-state-demo"><div class="cc-state cc-state-error"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3 2 20h20zM12 10v4M12 17v.5"/></svg><p class="cc-state-title">Lecture de l’instantané impossible</p><p>Le fichier manque ou est abîmé. Reconstruisez le site à partir d’une nouvelle capture.</p><a class="button button-secondary" href="../contact/">Signaler le problème</a></div><figcaption>Erreur</figcaption></figure>
</div>

## Raccourcis clavier

Appuyez sur <kbd>?</kbd> sur n’importe quelle page pour voir la liste.
<kbd>/</kbd> lance la recherche. <kbd>G</kbd> puis <kbd>O</kbd>,
<kbd>F</kbd>, <kbd>S</kbd> ou <kbd>T</kbd> change de page. <kbd>J</kbd> et
<kbd>K</kbd> passent d’une ligne à l’autre, et <kbd>Échap</kbd> ferme le
volet.

Vous pouvez couper les raccourcis à une touche dans cette même liste. Votre
navigateur garde ce choix en mémoire.

## Couleur et contraste

Il existe cinq niveaux de sévérité : `critical`, `high`, `medium`, `low` et
`ok`. Chacun a une couleur pleine pour les points, les arcs et les barres,
et un couple teinte et encre pour les pastilles.

Chaque couple de texte dépasse 7:1 en clair comme en sombre. Chaque couleur
pleine dépasse 3:1 sur les surfaces qui la portent. `scripts/contrast.py`
vérifie les deux à chaque commit. La sévérité s’écrit aussi en toutes
lettres : la couleur n’est jamais le seul signal.

## Ce que Dashboard ne fait pas

C’est un site statique : rien ne se met à jour tout seul. Le formulaire des
paramètres n’envoie rien tant que vous ne lui donnez pas d’adresse. Le tri
et le filtrage demandent JavaScript. Sans lui, les tableaux restent lisibles
dans leur ordre d’écriture.
