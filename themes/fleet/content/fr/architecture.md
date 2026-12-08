---
name: "Corral"
short_name: "Corral"
title: "Fonctionnement de corralctl : de l'API de la forge au pool de workers | Corral"
description: "Ce qui se passe lors d'une exécution de corralctl : la vérification préalable de git, l'authentification, le listage paginé concurrent, le rendu de l'arborescence, le pool de workers, les décisions de synchronisation intelligente et le fichier d'état annexe."
keywords: "architecture corralctl, fonctionnement de corralctl, pool de workers git clone, synchronisation intelligente pushed_at"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "architecture"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnement"
headline: "Ce qui se passe lors d'une exécution de corralctl"
lead: "Une exécution suit une séquence d'étapes fixe, et chacune peut être observée avec --dry-run ou --log-level debug."
nav_docs: "true"
---
## Les étapes d'une exécution

1. **Vérification préalable.** corralctl vérifie que `git` est dans le
   `PATH` et s'arrête avec une erreur claire si ce n'est pas le cas.
2. **Authentification.** Il résout les identifiants : un jeton explicite,
   l'environnement, ou la CLI `gh`.
3. **Listage des dépôts.** Il récupère la première page depuis l'API de la
   forge et, s'il y en a d'autres, récupère le reste en parallèle, jusqu'à
   cinq pages à la fois.
4. **Filtrage et sélection.** Les filtres de visibilité, de langage, de fork
   et d'archivage s'appliquent ; avec `-i`, vous faites votre choix dans le
   tableau de bord du terminal.
5. **Rendu des chemins.** Le modèle d'arborescence transforme chaque dépôt en
   son chemin `Collection/Bucket/Name`.
6. **Répartition entre les workers.** Un pool de `--concurrency` workers prend
   chaque dépôt et décide : le cloner, l'ignorer ou le synchroniser.
7. **Synchronisation intelligente.** Pour un clone existant, le worker compare
   le `pushed_at` de la forge à la valeur enregistrée dans
   `.corral-state.json`, et ne lance `git pull --rebase --autostash` que si
   elle a avancé.
8. **Enregistrement et nettoyage.** Chaque worker horodate le fichier annexe ;
   à la fin, les dossiers vides laissés par une ancienne arborescence plate
   sont supprimés et, avec `--orphans`, les clones qui n'existent plus en
   amont sont signalés.

## Pourquoi un seul binaire statique

corralctl est écrit en Go sans dépendance C (`CGO_ENABLED=0`), si bien qu'un
binaire de version n'est lié à aucune libc et s'exécute comme un seul
fichier. Le même binaire fait office de CLI, de tableau de bord en terminal
et de serveur MCP.

## Pour aller plus loin

Les choix de conception sont consignés sous forme d'ADR (architecture
decision records) dans le
[dépôt](https://github.com/sebastienrousseau/corralctl/tree/main/docs/adr),
et [docs/ARCHITECTURE.md](https://github.com/sebastienrousseau/corralctl/blob/main/docs/ARCHITECTURE.md)
décrit les paquets.
