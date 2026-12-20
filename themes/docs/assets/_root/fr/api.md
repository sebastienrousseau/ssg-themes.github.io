# Référence de l'API

> Cinq points de terminaison pour les pages et la recherche, chacun avec ses paramètres à côté de la requête et de la réponse.

**Produit fictif:** L'API Docs est fictive et aucune requête de cette page n'atteint un vrai service. La mise en page est celle que reçoit votre propre référence : les paramètres de chaque point de terminaison à côté de sa requête et de sa réponse.

Tous les points de terminaison se trouvent sous `https://api.example.com/v1`, reçoivent et renvoient du JSON, et demandent une [clé bearer](/docs/fr/authentification/).

- [GET `/v1/pages`](#lister-les-pages)
- [GET `/v1/pages/{slug}`](#lire-une-page)
- [PUT `/v1/pages/{slug}`](#publier-une-page)
- [DELETE `/v1/pages/{slug}`](#supprimer-une-page)
- [GET `/v1/search`](#chercher-des-sections)

## Lister les pages

GET `/v1/pages`

Renvoie les pages, les plus récentes d'abord, une page de résultats à la fois.

### Paramètres de requête

- `locale` (string): Seulement les pages dans cette langue, comme `en` ou `fr`.
- `limit` (integer): Nombre de pages à renvoyer, de 1 à 100. 20 par défaut.
- `starting_after` (string): Un slug de page ; les résultats commencent après lui. Prenez le dernier slug de la liste précédente.

**Requête**

```bash
curl "https://api.example.com/v1/pages?locale=fr&limit=2" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Réponse**

```json
{
  "object": "list",
  "data": [
    { "slug": "installation", "title": "Installer le thème" },
    { "slug": "demarrage-rapide", "title": "Démarrage rapide de l'API" }
  ],
  "has_more": true
}
```

## Lire une page

GET `/v1/pages/{slug}`

Renvoie une page, avec son corps en Markdown ou en HTML.

### Paramètres

- `slug` (string) (obligatoire): Le slug de la page, dans le chemin.
- `format` (string): `markdown` ou `html`. `markdown` par défaut.

**Requête**

```bash
curl https://api.example.com/v1/pages/demarrage-rapide \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Réponse**

```json
{
  "object": "page",
  "slug": "demarrage-rapide",
  "title": "Démarrage rapide de l'API",
  "locale": "fr",
  "updated": "2026-12-20T09:14:03Z",
  "markdown": "## Obtenir une clé de test\n..."
}
```

## Publier une page

PUT `/v1/pages/{slug}`

Crée la page ou la remplace. Envoyer deux fois le même corps ne change rien : une nouvelle tentative est toujours sûre.

### Paramètres du corps

- `title` (string) (obligatoire): Le titre de la page, jusqu'à 120 caractères.
- `markdown` (string) (obligatoire): Le corps de la page, jusqu'à 1 Mo.
- `locale` (string): La langue de la page. Par défaut, la langue principale du projet.

**Requête**

```bash
curl -X PUT https://api.example.com/v1/pages/demarrage-rapide \
  -H "Authorization: Bearer $DOCS_API_KEY" \
  -d '{"title": "Démarrage rapide", "markdown": "## Obtenir une clé"}'
```

**Réponse**

```json
{
  "object": "page",
  "slug": "demarrage-rapide",
  "status": "published",
  "updated": "2026-12-20T09:20:41Z"
}
```

## Supprimer une page

DELETE `/v1/pages/{slug}`

Supprime la page dans toutes les langues. L'opération est irréversible ; le slug peut être réutilisé aussitôt.

### Paramètres

- `slug` (string) (obligatoire): La page à supprimer, dans le chemin.

**Requête**

```bash
curl -X DELETE https://api.example.com/v1/pages/ancien-guide \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Réponse**

```json
{ "object": "page", "slug": "ancien-guide", "deleted": true }
```

## Chercher des sections

GET `/v1/search`

Classe les sections titrées par rapport à une question en langage courant, comme le fait le champ de recherche de ce site.

### Paramètres de requête

- `q` (string) (obligatoire): La question ou les mots-clés, jusqu'à 200 caractères.
- `locale` (string): Chercher dans une seule langue.
- `limit` (integer): De 1 à 20. 5 par défaut.

**Requête**

```bash
curl "https://api.example.com/v1/search?q=renouveler+une+cle" \
  -H "Authorization: Bearer $DOCS_API_KEY"
```

**Réponse**

```json
{
  "object": "list",
  "data": [
    {
      "slug": "authentification",
      "section": "renouveler-une-cle",
      "title": "Renouveler une clé",
      "score": 7.42
    }
  ],
  "has_more": false
}
```
