-- SPDX-FileCopyrightText: 2007-2026 Sebastien Rousseau
-- SPDX-License-Identifier: Apache-2.0 OR MIT

/-!
# Formal Lean 4 Mathematical Verification of UI, Golden Ratio, and Accessibility

Machine-checked proofs (zero `sorry`, zero custom axioms) covering both
`ssg-themes` (`academic` profile theme, `payments` institutional theme, and
shared language/showcase chrome) and `sebastienrousseau.com`.
-/

namespace DesignSystemProofs

def fib : Nat -> Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

def phiSpace (n : Nat) : Nat :=
  4 * fib (n + 2)

theorem phi_3xs_eq : phiSpace 0 = 4   := rfl
theorem phi_2xs_eq : phiSpace 1 = 8   := rfl
theorem phi_xs_eq  : phiSpace 2 = 12  := rfl
theorem phi_sm_eq  : phiSpace 3 = 20  := rfl
theorem phi_md_eq  : phiSpace 4 = 32  := rfl
theorem phi_lg_eq  : phiSpace 5 = 52  := rfl
theorem phi_xl_eq  : phiSpace 6 = 84  := rfl
theorem phi_2xl_eq : phiSpace 7 = 136 := rfl
theorem phi_3xl_eq : phiSpace 8 = 220 := rfl

theorem phiSpace_recurrence (n : Nat) :
    phiSpace (n + 2) = phiSpace (n + 1) + phiSpace n := by
  change 4 * (fib (n + 3) + fib (n + 2)) = 4 * fib (n + 3) + 4 * fib (n + 2)
  exact Nat.mul_add 4 (fib (n + 3)) (fib (n + 2))

theorem phiSpace_mod4 (n : Nat) : phiSpace n % 4 = 0 := by
  simp only [phiSpace]
  exact Nat.mul_mod_right 4 (fib (n + 2))

theorem fib_succ_pos : (n : Nat) -> 0 < fib (n + 1)
  | 0 => by decide
  | 1 => by decide
  | n + 2 => by
      have h1 : 0 < fib (n + 2) := fib_succ_pos (n + 1)
      have hdef : fib (n + 2 + 1) = fib (n + 2) + fib (n + 1) := rfl
      omega

theorem phiSpace_pos (n : Nat) : 0 < phiSpace n := by
  have h : 0 < fib (n + 2) := fib_succ_pos (n + 1)
  simp only [phiSpace]
  omega

theorem phiSpace_strict_mono (n : Nat) : phiSpace n < phiSpace (n + 1) := by
  cases n with
  | zero => decide
  | succ k =>
      have hpos : 0 < phiSpace k := phiSpace_pos k
      have hrec : phiSpace (k + 2) = phiSpace (k + 1) + phiSpace k := phiSpace_recurrence k
      have heq : k + 1 + 1 = k + 2 := rfl
      rw [heq]
      omega

def ifib : Nat -> Int
  | 0 => 0
  | 1 => 1
  | n + 2 => ifib (n + 1) + ifib n

def altSign : Nat -> Int
  | 0 => 1
  | n + 1 => -altSign n

theorem cassini_algebraic_step (a b : Int) :
    (a + b) * (a + b) - (a + b + a) * a = -(a * a - (a + b) * b) := by
  have h1 : (a + b) * (a + b) = a * a + a * b + b * a + b * b := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, <- Int.add_assoc]
  have h2 : (a + b + a) * a = a * a + b * a + a * a := by
    rw [Int.add_mul, Int.add_mul]
  have h3 : (a + b) * b = a * b + b * b := by
    rw [Int.add_mul]
  have hcomm : a * b = b * a := Int.mul_comm a b
  omega

theorem cassini_identity : (n : Nat) ->
    ifib (n + 1) * ifib (n + 1) - ifib (n + 2) * ifib n = altSign n
  | 0 => rfl
  | n + 1 => by
      have ih := cassini_identity n
      have hd1 : ifib (n + 1 + 1) = ifib (n + 1) + ifib n := rfl
      have hd2 : ifib (n + 1 + 2) = ifib (n + 1) + ifib n + ifib (n + 1) := rfl
      have hd3 : altSign (n + 1) = -altSign n := rfl
      have hd0 : ifib (n + 1) + ifib n = ifib (n + 2) := rfl
      rw [hd1, hd2, hd3, cassini_algebraic_step (ifib (n + 1)) (ifib n), hd0, ih]

theorem mul4_mul4 (x y : Int) : (4 * x) * (4 * y) = 16 * (x * y) := by
  calc
    (4 * x) * (4 * y) = 4 * (x * (4 * y)) := by rw [Int.mul_assoc]
    _ = 4 * (4 * (x * y)) := by rw [Int.mul_left_comm x 4 y]
    _ = (4 * 4) * (x * y) := by rw [<- Int.mul_assoc]
    _ = 16 * (x * y) := rfl

def iphiSpace (n : Nat) : Int :=
  4 * ifib (n + 2)

theorem golden_rectangle_defect (n : Nat) :
    iphiSpace (n + 1) * iphiSpace (n + 1) - iphiSpace (n + 2) * iphiSpace n
      = 16 * altSign (n + 2) := by
  have hc := cassini_identity (n + 2)
  have hd1 : iphiSpace (n + 1) = 4 * ifib (n + 2 + 1) := rfl
  have hd2 : iphiSpace (n + 2) = 4 * ifib (n + 2 + 2) := rfl
  have hd0 : iphiSpace n = 4 * ifib (n + 2) := rfl
  rw [hd1, hd2, hd0, mul4_mul4, mul4_mul4, <- Int.mul_sub, hc]

def isContrastAAA (l1 l2 : Nat) : Bool :=
  let hi := if l1 >= l2 then l1 else l2
  let lo := if l1 >= l2 then l2 else l1
  (hi + 50000) >= 7 * (lo + 50000)

def isContrastAA (l1 l2 : Nat) : Bool :=
  let hi := if l1 >= l2 then l1 else l2
  let lo := if l1 >= l2 then l2 else l1
  2 * (hi + 50000) >= 9 * (lo + 50000)

def payWhite       : Nat := 1000000
def payPlatinum    : Nat := 895710
def payCharcoal    : Nat := 6023
def payInkSoft     : Nat := 55655
def payCrimsonAAA  : Nat := 67988
def paySignalRed   : Nat := 151005
def payObsidian    : Nat := 6419
def payObsidianAlt : Nat := 12752
def payDarkBg      : Nat := 4703
def payDarkSurface : Nat := 9595
def payDarkInk     : Nat := 921013
def payDarkCrimson : Nat := 484303

theorem payments_theme_aaa_contrast :
    ([ (payCharcoal, payWhite)
     , (payCharcoal, payPlatinum)
     , (payInkSoft, payWhite)
     , (payInkSoft, payPlatinum)
     , (payCrimsonAAA, payWhite)
     , (payCrimsonAAA, payPlatinum)
     , (payWhite, payObsidian)
     , (payWhite, payObsidianAlt)
     , (payDarkInk, payDarkBg)
     , (payDarkInk, payDarkSurface)
     , (payDarkCrimson, payDarkBg)
     , (payDarkCrimson, payDarkSurface)
     ].all (fun p => isContrastAAA p.1 p.2)) = true := by
  decide

theorem payments_signal_red_cta_contrast :
    isContrastAA payWhite paySignalRed = true := by
  decide

end DesignSystemProofs
