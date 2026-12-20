---
name: "Corvane"
short_name: "PR"
title: "Développeurs | Fintech, thème d'infrastructure financière"
description: "Spécifications OpenAPI, SDK typés et bac à sable local : ce dont une équipe a besoin pour intégrer la plateforme."
keywords: "corvane, page développeurs, exemple de documentation d'api, bloc de code"
author: "SSG Theme Suite"
date: "2026-09-13"
news_publication_date: "2026-09-13"
layout: "page"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
nav_developers: "true"
eyebrow: "Développeurs"
headline: "Intégrer en quelques minutes"
lead: "Des SDK typés, une spécification OpenAPI et un bac à sable local. Le code ci-dessous est illustratif et n'appelle aucun service réel : il montre comment le thème présente un bloc de code."
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
ui_products: "Produits"
ui_products_menu: "Menu Produits"
ui_core_ledger_engine: "Moteur de registre central"
ui_multi_asset_settlement_with: "Règlement multi-actifs avec une stricte cohérence en partie double."
ui_global_treasury: "Trésorerie mondiale"
ui_multi_currency_accounts_with: "Comptes multidevises avec équilibrage automatique de la liquidité."
ui_subscription_billing: "Facturation par abonnement"
ui_usage_based_contracts_recurring: "Contrats à l'usage, facturation récurrente et relances."
ui_marketplace_settlements: "Règlements de place de marché"
ui_split_disbursements_fee_deductions: "Versements fractionnés, déduction des frais et rails locaux."
ui_solutions: "Solutions"
ui_solutions_menu: "Menu Solutions"
ui_software_platforms: "Plateformes logicielles"
ui_embedded_banking_for_multi: "Banque intégrée pour les logiciels multilocataires."
ui_sustainable_finance: "Finance durable"
ui_carbon_audited_rails_and: "Rails audités carbone et reporting de gouvernance."
ui_private_wealth: "Gestion privée"
ui_digital_custody_with_multi: "Conservation numérique avec contrôles multisignataires."
ui_global_commerce: "Commerce mondial"
ui_localised_checkout_in_140: "Paiement localisé sur 140 marchés."
ui_developers: "Développeurs"
ui_developers_menu: "Menu Développeurs"
ui_api_documentation: "Documentation de l'API"
ui_openapi_schemas_references_and: "Schémas OpenAPI, références et démarrages rapides."
ui_sdks_amp_cli: "SDK &amp; CLI"
ui_typescript_python_rust_and: "Clients TypeScript, Python, Rust et Go."
ui_real_time_webhooks: "Webhooks en temps réel"
ui_signed_event_streams_with: "Flux d'événements signés, avec relances automatiques."
ui_local_sandbox: "Bac à sable local"
ui_the_whole_platform_in: "Toute la plateforme dans un binaire, avec des données de test."
ui_governance: "Gouvernance"
ui_book_a_platform_consultation: "Demander une présentation"
ui_primary: "Principale"
ui_products_2: "Produits"
ui_core_ledger_engine_2: "Moteur de registre central"
ui_global_treasury_2: "Trésorerie mondiale"
ui_subscription_billing_2: "Facturation par abonnement"
ui_marketplace_settlements_2: "Règlements de place de marché"
ui_risk_amp_heuristic_guard: "Risque &amp; garde heuristique"
ui_solutions_2: "Solutions"
ui_software_platforms_2: "Plateformes logicielles"
ui_sustainable_finance_2: "Finance durable"
ui_private_wealth_2: "Gestion privée"
ui_global_commerce_2: "Commerce mondial"
ui_developers_2: "Développeurs"
ui_api_documentation_2: "Documentation de l'API"
ui_sdks_amp_cli_2: "SDK &amp; CLI"
ui_webhooks: "Webhooks"
ui_local_sandbox_2: "Bac à sable local"
ui_governance_2: "Gouvernance"
ui_security: "Sécurité"
ui_accessibility: "Accessibilité"
ui_static_site_generator: "Static Site Generator"
ui_systems_operational_99_999: "Systèmes opérationnels : 99,999 % de disponibilité sur douze mois. Chiffre illustratif."
ui_made_with_ssg: "Réalisé avec SSG"
ui_language: "Langue"
locale_path: "/fintech/fr/"
base_path: "/fintech/"
en_current: ""
fr_current: ' aria-current="true"'
translation_key: "developers"
slug_contact: "contact"
slug_developers: "developpeurs"
slug_governance: "gouvernance"
slug_products: "produits"
slug_solutions: "solutions"
ui_skip_link: "Aller au contenu principal"
ui_sitemap: "Plan du site"
ui_company: "Entreprise"
ui_footer_note: "Thème de démonstration : l'entreprise, les produits, les partenaires et les chiffres de ces pages sont fictifs et ne décrivent aucune activité réelle."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

<h2 id="api-documentation">Documentation de l'API</h2>

Chaque point d'accès est décrit dans un document OpenAPI 3.1, dont sont
tirés les pages de référence, les types des SDK et le validateur de
requêtes. La source est unique : la documentation ne peut pas décrire un
champ que l'API n'accepte plus.

<h2 id="sdks-and-cli">SDK et ligne de commande</h2>

Des bibliothèques clientes pour TypeScript, Python, Rust et Go, toutes
générées à partir de la même spécification et livrées avec leurs types.
Voici un règlement passé avec le client TypeScript :

```ts
import { CorvaneClient } from "@corvane/sdk";

const corvane = new CorvaneClient({
  apiKey: process.env.CORVANE_SECRET_KEY,
  environment: "sandbox",
});

const reglement = await corvane.treasury.settlements.create({
  sourceAccount: "acct_prime_9421",
  destinationAccount: "acct_meridian_0814",
  amount: { value: 45_000_000, currency: "EUR" },
  compliance: { esgTracking: true, auditTag: "T3_CAPITAL" },
});

console.log(reglement.referenceId);
```

<h2 id="real-time-webhooks">Webhooks en temps réel</h2>

Les flux d'événements sont signés avec une clé propre à chaque point de
réception et livrés avec un en-tête d'idempotence : une nouvelle tentative
se reconnaît au lieu d'être traitée deux fois. La livraison est retentée
selon un calendrier exponentiel pendant 72 heures, et chaque tentative
reste visible dans le tableau de bord.

<h2 id="static-architecture">Architecture statique</h2>

Les interfaces destinées aux clients sont compilées à l'avance et servies
sous forme de fichiers statiques. Le thème que vous lisez est construit de
la même façon, par le même générateur, et passe les mêmes contrôles.

<h2 id="local-sandbox">Bac à sable local</h2>

Un seul binaire fait tourner toute la plateforme en local avec des données
de test déterministes : des taux de change fixes, une horloge réglable et
chaque cas d'échec accessible par un numéro de compte documenté.
