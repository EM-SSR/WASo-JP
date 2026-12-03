# エージェントソサエティーのスキルの定式化：和訳への適用

## 範囲

このファイルは、[formalization.md](formalization.md) の節「和訳への適用」の内容である。formalization.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を formalization-translation.md に分割した。

## 和訳への適用

W3C の COGA（Cognitive and Learning Disabilities Accessibility Task Force）が記載したドキュメントを和訳するとき、残りのユニットはこのスキルで訳す。訳文の集合は、[docs/translation/standard/formalization.md](../translation/standard/formalization.md) の $X_3$ である。次の式は、$X_3$ のうち残りのバッチの部分 $X_3^{\mathrm{rest}}$ を計算する。$\mathcal{B}_{\mathrm{rest}}$ は、119 ユニットのうち、まだ訳していない 62 ユニットのバッチの集合である。$X_3$ は、訳が完了した 57 ユニットの訳文と、$X_3^{\mathrm{rest}}$ の和集合である。

```math
X_3^{\mathrm{rest}} = \{\, \mathrm{review}^{*}_{\mathrm{skill}}\bigl(\mathrm{translate}(b \mid C_{\mathrm{tr}}(b))\bigr) : b \in \mathcal{B}_{\mathrm{rest}} \,\}
```

$C_{\mathrm{tr}}(b)$ は、上の組立てで、ファイルを次のように置いたものである。

- 段階 0：公用文の本体
- 段階 1：用語集と訳し方
- 段階 2：ユニットの原文

$\mathrm{review}^{*}_{\mathrm{skill}}$ は、ドキュメントのレビューである。エディターには $\kappa_c$ の表の「訳文」の行を提供し、ジャッジには `kind` として翻訳を指定する。検査項目は、docs/translation/standard/formalization.md の 6 項目のままである。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[formalization.md](formalization.md) の節「和訳への適用」を移した |
