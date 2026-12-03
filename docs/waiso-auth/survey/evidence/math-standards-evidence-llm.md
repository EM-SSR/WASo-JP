# 数式、数値、証明の規格：LLM の誤りと検証器の出典の記録

## 範囲

このファイルは、[math-standards-evidence.md](math-standards-evidence.md) の節「LLM（大規模言語モデル）の誤りと検証器」の内容である。math-standards-evidence.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を math-standards-evidence-llm.md に分割した。

## LLM の誤りと検証器

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| USAMO 2025 で 30 % を超えたモデルはない | [Petrov ら 2025](https://arxiv.org/abs/2503.21934) | 要旨 | 「none exceeding a score of 30%」 |
| 最高の得点 | 同上（HTML 版） | 主結果の表 | DeepSeek-R1（05/28）12.6 / 42 |
| 誤りの 4 分類 | 同上 | 失敗の分析の節 | Logic、Assumption、Creativity、Algebra/Arithmetic。最も多いのは Logic |
| LLM の採点者は得点を最大 22 倍に高く付けた | 同上 | 自動採点の節 | o3-mini と Claude 3.7 は得点を最大 22 倍にした |
| 最終の答えが正しくても過程に誤りがある割合 | [ProcessBench](https://arxiv.org/html/2412.06559) | 3 節 | GSM8K 3.5 %、MATH 18.8 %、OlympiadBench 32.2 %、Omni-MATH 51.8 % |
| 最初の誤りの段の検出の F1 | 同上 | 表 3 | o1-mini 87.9、QwQ-32B-Preview 71.5、GPT-4o 61.9、Qwen2.5-Math-7B-PRM800K 56.5 |
| 過程の監督は 78 % を解いた | [Lightman ら 2023](https://arxiv.org/abs/2305.20050) | 要旨 | 「Our process-supervised model solves 78% of problems from a representative subset of the MATH test set.」 |
| 計算を Python に任せると GSM8K で 15 ポイント上がった | [PAL](https://arxiv.org/abs/2211.10435) | 要旨 | 「surpassing PaLM-540B which uses chain-of-thought by absolute 15% top-1」 |
| Lean の検証器と組み合わせた証明の生成 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) | 要旨 | miniF2F-test 88.9 %、PutnamBench 658 問のうち 49 問 |
| 競技の問題の 25.3 % を正しく形式化した | [Wu ら 2022](https://arxiv.org/abs/2205.12615) | 要旨 | Isabelle/HOL へ 25.3 %、miniF2F の証明率 29.6 % から 35.2 % |
| 学部の水準の定理の形式化の正解率は最高 45.1 % | [Poiroux ら 2025](https://arxiv.org/abs/2406.07222) | 要旨 | 「current techniques can achieve up to 45.1% accuracy on undergraduate mathematics」 |
| コンパイルは意図の一致を示さない | [Zhang ら 2026](https://arxiv.org/abs/2606.31002) | 要旨 | 「Lean verifies that a generated declaration is well typed, but cannot check whether it states what the user intended.」 |
| コンパイル 87.2 %、受理 57.7 % | 同上 | 要旨 | 227 件、8 システム、差は 1.3〜29.5 ポイント、判定基準と人の多数決の一致 91.5 % |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[math-standards-evidence.md](math-standards-evidence.md) の節「LLM の誤りと検証器」を移した |
