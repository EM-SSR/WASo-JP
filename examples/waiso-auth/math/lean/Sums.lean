/-
有限和の公式の形式の証明。定理と定式化のドキュメントの対応は、../docs/records/thm.qmd にある。
標準のライブラリーだけを使う。
-/

namespace Sums

/-- `sumTo f n` は、`f 0 + f 1 + ⋯ + f (n - 1)` である。`n = 0` のときは 0 である。 -/
def sumTo (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo f n + f n

/-- 最初の `n` 個の奇数の和は `n * n` である。 -/
theorem sum_odd (n : Nat) : sumTo (fun i => 2 * i + 1) n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, ih]
    simp only [Nat.succ_mul, Nat.mul_succ]
    omega

/-- `1` から `n` までの整数の和の 2 倍は `n * (n + 1)` である。 -/
theorem two_mul_sum_succ (n : Nat) : 2 * sumTo (fun i => i + 1) n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, Nat.mul_add, ih]
    simp only [Nat.succ_mul, Nat.mul_succ]
    omega

/-- 連続する 2 個の自然数の積は偶数である。 -/
theorem mul_succ_mod_two (n : Nat) : n * (n + 1) % 2 = 0 := by
  rw [← two_mul_sum_succ n]
  exact Nat.mul_mod_right 2 _

end Sums
