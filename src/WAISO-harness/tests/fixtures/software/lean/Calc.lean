-- 証明の検査の試験に使う。add_zero は公理を使わず、add_comm' は sorry を使い、em' は Classical.choice を使う。

theorem Calc.add_zero (n : Nat) : n + 0 = n := rfl

theorem Calc.add_comm' (a b : Nat) : a + b = b + a := by
  sorry

theorem Calc.em' (p : Prop) : p ∨ ¬p := Classical.em p
