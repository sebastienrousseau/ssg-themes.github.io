-- SPDX-License-Identifier: Apache-2.0 OR MIT
import SeoFacts

/-!
# The built site scores ten out of ten

These statements are about the pages in public/, as measured. If one page
loses one point, this file does not compile and the release stops.
-/

namespace Seo

theorem every_page_scores_ten : ∀ p ∈ site, score p = 10 :=
  all_ten (by decide +kernel)

theorem titles_are_unique : (site.map Page.title).Nodup :=
  nodup_of_distinct _ (by decide +kernel)

theorem descriptions_are_unique : (site.map Page.description).Nodup :=
  nodup_of_distinct _ (by decide +kernel)

theorem sitemap_lists_exactly_these_pages : sitemap = site.map Page.url := by
  decide +kernel

theorem ready_for_search :
    (∀ p ∈ site, score p = 10) ∧ (site.map Page.title).Nodup ∧
    (site.map Page.description).Nodup ∧ sitemap = site.map Page.url :=
  ⟨every_page_scores_ten, titles_are_unique, descriptions_are_unique, sitemap_lists_exactly_these_pages⟩

end Seo

#print axioms Seo.ready_for_search
