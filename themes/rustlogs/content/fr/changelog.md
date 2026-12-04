---
name: "rlg"
short_name: "rlg"
title: "Journal des versions de rlg jusqu'à la 0.0.23 | rlg"
description: "Ce qui a changé dans les dernières versions de rlg, de l'arbre de dépendances allégé de la 0.0.13 au cœur no_std de la 0.0.23."
keywords: "changelog rlg, versions rlg, rlg 0.0.23, rlg 0.0.22, rlg 0.0.21, rlg 0.0.20, rlg 0.0.19"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Journal des versions"
headline: "Les versions de rlg jusqu'au 28 novembre 2026"
lead: "Les versions récentes, résumées d'après le CHANGELOG.md du projet et datées par leurs publications GitHub."
---
## 0.0.23, 28 novembre 2026

- Nouvelle crate `rlg-core` : `LogLevel`, un `Record` emprunté et les 14
  formats en `#![no_std]` + `alloc`, qui se compile pour des cibles sans
  système d'exploitation. rlg réexporte les niveaux et produit son rendu par
  elle ; aucun changement d'API ni de sortie.
- La CI ajoute l'orthographe, les données de licence REUSE et des builds par
  fonctionnalité.
- L'étape des changements incompatibles passe à la 0.0.24.

## 0.0.22, 28 novembre 2026

- Corrections de documentation et de conformité dans tout l'espace de
  travail ; aucun changement d'API ni de comportement depuis la 0.0.21.
- L'étape des changements incompatibles prévue pour cette version passe à la
  0.0.23. `rlg-mcp` sans `--root` reste déprécié, avec un avertissement, et
  devient une erreur à partir de la première version publiée le 2027-02-26
  ou après.
- rustlogs.com rejoint la famille de versions et paraît en 0.0.22 avec elle.

## 0.0.21, 28 novembre 2026

Une version de sécurité ; rien ne change dans l'API publique.

- **`rlg-mcp` ne lit les fichiers de journaux que sous une racine**
  (`--root` ou `RLG_MCP_ROOT`, sinon le répertoire courant avec un
  avertissement), avec des lectures bornées. **Changement de comportement :**
  un chemin absolu hors du répertoire courant est refusé, sauf si `--root` le
  couvre.
- **Aucun champ ne peut forger un enregistrement :** chaque format texte
  échappe les caractères de contrôle et ses propres délimiteurs, et le JSON
  échappe DEL et les caractères de contrôle C1. Une sortie qui contenait de
  tels caractères se lit différemment.
- Les valeurs journald contenant des sauts de ligne utilisent la forme de
  champ binaire, et `SYSLOG_IDENTIFIER` est le nom du programme.
- `rlg-otlp` valide les URL de point de terminaison et décode les
  pourcentages de `OTEL_EXPORTER_OTLP_[TRACES_]HEADERS`.
- Les fichiers de journaux sont créés en `0640` et les répertoires en
  `0750` ; le `Debug` de `Config` masque les valeurs de `env_vars` ;
  `rlg-tower` ne journalise que des en-têtes de trace bien formés.
- L'image de conteneur `rlg-mcp` est signée avec cosign et porte sa
  provenance et une nomenclature ; une cinquième cible de fuzzing,
  `render_one_line`, couvre le rendu, et `docs/THREAT-MODEL.md` nomme chaque
  frontière de confiance.

## 0.0.20, 27 novembre 2026

- Un span racine doté d'un champ W3C `traceparent` valide rejoint cette
  trace.
- `rlg::engine::set_sink` choisit dans le code la sortie du moteur, avant le
  premier enregistrement.
- Une fonctionnalité `config`, active par défaut, regroupe le chargement
  depuis les fichiers et l'environnement. **Breaking** pour les utilisateurs
  de `default-features = false`, qui doivent désormais l'activer.
- `caller` désigne le site d'appel de l'événement pour les enregistrements
  venus de `RlgLayer`, et les chemins absolus sont coupés pour commencer au
  répertoire de la crate.
- Le transport SSE de `rlg-mcp` refuse un message de plus de 1 Mio.

## 0.0.19, 27 novembre 2026

- `RlgLayer` porte le contexte des spans : les champs des spans, `span`,
  `span_path`, `trace_id` et `span_id`.
- `RlgLayer::with_scrub` et `RlgLayer::with_span_sink` ajoutent des points
  d'accroche pour le masquage et l'export des spans ; `rlg-otlp` exporte les
  spans vers `/v1/traces` et `rlg-redact` masque le chemin `tracing`, tous
  deux derrière une fonctionnalité `tracing`.
- **Breaking :** `RlgLayer` n'est plus `Copy`.
- rmcp 3.12 (RUSTSEC-2026-0462), suppression de chrono (RUSTSEC-2026-0543)
  et rustix 1.1.6 (RUSTSEC-2026-0486).

## 0.0.18, 6 novembre 2026

- **Breaking :** `rlg::commons` est supprimé ; dépendez directement de
  `euxis-commons`.
- Les transports HTTP de `rlg-mcp` vérifient Host et Origin, n'acceptent que
  des messages JSON, plafonnent les sessions ouvertes et la longueur des
  lignes sur l'entrée standard.

## 0.0.17, 6 novembre 2026

- euxis-commons 0.0.7 passe à toml 1.0, si bien que les builds compilent un
  seul exemplaire de `toml` au lieu de deux.

## 0.0.16, 1er novembre 2026

- **Breaking :** la version minimale de Rust est 1.89.0, pour chaque crate.
- La documentation de l'API `rlg` sur doc.rustlogs.com liste de nouveau la
  bibliothèque, et ses pages portent des liens canoniques et un sitemap.
- tokio 1.54 est requis (RUSTSEC-2026-0386).

## 0.0.15, 11 octobre 2026

- Les nomenclatures des versions sont signées avec cosign 3, sous forme d'un
  bundle Sigstore par fichier au lieu de fichiers `.sig` et `.crt` séparés.
- `make verify-release` s'arrête désormais à la première nomenclature dont la
  vérification échoue.
- Mises à jour des dépendances et de la CI.

## 0.0.14, 1er octobre 2026

- **Sûreté mémoire, macOS :** la sortie `os_log` déclarait la fonction
  variadique `syslog(3)` avec une liste d'arguments fixe, si bien que sur
  Apple Silicon elle pouvait lire un mot de pile périmé comme pointeur du
  message. Présent depuis la 0.0.9 ; corrigé.
- `fire()` coûte environ deux fois moins par thread quand huit threads
  journalisent en même temps, et ne construit plus l'attribut `caller` sur le
  thread appelant. **Breaking** pour le code qui construit un `LogEvent`
  littéral.
- **Breaking** (`rlg-otlp`) : l'exportateur bloquant utilise le client
  HTTP/1.1 propre à la crate et ne dépend plus de `ureq`.
- Le décompte des événements abandonnés est désormais exact quand le tampon
  est plein.

## 0.0.13, 1er octobre 2026

- `rlg-mcp` passe au SDK MCP officiel et sert stdio, le HTTP en flux et
  HTTP+SSE.
- `rlg` et `rlg-report` affichent les complétions de shell et les pages de
  manuel, et `make install` les installe.
- `fire()` est environ 40 % moins coûteux sur le thread appelant, avec une
  sortie identique à l'octet près.
- **Breaking** (`rlg-otlp`) : il envoie de l'OTLP/HTTP simple à un
  collecteur OpenTelemetry local et refuse les points de terminaison
  `https://` ; la fonctionnalité `grpc`, une ébauche, est supprimée.
- 82 crates quittent l'arbre de dépendances, dont `reqwest`, `tonic` et
  `notify` ; le rechargement à chaud de la configuration interroge désormais
  le fichier à intervalles réguliers.
- `rlg` se compile de nouveau sous Windows, et la CI le vérifie.

## 0.0.12, 26 août 2026

- Se compile pour des cibles sans atomiques 64 bits.
- Les crates sont publiées par le Trusted Publishing de crates.io.
- `rlg-mcp` gagne son prompt, ses ressources et l'outil `tail_logs_glob`.
- Corrige RUSTSEC-2026-0204.

## Où est l'historique complet ?

Chaque changement est dans
[CHANGELOG.md](https://github.com/sebastienrousseau/rlg/blob/main/CHANGELOG.md),
et les versions sont sur
[GitHub](https://github.com/sebastienrousseau/rlg/releases) et
[crates.io](https://crates.io/crates/rlg/versions).
