# SDK et bibliothèques

> Des clients typés pour JavaScript et Python qui couvrent chaque point de terminaison, relancent ce qui peut l'être et lèvent des erreurs claires.

**Produit fictif:** Les bibliothèques `docs-client` sont fictives. Cette page montre comment se lit la documentation d'une bibliothèque dans ce thème.

## Installer

**JavaScript**

```bash
npm install docs-client
```

**Python**

```bash
pip install docs-client
```

| Bibliothèque | Environnement | Licence |
| --- | --- | --- |
| `docs-client` pour JavaScript | Node.js 20 ou plus récent, et les navigateurs actuels | MIT |
| `docs-client` pour Python | Python 3.10 ou plus récent | MIT |

## Créer un client

Passez la clé une fois ; chaque appel fait par le client l'envoie.

```js
import { Docs } from "docs-client";

const docs = new Docs(process.env.DOCS_API_KEY, { maxRetries: 2 });
```

## Méthodes

Chaque méthode correspond à un point de terminaison de la [référence de l'API](/docs/fr/api/) et renvoie le même JSON, typé.

| Méthode | Point de terminaison | Renvoie |
| --- | --- | --- |
| `pages.list(params)` | `GET /v1/pages` | Une liste de pages |
| `pages.retrieve(slug)` | `GET /v1/pages/{slug}` | Une page |
| `pages.publish(slug, body)` | `PUT /v1/pages/{slug}` | La page publiée |
| `pages.delete(slug)` | `DELETE /v1/pages/{slug}` | Un reçu de suppression |
| `search(q, params)` | `GET /v1/search` | Des sections classées |

## Nouvelles tentatives et erreurs

Les clients relancent jusqu'à `maxRetries` fois une requête qui a échoué avec `429` ou un statut `5xx`, en respectant `Retry-After` quand l'API l'envoie. Tout autre échec lève une erreur qui porte le `type`, le `code` et le `message` de l'API :

```python
from docs_client import Docs, AuthenticationError

try:
    docs.pages.retrieve("demarrage-rapide")
except AuthenticationError as err:
    print(err.code)  # "key_revoked"
```

## Versions

Les bibliothèques suivent le versionnage sémantique. Une version mineure ajoute des méthodes ; seule une version majeure en retire ou en renomme une, et les [notes de version](/docs/fr/notes-de-version/) listent chaque changement.
