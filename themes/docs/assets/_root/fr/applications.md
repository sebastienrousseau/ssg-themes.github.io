# Application de bureau et ligne de commande

> Lisez, cherchez et interrogez votre documentation hors ligne, sur macOS, Windows et Linux.

**Produit fictif:** L'application de bureau et la ligne de commande Docs sont fictives. Cette page montre comment se lit la documentation d'une application dans ce thème : plateformes, installation, raccourcis et dépannage.

## Plateformes

| Plateforme | Version minimale | Architecture |
| --- | --- | --- |
| macOS | 14 Sonoma | Apple silicon et Intel |
| Windows | 11 | x64 et Arm64 |
| Linux | glibc 2.35 | x64 |

## Installer la ligne de commande

**macOS**

```bash
brew install docs-cli
```

**Windows**

```powershell
winget install docs-cli
```

**Linux**

```bash
curl -fsSL https://example.com/docs-cli/install.sh | sh
```

## Lire hors ligne

L'application de bureau garde une copie de votre documentation sur le disque. Elle la parcourt avec le même index que le site : la recherche et les réponses marchent même dans un train.

```bash
docs sync          # télécharger les dernières pages
docs ask "comment renouveler une clé"
```

## Raccourcis clavier

| Raccourci | Action |
| --- | --- |
| `⌘ K` ou `Ctrl K` | Chercher ou demander |
| `⌘ [` et `⌘ ]` | Précédent et suivant |
| `⌘ Maj C` | Copier la page en Markdown |

## Dépannage

Si `docs sync` signale `401`, quelqu'un a révoqué la clé enregistrée : lancez `docs login` pour en enregistrer une nouvelle. Si la recherche ne trouve rien après une mise à jour, lancez `docs sync --reindex` pour reconstruire l'index local.
