---
name: "SSG Themes"
short_name: "SSG"
title: "Thèmes Static Site Generator | Démos et sources"
description: "Comparez des thèmes de sites statiques pour la documentation, les portfolios et les publications. Ouvrez une démo, puis téléchargez la source."
keywords: "ssg themes, static site generator, accessible themes, research, product, dashboard, investment, ecommerce, generator, portfolio, saas, docs, app, blog, advisor, ide, academic, cli, audio, science, payments, club, accounting, opensource, specification, platform, font, planner, security, ai, banking, data, consulting"
author: "SSG Theme Suite"
date: "2026-09-13"
layout: "index"
language: "fr-FR"
eyebrow: "Thèmes pour Static Site Generator"
headline: "À chaque projet, sa mise en page."
lead: "Un guide technique ne se lit pas comme un magazine ou une page de lancement. Explorez les démonstrations, choisissez un thème adapté à votre projet et téléchargez les sources."
news_publication_date: "2026-09-13"
nav_label_home: "Accueil"
nav_label_themes: "Thèmes"
nav_label_gates: "Contrôles"
nav_label_repo: "Dépôt"
repo_url: "https://github.com/sebastienrousseau/ssg-themes.github.io"
label_nav: "Principale"
label_menu: "Menu"
label_theme: "Apparence"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_made_with: "Réalisé avec SSG"
copyright_year: "2026"
form_origin: "https://example.com"
alternates: true
changefreq: "weekly"
schema: "page"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
base_path: "/"
en_current: ""
fr_current: ' aria-current="true"'
translation_key: "home"
locale_path: "/fr/"
stat_tokens: "paires de jetons de couleur au contraste AAA, en clair et en sombre"
stat_a11y: "problèmes d’accessibilité sur l’ensemble des pages de thème"
stat_weight: "page la plus lourde, gzippée, CSS et JS compris"
stat_thirdparty: "requêtes tierces, sur chaque page"
---

<div class="sc-filter-bar" role="group" aria-label="Filtrer les thèmes par catégorie">
  <button type="button" class="sc-filter-chip" data-filter="all" aria-pressed="true">Tous</button>
  <button type="button" class="sc-filter-chip" data-filter="Marketing" aria-pressed="false">Marketing</button>
  <button type="button" class="sc-filter-chip" data-filter="Outils pour développeurs" aria-pressed="false">Outils pour développeurs</button>
  <button type="button" class="sc-filter-chip" data-filter="Portfolio" aria-pressed="false">Portfolio</button>
  <button type="button" class="sc-filter-chip" data-filter="Publication" aria-pressed="false">Publication</button>
  <button type="button" class="sc-filter-chip" data-filter="Blog" aria-pressed="false">Blog</button>
  <button type="button" class="sc-filter-chip" data-filter="Documentation" aria-pressed="false">Documentation</button>
  <span id="filterStatus" class="visually-hidden" aria-live="polite"></span>
</div>

<section class="section section-promo" aria-labelledby="themes-heading">
  <h2 id="themes-heading" class="visually-hidden">Choisir un thème</h2>
    <article class="tile-wrapper theme-dark" data-tile-id="research">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Publication</p>
          <h3>Research</h3>
          <p class="tile-subhead">Thème d’essais et de recherche aux tons de l’heure bleue&nbsp;: une colonne de lecture sereine, des fiches de citation, des corrections datées, des pages d’étiquettes et de la place pour des notes de recherche longues.</p>
          <p class="tile-callout">8 gabarits · Publication de recherche et d’essais</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../research/fr/" aria-label="Voir la démo&nbsp;: Research">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/research.zip" aria-label="Télécharger .zip&nbsp;: Research" download>.zip</a>
          <a class="button button-secondary" href="../downloads/research.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Research" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../research/images/card.webp" srcset="../research/images/card.webp 640w, ../research/images/tn.webp 900w, ../research/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Research." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="saas">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>SaaS</h3>
          <p class="tile-subhead">Thème marketing SaaS&nbsp;: accueil, visite de la plateforme par onglets, grille de fonctionnalités et tableau tarifaire avec bascule mensuelle et annuelle.</p>
          <p class="tile-callout">5 gabarits · Site marketing d’un espace de travail SaaS</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../saas/fr/" aria-label="Voir la démo&nbsp;: SaaS">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/saas.zip" aria-label="Télécharger .zip&nbsp;: SaaS" download>.zip</a>
          <a class="button button-secondary" href="../downloads/saas.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: SaaS" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../saas/images/card.webp" srcset="../saas/images/card.webp 640w, ../saas/images/tn.webp 900w, ../saas/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème SaaS." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="docs">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>Docs</h3>
          <p class="tile-subhead">Thème de documentation&nbsp;: référence d’API, guides de SDK et manuels d’application avec recherche sémantique intégrée, réponses sourcées, copies en Markdown et llms.txt.</p>
          <p class="tile-callout">4 gabarits · Documentation d’API, de bibliothèques et d’applications avec recherche intégrée</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../docs/fr/" aria-label="Voir la démo&nbsp;: Docs">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/docs.zip" aria-label="Télécharger .zip&nbsp;: Docs" download>.zip</a>
          <a class="button button-secondary" href="../downloads/docs.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Docs" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../docs/images/card.webp" srcset="../docs/images/card.webp 640w, ../docs/images/tn.webp 900w, ../docs/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Docs." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="blog">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Blog</p>
          <h3>Blog</h3>
          <p class="tile-subhead">Thème de blog éditorial&nbsp;: un article à la une, des pages par rubrique et par auteur, des articles longs avec sommaire, des articles liés et un formulaire d’inscription à la lettre d’information.</p>
          <p class="tile-callout">5 gabarits · Magazine éditorial et blog</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../blog/fr/" aria-label="Voir la démo&nbsp;: Blog">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/blog.zip" aria-label="Télécharger .zip&nbsp;: Blog" download>.zip</a>
          <a class="button button-secondary" href="../downloads/blog.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Blog" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../blog/images/card.webp" srcset="../blog/images/card.webp 640w, ../blog/images/tn.webp 900w, ../blog/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Blog." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="ide">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>IDE</h3>
          <p class="tile-subhead">Thème pour un éditeur de code IA&nbsp;: capture produit de l’éditeur, bandes de workflow de la planification à la livraison, tarifs, téléchargements, notes de version, documentation et journal des modifications.</p>
          <p class="tile-callout">3 gabarits · Site d’un éditeur de code ou d’un IDE avec IA</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ide/fr/" aria-label="Voir la démo&nbsp;: IDE">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ide.zip" aria-label="Télécharger .zip&nbsp;: IDE" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ide.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: IDE" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../ide/images/card.webp" srcset="../ide/images/card.webp 640w, ../ide/images/tn.webp 900w, ../ide/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème IDE." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="advisor">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Advisor</h3>
          <p class="tile-subhead">Thème de conseil financier&nbsp;: une accroche forte à côté d’un menu de situations clients, des services de planification, les questions des clients et une prise de contact claire.</p>
          <p class="tile-callout">3 gabarits · Site d’un cabinet de conseil en gestion de patrimoine</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../advisor/fr/" aria-label="Voir la démo&nbsp;: Advisor">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/advisor.zip" aria-label="Télécharger .zip&nbsp;: Advisor" download>.zip</a>
          <a class="button button-secondary" href="../downloads/advisor.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Advisor" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../advisor/images/card.webp" srcset="../advisor/images/card.webp 640w, ../advisor/images/tn.webp 900w, ../advisor/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Advisor." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="portfolio">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Portfolio</p>
          <h3>Portfolio</h3>
          <p class="tile-subhead">Thème de portfolio de direction artistique&nbsp;: palette ivoire et or ancien, proportions du nombre d’or, études de cas et commandes portées par la photographie.</p>
          <p class="tile-callout">3 gabarits · Portfolio de direction artistique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../portfolio/fr/" aria-label="Voir la démo&nbsp;: Portfolio">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/portfolio.zip" aria-label="Télécharger .zip&nbsp;: Portfolio" download>.zip</a>
          <a class="button button-secondary" href="../downloads/portfolio.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Portfolio" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../portfolio/images/card.webp" srcset="../portfolio/images/card.webp 640w, ../portfolio/images/tn.webp 900w, ../portfolio/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Portfolio." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="product">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Product</h3>
          <p class="tile-subhead">Thème de lancement pour un produit que l’on tient en main&nbsp;: points forts qui présentent le produit, caractéristiques traduites en bénéfices, finitions, comparatif des modèles, fiche technique et formulaire de précommande.</p>
          <p class="tile-callout">6 gabarits · Page de lancement d’un produit physique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../product/fr/" aria-label="Voir la démo&nbsp;: Product">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/product.zip" aria-label="Télécharger .zip&nbsp;: Product" download>.zip</a>
          <a class="button button-secondary" href="../downloads/product.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Product" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../product/images/card.webp" srcset="../product/images/card.webp 640w, ../product/images/tn.webp 900w, ../product/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Product." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="investment">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Investment</h3>
          <p class="tile-subhead">Thème de société de capital-investissement&nbsp;: fiche des critères d’investissement, grille de portefeuille d’exemple, équipe, analyses et investissement responsable, chaque chiffre étant signalé comme exemple.</p>
          <p class="tile-callout">4 gabarits · Site d’une société de capital-investissement</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../investment/fr/" aria-label="Voir la démo&nbsp;: Investment">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/investment.zip" aria-label="Télécharger .zip&nbsp;: Investment" download>.zip</a>
          <a class="button button-secondary" href="../downloads/investment.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Investment" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../investment/images/card.webp" srcset="../investment/images/card.webp 640w, ../investment/images/tn.webp 900w, ../investment/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Investment." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="ecommerce">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Ecommerce</h3>
          <p class="tile-subhead">Thème de boutique de mobilier et de décoration&nbsp;: filtres de collection, fiches produit avec dimensions et entretien, panier de démonstration et conditions de livraison claires.</p>
          <p class="tile-callout">6 gabarits · Boutique de mobilier et de décoration</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ecommerce/fr/" aria-label="Voir la démo&nbsp;: Ecommerce">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ecommerce.zip" aria-label="Télécharger .zip&nbsp;: Ecommerce" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ecommerce.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Ecommerce" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../ecommerce/images/card.webp" srcset="../ecommerce/images/card.webp 640w, ../ecommerce/images/tn.webp 900w, ../ecommerce/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Ecommerce." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="app">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>App</h3>
          <p class="tile-subhead">Thème pour une application Mac et Windows&nbsp;: la fenêtre de l’application en accueil, une fonctionnalité par section, une carte tarifaire, des téléchargements avec la configuration requise, les notes de version et une FAQ.</p>
          <p class="tile-callout">4 gabarits · Site de téléchargement d’une application de bureau</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../app/fr/" aria-label="Voir la démo&nbsp;: App">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/app.zip" aria-label="Télécharger .zip&nbsp;: App" download>.zip</a>
          <a class="button button-secondary" href="../downloads/app.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: App" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../app/images/card.webp" srcset="../app/images/card.webp 640w, ../app/images/tn.webp 900w, ../app/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème App." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="generator">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Generator</h3>
          <p class="tile-subhead">Thème pour un outil générateur à usage unique&nbsp;: le générateur de phrases de passe et de mots de passe est l’accueil, suivi de la méthode, des notes de confidentialité, d’usages prédéfinis et d’une FAQ.</p>
          <p class="tile-callout">4 gabarits · Outil générateur en ligne à usage unique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../generator/fr/" aria-label="Voir la démo&nbsp;: Generator">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/generator.zip" aria-label="Télécharger .zip&nbsp;: Generator" download>.zip</a>
          <a class="button button-secondary" href="../downloads/generator.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Generator" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../generator/images/card.webp" srcset="../generator/images/card.webp 640w, ../generator/images/tn.webp 900w, ../generator/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Generator." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="dashboard">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Dashboard</h3>
          <p class="tile-subhead">Thème de tableau de bord d’administration&nbsp;: application avec barre latérale, indicateurs clés, graphiques SVG, tableaux triables, panneau de détail et page de réglages.</p>
          <p class="tile-callout">5 gabarits · Tableau de bord d’administration et d’exploitation</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../dashboard/fr/" aria-label="Voir la démo&nbsp;: Dashboard">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/dashboard.zip" aria-label="Télécharger .zip&nbsp;: Dashboard" download>.zip</a>
          <a class="button button-secondary" href="../downloads/dashboard.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Dashboard" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../dashboard/images/card.webp" srcset="../dashboard/images/card.webp 640w, ../dashboard/images/tn.webp 900w, ../dashboard/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Dashboard." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="academic">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Publication</p>
          <h3>Academic</h3>
          <p class="tile-subhead">Thème de site personnel pour chercheurs et auteurs&nbsp;: articles, publications, interventions, projets et playlists au même endroit, en anglais et en français.</p>
          <p class="tile-callout">13 gabarits · Profil de chercheur ou d’auteur</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../academic/fr/" aria-label="Voir la démo&nbsp;: Academic">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/academic.zip" aria-label="Télécharger .zip&nbsp;: Academic" download>.zip</a>
          <a class="button button-secondary" href="../downloads/academic.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Academic" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../academic/images/card.webp" srcset="../academic/images/card.webp 640w, ../academic/images/tn.webp 900w, ../academic/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Academic." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="cli">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>CLI</h3>
          <p class="tile-subhead">Thème pour un outil en ligne de commande qui gère de nombreux dépôts Git&nbsp;: page produit, guides d’installation et d’usage, en anglais et en français.</p>
          <p class="tile-callout">4 gabarits · Site d’un outil en ligne de commande pour dépôts Git</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../cli/fr/" aria-label="Voir la démo&nbsp;: CLI">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/cli.zip" aria-label="Télécharger .zip&nbsp;: CLI" download>.zip</a>
          <a class="button button-secondary" href="../downloads/cli.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: CLI" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../cli/images/card.webp" srcset="../cli/images/card.webp 640w, ../cli/images/tn.webp 900w, ../cli/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème CLI." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="audio">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Portfolio</p>
          <h3>Audio</h3>
          <p class="tile-subhead">Thème pour un DJ, un producteur, un groupe ou un label&nbsp;: dernière sortie avec lecteur de titres, dates de tournée, dossier de presse et réservation, en anglais et en français.</p>
          <p class="tile-callout">4 gabarits · Site de musicien, de DJ, de groupe ou de label</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../audio/fr/" aria-label="Voir la démo&nbsp;: Audio">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/audio.zip" aria-label="Télécharger .zip&nbsp;: Audio" download>.zip</a>
          <a class="button button-secondary" href="../downloads/audio.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Audio" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../audio/images/card.webp" srcset="../audio/images/card.webp 640w, ../audio/images/tn.webp 900w, ../audio/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Audio." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="science">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Science</h3>
          <p class="tile-subhead">Thème pour une bibliothèque scientifique ou numérique&nbsp;: figure tracée en accueil, mathématiques en MathML, bancs d’essai accompagnés de leur méthode, informations de reproductibilité et citation à copier.</p>
          <p class="tile-callout">4 gabarits · Site d’une bibliothèque scientifique ou numérique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../science/fr/" aria-label="Voir la démo&nbsp;: Science">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/science.zip" aria-label="Télécharger .zip&nbsp;: Science" download>.zip</a>
          <a class="button button-secondary" href="../downloads/science.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Science" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../science/images/card.webp" srcset="../science/images/card.webp 640w, ../science/images/tn.webp 900w, ../science/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Science." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="payments">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Payments</h3>
          <p class="tile-subhead">Thème d’infrastructure de paiement&nbsp;: suivi des paiements en accueil, normes ISO 20022, API pour les développeurs, couverture mondiale, preuves de sécurité et analyses.</p>
          <p class="tile-callout">6 gabarits · Site d’une infrastructure de paiement</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../payments/" aria-label="Voir la démo&nbsp;: Payments" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/payments.zip" aria-label="Télécharger .zip&nbsp;: Payments" download>.zip</a>
          <a class="button button-secondary" href="../downloads/payments.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Payments" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../payments/images/card.webp" srcset="../payments/images/card.webp 640w, ../payments/images/tn.webp 900w, ../payments/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Payments." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="club">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Club</h3>
          <p class="tile-subhead">Thème de club multisport, du cyclisme à la course et à la boxe&nbsp;: pages par sport, planning hebdomadaire commun, séance d’essai, adhésion, résultats et entraîneurs.</p>
          <p class="tile-callout">3 gabarits · Site de club sportif</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../club/" aria-label="Voir la démo&nbsp;: Club" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/club.zip" aria-label="Télécharger .zip&nbsp;: Club" download>.zip</a>
          <a class="button button-secondary" href="../downloads/club.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Club" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../club/images/card.webp" srcset="../club/images/card.webp 640w, ../club/images/tn.webp 900w, ../club/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Club." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="accounting">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Accounting</h3>
          <p class="tile-subhead">Thème pour un petit cabinet comptable&nbsp;: méga-menu des services, accueil avec un agenda fiscal d’exemple, pages de services avec FAQ, tarifs et contact.</p>
          <p class="tile-callout">3 gabarits · Site d’un cabinet comptable pour petites entreprises</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../accounting/" aria-label="Voir la démo&nbsp;: Accounting" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/accounting.zip" aria-label="Télécharger .zip&nbsp;: Accounting" download>.zip</a>
          <a class="button button-secondary" href="../downloads/accounting.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Accounting" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../accounting/images/card.webp" srcset="../accounting/images/card.webp 640w, ../accounting/images/tn.webp 900w, ../accounting/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Accounting." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="opensource">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Opensource</h3>
          <p class="tile-subhead">Thème pour un projet open source&nbsp;: accueil centré sur le téléchargement avec l’application à l’écran, fonctionnalités en bandes alternées, éditions comparées, téléchargements, version, contributeurs et mécènes.</p>
          <p class="tile-callout">4 gabarits · Site d’un projet open source</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../opensource/" aria-label="Voir la démo&nbsp;: Opensource" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/opensource.zip" aria-label="Télécharger .zip&nbsp;: Opensource" download>.zip</a>
          <a class="button button-secondary" href="../downloads/opensource.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Opensource" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../opensource/images/card.webp" srcset="../opensource/images/card.webp 640w, ../opensource/images/tn.webp 900w, ../opensource/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Opensource." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="specification">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>Specification</h3>
          <p class="tile-subhead">Thème de documentation pour une bibliothèque d’analyse&nbsp;: accueil avec terminal de code, pages de guide et de référence, FAQ par thèmes, formulaire de contact et page hors ligne.</p>
          <p class="tile-callout">6 gabarits · Documentation d’un analyseur de métadonnées</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../specification/" aria-label="Voir la démo&nbsp;: Specification">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/specification.zip" aria-label="Télécharger .zip&nbsp;: Specification" download>.zip</a>
          <a class="button button-secondary" href="../downloads/specification.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Specification" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../specification/images/card.webp" srcset="../specification/images/card.webp 640w, ../specification/images/tn.webp 900w, ../specification/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Specification." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="platform">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Platform</h3>
          <p class="tile-subhead">Thème d’entreprise et de famille de produits&nbsp;: cartes de produits et tableau de la famille sur l’accueil, longue page produit avec score, et documentation.</p>
          <p class="tile-callout">4 gabarits · Site d’une plateforme pour développeurs</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../platform/" aria-label="Voir la démo&nbsp;: Platform">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/platform.zip" aria-label="Télécharger .zip&nbsp;: Platform" download>.zip</a>
          <a class="button button-secondary" href="../downloads/platform.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Platform" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../platform/images/card.webp" srcset="../platform/images/card.webp 640w, ../platform/images/tn.webp 900w, ../platform/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Platform." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="font">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Font</h3>
          <p class="tile-subhead">Thème de spécimen typographique&nbsp;: bandeau bleu marine, une ligne par graisse et par style, une page de droite à gauche pour une seconde écriture et une page de texte.</p>
          <p class="tile-callout">3 gabarits · Site de spécimen typographique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../font/" aria-label="Voir la démo&nbsp;: Font">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/font.zip" aria-label="Télécharger .zip&nbsp;: Font" download>.zip</a>
          <a class="button button-secondary" href="../downloads/font.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Font" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../font/images/card.webp" srcset="../font/images/card.webp 640w, ../font/images/tn.webp 900w, ../font/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Font." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="planner">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Publication</p>
          <h3>Planner</h3>
          <p class="tile-subhead">Thème de journal pour de courtes réflexions quotidiennes&nbsp;: une entrée à la une avec photographie de paysage, une page par date et des archives classées par thème.</p>
          <p class="tile-callout">4 gabarits · Journal personnel d’organisation</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../planner/" aria-label="Voir la démo&nbsp;: Planner">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/planner.zip" aria-label="Télécharger .zip&nbsp;: Planner" download>.zip</a>
          <a class="button button-secondary" href="../downloads/planner.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Planner" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../planner/images/card.webp" srcset="../planner/images/card.webp 640w, ../planner/images/tn.webp 900w, ../planner/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Planner." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="security">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Security</h3>
          <p class="tile-subhead">Thème produit pour un outil de sécurité sans mot de passe&nbsp;: accueil avec le logo, cartes de fonctionnalités, articles de fond, FAQ et appel au téléchargement.</p>
          <p class="tile-callout">3 gabarits · Site d’un outil d’approbation des commandes</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../security/" aria-label="Voir la démo&nbsp;: Security">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/security.zip" aria-label="Télécharger .zip&nbsp;: Security" download>.zip</a>
          <a class="button button-secondary" href="../downloads/security.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Security" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../security/images/card.webp" srcset="../security/images/card.webp 640w, ../security/images/tn.webp 900w, ../security/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Security." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="ai">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>AI</h3>
          <p class="tile-subhead">Thème de documentation pour un assistant IA&nbsp;: barre latérale repliable, démo de terminal sur l’accueil et dialogue de recherche et de questions hors ligne.</p>
          <p class="tile-callout">3 gabarits · Documentation d’un assistant IA</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ai/fr/" aria-label="Voir la démo&nbsp;: AI">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ai.zip" aria-label="Télécharger .zip&nbsp;: AI" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ai.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: AI" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../ai/images/card.webp" srcset="../ai/images/card.webp 640w, ../ai/images/tn.webp 900w, ../ai/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème AI." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="banking">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Banking</h3>
          <p class="tile-subhead">Thème bilingue pour les outils de fichiers de paiement&nbsp;: méga-menu avec choix de la langue, accueil qui commence par ce qui sera rejeté, pages de référence et gabarit d’application.</p>
          <p class="tile-callout">4 gabarits · Site d’un outil de validation de fichiers de compensation</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../banking/fr/" aria-label="Voir la démo&nbsp;: Banking">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/banking.zip" aria-label="Télécharger .zip&nbsp;: Banking" download>.zip</a>
          <a class="button button-secondary" href="../downloads/banking.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Banking" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../banking/images/card.webp" srcset="../banking/images/card.webp 640w, ../banking/images/tn.webp 900w, ../banking/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Banking." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="data">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Data</h3>
          <p class="tile-subhead">Thème de validateur dans le navigateur&nbsp;: espace de travail en trois colonnes avec un seul champ de collage, bac à sable à onglets, page produit et formulaire de contact.</p>
          <p class="tile-callout">7 gabarits · Site d’un outil de validation de données de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../data/" aria-label="Voir la démo&nbsp;: Data">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/data.zip" aria-label="Télécharger .zip&nbsp;: Data" download>.zip</a>
          <a class="button button-secondary" href="../downloads/data.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Data" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../data/images/card.webp" srcset="../data/images/card.webp 640w, ../data/images/tn.webp 900w, ../data/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Data." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="consulting">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Portfolio</p>
          <h3>Consulting</h3>
          <p class="tile-subhead">Thème pour consultant indépendant&nbsp;: une accroche qui nomme le public et le résultat, des prestations au périmètre fixe, des preuves tirées d’un livrable d’exemple, une méthode en quatre étapes et une seule prise de rendez-vous.</p>
          <p class="tile-callout">10 gabarits · Consultant indépendant ou cabinet de conseil</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../consulting/" aria-label="Voir la démo&nbsp;: Consulting">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/consulting.zip" aria-label="Télécharger .zip&nbsp;: Consulting" download>.zip</a>
          <a class="button button-secondary" href="../downloads/consulting.tar.gz" aria-label="Télécharger .tar.gz&nbsp;: Consulting" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../consulting/images/card.webp" srcset="../consulting/images/card.webp 640w, ../consulting/images/tn.webp 900w, ../consulting/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Consulting." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
</section>

<section class="section sc-gates" aria-labelledby="gates-heading">
  <div class="container stack">
      <h2 id="gates-heading">Ce que vérifie chaque contrôle</h2>
      <div class="scroll">
        <table>
          <caption class="visually-hidden">Les contrôles d’intégration continue et ce que chacun garantit</caption>
          <thead>
            <tr><th scope="col">Contrôle</th><th scope="col">Garantit</th></tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">Contraste</th>
              <td>Paires de jetons de texte à 7:1 (WCAG 1.4.6, AAA)&nbsp;; bordures et anneau de focus à 3:1 (1.4.11), en clair comme en sombre</td>
            </tr>
            <tr>
              <th scope="row">Structure</th>
              <td>Les manifestes concordent, les captures respectent les dimensions du registre, aucun hôte tiers n’apparaît dans la source d’un thème</td>
            </tr>
            <tr>
              <th scope="row">Poids de page</th>
              <td>Chaque page sous 20 Ko gzippés, CSS et JS compris&nbsp;; chaque thème sous 50 Kio transférés, images comprises&nbsp;; aucune sous-ressource tierce</td>
            </tr>
            <tr>
              <th scope="row">Accessibilité</th>
              <td>Le rapport du générateur ne relève aucun problème&nbsp;; axe-core valide <code>wcag22aa</code> et <code>wcag2aaa</code>&nbsp;; pa11y valide <code>WCAG2AAA</code> dans ses deux moteurs&nbsp;; et le texte posé sur un dégradé ou une photographie est mesuré à partir des pixels rendus</td>
            </tr>
            <tr>
              <th scope="row">Audit du générateur</th>
              <td>JSON-LD, hreflang, CSP et SRI, HTML5, liens morts, Open Graph, flux, index de recherche</td>
            </tr>
          </tbody>
        </table>
      </div>
      </div>
  </div>
</section>
