---
name: "SSG Themes"
short_name: "SSG"
title: "Thèmes Static Site Generator | Démos et sources"
description: "Comparez des thèmes de sites statiques pour la documentation, les portfolios et les publications. Ouvrez une démo, puis téléchargez la source."
keywords: "ssg themes, static site generator, accessible themes, research, product, dashboard, investment, ecommerce, generator, portfolio, saas, docs, app, fintech, blog, advisor, ide, academic, cli, library, audio, cryptography, science, payments, cycling, accounting, opensource, specification, platform, font, agency, planner, security, gym, ai, banking, data, waveform, manual, consulting, api"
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
          <p class="tile-subhead">Thème d’essais et de recherche : une colonne de lecture en serif, des articles faciles à citer, des pages d’étiquettes et de la place pour des notes de recherche longues.</p>
          <p class="tile-callout">7 gabarits · Recherche, essais, référence</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../research/fr/" aria-label="Voir la démo : Research">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/research.zip" aria-label="Télécharger .zip : Research" download>.zip</a>
          <a class="button button-secondary" href="../downloads/research.tar.gz" aria-label="Télécharger .tar.gz : Research" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème marketing SaaS : hero, visite de la plateforme par onglets, grille de fonctionnalités et tableau tarifaire avec bascule mensuelle et annuelle.</p>
          <p class="tile-callout">5 gabarits · SaaS multi-produits, sites de lancement</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../saas/fr/" aria-label="Voir la démo : SaaS">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/saas.zip" aria-label="Télécharger .zip : SaaS" download>.zip</a>
          <a class="button button-secondary" href="../downloads/saas.tar.gz" aria-label="Télécharger .tar.gz : SaaS" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de documentation sur le modèle de page du U.S. Web Design System : navigation latérale, sommaire en page, fil d’Ariane et liens précédent et suivant.</p>
          <p class="tile-callout">4 gabarits · Documentation logicielle, manuels, références</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../docs/fr/" aria-label="Voir la démo : Docs">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/docs.zip" aria-label="Télécharger .zip : Docs" download>.zip</a>
          <a class="button button-secondary" href="../downloads/docs.tar.gz" aria-label="Télécharger .tar.gz : Docs" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../docs/images/card.webp" srcset="../docs/images/card.webp 640w, ../docs/images/tn.webp 900w, ../docs/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu du thème de documentation Docs." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="fintech">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Fintech</h3>
          <p class="tile-subhead">Thème marketing d’infrastructure de paiement : bandeau bleu marine avec menus à divulgation, hero inclinée avec maquettes produit et panneau de code pour développeurs.</p>
          <p class="tile-callout">4 gabarits · Fintech, paiements, plateformes d’entreprise</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../fintech/fr/" aria-label="Voir la démo : Fintech">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/fintech.zip" aria-label="Télécharger .zip : Fintech" download>.zip</a>
          <a class="button button-secondary" href="../downloads/fintech.tar.gz" aria-label="Télécharger .tar.gz : Fintech" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../fintech/images/card.webp" srcset="../fintech/images/card.webp 640w, ../fintech/images/tn.webp 900w, ../fintech/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Fintech." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="blog">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Blog</p>
          <h3>Blog</h3>
          <p class="tile-subhead">Thème de magazine éditorial : logotype centré entre les liens et les réglages, grandes cartes à la une, étiquettes de catégorie et signatures.</p>
          <p class="tile-callout">4 gabarits · Blogs éditoriaux, magazines, écriture personnelle</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../blog/fr/" aria-label="Voir la démo : Blog">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/blog.zip" aria-label="Télécharger .zip : Blog" download>.zip</a>
          <a class="button button-secondary" href="../downloads/blog.tar.gz" aria-label="Télécharger .tar.gz : Blog" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème d’une page pour un outil de développement : aperçu d’IDE en terminal à quatre panneaux, cartes de fonctionnalités, démarrage rapide, comparatif et FAQ.</p>
          <p class="tile-callout">3 gabarits · Outils pour développeurs, vitrine CLI &amp; IA, page unique</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ide/fr/" aria-label="Voir la démo : IDE">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ide.zip" aria-label="Télécharger .zip : IDE" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ide.tar.gz" aria-label="Télécharger .tar.gz : IDE" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de conseil financier : typographie serif éditoriale, grilles rigoureuses, questions des clients, services de planification et prise de contact.</p>
          <p class="tile-callout">3 gabarits · Conseils, family offices, institutions</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../advisor/fr/" aria-label="Voir la démo : Advisor">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/advisor.zip" aria-label="Télécharger .zip : Advisor" download>.zip</a>
          <a class="button button-secondary" href="../downloads/advisor.tar.gz" aria-label="Télécharger .tar.gz : Advisor" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de portfolio de direction artistique : typographie surdimensionnée, géométrie originale et place pour des études de cas complètes et des commandes.</p>
          <p class="tile-callout">3 gabarits · Designers, studios, directions artistiques</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../portfolio/fr/" aria-label="Voir la démo : Portfolio">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/portfolio.zip" aria-label="Télécharger .zip : Portfolio" download>.zip</a>
          <a class="button button-secondary" href="../downloads/portfolio.tar.gz" aria-label="Télécharger .tar.gz : Portfolio" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de cyclisme de performance : typographie cinématographique, photographies de route, gammes de vélos et détails techniques propres à chaque modèle.</p>
          <p class="tile-callout">4 gabarits · Fabricants de vélos, équipes, marques d’endurance</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../product/fr/" aria-label="Voir la démo : Product">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/product.zip" aria-label="Télécharger .zip : Product" download>.zip</a>
          <a class="button button-secondary" href="../downloads/product.tar.gz" aria-label="Télécharger .tar.gz : Product" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de société de capital privé : géométrie noire, ivoire et rouge, catalogue de services et récits de portefeuille aux chiffres clairement signalés.</p>
          <p class="tile-callout">4 gabarits · Sociétés d’investissement, groupes de portefeuille, institutions</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../investment/fr/" aria-label="Voir la démo : Investment">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/investment.zip" aria-label="Télécharger .zip : Investment" download>.zip</a>
          <a class="button button-secondary" href="../downloads/investment.tar.gz" aria-label="Télécharger .tar.gz : Investment" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de catalogue de mobilier : photographies à l’échelle de la pièce, collections par pièce et conseils pratiques sur les matières, le confort et l’entretien.</p>
          <p class="tile-callout">4 gabarits · Fabricants de mobilier, intérieurs, studios produit</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ecommerce/fr/" aria-label="Voir la démo : Ecommerce">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ecommerce.zip" aria-label="Télécharger .zip : Ecommerce" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ecommerce.tar.gz" aria-label="Télécharger .tar.gz : Ecommerce" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème pour un outil de test de serveurs MCP : verdict d’abord, registre de sévérité, preuves numérotées par requête et phases du score.</p>
          <p class="tile-callout">4 gabarits · Scanners, outils de protocole, rapports d’ingénierie</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../app/fr/" aria-label="Voir la démo : App">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/app.zip" aria-label="Télécharger .zip : App" download>.zip</a>
          <a class="button button-secondary" href="../downloads/app.tar.gz" aria-label="Télécharger .tar.gz : App" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème pour un générateur de mots de passe libre : console en direct avec modes Diceware et honeywords, mesure d’entropie, démo de terminal et FAQ.</p>
          <p class="tile-callout">4 gabarits · Utilitaires de mots de passe, outils de sécurité, rapports d'audit</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../generator/fr/" aria-label="Voir la démo : Generator">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/generator.zip" aria-label="Télécharger .zip : Generator" download>.zip</a>
          <a class="button button-secondary" href="../downloads/generator.tar.gz" aria-label="Télécharger .tar.gz : Generator" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de tableau de bord d’exploitation : application avec barre latérale, anneau d’état, indicateurs clés, pastilles de sévérité et tableaux de preuves.</p>
          <p class="tile-callout">4 gabarits · Posture de sécurité, pages d’état, rapports d’exploitation</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../dashboard/fr/" aria-label="Voir la démo : Dashboard">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/dashboard.zip" aria-label="Télécharger .zip : Dashboard" download>.zip</a>
          <a class="button button-secondary" href="../downloads/dashboard.tar.gz" aria-label="Télécharger .tar.gz : Dashboard" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de site personnel pour chercheurs et auteurs : douze gabarits pour les articles, les publications et les interventions, et un menu de 35 langues.</p>
          <p class="tile-callout">12 gabarits · Publication de recherche, articles longs, 34 langues</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../academic/fr/" aria-label="Voir la démo : Academic">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/academic.zip" aria-label="Télécharger .zip : Academic" download>.zip</a>
          <a class="button button-secondary" href="../downloads/academic.tar.gz" aria-label="Télécharger .tar.gz : Academic" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème pour un outil en ligne de commande qui gère de nombreux dépôts Git : page produit, guides d’installation et d’usage, en anglais et en français.</p>
          <p class="tile-callout">4 gabarits · Page produit, pages de documentation, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../cli/fr/" aria-label="Voir la démo : CLI">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/cli.zip" aria-label="Télécharger .zip : CLI" download>.zip</a>
          <a class="button button-secondary" href="../downloads/cli.tar.gz" aria-label="Télécharger .tar.gz : CLI" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../cli/images/card.webp" srcset="../cli/images/card.webp 640w, ../cli/images/tn.webp 900w, ../cli/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème CLI." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="library">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Library</h3>
          <p class="tile-subhead">Thème pour une bibliothèque JavaScript : page produit avec extraits d’installation, référence d’API et guides, en anglais et en français.</p>
          <p class="tile-callout">3 gabarits · Page produit, pages de documentation, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../library/fr/" aria-label="Voir la démo : Library">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/library.zip" aria-label="Télécharger .zip : Library" download>.zip</a>
          <a class="button button-secondary" href="../downloads/library.tar.gz" aria-label="Télécharger .tar.gz : Library" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../library/images/card.webp" srcset="../library/images/card.webp 640w, ../library/images/tn.webp 900w, ../library/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Library." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="audio">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Audio</h3>
          <p class="tile-subhead">Thème pour un outil d’analyse audio : page produit et guides de l’enregistrement à la transcription et au rapport de signal, en anglais et en français.</p>
          <p class="tile-callout">4 gabarits · Page produit, pages de documentation, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../audio/fr/" aria-label="Voir la démo : Audio">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/audio.zip" aria-label="Télécharger .zip : Audio" download>.zip</a>
          <a class="button button-secondary" href="../downloads/audio.tar.gz" aria-label="Télécharger .tar.gz : Audio" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../audio/images/card.webp" srcset="../audio/images/card.webp 640w, ../audio/images/tn.webp 900w, ../audio/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Audio." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="cryptography">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Cryptography</h3>
          <p class="tile-subhead">Thème pour une bibliothèque de cryptographie : accueil centré sur le code, exemple d’API et documentation sur les niveaux de sécurité et la migration.</p>
          <p class="tile-callout">4 gabarits · Page produit, pages de documentation, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../cryptography/fr/" aria-label="Voir la démo : Cryptography">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/cryptography.zip" aria-label="Télécharger .zip : Cryptography" download>.zip</a>
          <a class="button button-secondary" href="../downloads/cryptography.tar.gz" aria-label="Télécharger .tar.gz : Cryptography" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../cryptography/images/card.webp" srcset="../cryptography/images/card.webp 640w, ../cryptography/images/tn.webp 900w, ../cryptography/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Cryptography." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="science">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Science</h3>
          <p class="tile-subhead">Thème pour une bibliothèque de nombres aléatoires : accueil produit avec exemple de code, documentation sur les graines et les sources, et formulaire de contact.</p>
          <p class="tile-callout">4 gabarits · Page produit, pages de documentation, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../science/fr/" aria-label="Voir la démo : Science">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/science.zip" aria-label="Télécharger .zip : Science" download>.zip</a>
          <a class="button button-secondary" href="../downloads/science.tar.gz" aria-label="Télécharger .tar.gz : Science" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème produit pour les paiements : méga-menu, démo pain.001 dans le navigateur, pages de comparatif et de preuves, et formulaire de contact.</p>
          <p class="tile-callout">7 gabarits · Page produit, démo dans le navigateur, comparatif, dossier pour les banques, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../payments/" aria-label="Voir la démo (en anglais) : Payments" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/payments.zip" aria-label="Télécharger .zip : Payments" download>.zip</a>
          <a class="button button-secondary" href="../downloads/payments.tar.gz" aria-label="Télécharger .tar.gz : Payments" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../payments/images/card.webp" srcset="../payments/images/card.webp 640w, ../payments/images/tn.webp 900w, ../payments/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Payments." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="cycling">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Cycling</h3>
          <p class="tile-subhead">Thème de club cycliste : vidéo plein écran derrière l’écusson, arrêtée si le mouvement réduit est demandé, cartes de plans et de séances, et pages de politique.</p>
          <p class="tile-callout">3 gabarits · Accueil vidéo, page de contenu avec bandeau, page introuvable</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../cycling/" aria-label="Voir la démo (en anglais) : Cycling" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/cycling.zip" aria-label="Télécharger .zip : Cycling" download>.zip</a>
          <a class="button button-secondary" href="../downloads/cycling.tar.gz" aria-label="Télécharger .tar.gz : Cycling" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../cycling/images/card.webp" srcset="../cycling/images/card.webp 640w, ../cycling/images/tn.webp 900w, ../cycling/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Cycling." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="accounting">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Outils pour développeurs</p>
          <h3>Accounting</h3>
          <p class="tile-subhead">Thème pour un analyseur de relevés bancaires : méga-menu, accueil camt.053 avec exemple en ligne de commande, tuiles de fonctionnalités et pages de référence.</p>
          <p class="tile-callout">3 gabarits · Page produit, pages de contenu, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../accounting/" aria-label="Voir la démo (en anglais) : Accounting" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/accounting.zip" aria-label="Télécharger .zip : Accounting" download>.zip</a>
          <a class="button button-secondary" href="../downloads/accounting.tar.gz" aria-label="Télécharger .tar.gz : Accounting" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de lancement pour un outil de développement : accent terre cuite, page produit, pages de documentation et formulaire de contact sous une barre fixe.</p>
          <p class="tile-callout">4 gabarits · Page produit, pages de documentation, formulaire de contact</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../opensource/" aria-label="Voir la démo (en anglais) : Opensource" hreflang="en">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/opensource.zip" aria-label="Télécharger .zip : Opensource" download>.zip</a>
          <a class="button button-secondary" href="../downloads/opensource.tar.gz" aria-label="Télécharger .tar.gz : Opensource" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de documentation pour une bibliothèque d’analyse : en-tête avec terminal de code, pages de guide et de référence, FAQ filtrable, formulaire de contact et page hors ligne.</p>
          <p class="tile-callout">6 gabarits · Accueil, documentation, FAQ, contact, hors ligne et 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../specification/" aria-label="Voir la démo : Specification">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/specification.zip" aria-label="Télécharger .zip : Specification" download>.zip</a>
          <a class="button button-secondary" href="../downloads/specification.tar.gz" aria-label="Télécharger .tar.gz : Specification" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème d’entreprise et de famille de produits : cartes de produits et tableau de la famille, longue page produit avec score, et documentation.</p>
          <p class="tile-callout">4 gabarits · Accueil de l’entreprise, page produit, pages de documentation, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../platform/" aria-label="Voir la démo : Platform">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/platform.zip" aria-label="Télécharger .zip : Platform" download>.zip</a>
          <a class="button button-secondary" href="../downloads/platform.tar.gz" aria-label="Télécharger .tar.gz : Platform" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de spécimen typographique : bandeau bleu marine, une ligne par graisse et par style, une page de droite à gauche pour une seconde écriture et une page de texte.</p>
          <p class="tile-callout">3 gabarits · Spécimen, page de texte et 404, de gauche à droite et de droite à gauche</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../font/" aria-label="Voir la démo : Font">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/font.zip" aria-label="Télécharger .zip : Font" download>.zip</a>
          <a class="button button-secondary" href="../downloads/font.tar.gz" aria-label="Télécharger .tar.gz : Font" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../font/images/card.webp" srcset="../font/images/card.webp 640w, ../font/images/tn.webp 900w, ../font/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Font." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="agency">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Agency</h3>
          <p class="tile-subhead">Thème de petit studio ou d’agence : mode de couleur à trois états, bandeau marine avec deux appels à l’action, pages de texte sur fond papier et formulaire de contact.</p>
          <p class="tile-callout">5 gabarits · Accueil, page de contenu, page de contact, 404, ossature commune</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../agency/" aria-label="Voir la démo : Agency">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/agency.zip" aria-label="Télécharger .zip : Agency" download>.zip</a>
          <a class="button button-secondary" href="../downloads/agency.tar.gz" aria-label="Télécharger .tar.gz : Agency" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../agency/images/card.webp" srcset="../agency/images/card.webp 640w, ../agency/images/tn.webp 900w, ../agency/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Agency." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="planner">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Publication</p>
          <h3>Planner</h3>
          <p class="tile-subhead">Thème de journal pour de courtes réflexions quotidiennes : une entrée à la une avec photographie de paysage, une page par date et des archives classées par thème.</p>
          <p class="tile-callout">4 gabarits · Entrée du jour, page d’entrée, page de texte, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../planner/" aria-label="Voir la démo : Planner">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/planner.zip" aria-label="Télécharger .zip : Planner" download>.zip</a>
          <a class="button button-secondary" href="../downloads/planner.tar.gz" aria-label="Télécharger .tar.gz : Planner" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème produit pour un outil de sécurité sans mot de passe : hero avec le logo, cartes de fonctionnalités, articles de fond, FAQ et appel au téléchargement.</p>
          <p class="tile-callout">3 gabarits · Accueil du produit, page de guide, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../security/" aria-label="Voir la démo : Security">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/security.zip" aria-label="Télécharger .zip : Security" download>.zip</a>
          <a class="button button-secondary" href="../downloads/security.tar.gz" aria-label="Télécharger .tar.gz : Security" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../security/images/card.webp" srcset="../security/images/card.webp 640w, ../security/images/tn.webp 900w, ../security/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Security." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="gym">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Marketing</p>
          <h3>Gym</h3>
          <p class="tile-subhead">Thème pour un club de sport ou de remise en forme : hero partagée avec photographie, cartes de programmes, plan d’entraînement en quatre phases, fiches des entraîneurs et page de contact.</p>
          <p class="tile-callout">5 gabarits · Accueil, page de contenu, page de contact, 404, gabarit de base</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../gym/" aria-label="Voir la démo : Gym">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/gym.zip" aria-label="Télécharger .zip : Gym" download>.zip</a>
          <a class="button button-secondary" href="../downloads/gym.tar.gz" aria-label="Télécharger .tar.gz : Gym" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../gym/images/card.webp" srcset="../gym/images/card.webp 640w, ../gym/images/tn.webp 900w, ../gym/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Gym." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="ai">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>AI</h3>
          <p class="tile-subhead">Thème de documentation pour un assistant IA : barre latérale repliable, démo de terminal sur l’accueil et dialogue de recherche et de questions hors ligne.</p>
          <p class="tile-callout">3 gabarits · Page d’accueil, pages de documentation et 404, en anglais et en français</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../ai/fr/" aria-label="Voir la démo : AI">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/ai.zip" aria-label="Télécharger .zip : AI" download>.zip</a>
          <a class="button button-secondary" href="../downloads/ai.tar.gz" aria-label="Télécharger .tar.gz : AI" download>.tar.gz</a>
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
          <p class="eyebrow">Developer Tools</p>
          <h3>Banking</h3>
          <p class="tile-subhead">Thème bilingue pour les outils de fichiers de paiement : méga-menu avec menu des langues, terminal avec chiffres clés, pages de référence et gabarit d’application.</p>
          <p class="tile-callout">4 gabarits · Accueil produit, pages de référence, application, 404 en deux langues</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../banking/fr/" aria-label="Voir la démo : Banking">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/banking.zip" aria-label="Télécharger .zip : Banking" download>.zip</a>
          <a class="button button-secondary" href="../downloads/banking.tar.gz" aria-label="Télécharger .tar.gz : Banking" download>.tar.gz</a>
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
          <p class="tile-subhead">Thème de validateur dans le navigateur : espace de travail en trois colonnes avec un seul champ de collage, bac à sable à onglets, page produit et formulaire de contact.</p>
          <p class="tile-callout">8 gabarits · Accueil, espace de travail, bac à sable, page d’annonce, contact, pages de contenu, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../data/" aria-label="Voir la démo : Data">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/data.zip" aria-label="Télécharger .zip : Data" download>.zip</a>
          <a class="button button-secondary" href="../downloads/data.tar.gz" aria-label="Télécharger .tar.gz : Data" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../data/images/card.webp" srcset="../data/images/card.webp 640w, ../data/images/tn.webp 900w, ../data/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Data." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="waveform">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Developer Tools</p>
          <h3>Waveform</h3>
          <p class="tile-subhead">Thème pour une bibliothèque d’animation sur canvas : démos en direct à côté de textes courts, galerie d’exemples avec boutons pause, et pages de guide et d’API.</p>
          <p class="tile-callout">4 gabarits · Accueil, page large, page de guide, 404</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../waveform/" aria-label="Voir la démo : Waveform">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/waveform.zip" aria-label="Télécharger .zip : Waveform" download>.zip</a>
          <a class="button button-secondary" href="../downloads/waveform.tar.gz" aria-label="Télécharger .tar.gz : Waveform" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../waveform/images/card.webp" srcset="../waveform/images/card.webp 640w, ../waveform/images/tn.webp 900w, ../waveform/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Waveform." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper theme-dark" data-tile-id="manual">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>Manual</h3>
          <p class="tile-subhead">Thème de guide d’installation sur plusieurs pages : barre latérale par sections, fil d’Ariane, sommaire, pagination et encadrés astuce, avertissement et danger.</p>
          <p class="tile-callout">5 gabarits · Accueil, pages de guide, page de texte et 404, sur un même gabarit de base</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../manual/" aria-label="Voir la démo : Manual">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/manual.zip" aria-label="Télécharger .zip : Manual" download>.zip</a>
          <a class="button button-secondary" href="../downloads/manual.tar.gz" aria-label="Télécharger .tar.gz : Manual" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../manual/images/card.webp" srcset="../manual/images/card.webp 640w, ../manual/images/tn.webp 900w, ../manual/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Manual." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="consulting">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Portfolio</p>
          <h3>Consulting</h3>
          <p class="tile-subhead">Thème de cabinet de conseil : accueil avec portrait, bandes alternées de pratiques et de parcours, notes de recherche longues et formulaire de contact par étapes.</p>
          <p class="tile-callout">10 gabarits · Conseil, recherche, atelier et conférences, en anglais et en français</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../consulting/" aria-label="Voir la démo : Consulting">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/consulting.zip" aria-label="Télécharger .zip : Consulting" download>.zip</a>
          <a class="button button-secondary" href="../downloads/consulting.tar.gz" aria-label="Télécharger .tar.gz : Consulting" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../consulting/images/card.webp" srcset="../consulting/images/card.webp 640w, ../consulting/images/tn.webp 900w, ../consulting/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème Consulting." width="1500" height="1000" loading="lazy" decoding="async" />
        </picture>
      </div>
    </article>
    <article class="tile-wrapper" data-tile-id="api">
      <div class="tile-content">
        <div class="tile-copy-wrapper">
          <p class="eyebrow">Documentation</p>
          <h3>API</h3>
          <p class="tile-subhead">Thème de documentation en Luminous Blue : bandeau bleu nuit avec illustration en vagues, onglets de code en terminal, documentation avec barre latérale et bac à sable.</p>
          <p class="tile-callout">7 gabarits · Documentation et terrain d’essai, en anglais et en français</p>
        </div>
        <div class="tile-ctas">
          <a class="button" href="../api/" aria-label="Voir la démo : API">Voir la démo</a>
          <a class="button button-secondary" href="../downloads/api.zip" aria-label="Télécharger .zip : API" download>.zip</a>
          <a class="button button-secondary" href="../downloads/api.tar.gz" aria-label="Télécharger .tar.gz : API" download>.tar.gz</a>
        </div>
      </div>
      <div class="tile-image-wrapper">
        <picture class="static">
          <img src="../api/images/card.webp" srcset="../api/images/card.webp 640w, ../api/images/tn.webp 900w, ../api/images/screenshot.webp 1500w" sizes="(max-width: 48rem) 360px, 600px" alt="Aperçu de la page d’accueil du thème API." width="1500" height="1000" loading="lazy" decoding="async" />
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
              <td>Paires de jetons de texte à 7:1 (WCAG 1.4.6, AAA) ; bordures et anneau de focus à 3:1 (1.4.11), en clair comme en sombre</td>
            </tr>
            <tr>
              <th scope="row">Structure</th>
              <td>Les manifestes concordent, les captures respectent les dimensions du registre, aucun hôte tiers n’apparaît dans la source d’un thème</td>
            </tr>
            <tr>
              <th scope="row">Poids de page</th>
              <td>Chaque page sous 20 Ko gzippés, CSS et JS compris ; chaque thème sous 50 Kio transférés, images comprises ; aucune sous-ressource tierce</td>
            </tr>
            <tr>
              <th scope="row">Accessibilité</th>
              <td>Le rapport du générateur ne relève aucun problème ; axe-core valide<code>wcag22aa</code>et<code>wcag2aaa</code> ; pa11y valide<code>WCAG2AAA</code>dans ses deux moteurs ; et le texte posé sur un dégradé ou une photographie est mesuré à partir des pixels rendus</td>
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
