#!/usr/bin/env bash
set -euo pipefail

# Build script for the SSG theme showcase.
#
#   ./scripts/build.sh [theme|all]
#
# Each theme is driven entirely by its own `ssg.toml`, which carries the
# site name, description, base URL and the content/template/output paths.
# Nothing here rewrites generated HTML, with one documented exception: a
# site-tier theme (`tier = "site"` in its theme.toml) has its root-absolute
# links re-based onto its gallery path by scripts/rebase_links.py, the
# showcase-side equivalent of the `{{base_path}}` prefix the other themes
# carry in their templates. Its templates must stay byte-identical to the
# site they come from, so the prefix cannot live in them.
#
# What this script deliberately no longer does, and why:
#
#   * It does not strip `integrity="..."` attributes. The previous version
#     ran `sed -e 's| integrity="[^"]*"||g'` across every built file, which
#     removed exactly the Subresource Integrity hashes the README claimed
#     as a feature.
#   * It does not cache-bust by string-replacing `.js"` and `.css"`. The
#     generator already emits content-addressed filenames under `_csp/`,
#     and the blind replacement also corrupted those strings wherever they
#     appeared in prose or code samples.
#   * It does not delete `<div lang="en">…</div>` with a DOTALL regex. That
#     was a workaround for Markdown bodies rendering as escaped source; the
#     real fix was `{{!content}}` (unescaped) in the layouts.
#   * It does not copy every asset into every output subdirectory. Layouts
#     now use a `{{base_path}}` root-relative prefix, so one copy resolves
#     from any depth.

cd "$(git rev-parse --show-toplevel)"

THEMES=(research product dashboard investment ecommerce portfolio saas docs app generator blog advisor ide academic cli audio science payments club accounting opensource specification platform font planner security ai banking data consulting)
TARGET="${1:-all}"

# Where GitHub Pages actually serves this repository. Confirm with:
#   gh api repos/<owner>/<repo>/pages --jq .html_url
#
# A dedicated subdomain, so the site is served from the root of its own
# host. It used to be a project path under sebastienrousseau.com, which
# is why so much of this repo's tooling had to mirror a path prefix
# before it could audit the output — at the root there is no prefix to
# mirror, and `SHOWCASE_PATH_PREFIX` is empty everywhere.
SHOWCASE_BASE_URL="${SHOWCASE_BASE_URL:-https://themes.static-site-generator.com}"

BUILD_TMP="$(mktemp -d)"
trap 'rm -rf "${BUILD_TMP}"' EXIT

# Resolve the generator and hold it to the CI pin; see resolve-ssg.sh.
# shellcheck source=scripts/resolve-ssg.sh
source "$(dirname "${BASH_SOURCE[0]}")/resolve-ssg.sh"

# ssg 0.0.62 fingerprints layout-owned CSS and JavaScript and rewrites the
# generated references. The currently published 0.0.56 binary fingerprints
# only part of that set: its HTML still points at stable layout paths such as
# `styles.css` and `theme-init.js`, but it does not copy those files. Keep the
# build compatible with both releases by publishing a stable asset only when
# the generated HTML references it and the generator did not emit it. Newer
# releases therefore retain their fingerprint-only output with no dead copies.
publish_missing_layout_assets() {
  local layouts="$1" output="$2" asset generated

  for asset in skeletonic.min.css styles.css theme-init.js main.js; do
    [[ -f "${layouts}/${asset}" ]] || continue
    # Theme output directories are recreated by SSG, but the showcase is
    # merged into the existing public root so its stable compatibility files
    # can otherwise survive from an older build. Refresh only assets the new
    # HTML still references; fingerprint-only output remains untouched.
    if [[ "${output}" == "public" ]] &&
       grep -rqE --include='*.html' "(href|src)=\"[^\"]*/${asset}\"" "${output}"; then
      cp -f "${layouts}/${asset}" "${output}/${asset}"
      echo "==> refreshed compatibility asset ${output}/${asset}"
      continue
    fi
    [[ -f "${output}/${asset}" ]] && continue
    if grep -rqE --include='*.html' "(href|src)=\"[^\"]*/${asset}\"" "${output}"; then
      generated=""
      if [[ "${asset}" == "main.js" ]]; then
        generated="$(find "${output}" -maxdepth 1 -type f -name 'main.*.js' -print -quit)"
      fi
      if [[ -n "${generated}" ]]; then
        cp -f "${generated}" "${output}/${asset}"
      else
        cp -f "${layouts}/${asset}" "${output}/${asset}"
      fi
      echo "==> compatibility asset ${output}/${asset}"
    fi
  done
}

# Pages renamed inside a theme, as old:new paths under public/. Their old
# URLs were deployed, so each keeps a stub that sends readers on. Blog's
# posts had Quill's slugs until 2026-12-20. The made-with-ssg credit pages
# took the slug sebastienrousseau.com uses on 2026-12-20. Accounting's
# bank-statement parser pages became an accountancy practice's on
# 2026-12-20. Audio became a music artist theme on 2026-12-20; its
# software pages point to the nearest artist page. Payments kept English
# and French only on 2026-12-20; its German, Spanish, Italian and Dutch
# stubs and its languages page send readers to the English home. Pages of
# retired themes are listed in scripts/retired-pages.txt instead.
PAGE_REDIRECTS=(
  consulting/projects:consulting/services
  consulting/historian:consulting/about
  consulting/studio:consulting/about
  consulting/fr/projets:consulting/fr/services
  consulting/fr/historienne:consulting/fr/a-propos
  consulting/fr/atelier:consulting/fr/a-propos
  blog/posts/the-cost-of-a-sticky-header:blog/posts/give-photographs-room
  blog/posts/writing-for-two-languages:blog/posts/one-issue-two-languages
  blog/posts/measuring-instead-of-claiming:blog/posts/plan-a-print-run-from-orders
  blog/fr/posts/le-cout-d-un-en-tete-fixe:blog/fr/posts/donner-de-la-place-aux-photos
  blog/fr/posts/ecrire-pour-deux-langues:blog/fr/posts/un-numero-en-deux-langues
  blog/fr/posts/mesurer-plutot-que-declarer:blog/fr/posts/preparer-un-tirage
  academic/fr/concu-avec-static-site-generator:academic/fr/fait-avec-static-site-generator
  audio/made-with-ssg:audio/made-with-static-site-generator
  audio/fr/made-with-ssg:audio/fr/fait-avec-static-site-generator
  audio/features:audio/music
  audio/signal-views:audio/music
  audio/changelog:audio/music
  audio/getting-started:audio/about
  audio/providers:audio/about
  audio/documentation:audio/press
  audio/contribute:audio/contact
  audio/security:audio/privacy
  audio/fr/features:audio/fr/musique
  audio/fr/signal-views:audio/fr/musique
  audio/fr/changelog:audio/fr/musique
  audio/fr/getting-started:audio/fr/a-propos
  audio/fr/providers:audio/fr/a-propos
  audio/fr/documentation:audio/fr/presse
  audio/fr/contribute:audio/fr/contact
  audio/fr/security:audio/fr/confidentialite
  audio/fr/music:audio/fr/musique
  audio/fr/tour:audio/fr/tournee
  audio/fr/about:audio/fr/a-propos
  audio/fr/press:audio/fr/presse
  audio/fr/faqs:audio/fr/questions-frequentes
  audio/fr/accessibility:audio/fr/accessibilite
  audio/fr/privacy:audio/fr/confidentialite
  audio/fr/terms:audio/fr/conditions
  cli/made-with-ssg:cli/made-with-static-site-generator
  cli/fr/made-with-ssg:cli/fr/fait-avec-static-site-generator
  science/made-with-ssg:science/made-with-static-site-generator
  science/fr/made-with-ssg:science/fr/fait-avec-static-site-generator
  opensource/made-with-ssg:opensource/made-with-static-site-generator
  club/rides:club/cycling
  accounting/features:accounting/services
  accounting/getting-started:accounting/contact
  accounting/camt-053:accounting/bookkeeping
  accounting/documentation:accounting/services
  accounting/ecosystem:accounting/services
  accounting/security:accounting/privacy
  payments/de:payments
  payments/es:payments
  payments/it:payments
  payments/nl:payments
  payments/languages:payments
)

# Academic offered landing pages in 33 more languages until 2026-12-20;
# the gallery now ships English and French only, so each language's old
# home (and its French-edition twin) sends readers to the edition home.
for academic_locale in ar bn cs de el es fa fil ha he hi hu id it ja ko mr ms \
  nl pl pt-br ro ru sv ta te th tr uk vi yo zh-hans zh-hant; do
  PAGE_REDIRECTS+=(
    "academic/${academic_locale}:academic"
    "academic/fr/${academic_locale}:academic/fr"
  )
done
unset academic_locale

# A noindex stub at public/<old>/ that sends readers to public/<new>/,
# built by emit_theme_stub so it carries the site's one CSP and the
# destination's social metadata. A page of a retired theme that moved to
# another theme says so rather than claiming the same theme.
emit_page_redirect() {
  local old="$1" new="$2"
  if [[ "${old%%/*}" != "${new%%/*}" ]]; then
    emit_retired_page_redirect "${old}" "${new}"
  elif [[ "${old}" == */fr/* ]]; then
    emit_theme_stub "${old}" "${new}/" fr-FR "Cette page a changé d’adresse" \
      "Elle se trouve désormais à une nouvelle adresse." "Aller à la nouvelle page" \
      "Cette page a changé d’adresse. Elle redirige vers sa nouvelle adresse dans le même thème."
  else
    emit_theme_stub "${old}" "${new}/" en-GB "This page has moved" \
      "It now lives at a new address." "Continue to the new page" \
      "This page has moved. It redirects to its new address in the same theme."
  fi
}

# A page of a retired theme, sent to the matching page of the closest kept
# theme, or to that theme's home (a <new> with no slash) when it has none.
# A French page gets a French stub.
emit_retired_page_redirect() {
  local old="$1" new="$2"
  local from="${old%%/*}" to="${new%%/*}"
  local en="This page now lives in the <strong>${to}</strong> theme."
  local fr="Cette page se trouve désormais dans le thème <strong>${to}</strong>."
  if [[ "${new}" != */* ]]; then
    en="The closest theme is <strong>${to}</strong>."
    fr="Le thème le plus proche est <strong>${to}</strong>."
  fi
  if [[ "${old}" == */fr/* ]]; then
    emit_theme_stub "${old}" "${new}/" fr-FR "Cette page a changé d’adresse" \
      "Le thème ${from} a été retiré. ${fr}" "Continuer vers ${to}" \
      "Le thème ${from} a été retiré de la galerie. Cette page renvoie vers le thème ${to}."
  else
    emit_theme_stub "${old}" "${new}/" en-GB "This page has moved" \
      "The ${from} theme was retired. ${en}" "Continue to ${to}" \
      "The ${from} theme was retired. This page redirects to the closest page of the ${to} theme."
  fi
}

build_theme() {
  local theme="$1"
  local config="themes/${theme}/ssg.toml"

  if [[ ! -f "${config}" ]]; then
    echo "error: ${config} not found" >&2
    return 1
  fi

  echo "==> building ${theme}"

  # Themes ship `base_url = "https://example.com"` because they are
  # distributable artefacts — the showcase's deployment origin is not
  # theirs to carry, and a user copying a theme must not inherit it.
  #
  # The showcase overrides it here. SHOWCASE_BASE_URL must match where
  # GitHub Pages actually serves this repo: it is a *project* site, so the
  # repository name is part of the path. Getting this wrong is silent —
  # canonical URLs, hreflang, JSON-LD and the fingerprinted `_csp/` and
  # `_islands/` prefixes are all derived from it.
  local staged_config="${BUILD_TMP}/${theme}.ssg.toml"
  sed "s|^base_url = .*|base_url = \"${SHOWCASE_BASE_URL}/${theme}\"|" \
    "${config}" > "${staged_config}"

  "${SSG}" build -f "${staged_config}"

  publish_missing_layout_assets "themes/${theme}/_layouts" "public/${theme}"

  # Tag and term listings are written by the generator, not by the theme's
  # own templates, so they never pass through `base.html`. This gives them
  # the robots directive, structured data and full-length description that
  # every authored page in the suite already carries.
  python3 scripts/enrich_taxonomy.py "public/${theme}"

  # The not-found page: written to the filename static hosts actually serve,
  # marked noindex, and removed from the sitemaps and feed it otherwise leaks
  # into. See scripts/publish_404.py for why each step is needed.
  # One language switcher per page; see the script for why there can be two.
  python3 scripts/dedupe_lang_nav.py "public/${theme}"

  python3 scripts/publish_404.py "public/${theme}"


  # The stylesheet and scripts that live in `_layouts/` beside the templates
  # referencing them are staged and fingerprinted by the generator itself, so
  # they are not copied here.
  #
  # They used to be. Copying them back after the build re-created an
  # unfingerprinted, unminified duplicate of each one at a stable URL, with no
  # `integrity` attribute covering it, while every page referenced only the
  # fingerprinted name. Three dead files per theme, and a reachable copy of
  # the site's own JavaScript that SRI did not protect.

  # Screenshots, referenced by the gallery landing page.
  # AVIF rungs are optional (a theme may ship them beside its WebP ladder),
  # so they are matched with nullglob rather than as a required pattern.
  if [[ -d "themes/${theme}/images" ]]; then
    mkdir -p "public/${theme}/images"
    cp -f "themes/${theme}/images/"*.png "themes/${theme}/images/"*.webp \
       "public/${theme}/images/"
    local avif=()
    shopt -s nullglob
    avif=("themes/${theme}/images/"*.avif)
    shopt -u nullglob
    if (( ${#avif[@]} > 0 )); then
      cp -f "${avif[@]}" "public/${theme}/images/"
    fi
  fi

  # Static assets that are not generated: images, favicon, downloads.
  if [[ -d "themes/${theme}/assets" ]]; then
    mkdir -p "public/${theme}/assets"
    cp -R "themes/${theme}/assets/." "public/${theme}/assets/"
  fi
  if [[ -f "themes/${theme}/assets/favicon.ico" ]]; then
    cp -f "themes/${theme}/assets/favicon.ico" "public/${theme}/favicon.ico"
  elif [[ -f "favicon.ico" ]]; then
    cp -f "favicon.ico" "public/${theme}/favicon.ico"
  fi
  # Files a theme's templates load from a fixed root path rather than from
  # `assets/`: `assets/_root/` is published onto the theme root as-is. The
  # academic playlist layout, for one, loads a store badge from
  # `/_csp/`, where its site's build places it beside the fingerprinted
  # assets, so a copy of the theme must serve the same path.
  if [[ -d "themes/${theme}/assets/_root" ]]; then
    cp -R "themes/${theme}/assets/_root/." "public/${theme}/"
    rm -rf "public/${theme}/assets/_root"
  fi

  # A site-tier theme owns its host's root, so its chrome and sample pages
  # link to `/about/`, `/fr/`, `/main.js` with no prefix. Under the gallery
  # path those resolve against the gallery root and 404; see the header of
  # this script and scripts/rebase_links.py. Runs last, after every pass
  # that writes pages, so the taxonomy listings and the 404 are covered.
  if grep -qE '^tier = "site"' "themes/${theme}/theme.toml" 2>/dev/null; then
    python3 scripts/rebase_links.py "public/${theme}" "/${theme}/"
  fi
  python3 scripts/inject_return_pill.py "public/${theme}"

  # Canonical hreflang, og:url and social descriptions, and no stray
  # per-folder sitemaps: generator faults; see the script's header.
  python3 scripts/seo_head.py "public/${theme}"

  # ssg 0.0.77 writes an empty sitemap.xml (publish_404.py then leaves the
  # home page alone in it), so search engines were offered one URL per
  # theme. List every indexable canonical page instead, without the dates
  # the generator cannot be trusted to assign. Runs after every pass that
  # writes pages or canonicals.
  python3 scripts/sitemap.py "public/${theme}/sitemap.xml"
}

mkdir -p public

if [[ "${TARGET}" == "all" ]]; then
  for theme in "${THEMES[@]}"; do
    build_theme "${theme}"
  done
elif [[ "${TARGET}" != "showcase" ]]; then
  build_theme "${TARGET}"
fi

# Release archives, built from the theme sources rather than the output so
# what a visitor downloads is the theme, not a rendered copy of the demo.
if [[ "${TARGET}" != "showcase" && -f "scripts/package-themes.sh" ]]; then
  bash scripts/package-themes.sh
fi

# Legacy theme paths.
#
# The themes were renamed (portfolio -> apex, and the brand-named themes
# below) and the old build mirrored the output into both. Those paths are
# live and may have inbound links, so dropping the mirror without a
# redirect would turn working URLs into 404s. Twenty-eight themes were
# retired on 2026-12-20; their paths were deployed too, so each keeps a stub
# that says so and names the closest kept theme.
#
# GitHub Pages serves no redirect rules, so this is the static equivalent:
# a canonical pointing at the new home for crawlers, a meta refresh for
# browsers, and a visible link for anyone with JavaScript and refresh
# disabled. Deliberately not a copy of the site: two live copies of the
# same content is what the canonical is there to prevent.

# An external stylesheet rather than an inline <style>: an inline block
# would force `style-src 'unsafe-inline'` on the stub alone, and one page
# with a looser policy than the others is exactly the drift the audit
# reports. Same-origin, so `style-src 'self'` covers it.
write_redirect_css() {
  cat > "$1/redirect.css" <<'CSS'
body {
  margin: 4rem auto;
  max-width: 40rem;
  padding-inline: 1.5rem;
  color: #1d1d1f;
  background: #fbfbfd;
  font-family: system-ui, sans-serif;
  line-height: 1.6;
}

a { color: #00458f; }

@media (prefers-color-scheme: dark) {
  body { color: #f5f5f7; background: #000; }
  a { color: #4db0ff; }
}
CSS
}

# A noindex stub at public/<dir>/ sending readers to public/<dest>, where
# <dest> ends in a slash. The remaining arguments are the page's language,
# its heading, its message (HTML), its link text and its description.
emit_theme_stub() {
  local dir="$1" dest="$2" lang="$3" heading="$4" message="$5" link="$6"
  local description="$7"
  local url="${SHOWCASE_BASE_URL}/${dest}"
  local target="${dest%%/*}"
  mkdir -p "public/${dir}"
  write_redirect_css "public/${dir}"

  # The CSP is the one every theme page carries, so the site serves exactly
  # one policy, which is what the audit checks. No backticks in this
  # heredoc: it is unquoted so that the names interpolate, which means a
  # backtick would run a command and paste its output into the page.
  # Social metadata describes the destination, not this stub: anything
  # that unfurls this URL should show the theme it redirects to.
  cat > "public/${dir}/index.html" <<HTML
<!DOCTYPE html>
<html lang="${lang}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>${heading} | SSG Themes</title>
    <meta name="description" content="${description}" />
    <meta http-equiv="Content-Security-Policy" content="default-src 'self';base-uri 'none';object-src 'none';script-src 'self';style-src 'self';img-src 'self' data:;font-src 'self';connect-src 'self';manifest-src 'self';form-action 'self' https://example.com" />
    <link rel="canonical" href="${url}" />
    <meta name="robots" content="noindex, follow" />
    <meta property="og:type" content="website" />
    <meta property="og:title" content="${target} | SSG Themes" />
    <meta property="og:description" content="${description}" />
    <meta property="og:url" content="${url}" />
    <meta property="og:image" content="${SHOWCASE_BASE_URL}/${target}/images/screenshot.png" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="${target} | SSG Themes" />
    <meta name="twitter:image" content="${SHOWCASE_BASE_URL}/${target}/images/screenshot.png" />
    <meta http-equiv="refresh" content="0; url=${url}" />
    <link rel="stylesheet" href="redirect.css" />
  </head>
  <body>
    <main>
      <h1>${heading}</h1>
      <p>${message}</p>
      <p><a href="${url}">${link}</a></p>
    </main>
  </body>
</html>
HTML
  echo "==> redirect ${dir}/ -> ${dest}"
}

# A renamed theme: its old slug now lives at the target.
# Every deployed page under an old slug keeps working: each page the
# renamed theme publishes gets a stub at the same path under the old slug.
# The roots are left to emit_legacy_redirect, which words them for a theme.
emit_deep_redirects() {
  local legacy="$1" target="$2" page rel
  while IFS= read -r page; do
    rel="${page#"public/${target}/"}"
    rel="${rel%index.html}"
    rel="${rel%/}"
    if [[ -z "${rel}" || "${rel}" == "fr" ]]; then
      continue
    fi
    # A not-found page needs no stub (as in scripts/retired-pages.txt).
    # A stub at <legacy>/404/ also made publish_404.py promote it to
    # <legacy>/404.html, a redirect off-origin that the browser gates
    # discover as a page and cannot load.
    if [[ "${rel}" == "404" || "${rel}" == */404 ]]; then
      continue
    fi
    emit_page_redirect "${legacy}/${rel}" "${target}/${rel}"
  done < <(find "public/${target}" -name index.html -not -path '*/_csp/*' | sort)

  # Pages that moved inside the renamed theme (PAGE_REDIRECTS) were live
  # under the old slug too, so the old slug sends them to their new page.
  local pair
  for pair in "${PAGE_REDIRECTS[@]}"; do
    if [[ "${pair}" == "${target}/"* ]]; then
      rel="${pair%%:*}"
      emit_page_redirect "${legacy}/${rel#"${target}/"}" "${pair#*:}"
    fi
  done
}

emit_legacy_redirect() {
  local legacy="$1" target="$2" fr="${3:-}"
  emit_theme_stub "${legacy}" "${target}/" en-GB "This theme has moved" \
    "Continue to <strong>${target}</strong>." "Continue to ${target}" \
    "The ${legacy} theme is available at ${target}. This page redirects to its new home."
  [[ "${fr}" == "fr" ]] || return 0
  emit_theme_stub "${legacy}/fr" "${target}/fr/" fr-FR "Ce thème a changé d’adresse" \
    "Continuer vers <strong>${target}</strong>." "Continuer vers ${target}" \
    "Le thème ${legacy} se trouve désormais à l’adresse ${target}. Cette page y renvoie."
}

# A retired theme: nothing of it is published any more (no pages, no
# download archives), only a stub naming the closest kept theme. With
# "fr", its French root gets a French stub too, sent to the target's
# French root when the target has one.
emit_retired_redirect() {
  local slug="$1" target="$2" fr="${3:-}"
  local fr_dest="${target}/"
  rm -rf "public/${slug}"
  rm -f "public/downloads/${slug}.zip" "public/downloads/${slug}.tar.gz"
  emit_theme_stub "${slug}" "${target}/" en-GB "The ${slug} theme was retired" \
    "The ${slug} theme was retired. The closest theme is <strong>${target}</strong>." \
    "Continue to ${target}" \
    "The ${slug} theme was retired from the gallery. The closest theme is ${target}, and this page redirects to it."
  [[ "${fr}" == "fr" ]] || return 0
  if [[ -f "themes/${target}/content/fr/index.md" ]]; then
    fr_dest="${target}/fr/"
  fi
  emit_theme_stub "${slug}/fr" "${fr_dest}" fr-FR "Le thème ${slug} a été retiré" \
    "Le thème ${slug} a été retiré. Le thème le plus proche est <strong>${target}</strong>." \
    "Continuer vers ${target}" \
    "Le thème ${slug} a été retiré de la galerie. Le thème le plus proche est ${target}, et cette page y renvoie."
}

# The brand-named themes became anonymous on 2026-12-08 (theme names
# describe what a theme is for, never a site, product or person). These
# old slugs were deployed from main, so each keeps a redirect stub, and its
# published download URLs keep serving the renamed theme's archives. The
# slugs that never reached main (eaglerex, camt053, static-site-generator,
# hshlib, password-generator, minifunctions) have nothing to keep. A rename
# whose theme was later retired is listed in scripts/retired-themes.txt
# instead, pointing at the closest kept theme, never through a second stub.
# The themes were renamed again on 2026-12-20, each to the one word people
# search for (fleet became cli, stablo became blog, and so on). Those old
# slugs were deployed too, so they join the list, with :fr when the theme
# has a French edition whose root also keeps a stub.
# Cycling became Club the same day, one sports club theme for every sport.
# Keep in step with LEGACY_PATHS in scripts/validate.py.
LEGACY_RENAMES=(
  assistant:ai
  audioanalyser:audio
  corrallib:cli
  jspassgen:generator
  pain001:payments
  passmcp:app
  sebastienrousseau:academic
  vrdlib:science
  almanac:planner
  atlas:research:fr
  avela:ai:fr
  cadence:product:fr
  control-centre:dashboard:fr
  counsel:consulting:fr
  covenant:investment:fr
  entropy:science:fr
  fleet:cli:fr
  hearth:ecommerce:fr
  kairo:portfolio:fr
  keyless:security
  kinetic:saas:fr
  launch:opensource
  lucid:docs:fr
  metadata:specification
  orbit:platform
  passphrase:generator:fr
  profile:academic:fr
  relay:app:fr
  remit:payments:fr
  ride:club
  settlement:banking:fr
  specimen:font
  spectrum:audio:fr
  stablo:blog:fr
  statement:accounting
  steward:advisor:fr
  voxt:ide:fr
  workspace:data
  cycling:club
)


if [[ "${TARGET}" == "all" ]]; then
  # Retired themes (see the list's header), then their deep pages, written
  # once every retired slug has been cleared.
  while read -r slug target fr; do
    [[ -z "${slug}" || "${slug}" == \#* ]] && continue
    emit_retired_redirect "${slug}" "${target}" "${fr}"
  done < scripts/retired-themes.txt
  while read -r old new; do
    [[ -z "${old}" || "${old}" == \#* ]] && continue
    emit_page_redirect "${old}" "${new}"
  done < scripts/retired-pages.txt
  for entry in "${LEGACY_RENAMES[@]}"; do
    IFS=: read -r legacy target fr <<< "${entry}"
    emit_legacy_redirect "${legacy}" "${target}" "${fr}"
    emit_deep_redirects "${legacy}" "${target}"
    for ext in zip tar.gz; do
      if [[ -f "public/downloads/${target}.${ext}" ]]; then
        cp -f "public/downloads/${target}.${ext}" "public/downloads/${legacy}.${ext}"
      fi
    done
  done
fi

# Gallery landing page.
#
# Generated by ssg from `showcase/content/index.md`, using the showcase's
# complete template in `showcase/layout/`. It used to be
# `cp -f public_index.html public/index.html`
# -- a hand-authored file with its own inline stylesheet, which never went
# through the generator at all. That is how a third-party CSS framework
# (Skeletonic v2.0.0) came to be pasted over the showcase's own styles
# without any gate noticing: nothing about the page was generated, so
# nothing about it was checked.
#
# The showcase used to overlay a few fragments onto a temporary copy of Apex
# and append CSS and JavaScript during the build. That made the root depend on
# another site's template and allowed its header and footer to drift. It now
# owns its base, header, footer, layouts and assets as a first-class SSG site.
if [[ -f "showcase/ssg.toml" && -d "showcase/layout" ]]; then
  echo "==> building the gallery landing page (showcase template)"

  SHOWCASE_OUT="${BUILD_TMP}/showcase-out"
  mkdir -p "${SHOWCASE_OUT}"

  sed -e "s|^base_url = .*|base_url = \"${SHOWCASE_BASE_URL}\"|" \
      -e "s|SHOWCASE_OUT|${SHOWCASE_OUT}|" \
      "showcase/ssg.toml" > "${BUILD_TMP}/showcase.ssg.toml"

  "${SSG}" build -f "${BUILD_TMP}/showcase.ssg.toml"

  # Merge into public/ rather than pointing output_dir at it: public/ already
  # holds every built theme, and handing it to the generator as an output
  # directory risks it being treated as one to manage.
  cp -R "${SHOWCASE_OUT}/." "public/"
  publish_missing_layout_assets "showcase/layout" "public"

  # The gallery's own social preview. Without it, `og:image` and
  # `twitter:image` resolve to <base_url>/images/screenshot.png — the
  # generator's default — and that file did not exist, so every share of the
  # landing page unfurled with no picture at all.
  # The gallery's own not-found page. This is the one a static host actually
  # serves for an unmatched path anywhere on the domain, so it matters more
  # than the per-theme copies.
  python3 scripts/publish_404.py "public"

  if [[ -d "showcase/images" ]]; then
    mkdir -p "public/images"
    cp -f "showcase/images/"* "public/images/"
  fi
else
  echo "error: showcase/ssg.toml and showcase/layout/ are required to build" >&2
  echo "       the landing page. The hand-authored public_index.html fallback" >&2
  echo "       was removed: it was a second, ungenerated source of truth that" >&2
  echo "       drifted (its meta tags still said \"Eight themes\" with nine on" >&2
  echo "       disk, and a third-party CSS framework was once pasted over its" >&2
  echo "       styles unnoticed)." >&2
  exit 1
fi
if [[ -f "favicon.ico" ]]; then
  cp -f "favicon.ico" "public/favicon.ico"
fi

# GitHub Pages reads the custom domain from this file in the published
# artifact. Without it, a deploy silently reverts the site to the
# *.github.io default and every canonical URL on the site points
# somewhere that no longer serves it.
# Only when the site owns the whole host. A base URL carrying a path is a
# project site served under someone else's domain, where a CNAME would be
# wrong.
if [[ -z "${SHOWCASE_PATH_PREFIX:-}" ]]; then
  SHOWCASE_HOST="${SHOWCASE_BASE_URL#https://}"
  SHOWCASE_HOST="${SHOWCASE_HOST%%/*}"
  printf '%s\n' "${SHOWCASE_HOST}" > "public/CNAME"
  echo "==> CNAME -> ${SHOWCASE_HOST}"
fi

# Root-level agent discovery for the gallery. Each theme gets its own
# generated llms.txt; this one describes the collection.
if [[ -f "llms.txt" ]]; then
  cp -f "llms.txt" "public/llms.txt"
fi

# RFC 9116 disclosure contact. The generator writes an empty security.txt
# at the root of every output; the one a client looks for is the gallery's
# /.well-known/security.txt, so publish the maintained file there and over
# the empty root copy.
if [[ -f ".well-known/security.txt" ]]; then
  mkdir -p "public/.well-known"
  cp -f ".well-known/security.txt" "public/.well-known/security.txt"
  cp -f ".well-known/security.txt" "public/security.txt"
fi

# Root-level crawler discovery.
#
# Every theme generates its own robots.txt and sitemap.xml, and a crawler
# reads neither: robots.txt is defined only at the host root, and nothing
# linked the per-theme sitemaps. The domain root served a 404 for both, so
# the four sitemaps the build produces were undiscoverable.
#
# Only when the site owns the host — under a path prefix the root belongs
# to someone else and these files are not ours to write.
if [[ "${TARGET}" == "all" && -z "${SHOWCASE_PATH_PREFIX:-}" ]]; then
  cat > "public/robots.txt" <<EOF
User-agent: *
Allow: /

Sitemap: ${SHOWCASE_BASE_URL}/sitemap.xml
EOF
  echo "==> robots.txt -> ${SHOWCASE_BASE_URL}/sitemap.xml"


  # Pages that moved inside a theme keep their old URL as a redirect stub,
# for every theme this run built. Written after the sitemap step, so the
# noindex stubs are never listed.
for pair in "${PAGE_REDIRECTS[@]}"; do
  if [[ -d "public/${pair#*:}" ]]; then
    emit_page_redirect "${pair%%:*}" "${pair#*:}"
  fi
done

if [[ "${TARGET}" == "all" ]]; then
    # A sitemap index rather than a copy of one theme's sitemap: it points at
    # each theme's own, which the generator already writes and keeps current.
    {
      printf '%s\n' '<?xml version="1.0" encoding="UTF-8"?>'
      printf '%s\n' '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
      printf '  <sitemap><loc>%s/catalogue-sitemap.xml</loc></sitemap>\n' "${SHOWCASE_BASE_URL}"
      for theme in "${THEMES[@]}"; do
        [[ -f "public/${theme}/sitemap.xml" ]] || continue
        printf '  <sitemap><loc>%s/%s/sitemap.xml</loc></sitemap>\n' \
          "${SHOWCASE_BASE_URL}" "${theme}"
      done
      printf '%s\n' '</sitemapindex>'
    } > "public/sitemap.xml"
    echo "==> sitemap.xml indexes $(grep -c '<sitemap>' "public/sitemap.xml") sitemap(s)"
    python3 scripts/theme_discovery.py "${SHOWCASE_BASE_URL}"
  fi
fi

# ssg emits no heading ids, so a theme declaring an "On this page" list
# renders a contents block whose every entry points at nothing. This adds the
# ids and fails the build on a fragment that still does not resolve.
# ssg emits the highlighter stylesheet per theme under a content hash, but
# the pages it generates link to /highlight.css at the site root. Without
# this every page carrying a code block loads an unstyled one — which was
# true of the live docs pages, and went unseen because the showcase did not
# link to docs, so the crawler never reached them.
hl="$(find public -maxdepth 2 -name 'highlight.*.css' -print -quit)"
if [[ -n "${hl}" ]]; then
  cp -f "${hl}" "public/highlight.css"
  echo "==> highlight.css published at the site root (from ${hl##*/})"
else
  echo "==> no highlighter stylesheet emitted; skipping root copy"
fi

# The generator's search widget and highlighter carry families of their own;
# set them in the Skeletonic stacks every theme uses. See the script.
python3 scripts/generator_fonts.py public
# Its search widget is English on every page and misquotes its no-results
# message: French pages get French, every page gets the message fixed.
python3 scripts/generator_search.py public

python3 scripts/anchor_headings.py public

# The showcase's headline figures come from the gates rather than from
# whoever last edited the page. This runs last, after anchoring: adding
# heading ids grows every page, so measuring before it reported a heaviest
# page of 12.2 KB when the file finally published was 12.4 KB.
python3 scripts/facts.py "${TARGET}"

# The AI-discovery surface is a claim like any other: JSON-LD must parse,
# posts must carry article-level schema, and llms.txt/agents.txt must exist.
python3 scripts/structured_data.py public

echo "==> showcase built into public/"
