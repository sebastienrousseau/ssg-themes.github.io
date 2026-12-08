---
name: "rlg"
short_name: "rlg"
title: "Questions fréquentes sur rlg | rlg"
description: "Réponses sur rlg : son coût face à tracing, les appels log et tracing, où vont les enregistrements, les spans, Windows, la stabilité et la licence."
keywords: "faq rlg, rlg contre tracing, rlg windows, spans rlg, plantage rlg, licence rlg"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions fréquentes"
lead: "Les réponses courtes d'abord ; chacune renvoie à la page qui donne le détail, quand il y en a une."
nav_faqs: "true"
---
## Qu'est-ce que rlg ?

rlg, le projet RustLogs, est une bibliothèque de journalisation structurée pour Rust, libre et gratuite. `fire()` pousse un enregistrement dans un tampon circulaire et rend la main ; un thread d'arrière-plan le formate dans l'un de 14 formats et l'écrit dans os_log sous macOS, journald sous Linux ou sur la sortie standard. Voir les [fonctionnalités](/features/).

## Est-il plus rapide que tracing ?

Sur le thread appelant, il coûte à peu près autant : 598 ns contre 591 ns pour un enregistrement dans une exécution de CI publiée, et 947 ns contre 1 117 ns avec trois attributs. La différence est que rlg n'a pas encore formaté ni écrit l'enregistrement : votre thread n'attend donc jamais les entrées-sorties. La [page performances](/benchmarks/) donne le tableau complet.

## Puis-je garder mes appels log et tracing ?

Oui. `rlg::init()` installe rlg derrière la façade log et comme abonné tracing, de sorte que les appels existants `log::info!` et `tracing::info!` sont écrits par rlg. Voir le [guide de migration](/migration/).

## Où vont mes enregistrements ?

Dans os_log sous macOS et journald sous Linux, et sur la sortie standard ailleurs, y compris sous Windows, ou sous Linux quand journald ne tourne pas. Définissez `RLG_FALLBACK_STDOUT=1` pour les envoyer sur la sortie standard. Voir [les sorties natives](/features/#native-sinks).

## Un plantage peut-il faire perdre des enregistrements ?

Oui. Les enregistrements attendent en mémoire que le thread d'arrière-plan les écrive, si bien que ceux encore dans le tampon quand le processus est tué sont perdus. Libérer le `FlushGuard` renvoyé par `rlg::init()` les écrit.

## Fonctionne-t-il sous Windows ?

rlg se compile sous Windows, ce que la CI vérifie, et y écrit sur la sortie standard. Il n'y a pas de sortie native vers le journal d'événements de Windows. Des binaires précompilés de rlg, rlg-report et `rlg-mcp` sont publiés pour Windows.

## Prend-il en charge les spans ?

Oui, depuis la 0.0.19, par `tracing`. Avec la fonctionnalité `tracing-layer`, `RlgLayer` donne à chaque enregistrement les champs des spans actifs, le nom et le chemin du span, ainsi qu'un `trace_id` et un `span_id`. `RlgLayer::with_span_sink` reçoit chaque span fermé, et le `SpanExporter` de rlg-otlp les envoie au point `/v1/traces` d'un collecteur OpenTelemetry. Depuis la 0.0.20, un span racine doté d'un champ W3C `traceparent` rejoint cette trace. Vous créez toujours les spans avec `tracing`. Voir [le contexte de span](/features/#span-context-and-trace-export).

## Un agent d'IA peut-il lire mes journaux ?

Oui, par le serveur `rlg-mcp`, qui donne aux clients MCP des outils pour suivre, filtrer et résumer des fichiers de journaux, sur stdio ou HTTP. Voir [les journaux pour les agents d'IA](/features/#logs-for-ai-agents-over-mcp).

## L'API est-elle stable ?

Non. rlg en est à la 0.0.x : n'importe quelle version peut donc casser votre build, et il n'a qu'un mainteneur. Les changements incompatibles sont marqués dans le CHANGELOG, et cargo-semver-checks s'exécute sur les pull requests qui modifient les crates.

## Combien coûte-t-il, et sous quelle licence ?

Rien. rlg est un logiciel libre sous licence Apache 2.0 ou MIT, au choix.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que rlg ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "rlg, le projet RustLogs, est une bibliothèque de journalisation structurée pour Rust, libre et gratuite. fire() pousse un enregistrement dans un tampon circulaire et rend la main ; un thread d'arrière-plan le formate dans l'un de 14 formats et l'écrit dans os_log sous macOS, journald sous Linux ou sur la sortie standard."
      }
    },
    {
      "@type": "Question",
      "name": "Est-il plus rapide que tracing ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Sur le thread appelant, il coûte à peu près autant : 598 ns contre 591 ns pour un enregistrement dans une exécution de CI publiée, et 947 ns contre 1 117 ns avec trois attributs. La différence est que rlg n'a pas encore formaté ni écrit l'enregistrement : votre thread n'attend donc jamais les entrées-sorties."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je garder mes appels log et tracing ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. rlg::init() installe rlg derrière la façade log et comme abonné tracing, de sorte que les appels existants log::info! et tracing::info! sont écrits par rlg."
      }
    },
    {
      "@type": "Question",
      "name": "Où vont mes enregistrements ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Dans os_log sous macOS et journald sous Linux, et sur la sortie standard ailleurs, y compris sous Windows, ou sous Linux quand journald ne tourne pas. Définissez RLG_FALLBACK_STDOUT=1 pour les envoyer sur la sortie standard."
      }
    },
    {
      "@type": "Question",
      "name": "Un plantage peut-il faire perdre des enregistrements ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Les enregistrements attendent en mémoire que le thread d'arrière-plan les écrive, si bien que ceux encore dans le tampon quand le processus est tué sont perdus. Libérer le FlushGuard renvoyé par rlg::init() les écrit."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-il sous Windows ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "rlg se compile sous Windows, ce que la CI vérifie, et y écrit sur la sortie standard. Il n'y a pas de sortie native vers le journal d'événements de Windows. Des binaires précompilés de rlg, rlg-report et rlg-mcp sont publiés pour Windows."
      }
    },
    {
      "@type": "Question",
      "name": "Prend-il en charge les spans ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui, depuis la 0.0.19, par tracing. Avec la fonctionnalité tracing-layer, RlgLayer donne à chaque enregistrement les champs des spans actifs, le nom et le chemin du span, ainsi qu'un trace_id et un span_id. RlgLayer::with_span_sink reçoit chaque span fermé, et le SpanExporter de rlg-otlp les envoie au point /v1/traces d'un collecteur OpenTelemetry. Depuis la 0.0.20, un span racine doté d'un champ W3C traceparent rejoint cette trace. Vous créez toujours les spans avec tracing."
      }
    },
    {
      "@type": "Question",
      "name": "Un agent d'IA peut-il lire mes journaux ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui, par le serveur rlg-mcp, qui donne aux clients MCP des outils pour suivre, filtrer et résumer des fichiers de journaux, sur stdio ou HTTP."
      }
    },
    {
      "@type": "Question",
      "name": "L'API est-elle stable ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. rlg en est à la 0.0.x : n'importe quelle version peut donc casser votre build, et il n'a qu'un mainteneur. Les changements incompatibles sont marqués dans le CHANGELOG, et cargo-semver-checks s'exécute sur les pull requests qui modifient les crates."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-il, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. rlg est un logiciel libre sous licence Apache 2.0 ou MIT, au choix."
      }
    }
  ]
}
</script>
