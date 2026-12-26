-- SPDX-License-Identifier: Apache-2.0 OR MIT
import SeoFacts

/-! Prints the average score, then `<address> <rule>` for each lost point. -/

namespace Seo

def names : List String :=
  ["title", "description", "headings", "canonical", "languages", "social", "structured-data", "images", "links", "content"]

def lost (p : Page) : List String :=
  ((rules p).zip names).filterMap fun (held, name) => if held then none else some s!"lost {p.url} {name}"

#eval do
  IO.println s!"pages {site.length}, points {(site.map score).sum} of {10 * site.length}"
  (site.flatMap lost).forM IO.println

end Seo
