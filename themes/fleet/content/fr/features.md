---
name: "Corral"
short_name: "Corral"
title: "Fonctionnalités : arborescence, synchronisation intelligente, exec, réplication et recherche de symboles | Corral"
description: "Ce que fait corralctl : une arborescence ordonnée Public/Private/Forks avec tags Finder, une synchronisation intelligente qui ignore les clones inchangés, un exec parallèle, la réplication vers d'autres forges, et la recherche de symboles inter-dépôts."
keywords: "fonctionnalités corralctl, synchronisation git intelligente, git exec sur tous les dépôts, réplication entre forges git, recherche de symboles inter-dépôts"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Six choses que corralctl fait pour vos dépôts"
lead: "Chaque section explique ce que fait la fonctionnalité, la commande qui la lance et ses limites. Le serveur MCP a sa propre page."
nav_features: "true"
---

<h2 id="organised-layout">Arborescence ordonnée</h2>

**corralctl place chaque clone à un chemin prévisible :**
`Collection/Bucket/Name`. La collection est `Public`, `Private` ou `Forks` ; le
bucket est un nom d'écosystème lisible dans le Finder, comme `Go`, `Rust`,
`Python` ou `Web`. Les dépôts sans langage principal vont dans `Other`, et les
dépôts `.github.io` vont toujours dans `Web`.

```text
~/Code/
├── Public/
│   ├── Go/corral/
│   └── Web/project.github.io/
├── Private/Python/internal-tool/
└── Forks/Rust/upstream-project/
```

Les arborescences plates existantes sont migrées vers cette structure et les
dossiers vides laissés derrière sont supprimés. Si un chemin fixe compte pour
vous, `--layout` accepte un modèle construit à partir des variables `.Owner`,
`.Name`, `.Collection`, `.Bucket`, `.Language` et `.Visibility`.

Sur macOS, corralctl écrit aussi des tags Finder natifs (couleurs de cycle de
vie, plus des métadonnées de visibilité, d'écosystème, de propriétaire, de
fork, d'archivage, de modèle et de miroir) sans remplacer les tags que vous
avez ajoutés vous-même. Désactivez-les avec `--finder-tags=false`.

<h2 id="smart-syncing">Synchronisation intelligente</h2>

**corralctl évite `git pull` quand rien de nouveau n'a été poussé.** À côté
du dossier `.git/` de chaque clone, il conserve un fichier annexe
`.corral-state.json` qui enregistre l'horodatage `pushed_at` de la forge.
Lorsque la forge renvoie la même valeur à l'exécution suivante, le pull est
entièrement évité. Le README du projet chiffre le gain à un facteur de 10 à
50 sur les synchronisations.

- `--force-sync` fait un pull sur chaque clone quoi qu'il arrive.
- `--no-sync` clone ce qui manque et ne met rien à jour.

<h2 id="exec-mode">Mode exec</h2>

**`corralctl exec` exécute une commande shell dans chaque clone en
parallèle.** Restreignez-la avec les mêmes filtres que pour le clonage :

```bash
corralctl exec "git status -s" --languages go,rust --visibility private
```

<h2 id="mirror-to-other-forges">Réplication vers d'autres forges</h2>

**`corralctl sync` pousse l'arborescence ordonnée vers d'autres forges.** Pour
chaque dépôt et chaque destination, il crée le dépôt distant si nécessaire,
avec la visibilité qu'indique son dossier (`Public/` ou `Private/`), puis
pousse toutes les branches et tous les tags en un seul aller-retour.

```bash
corralctl sync --to gitlab --to gitea@https://git.example.com --dry-run
```

Les branches ne sont jamais poussées en force : une destination qui a divergé
est refusée et signalée. Deux dépôts locaux portant le même nom, un push vers
l'origine même d'un dépôt, et une destination de visibilité opposée sont tous
refusés plutôt que devinés. Les résultats sont fournis en texte, JSON ou
NDJSON, et le code de sortie est non nul si un dépôt a échoué.

## Sélection interactive

**`corralctl -i <owner>` ouvre un tableau de bord dans le terminal** pour
rechercher, trier et choisir les dépôts à cloner avant toute exécution.
Espace sélectionne ou désélectionne un dépôt, `/` passe en mode commande
(`/sort language`, `/all`, `/none`), et Entrée lance l'exécution.

<h2 id="cross-repository-symbol-lookup">Recherche de symboles inter-dépôts</h2>

**corralctl indique où un élément est déclaré parmi tous les clones de la
machine,** et pas seulement dans le dépôt ouvert dans un éditeur. Via le
[serveur MCP](/mcp-server/), `corral_find_symbol` renvoie le dépôt, le
fichier, la ligne et la nature d'une déclaration ; `corral_search_code`
trouve où un texte est écrit ; `corral_repo_overview` résume un dépôt en un
seul appel.

- **Langages indexés :** Go, Python, TypeScript, JavaScript et Rust. Le Go
  est analysé avec le propre parseur du compilateur Go ; les autres avec un
  analyseur ligne par ligne qui ignore les commentaires et le contenu des
  chaînes.
- **Mesuré :** sur un espace de travail réel de 187 dépôts, une recherche
  inter-dépôts est passée de 6,9 s à 1,3 s, principalement grâce à la
  recherche en parallèle dans les dépôts et, pour le reste, grâce à un cache
  de symboles.
- **Limites :** il ne résout pas les types, ne trouve pas les références et
  ne renomme pas. Un serveur de langage le fait, un projet à la fois.
