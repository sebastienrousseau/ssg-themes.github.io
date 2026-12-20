# Authentifier les requêtes

> Envoyez une clé bearer avec chaque requête, séparez clés de test et de production, et renouvelez-les sans interruption.

**Produit fictif:** L'API Docs et ses clés sont fictives. Ce guide montre comment se lit une page d'authentification dans ce thème.

## Envoyer la clé

Authentifiez chaque requête avec une clé de type bearer dans l'en-tête `Authorization`. Les requêtes sans clé, ou avec la clé dans l'URL, sont refusées.

```bash
curl https://api.example.com/v1/pages \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

## Clés de test et de production

| Préfixe | Accède à | Usage |
| --- | --- | --- |
| `dk_test_` | Données de test seulement | Développement, intégration continue, essais |
| `dk_live_` | Votre documentation publiée | Tâches de publication en production |

Une clé de test ne peut jamais modifier une page publiée : une erreur dans un script n'atteint pas vos lecteurs.

## Renouveler une clé

Créez la nouvelle clé, déployez-la, puis révoquez l'ancienne. Les deux clés fonctionnent pendant le chevauchement, si bien qu'un renouvellement ne cause aucune interruption. Une clé révoquée cesse de fonctionner en moins d'une minute.

## Erreurs

Une clé absente, mal formée ou révoquée renvoie `401` avec un objet d'erreur. Une clé valide sans droit sur la page renvoie `403`.

```json
{
  "error": {
    "type": "authentication_error",
    "code": "key_revoked",
    "message": "Cette clé d'API a été révoquée. Créez une nouvelle clé et réessayez."
  }
}
```

## Limites de débit

Chaque clé peut envoyer 100 requêtes par minute. Chaque réponse porte `RateLimit-Remaining` ; une requête au-delà de la limite renvoie `429` avec un en-tête `Retry-After` en secondes.
