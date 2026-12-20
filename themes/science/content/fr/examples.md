---
name: "Science"
short_name: "Science"
title: "Exemples commentés d'échantillonnage | Science"
description: "Trois courts programmes Rust avec Science : estimer π avec des points de Halton, une marche aléatoire à graine et un processus de Poisson."
keywords: "exemple monte-carlo, marche aléatoire, processus de poisson, exemples rust"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "examples"
schema: "page"
changefreq: "monthly"
eyebrow: "Exemples"
headline: "Des exemples à exécuter et à refaire"
lead: "Chaque exemple est un fichier du dossier examples du dépôt. Lancez-le avec cargo run --example : une graine fixe donne la même sortie à chaque fois."
nav_examples: "true"
brand_name: "Science"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque d'échantillonnage aléatoire pour le calcul scientifique en Rust : générateurs à graine, lois de probabilité, suites quasi aléatoires et un moteur sûr en option."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Science est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_science: "true"
version_label: "v1.1.0"
label_methods: "Méthodes"
label_examples: "Exemples"
label_benchmarks: "Mesures"
label_cite: "Citer"
label_research: "Recherche"
label_copy: "Copier"
label_copied: "Copié"
nav_feature_1_anchor: "un-generateur-par-defaut-rapide"
nav_feature_1_title: "Un défaut rapide"
nav_feature_1_desc: "Un petit état, amorcé par le système d'exploitation."
nav_feature_2_anchor: "choisir-un-moteur"
nav_feature_2_title: "Plusieurs moteurs"
nav_feature_2_desc: "Rapide, compact ou cryptographiquement sûr."
nav_feature_3_anchor: "suites-reproductibles"
nav_feature_3_title: "Suites reproductibles"
nav_feature_3_desc: "Graines, instantanés et flux séparés."
nav_feature_4_anchor: "no-std-et-webassembly"
nav_feature_4_title: "no_std et WebAssembly"
nav_feature_4_desc: "Compilations embarquées et wasm32 vérifiées en CI."
nav_start_desc: "Ajoutez la bibliothèque et tirez un premier nombre."
nav_guide_desc: "Méthodes, moteurs et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de nombres aléatoires."
nav_performance_desc: "Chronométrer chaque moteur sur votre matériel."
footer_feature_1_anchor: "un-generateur-par-defaut-rapide"
footer_feature_1_label: "Générateur par défaut"
footer_feature_2_anchor: "choisir-un-moteur"
footer_feature_2_label: "Moteurs"
footer_feature_3_anchor: "lois-de-probabilite"
footer_feature_3_label: "Lois de probabilité"
footer_feature_4_anchor: "suites-reproductibles"
footer_feature_4_label: "Suites reproductibles"
footer_feature_5_anchor: "suites-quasi-aleatoires"
footer_feature_5_label: "Suites quasi aléatoires"
footer_feature_6_anchor: "no-std-et-webassembly"
footer_feature_6_label: "no_std et WebAssembly"
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Science"
label_theme: "Thème"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_features: "Fonctionnalités"
label_features_menu: "Menu Fonctionnalités"
label_docs: "Documentation"
label_docs_menu: "Menu Documentation"
label_security: "Sécurité"
label_faqs: "FAQ"
label_migrate: "Migrer"
label_project: "Projet"
label_site: "Site"
label_getting_started: "Premiers pas"
label_api_guide: "Guide de l'API"
label_migration: "Migration"
label_performance: "Performances"
label_about: "À propos"
label_changelog: "Journal des modifications"
label_contributing: "Contribuer"
label_contact: "Contact"
label_accessibility: "Accessibilité"
label_privacy: "Confidentialité"
label_terms: "Conditions d'utilisation"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_built_with: "Réalisé avec"
label_and: "et"
label_form_name: "Votre nom"
label_form_email: "Adresse e-mail"
label_form_email_hint: "Utilisée uniquement pour vous répondre."
label_form_message: "Votre message"
label_form_send: "Envoyer le message"
label_home_page: "Retour à l'accueil"
label_start: "Démarrer"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
label_platforms: "Plateformes et cibles"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ''
fr_current: ' aria-current="true"'
---

<h2 id="estimer-pi">Estimer π avec des points de Halton</h2>

Comptez les points du carré unité qui tombent dans le quart de disque, puis
multipliez la proportion par quatre. Le même nombre de points sert à une
suite de Halton et à des tirages aléatoires à graine.

```rust
use your_library::{Random, quasi::Halton};

fn main() {
    let n = 65_536;
    let inside = |(x, y): (f64, f64)| x * x + y * y <= 1.0;

    let mut halton = Halton::new(&[2, 3]);
    let q = (0..n).filter(|_| inside(halton.next_pair())).count();

    let mut rng = Random::from_u64_seed(42);
    let r = (0..n).filter(|_| inside((rng.double(), rng.double()))).count();

    println!("Halton: {}", 4.0 * q as f64 / n as f64);
    println!("Random: {}", 4.0 * r as f64 / n as f64);
}
```

Avec 65 536 points, l'estimation de Halton vaut 3,14166, soit une erreur de
7 × 10⁻⁵. Sur 20 graines, l'estimation aléatoire s'écartait en moyenne de
0,004. Ces chiffres ont été calculés pour cette page avec un court script
Python ; la valeur de Halton est la même dans toute implémentation correcte,
car la suite n'a pas de graine.

<h2 id="marche-aleatoire">Simuler une marche aléatoire</h2>

Additionnez des pas gaussiens tirés d'un générateur à graine. Tracez les deux
colonnes : vous obtenez le même chemin à chaque exécution et sur chaque
plateforme.

```rust
use your_library::{Random, dist::Normal};

fn main() {
    let mut rng = Random::from_u64_seed(7);
    let step = Normal::new(0.0, 1.0);
    let mut x = 0.0;
    for t in 1..=80 {
        x += step.sample(&mut rng);
        println!("{t}\t{x:.3}");
    }
}
```

<h2 id="processus-de-poisson">Modéliser un processus de Poisson</h2>

Les intervalles entre les événements d'un processus de Poisson d'intensité λ
suivent une loi exponentielle de moyenne 1/λ. Tirez-les par inversion, comme
dans l'équation (5) de la [page des méthodes](/fr/methods/#lois-de-probabilite),
additionnez-les, puis comparez l'histogramme des intervalles à la densité
exponentielle.

```rust
use your_library::{Random, dist::Exponential};

fn main() {
    let mut rng = Random::from_u64_seed(11);
    let gap = Exponential::new(1.0); // un événement par unité de temps
    let mut t = 0.0;
    let times: Vec<f64> = (0..2_000)
        .map(|_| { t += gap.sample(&mut rng); t })
        .collect();
    println!("last event at t = {:.1}", times[times.len() - 1]);
}
```

## Où sont les fichiers ?

Dans le dossier `examples` du [code source](https://example.com/your-library/source/).
Chaque fichier commence par un commentaire qui donne la commande à lancer.
