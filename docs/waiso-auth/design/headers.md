# プロファイル Design の評価の報告書と検査の結果の記録のヘッダー

## 範囲

このファイルは、Design の検査が読む 2 種類の qmd の YAML のヘッダーを規定する。

- 評価の報告書（[process.md](process.md) の EVR）
- 検査の結果の記録（process.md の CHK）

検査の式は、[checks.md](checks.md) にある。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [checks.md](checks.md) | 検査 contrast、spacing、target、color-difference、report-items の式と指摘 |
| [formalization.md](formalization.md) | 記号と、$Q_{\mathrm{aes}}$ の評定の記録 |
| [process.md](process.md) | EVR と CHK の行と、記録の行の成熟度 |
| [profiles/generalization.md](../profiles/generalization.md) | 出典にしきい値がない量の扱い |

## qmd の探し方

ハーネスは、成果物 $\delta$ のディレクトリーから親のディレクトリーへ順にたどり、各ディレクトリーの直下と、その子のディレクトリーの直下にある qmd の YAML のヘッダーを読む。子のディレクトリーまで読むので、評価の報告書を docs/ のようなディレクトリーに置ける。たどるのは、リポジトリーのルートまでである。評価の報告書は、欄 type に「評価の報告書」を含む qmd である。検査の結果の記録は、欄 type に「検査の結果の記録」を含む qmd である。どちらの qmd でも、欄に書くパスは、その qmd のディレクトリーからの相対パスである。

## 評価の報告書の欄

| 欄 | 内容 | 必須 |
|---|---|---|
| type | 「評価の報告書」 | 必須 |
| targets | 評価した成果物の、パスと SHA-256 の組の列 | 必須 |
| context、requirements | 利用の状況の記述とユーザーの要求の qmd のパス | 必須 |
| method | 評価の方法 | 必須 |
| checks | 検査の結果の記録のパス | 必須 |
| ratings | $Q_{\mathrm{aes}}$ の評定の記録の ID の列（formalization.md「判定者」） | 必須 |
| screens | 画面のパスとビューポートの組の列 | 画面があるときに使う |
| regions | PNG のパスと、領域の列の組の列 | PNG があるときに使う |

ISO 9241-210 の 7.5 と ISO/IEC/IEEE 15289 の 10.17 の題名は、目次で確認した。欄の組は、その題名から決定した（仮説）。

### 欄 screens

screens の各項は、path と viewport の 2 個の鍵を持つ。viewport は、CSS px の幅と高さの列 $[w, h]$ である。1 個の画面に、複数の項を書ける。

### 欄 regions

regions の各項は、path と regions の 2 個の鍵を持つ。path は PNG のパスで、regions は領域 $\rho$ の列である。領域の各項は、次の 4 個の鍵を持つ。

| 鍵 | 内容 | checks.md の記号 |
|---|---|---|
| id | 領域の名前 | $\mathit{id}$ |
| box | 画素の単位の、左上の座標と幅と高さの列 $[x, y, w, h]$ | $[x, y, w, h]$ |
| use | 用途。text、large-text、non-text のどれか | $u$ |
| fg | 前景の色。"#rrggbb" の形で書く | $f$ |

```yaml
type: 評価の報告書
screens:
  - path: screens/home.html
    viewport: [390, 844]
regions:
  - path: images/banner.png
    regions:
      - id: title
        box: [24, 16, 320, 48]
        use: large-text
        fg: "#1a1a1a"
```

## 検査の結果の記録の欄

検査の結果の記録は、YAML の欄 checks に、検査ごとの項を列挙する。各項は、次の 5 個の鍵を持つ。

| 鍵 | 内容 |
|---|---|
| check | 検査の名前（例：color-difference） |
| path | 検査した成果物のパス |
| theta | 検査に使ったしきい値 $\theta$ |
| date | 検査した日付（YYYY-MM-DD） |
| approved_by | しきい値の変更を承認した人間の名前。変更がない項では書かない |

```yaml
type: 検査の結果の記録
checks:
  - check: color-difference
    path: tokens/base.tokens.json
    theta: {deltaE00-distinct: 10, deltaE00-match: 2}
    date: 2026-11-20
```

記録は、作った後に内容を変えない（規則 WD-17）。各レビューでは、新しい版の記録を別の qmd として作る（process.md「成熟度」）。ハーネスは、$\delta$ から親へたどって検出した全ての記録の項を、まとめて読む。

### 最初のしきい値と、承認した変更

$C_{c}(\delta)$ は、検出した記録の項のうち、check が $c$ で、path が $\delta$ を指し、theta を持つ項の集合である。項を date の順に並べ、最初の項を $r_0$ とする。

```math
\theta^{(0)}_c(\delta) = r_0.\mathit{theta}, \qquad
A_c(\delta) = \{\, r.\mathit{theta} : r \in C_c(\delta) \setminus \{r_0\},\ r.\mathit{approved\_by} \text{ がある} \,\}
```

$A_c(\delta)$ は、人間が承認した後のしきい値の集合である。checks.md「しきい値を書いた時期」は、この 2 個の値で違反を決定する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版。checks.md から評価の報告書の欄を移し、欄 screens と regions の形と、検査の結果の記録の欄を追加した |
