# Envoyer votre première requête

> Obtenez une clé de test, envoyez une requête et lisez la réponse en moins de cinq minutes.

**Produit fictif:** L'API Docs de cette page est fictive. Elle montre comment se lit un démarrage rapide dans ce thème ; aucune requête n'atteint un vrai service.

## Obtenir une clé de test

Chaque requête porte une clé secrète. Les clés de test commencent par `dk_test_` et ne touchent que des données de test : vous pouvez essayer chaque point de terminaison sans rien publier. Gardez la clé dans une variable d'environnement plutôt que dans le code :

```bash
export DOCS_API_KEY="dk_test_51Hc8sample"
```

## Envoyer votre première requête

Listez les pages de votre documentation. L'API répond en JSON sur HTTPS à l'adresse `https://api.example.com/v1` :

**cURL**

```bash
curl https://api.example.com/v1/pages?limit=2 \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**JavaScript**

```js
import { Docs } from "docs-client";

const docs = new Docs(process.env.DOCS_API_KEY);
const pages = await docs.pages.list({ limit: 2 });
```

**Python**

```python
from docs_client import Docs

docs = Docs(os.environ["DOCS_API_KEY"])
pages = docs.pages.list(limit=2)
```

## Lire la réponse

Une liste a toujours la même forme : les éléments dans `data`, et `has_more` quand une autre page de résultats suit.

```json
{
  "object": "list",
  "data": [
    { "slug": "installation", "title": "Installer le thème", "locale": "fr" },
    { "slug": "demarrage-rapide", "title": "Démarrage rapide de l'API", "locale": "fr" }
  ],
  "has_more": true
}
```

## Étapes suivantes

- [Authentifier les requêtes](/docs/fr/authentification/) explique les clés de production, leur renouvellement et les erreurs qu'une mauvaise clé renvoie.
- La [référence de l'API](/docs/fr/api/) liste chaque point de terminaison avec ses paramètres, une requête et le JSON renvoyé.
- Les [bibliothèques JavaScript et Python](/docs/fr/sdk/) enveloppent les mêmes appels, avec nouvelles tentatives et réponses typées.
