# Installer le thème Docs

> Copiez le thème dans votre site, construisez son index de recherche et lancez le générateur. Ni gestionnaire de paquets, ni bundler, ni serveur.

## Prérequis

Le thème a besoin du binaire `ssg`, version 0.0.56 ou plus récente, et de rien d'autre : ni chaîne d'outils Node, ni bundler, ni gestionnaire de paquets. Il se compose de Markdown, de gabarits HTML, d'une feuille de style et de deux petits scripts.

```bash
ssg --version
```

## Ajouter le thème

Copiez le dossier `docs` dans le dossier `themes/` de votre site :

**Linux et macOS**

```bash
cp -r themes/docs /chemin/vers/votre-site/themes/
```

**Windows**

```powershell
Copy-Item -Recurse themes\docs C:\chemin\vers\votre-site\themes\
```

Le thème apporte son propre `ssg.toml`. Indiquez-lui votre contenu et votre sortie avec trois clés :

| Clé | Rôle |
| --- | --- |
| `content_dir` | L'emplacement de vos fichiers Markdown |
| `template_dir` | Le dossier `_layouts` du thème |
| `output_dir` | L'emplacement du site construit |

## Construire l'index de recherche

La recherche et « Demander à la documentation » lisent un index statique que le script du thème construit à partir de votre Markdown. Lancez-le à chaque modification de page, puis versionnez ce qu'il écrit :

```bash
python3 themes/docs/tools/build_search.py
```

Le script demande Python 3.11 ou plus récent, avec sa seule bibliothèque standard. Il écrit un index par langue, une copie Markdown de chaque page, `llms.txt`, `llms-full.txt` et les liens vers les pages connexes en bas de chaque page.

## Construire le site

Lancez le générateur avec la configuration du thème :

```bash
ssg build -f themes/docs/ssg.toml
```

**Remarque:** Le résultat est un site statique sans code serveur. La lecture se passe de JavaScript ; les scripts ajoutent la recherche, les réponses, les onglets de code, les boutons de copie et le choix du thème de couleur.

Poursuivez avec le [démarrage rapide de l'API](/docs/fr/demarrage-rapide/) pour voir comment se lit la première requête d'un produit dans ce thème, ou [configurez le thème](/docs/fr/configuration/) pour définir vos propres libellés et langues.
