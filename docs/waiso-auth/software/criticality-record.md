# 重要度の分類の記録の形式

## 範囲

このファイルは、[formalization.md](formalization.md)「重要度の分類」の記録の形式を規定する。記録は、コンポーネントごとに、重要度の分類の案と承認を持つ（決定 45）。ハーネスの src/WAISO-harness/waiso_for_software/components.py が、この記録を読む。記号は formalization.md の「記号」の表による。「決定 N」は [decisions.md](../decisions.md) の決定である。調査と決定と実装のどれにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 重要度の分類の式、検査、しきい値の表 $\Theta^{0}_{\text{SW}}$ |
| [languages.md](languages.md) | 言語のアダプターと、共通の形式の略語 |
| [decisions.md](../decisions.md) | 決定 42（出典にしきい値がない量）と決定 45（重要度の分類を付ける者と単位） |

## 略語

| 略語 | 元の用語 |
|---|---|
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率、診断の共通の形式。内容は [languages.md](languages.md) の略語の表にある |

## 記録の欄

記録は qmd で、YAML のヘッダーに次の欄を持つ。欄 root はプロジェクトのルートを、記録のファイルのディレクトリーからの相対パスで書く。ほかの欄のパスは全て、プロジェクトのルートからの相対パスである。アダプターも、LCOV と SARIF に、プロジェクトのルートからの相対パスを書く。そのため、記録は、成果物のディレクトリーの先祖であれば、どのディレクトリーにも置ける。

| 欄 | 値 |
|---|---|
| type | 重要度の分類の記録 |
| root | プロジェクトのルートの、記録のディレクトリーからの相対パス。省くと「.」で、記録のディレクトリーがプロジェクトのルートである |
| sources | $\mathit{Src}(\delta)$ を決定するディレクトリーかファイルの列。$\mathit{Src}(\delta)$ は、次のファイルを合わせた集合である。<br>・列に書いたファイル<br>・列に書いたディレクトリーの下にあり、アダプターを登録した言語の拡張子を持つファイル |
| components | コンポーネントの列。各要素は、次の表の欄を持つ |

コンポーネント $x$ の欄は、次のとおりである。

| 欄 | 値 |
|---|---|
| id、language、units | $x$ の識別子、$\ell(x)$、$u(x)$。units の要素は、ビルドの単位 $u \in u(x)$ を、ディレクトリーかファイルのパスで書いたものである。ハーネスの $\mathrm{map}_{\ell(x)}(u)$ は、次のとおりである。<br>・$u$ がディレクトリーのとき：その下にあり、言語 $\ell(x)$ の拡張子を持つ全てのファイル<br>・$u$ がファイルのとき：そのファイルだけ<br>CMake のターゲットのように、ディレクトリーで表せない単位は、ファイルを列挙して書く |
| functions | $x$ が有する機能と、機能ごとの重大度（I〜IV）と補償の手段 |
| c0、reason | $c_0(x)$ と、その理由 |
| interferes | $(x, y) \in I$ を満たす $y$ の id の列 |
| separations | 分離を示した組と、分離の手段と証拠 |
| c | $c(x)$ |
| proposer、status、approver、date | 案を書いたライター、承認の状態 $\sigma \in \{\text{案},\ \text{承認}\}$、承認した人間、日付 |
| thresholds | 出典に値がないしきい値（決定 42）。YAML のキーは、次のとおりである。<br>・stmt、dec、mcdc：網羅率のしきい値<br>・lint、type：診断の数のしきい値<br>・cwe-$\chi$：特性 $\chi$ ごとの弱点の数のしきい値。$\chi$ は、規則 WF-13〜WF-16 のパラメーター cwe のキーで、cwe-reliability、cwe-security、cwe-performance-efficiency、cwe-maintainability の 4 個である<br>・written：値を書いた日付<br>・complexity_reason：$\theta_{\mathrm{cx}} = 15$ を使う理由<br>complexity_reason に理由を書くと、$\theta_{\mathrm{cx}} = 15$ になる（formalization.md「循環的複雑度」） |
| justified | 網羅の種類 $m$ から、$\lvert J_m(x) \rvert$ への対応（formalization.md「網羅率」） |

ハーネスが読む欄は、次のとおりである。

- 記録の欄：type、root、sources
- コンポーネントの欄：id、language、units、c0、c、status、interferes、thresholds、justified

コンポーネントのほかの欄（functions、reason、separations、proposer、approver、date）は、人間が承認のときに読む欄である。故障の伝搬か共有の資源の記述は、interferes の組ごとに、qmd の本文に書く（仮説）。

## 記録の探し方

検査は、共通の形式のファイルの成果物から、重要度の分類の記録を次のように探す。$d_0$ は成果物のディレクトリー、$d_{i+1}$ は $d_i$ の親のディレクトリーである。$\mathrm{rec}(d)$ は、ディレクトリー $d$ の直下の qmd のうち、YAML の type に「重要度の分類の記録」を持つものの集合である。

```math
i^{*} = \min\{\, i : \mathrm{rec}(d_i) \ne \emptyset \,\}, \qquad
\mathrm{record}(\delta) = \begin{cases}
r & \mathrm{rec}(d_{i^{*}}) = \{r\} \\
\text{情報不足} & \lvert \mathrm{rec}(d_{i^{*}}) \rvert \ge 2 \text{、又は } i^{*} \text{ がない}
\end{cases}
```

つまり、成果物のディレクトリーから親へたどり、最初に検出した記録を使う。次のどちらかのとき、判定の値は情報不足である。

- 根のディレクトリーまでたどっても、記録が 1 個もない。
- 最初に記録を検出したディレクトリーに、記録が 2 個以上ある。このときは、どの記録を使うかが決定されない。

探す順は、成果物のディレクトリーから開始される。そのため、アダプターが共通の形式のファイルを書くディレクトリーは、プロジェクトのルートの下に置く。

## 評価の日付と、記録のしきい値

評価の日付 $t_{\mathrm{eval}}(\delta)$ は、共通の形式のファイル $\delta$ を書いた日である。ハーネスは、ファイルの更新の日付を使う。thresholds の値は、評価の前に書く（決定 42）。$t_{\mathrm{w}}(x)$ を、コンポーネント $x$ の thresholds の written とする。$\theta^{\mathrm{rec}}_q(x)$ を、規則 $q$ について thresholds に書いた値とする。規則 $q$ のしきい値は、次のとおりである。

```math
\theta_q(x) = \begin{cases}
\theta_q\bigl(c(x)\bigr) & \Theta^{0}_{\text{SW}} \text{ が } c(x) \text{ の値を持つ} \\
\theta^{\mathrm{rec}}_q(x) & \Theta^{0}_{\text{SW}} \text{ が値を持たず、} \theta^{\mathrm{rec}}_q(x) \text{ と } t_{\mathrm{w}}(x) \text{ があり、} t_{\mathrm{w}}(x) \le t_{\mathrm{eval}}(\delta) \\
\text{情報不足} & \text{それ以外}
\end{cases}
```

$\sigma \ne \text{承認}$ のコンポーネントでは、しきい値が分類で変わる規則の $z_q$ は情報不足である。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版。formalization.md「案と承認の記録」の欄の表を移した。次の内容を追加した。<br>・ハーネスが読む欄<br>・記録の探し方<br>・評価の日付 |
