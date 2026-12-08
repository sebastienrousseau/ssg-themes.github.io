---
name: "Corral"
short_name: "Corral"
title: "Questions fréquentes sur corralctl | Corral"
description: "Réponses sur corralctl : ce que c'est, les forges prises en charge, s'il supprime quoi que ce soit, l'exécution sans surveillance, Windows, les sauvegardes, le serveur MCP et la licence."
keywords: "faq corralctl, questions corralctl, corralctl supprime-t-il des dépôts, corralctl windows"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions fréquentes"
lead: "Des réponses courtes d'abord ; chacune renvoie à la page détaillée lorsqu'elle existe."
nav_faqs: "true"
---
## Qu'est-ce que corralctl ?

corralctl est un outil en ligne de commande et un serveur MCP libres et gratuits, écrits en Go sous licence GPL-3.0, qui clonent vos dépôts depuis six forges dans une arborescence locale ordonnée et les tiennent synchronisés.

## Avec quelles forges fonctionne-t-il ?

GitHub, GitLab, Gitea, Forgejo, Codeberg et Bitbucket. Les dépôts clonés à la main depuis n'importe quel autre hôte fonctionnent quand même avec l'index, le serveur MCP et la recherche de symboles.

## Supprime-t-il les dépôts supprimés sur la forge ?

Pas lors d'une exécution normale. --orphans les signale, et la commande explicite prune ne supprime que ceux qui passent les contrôles de travail non publié, après votre confirmation avec --yes.

## Puis-je le lancer depuis cron ou un timer systemd ?

Oui. Il s'exécute par défaut de manière non interactive et toutes les demandes d'identifiants de git sont désactivées, si bien qu'une exécution planifiée ne reste jamais bloquée en attente d'une saisie.

## Où vont les dépôts sans langage principal ?

Dans le dossier d'écosystème Other, par exemple Public/Other/my-repo.

## Fonctionne-t-il sous Windows ?

Des binaires sont publiés pour Windows, mais les tags Finder de macOS n'y ont aucun effet et il y est moins testé que sous macOS et Linux ; WSL est la voie la mieux testée.

## Est-ce un outil de sauvegarde ?

Non. Il clone des copies de travail, pour les lire et les modifier. Pour des copies d'archive qui conservent toutes les références, utilisez git clone --mirror ou un outil de sauvegarde dédié.

## Le serveur MCP envoie-t-il mon code quelque part ?

Pas dans son mode par défaut en lecture seule : il n'effectue aucun appel réseau et ne contacte jamais l'API GitHub. Seuls les outils optionnels de clonage et de synchronisation accèdent au réseau, via git.

## Combien coûte-t-il ?

Rien. corralctl est un logiciel libre sous licence GNU General Public License v3.0.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que corralctl ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "corralctl est un outil en ligne de commande et un serveur MCP libres et gratuits, écrits en Go sous licence GPL-3.0, qui clonent vos dépôts depuis six forges dans une arborescence locale ordonnée et les tiennent synchronisés."
      }
    },
    {
      "@type": "Question",
      "name": "Avec quelles forges fonctionne-t-il ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "GitHub, GitLab, Gitea, Forgejo, Codeberg et Bitbucket. Les dépôts clonés à la main depuis n'importe quel autre hôte fonctionnent quand même avec l'index, le serveur MCP et la recherche de symboles."
      }
    },
    {
      "@type": "Question",
      "name": "Supprime-t-il les dépôts supprimés sur la forge ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Pas lors d'une exécution normale. --orphans les signale, et la commande explicite prune ne supprime que ceux qui passent les contrôles de travail non publié, après votre confirmation avec --yes."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je le lancer depuis cron ou un timer systemd ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Il s'exécute par défaut de manière non interactive et toutes les demandes d'identifiants de git sont désactivées, si bien qu'une exécution planifiée ne reste jamais bloquée en attente d'une saisie."
      }
    },
    {
      "@type": "Question",
      "name": "Où vont les dépôts sans langage principal ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Dans le dossier d'écosystème Other, par exemple Public/Other/my-repo."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-il sous Windows ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Des binaires sont publiés pour Windows, mais les tags Finder de macOS n'y ont aucun effet et il y est moins testé que sous macOS et Linux ; WSL est la voie la mieux testée."
      }
    },
    {
      "@type": "Question",
      "name": "Est-ce un outil de sauvegarde ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. Il clone des copies de travail, pour les lire et les modifier. Pour des copies d'archive qui conservent toutes les références, utilisez git clone --mirror ou un outil de sauvegarde dédié."
      }
    },
    {
      "@type": "Question",
      "name": "Le serveur MCP envoie-t-il mon code quelque part ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Pas dans son mode par défaut en lecture seule : il n'effectue aucun appel réseau et ne contacte jamais l'API GitHub. Seuls les outils optionnels de clonage et de synchronisation accèdent au réseau, via git."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-il ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. corralctl est un logiciel libre sous licence GNU General Public License v3.0."
      }
    }
  ]
}
</script>
