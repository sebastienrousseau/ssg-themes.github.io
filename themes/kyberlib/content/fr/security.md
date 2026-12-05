---
name: "kyberlib"
short_name: "kyberlib"
title: "Sécurité : modèle de menace et état de l'audit | kyberlib"
description: "Comment signaler une vulnérabilité de kyberlib, son modèle de menace, ses fonctions en temps constant, l'état de l'audit et la vérification des versions."
keywords: "sécurité kyberlib, ML-KEM temps constant, KyberSlash, audit kyberlib, vérifier une version kyberlib, SLSA"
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
lead: "Ce contre quoi kyberlib protège, ce qu'elle vous laisse, et les preuves de chaque affirmation, y compris ce qui n'a pas encore été fait."
nav_security: "true"
---
## Comment signaler une vulnérabilité ?

Signalez-la en privé via le
[signalement privé de vulnérabilités](https://github.com/sebastienrousseau/kyberlib/security/advisories/new)
de GitHub (l'onglet Security du dépôt, puis *Report a vulnerability*), avec
une description, la version concernée (un hachage de commit si vous en avez
un), un moyen de reproduire et l'impact que vous avez évalué. Les signalements
sont acceptés en anglais ou en français. N'ouvrez pas de ticket GitHub public
pour un bogue de sécurité.

Le projet vise à accuser réception d'un signalement sous 48 heures, à lui
attribuer une gravité sous 7 jours et à corriger les problèmes critiques sous
30 jours. La divulgation est coordonnée : un correctif est livré avec une
version corrigée, un CVE le cas échéant, un avis RustSec et, s'il le souhaite,
la mention de l'auteur du signalement. La politique complète, y compris la
protection des recherches menées de bonne foi, se trouve dans
[SECURITY.md](https://github.com/sebastienrousseau/kyberlib/security/policy).

Seule la dernière version 0.0.x publiée reçoit des correctifs de sécurité.

## Contre quoi kyberlib protège-t-elle ?

En tant qu'appelant, vous fournissez un générateur de nombres aléatoires
cryptographiquement sûr, gérez les clés privées selon votre propre politique,
et transportez clés publiques et chiffrés sur un canal offrant l'intégrité
dont vous avez besoin. Dans ce cadre, kyberlib protège contre :

| Menace | Défense |
| :--- | :--- |
| Oracles de décapsulation | Rejet implicite (FIPS 203, section 6.3) : aucun branchement selon la validité du chiffré |
| Fuites temporelles dans `decapsulate` | `verify` et `cmov` en temps constant ; aucune division sur des valeurs secrètes, contrôlé en CI |
| Matériel secret laissé en mémoire | `ZeroizeOnDrop` sur les clés secrètes et les secrets partagés ; les types de clé secrète ne sont pas `Copy` |
| Paniques sur une entrée malformée | Les constructeurs `try_from` renvoient une erreur pour une mauvaise longueur au lieu de paniquer, vérifié par fuzzing |
| Confusion d'algorithme | Un identifiant d'algorithme et un identifiant d'objet pour chaque jeu de paramètres |

Hors périmètre : les attaques physiques comme le cold boot, le JTAG ou
l'injection de fautes ; un noyau, un hyperviseur ou une source d'aléa
compromis ; les canaux auxiliaires d'un allocateur que vous branchez ; et les
attaques contre l'interface d'aléa du système d'exploitation.

## Quelles fonctions sont en temps constant ?

| Fonction | Implémentation en Rust pur |
| :--- | :--- |
| `decapsulate` | Temps constant |
| `encapsulate` | Temps constant |
| `verify`, `cmov` | Temps constant |
| `poly_compress`, `poly_tomsg` | Temps constant, audit KyberSlash sans constat |
| Sérialisation des clés | Temps constant sur les octets secrets |

Avec la fonctionnalité `fips`, ces opérations s'exécutent dans le module FIPS
d'AWS-LC, et ce sont ses propres propriétés de temps constant qui
s'appliquent.

L'affirmation est vérifiée statistiquement avec dudect, un test t de Welch sur
les distributions de temps ; les derniers résultats publiés sont sur la
[page performances](/benchmarks/#is-decapsulation-constant-time). L'audit des
divisions est consigné dans
l'[ADR 0003](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0003-kyberslash-audit.md)
et imposé en CI par `scripts/kyberslash-guard.sh`.

## A-t-elle été auditée ?

**Pas encore.** La version 1.0 ne sera pas publiée avant qu'un audit
indépendant soit terminé et que ses constats soient corrigés et revérifiés
([ticket #177](https://github.com/sebastienrousseau/kyberlib/issues/177)).
L'appel d'offres, le dossier de documentation et la liste de préparation
destinés aux auditeurs se trouvent dans
[docs/audits](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/audits).

## FIPS 140-3

Une crate en Rust pur ne peut pas être validée FIPS 140-3 seule. Passer les
vecteurs ACVP du NIST montre que la sortie de kyberlib correspond à FIPS 203 ;
ce n'est pas un certificat CMVP. Pour une charge de travail qui doit utiliser
un module validé, la fonctionnalité `fips` exécute l'API ML-KEM typée dans le
module FIPS d'AWS-LC via `aws-lc-rs`, en conservant l'API et les encodages de
clés de kyberlib. kyberlib elle-même ne détient aucun certificat et ne sera pas
soumise à la validation
([ADR 0007](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0007-no-cmvp-submission.md)).
Les opérations qui restent hors du module, et la façon de vérifier la
couverture du certificat dans votre environnement, sont décrites dans
[docs/FIPS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/FIPS.md).

## Comment la chaîne d'approvisionnement est-elle contrôlée ?

- `cargo deny` s'exécute en CI et vérifie les licences, les avis de sécurité
  et les sources.
- `cargo vet` enregistre les audits importés des jeux d'audits d'autres
  organisations.
- Une tâche de CI construit l'espace de travail hors ligne à partir de la
  sortie de `cargo vendor`.
- `Cargo.lock` est versionné, et chaque action GitHub est épinglée à un
  commit.
- Les seules dépendances d'exécution obligatoires de la bibliothèque
  principale sont `rand_core` et `zeroize`.

## Vérifier une version

Le workflow de publication enregistre la provenance de build SLSA de chaque
fichier `.crate` qu'il publie, signée via les attestations d'artefacts de
GitHub, et joint à la version la crate, un bundle cosign sans clé, les
empreintes SHA-256 et SHA-512 et une nomenclature cryptographique CycloneDX,
comme pour
[v0.0.18](https://github.com/sebastienrousseau/kyberlib/releases/tag/v0.0.18).
Pour les vérifier :

```bash
gh release download v0.0.18 -R sebastienrousseau/kyberlib \
  --pattern 'kyberlib-0.0.18.crate*' --pattern SHA256SUMS
gh attestation verify --owner sebastienrousseau kyberlib-0.0.18.crate
cosign verify-blob \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/kyberlib/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --bundle kyberlib-0.0.18.crate.cosign-bundle.json kyberlib-0.0.18.crate
shasum -a 256 --ignore-missing -c SHA256SUMS
```

L'attestation désigne `.github/workflows/release.yml` au tag `v0.0.18` comme
le build qui a produit le fichier.
