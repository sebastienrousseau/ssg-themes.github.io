---
name: "rlg"
short_name: "rlg"
title: "Sécurité de rlg : signalement, contrôles, vérification | rlg"
description: "Comment signaler une vulnérabilité de rlg, où le code unsafe est permis, les contrôles du moteur, la chaîne d'approvisionnement et la vérification."
keywords: "sécurité rlg, signaler une vulnérabilité rlg, unsafe journalisation Rust, sbom rlg, cosign verify rlg"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Le modèle de sécurité et comment le vérifier"
lead: "Ce que rlg garantit, ce qu'il vous laisse, et la preuve de chaque affirmation."
nav_security: "true"
---
## Comment signaler une vulnérabilité ?

En privé, via le
[formulaire de signalement de GitHub](https://github.com/sebastienrousseau/rlg/security/advisories/new) ;
la [politique de sécurité](https://github.com/sebastienrousseau/rlg/security/policy)
de rlg explique la suite. N'ouvrez pas de ticket public. Joignez un exemple
minimal qui reproduit le problème, la version concernée et votre évaluation
de l'impact. La politique vise un accusé de réception sous 5 jours ouvrés.
Seule la dernière version 0.0.x publiée reçoit des correctifs de sécurité.

## Où le code unsafe est-il permis ?

`unsafe_code` est interdit dans chaque crate de l'espace de travail. Les
exceptions sont les appels à travers une frontière C, chacun dans un module
signalé avec un commentaire de sûreté : `syslog(3)` pour la sortie macOS dans
`rlg`, et les appels d'identifiant de thread et d'utilisateur dans
`rlg-ebpf`.

## Quelles limites impose-t-il aux ressources ?

- Le tampon circulaire est borné à 65 536 enregistrements ; quand il est
  plein, les plus anciens sont abandonnés et comptés, si bien qu'une rafale
  ne peut pas faire croître la mémoire sans limite.
- `rlg-otlp` plafonne les en-têtes de réponse d'un collecteur à 16 Kio, met
  chaque requête sous délai et refuse les points de terminaison `https://`,
  faute de pile TLS propre.
- `rlg-mcp` ne lit que des fichiers ordinaires sous sa racine de journaux
  (`--root`, sinon `RLG_MCP_ROOT`, sinon le répertoire courant avec un
  avertissement) ; un chemin hors de cette racine, par `..`, un chemin absolu
  ou un lien symbolique, reçoit un unique message de refus. Les lectures sont
  bornées à 64 Mio par fichier, 1 Mio par ligne (les lignes plus longues sont
  ignorées), 10 000 enregistrements par réponse et 1 000 correspondances de
  motif. Ses transports HTTP plafonnent un message à 1 Mio et les sessions
  ouvertes à 64 par défaut. `--root` devient obligatoire à partir de la
  première version publiée le 2027-02-26 ou après.
- Aucun champ ne peut forger un enregistrement : depuis la 0.0.21, chaque
  format texte échappe les caractères de contrôle et ses propres délimiteurs,
  et les valeurs journald contenant des sauts de ligne utilisent la forme de
  champ binaire.
- `rlg-otlp` refuse une URL de point de terminaison contenant des caractères
  de contrôle, des espaces ou des caractères non ASCII, et résout le DNS dans
  le délai de la requête.
- Sous Unix, les fichiers de journaux sont créés en `0640` et les répertoires
  en `0750`, et la rotation n'écrase jamais une archive.
- La sortie `Debug` de `Config` et `Config::diff` masquent les valeurs de
  `env_vars`, et `rlg-tower` ne journalise un en-tête de trace que s'il s'agit
  d'un `traceparent` ou d'un identifiant court et simple.
- Les enregistrements encore dans le tampon quand le processus est tué, avant
  que le `FlushGuard` soit libéré, sont perdus.

Le [modèle de menaces](https://github.com/sebastienrousseau/rlg/blob/main/docs/THREAT-MODEL.md)
nomme chaque frontière de confiance, ce qui la protège et ce qui reste ouvert.

## Qu'est-ce qui est vérifié, et à quelle fréquence ?

| Contrôle | Ce qu'il couvre | Quand |
| :--- | :--- | :--- |
| Miri | Le comportement indéfini dans le moteur et l'appel `syslog` | Chaque push sur `main`, et les pull requests qui touchent le moteur |
| Loom | La poignée de main d'arrêt et le compteur de sessions, sous chaque entrelacement de threads | Les pull requests qui touchent le moteur |
| Kani | La conversion des niveaux et le compteur de sessions, vérifiés par modèle | Les fusions sur `main` et chaque semaine |
| cargo-fuzz | Cinq cibles : l'analyse d'un enregistrement, les noms de formats, le chargement de la configuration, le masquage, le rendu d'une ligne (`render_one_line`) | 30 secondes chacune quand le workflow Fuzz Smoke est lancé à la main |
| proptest | La sortie des formats, la règle NDJSON d'une ligne par enregistrement, les filtres | Chaque exécution des tests |
| cargo-semver-checks | Les changements incompatibles non annoncés | Les pull requests qui touchent les crates |

La suite de tests maintient la couverture de lignes à 95 % ou plus.

## Comment la chaîne d'approvisionnement est-elle contrôlée ?

- `cargo deny` vérifie les licences, les avis de sécurité et les sources, sur
  toutes les fonctionnalités.
- `cargo vet` exige que chaque dépendance soit auditée, importée d'un
  ensemble d'audits de confiance, ou exemptée avec une raison.
- Les crates sont publiées depuis la CI par le Trusted Publishing de
  crates.io.
- Chaque version porte des nomenclatures logicielles SPDX et CycloneDX,
  signées sans clé avec Sigstore.

## Vérifier une version

Depuis la version 0.0.15, chaque nomenclature est accompagnée d'un bundle
Sigstore. Avec cosign 3 ou plus récent :

```bash
TAG=v0.0.23
BASE="https://github.com/sebastienrousseau/rlg/releases/download/${TAG}"
for f in sbom.spdx.json sbom.cyclonedx.json; do
  curl -sLO "${BASE}/${f}"
  curl -sLO "${BASE}/${f}.sigstore.json"
  cosign verify-blob \
    --bundle "${f}.sigstore.json" \
    --certificate-identity-regexp \
      'https://github.com/sebastienrousseau/rlg/.github/workflows/release.yml@refs/tags/v[0-9]+.*' \
    --certificate-oidc-issuer https://token.actions.githubusercontent.com \
    "$f"
done
```

Chaque fichier doit afficher `Verified OK`. Les versions jusqu'à la 0.0.14
portent à la place un `.sig` et un `.crt` par fichier ; la
[procédure de vérification](https://github.com/sebastienrousseau/rlg/blob/main/pkg/VERIFY.md)
couvre les deux, ainsi que la vérification de la signature SSH d'un tag de
version avec les clés de `KEYS.asc`. Les binaires précompilés sont listés
avec leur SHA-256 dans le fichier `SHA256SUMS` de chaque version.

### L'image de conteneur rlg-mcp

Depuis la 0.0.21, l'image `ghcr.io/sebastienrousseau/rlg-mcp` est construite
avec sa provenance et une nomenclature, et signée sans clé avec cosign.
Vérifiez-la avant de l'exécuter :

```bash
cosign verify ghcr.io/sebastienrousseau/rlg-mcp:0.0.23 \
  --certificate-identity-regexp '^https://github.com/sebastienrousseau/rlg/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```
