---
name: "Corral"
short_name: "Corral"
title: "Serveur MCP pour les agents de code IA | Corral"
description: "corralctl mcp sert vos clones locaux à Claude Code, Cursor, Cline et aux autres clients MCP : en lecture seule par défaut, confiné à une seule racine, avec une recherche de symboles et de code inter-dépôts."
keywords: "corralctl mcp, serveur MCP pour dépôts git, espace de travail model context protocol, dépôts mcp claude code, recherche de code inter-dépôts"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "mcp-server"
schema: "page"
changefreq: "monthly"
eyebrow: "Serveur MCP"
headline: "Votre espace de travail local, servi aux agents de code IA"
lead: "corralctl mcp donne à un agent accès à chaque clone de la machine pour y chercher et lire, sans contacter l'API GitHub et sans rien écrire, sauf si vous l'autorisez."
---
## Que fait le serveur MCP ?

`corralctl mcp` est un serveur Model Context Protocol qui porte sur les
dépôts que corralctl a clonés. Là où le serveur MCP d'une forge couvre l'API
distante (tickets, pull requests, recherche), corralctl couvre les copies
locales, rangées par visibilité et par langage. **Dans son mode par défaut en
lecture seule, il n'effectue aucun appel réseau.**

## Quels outils propose-t-il ?

Neuf outils en lecture seule :

| Outil | Répond à |
| :--- | :--- |
| `corral_list_repos` | Les clones locaux filtrés par visibilité, langage, nom ou état de synchronisation |
| `corral_find_repo` | Un clone à partir d'un nom approximatif, ou les candidats |
| `corral_get_repo_metadata` | Les métadonnées complètes d'un clone, y compris sa branche |
| `corral_status_summary` | Les décomptes par visibilité et par langage |
| `corral_workspace_index` | L'espace de travail entier en un seul appel structuré |
| `corral_find_symbol` | Où un symbole est déclaré, parmi tous les clones |
| `corral_search_code` | Où un texte apparaît, parmi tous les clones |
| `corral_repo_overview` | La structure d'un dépôt en un seul appel |
| `corral_discover_repos` | Les dépôts sur le disque que corralctl ne gère pas encore |

Avec `--enable-mutations`, quatre de plus : `corral_sync_repo`,
`corral_clone_repo`, `corral_adopt_repo` et, uniquement si
`--enable-destructive-mutations` est aussi passé, `corral_delete_repo`.

## Comment l'ajouter à Claude Code ou à Cursor ?

Claude Code :

```bash
claude mcp add corral -- corralctl mcp
```

Cursor ou Cline, dans `mcp.json` :

```json
{
  "mcpServers": {
    "corral": { "command": "corralctl", "args": ["mcp"] }
  }
}
```

Une image de conteneur, `ghcr.io/sebastienrousseau/corralctl`, exécute le
même serveur sur un montage en lecture seule de votre espace de travail ; le
[README](https://github.com/sebastienrousseau/corralctl#install) en donne la
configuration.

## Qu'est-ce qui empêche un agent de faire des dégâts ?

- **Lecture seule par défaut.** Les écritures exigent `--enable-mutations` ;
  la suppression exige une seconde option.
- **La suppression échoue en mode fermé.** Un clone contenant du travail non
  validé, non poussé, remisé, dans un sous-module ou ignoré par git est
  refusé, et le motif est consigné dans le journal d'audit.
- **Une personne approuve chaque suppression** via l'élicitation MCP, sauf si
  vous passez `--no-confirm-deletes` pour un espace de travail que vous
  acceptez de perdre.
- **Chemins confinés.** Les accès aux fichiers résolvent les liens
  symboliques et bloquent `..`, si bien qu'un agent ne peut pas lire en
  dehors de la racine.
- **Audité.** Chaque mutation écrit un enregistrement d'intention avant de
  s'exécuter et un enregistrement d'achèvement après, dans
  `~/.local/state/corral/mutations.log`.
- **Local par défaut.** Le transport standard est stdio. Les transports HTTP
  n'écoutent que sur l'interface de bouclage et refusent `0.0.0.0`, sauf si
  vous passez `--allow-remote`.
