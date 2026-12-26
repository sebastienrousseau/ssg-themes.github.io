-- SPDX-License-Identifier: Apache-2.0 OR MIT

/-!
# What ten out of ten means

`Page` holds numbers that `scripts/seo_facts.py` counted on the built site.
Each of the ten rules is worth one point. Nothing here depends on opinion,
and nothing here claims a rank: the rules are what Google, Bing and Ahrefs
document, and WEBSITE-STANDARD.md section 4.
-/

namespace Seo

structure Page where
  url : Nat
  title : Nat
  description : Nat
  kind : Nat
  titles : Nat
  titleLength : Nat
  descriptions : Nat
  descriptionLength : Nat
  h1s : Nat
  h1Length : Nat
  headingSkips : Nat
  canonicals : Nat
  canonicalIsSelf : Nat
  socialUrlIsSelf : Nat
  languageAndViewport : Nat
  languageFaults : Nat
  socialTags : Nat
  socialTextMatches : Nat
  dataBlocks : Nat
  dataFaults : Nat
  imageFaults : Nat
  weakLinks : Nat
  inbound : Nat
  words : Nat

/-- Words a page needs: a gallery page, a demo's home page, any other page. -/
def wordsNeeded (kind : Nat) : Nat :=
  if kind = 2 then 350 else if kind = 1 then 120 else 150

def rules (p : Page) : List Bool := [
  p.titles == 1 && decide (30 ≤ p.titleLength) && decide (p.titleLength ≤ 60),
  p.descriptions == 1 && decide (110 ≤ p.descriptionLength) && decide (p.descriptionLength ≤ 160),
  p.h1s == 1 && decide (0 < p.h1Length) && decide (p.h1Length ≤ 70) && p.headingSkips == 0,
  p.canonicals == 1 && p.canonicalIsSelf == 1 && p.languageAndViewport == 1,
  p.languageFaults == 0,
  p.socialTags == 9 && p.socialTextMatches == 1 && p.socialUrlIsSelf == 1,
  decide (0 < p.dataBlocks) && p.dataFaults == 0,
  p.imageFaults == 0,
  p.weakLinks == 0 && decide (0 < p.inbound),
  decide (wordsNeeded p.kind ≤ p.words)]

def score (p : Page) : Nat := (rules p).countP id

/-- Ten points means that every rule holds: no rule can hide behind another. -/
theorem score_ten_iff (p : Page) : score p = 10 ↔ ∀ r ∈ rules p, r = true := by
  have length : (rules p).length = 10 := rfl
  rw [score, ← length, List.countP_eq_length]
  simp

def distinct : List Nat → Bool
  | [] => true
  | x :: rest => !rest.contains x && distinct rest

theorem nodup_of_distinct : (l : List Nat) → distinct l = true → l.Nodup
  | [], _ => List.nodup_nil
  | x :: rest, h => by
      simp only [distinct, Bool.and_eq_true, Bool.not_eq_true', List.contains_eq_mem, decide_eq_false_iff_not] at h
      exact List.nodup_cons.mpr ⟨h.1, nodup_of_distinct rest h.2⟩

theorem all_ten {pages : List Page} (h : pages.all (fun p => score p == 10) = true) :
    ∀ p ∈ pages, score p = 10 := by
  simpa [List.all_eq_true] using h

end Seo
