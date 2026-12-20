---
name: "Opensource"
short_name: "Opensource"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
language: "fr-FR"
schema: "page"
translation_key: "features"
title: "Fonctionnalités : construire, vérifier, publier | Opensource"
description: "Ce que fait Opensource à chaque étape : constructions incrémentales, vérifications qui arrêtent la CI, paquets signés, extensions, plateformes et limites."
keywords: "fonctionnalités, construction incrémentale, vérifications, versions signées, extensions"
layout: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait Opensource, et où il s’arrête"
lead: "Trois tâches dans l’ordre où vous les lancez, puis les façons d’étendre Opensource et ce qu’il laisse à d’autres outils."
nav_features: "true"
crumb_label: "Fonctionnalités"
brand_name: "Opensource"
nav_extra_label: "Versions"
nav_extra_url: "/fr/journal-des-modifications/"
nav_install_label: "Télécharger v2.1.0"
nav_install_href: "#download"
nav_repo_label: "Code source d’Opensource"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Opensource"
app_description: "Une application de bureau et un outil en ligne de commande libres et gratuits, qui construisent un projet, vérifient le résultat et signent chaque version."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "EUR"
repo_url: "https://example.com/opensource/source/"
repo_label: "Code source"
package_url: "https://example.com/opensource/download/"
package_label: "Téléchargements"
api_url: "https://example.com/opensource/api/"
author_name: "Les mainteneurs d’Opensource"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Guide de migration"
licence_href: "conditions/#la-licence-mit"
footer_tagline: "Une application et une ligne de commande libres et gratuites, qui construisent, vérifient et signent vos versions. Sous licence MIT, et gratuites pour de bon."
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "Les mainteneurs d’Opensource"
licence_note: "Opensource est un projet fictif d’exemple, libre et open source sous licence MIT."
label_skip: "Aller au contenu principal"
label_nav: "Navigation principale"
label_menu: "Menu"
label_features: "Fonctionnalités"
label_docs: "Docs"
label_community: "Communauté"
label_faq: "FAQ"
label_get_started: "Commencer"
label_reference: "Référence"
label_security: "Sécurité"
label_product: "Produit"
label_changelog: "Journal des modifications"
label_about: "À propos"
label_getting_started: "Premiers pas"
label_command_reference: "Référence des commandes"
label_api_reference: "Référence de l’API"
label_contributing: "Contribuer"
label_contact: "Contact"
label_governance: "Gouvernance"
label_licence: "Licence"
label_privacy: "Confidentialité"
label_accessibility: "Accessibilité"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_project: "Projet"
label_site: "Site"
label_terms: "Conditions"
label_documentation: "Documentation"
label_verifying: "Vérifier les versions"
label_home: "Accueil"
label_prev: "Précédent"
label_next: "Suivant"
label_pager: "Pages précédente et suivante"
label_breadcrumb: "Fil d’Ariane"
label_last_updated: "Dernière mise à jour le"
label_edit_page: "Modifier cette page"
label_report_problem: "Signaler un problème sur cette page"
label_go_home: "Revenir à la page d’accueil"
label_your_name: "Votre nom"
label_email: "Adresse e-mail"
label_email_hint: "Utilisée uniquement pour répondre à votre demande."
label_message: "Message"
label_send: "Envoyer la demande"
label_new: "Nouveau"
label_projects: "Projets"
label_steps: "Étapes"
label_last_run: "Dernière exécution"
label_latest_version: "Dernière version"
label_latest_release: "Dernière version publiée"
label_facts: "Le projet en bref"
label_feature_col: "Fonctionnalité"
label_verify_download: "Vérifier un téléchargement"
label_read_changelog: "Lire tout le journal des modifications"
label_read_guide: "Lire le guide de démarrage"
label_see_features: "Voir ce qu’il sait faire"
label_read_security: "Lire la page Sécurité"
label_terminal: "Terminal"
label_copy: "Copier"
label_copied: "Copié"
label_copy_what: "la commande d’installation"
label_theme: "Thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
slug_features: "fonctionnalites/"
slug_getting_started: "premiers-pas/"
slug_contribute: "contribuer/"
slug_faqs: "questions-frequentes/"
slug_documentation: "documentation/"
slug_security: "securite/"
slug_changelog: "journal-des-modifications/"
slug_about: "a-propos/"
slug_migration: "migration/"
slug_contact: "contact/"
slug_accessibility: "accessibilite/"
slug_privacy: "confidentialite/"
slug_terms: "conditions/"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
app_license: '"https://opensource.org/licenses/MIT"'
en_current: ''
fr_current: ' aria-current="true"'
---
## Construire

**`opensource build` ne reconstruit que les fichiers touchés par une
modification.** Il garde la trace de l’origine de chaque fichier produit :
une modification d’une ligne reconstruit une page, pas tout le projet. À la
fin, il affiche le récapitulatif de chaque fichier écrit.

```bash
opensource build
```

## Vérifier

**`opensource check` lance toutes les vérifications et n’écrit rien.** Il
signale chaque problème avec son fichier et son numéro de ligne, et renvoie
un code non nul quand un constat atteint le niveau fixé par `fail_on` : il
peut donc arrêter une tâche de CI.

- **Configuration :** clés inconnues et types incorrects dans `opensource.toml`.
- **Liens :** chaque lien interne mène à un fichier construit.
- **Images :** chaque image a un texte alternatif.

```bash
opensource check --json
```

## Publier

**`opensource release` empaquette la construction pour chaque plateforme**
et écrit une somme `.sha256` et une signature OpenPGP `.asc` à côté de
chaque paquet. Le [guide de vérification](/fr/securite/#verifier-un-telechargement)
montre comment un utilisateur les contrôle.

## Étendre avec des extensions

**Une extension ajoute une étape à la construction.** Les extensions
s’exécutent dans l’ordre où `opensource.toml` les liste, et une extension en
échec arrête la construction avec son propre message.

## Plateformes

**Un seul téléchargement autonome pour Linux, macOS et Windows**, en x86_64
et arm64. Rien d’autre à installer au préalable.

## Trois éditions

L’**application de bureau** affiche dans une fenêtre les résultats de
construction, de vérification et de publication de chaque projet, et ouvre
le fichier et la ligne derrière chaque problème. La **ligne de commande** est
le même moteur, en un seul binaire pour les terminaux et les scripts.
L’**image de CI** est un conteneur léger avec la ligne de commande et ses
outils de signature. Les trois lisent le même `opensource.toml`, lancent les
mêmes vérifications et sont gratuites.

## Ce qu’Opensource ne fait pas

- Il ne déploie pas. Envoyez les paquets de version avec l’outil que vous
  utilisez déjà.
- Il n’héberge rien et ne fonctionne pas comme un service.
- Il n’envoie aucune donnée sur le réseau, sauf quand le script
  d’installation télécharge le paquet que vous avez demandé.
