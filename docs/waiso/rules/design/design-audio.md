# design-audio の規則の表（音声のラウドネス、true-peak、報知音、心地よさ）

## 範囲

このファイルは、Design の規則のうち、音声（WAV：Waveform Audio File Format）を扱う規則を有する。対象は、次の四つである。

- ラウドネス
- true-peak のレベル
- 報知音と、危険を知らせる音の聞き分け
- 音声の心地よさ

規則の表の形と、規則の記述の規則は、[README.md](../README.md) にある。Design の規則を収めたファイルの一覧と、Design の意図した結果は、[design-overview.md](design-overview.md) にある。

## 略語

| 略語 | 元の用語 |
|---|---|
| EBU | 欧州放送連合（European Broadcasting Union） |
| ITU-R | 国際電気通信連合の無線通信部門（International Telecommunication Union Radiocommunication Sector） |
| LUFS | フルスケールを基準にしたラウドネスの単位（Loudness Units relative to Full Scale） |
| LU | ラウドネスの差の単位（Loudness Unit） |
| dBTP | true-peak のレベルの単位（decibels True Peak） |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [checks.md](../../../waiso-auth/design/checks.md) | Design のテストの式と、指摘の種類 |
| [design/formalization.md](../../../waiso-auth/design/formalization.md) | 人間とエディターの評定の記録の形 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) | 規格の版 |
| [EBU R 128 の和訳](../../../md-ref/WAISO-JP/audio/ebu-r-128) | WY-33 と WY-34 の根拠の本文 |
| [BS.1770-5 の和訳](../../../md-ref/WAISO-JP/audio/itu-r-bs-1770-5) | ラウドネスと true-peak の計算の方法 |
| [design-standards](../../../waiso-auth/survey/design-standards.md) | 7 段階の評定のソースの調査 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| EBU R 128 | 2023-11（V5） | 番組ラウドネスの目標レベル（h））、最大トゥルーピークレベル（m）） |
| ISO 24500 | 2010（第 1 版） | 報知音の基本周波数（4.3）、報知音の時間的なパターン（5） |
| ISO 7731 | 2003（第 2 版） | 危険信号の区別しやすさ（4.2.3） |
| ISO 9241-112 | 2025（第 2 版） | 情報の提示と美しさ（4.5） |

版は standards.tsv の版である。EBU R 128 は目次を有しない。そのため、箇条の列には、勧告の項目の記号を記載した。ISO 24500 の箇条の番号は、[英語の原文](../../../sources/standards/design/accessibility)の目次で確認した。ISO 7731 と ISO 9241-112 の箇条の番号は、[和訳](../../../md-ref/WAISO-JP)の目次で確認した。

## 根拠にした資料と水準

EBU R 128 は、全文が無料で公開されている。規則の列には、勧告の項目 h）と m）の原文の文を写した。2 個の文は、規定の表現 shall を含む。そのため、EBU R 128 の規則の水準は本文である。

ISO の規格は有料である。ISO の試し読みのサイト（OBP：Online Browsing Platform）で参照できるのは、目次と箇条 1〜3 である。ISO の規則の箇条は、どれも箇条 4 以降である。そのため、ISO の規則の水準は知識である。ISO の規則の列には、箇条の目次の見出しを、原文のまま写した。要求の内容は、節「要求の内容と本文で確認する点」にある。

ラウドネスと true-peak の計算の方法は、ITU-R BS.1770-5 の附属書 1 と附属書 2 にある（[BS.1770-5 の和訳](../../../md-ref/WAISO-JP/audio/itu-r-bs-1770-5)）。テスト loudness と true-peak は、この計算の方法で測定する（checks.md「loudness と true-peak」）。EBU R 128 の h）と m）は、BS.1770 に従うメーターで測定することを求める。そのため、BS.1770-5 の計算の方法を、別の規則に立てていない。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WY-33 | EBU R 128 | h） | 本文 | S | 音声 | loudness | that the Programme Loudness Level shall be normalised to a Target Level of −23.0 LUFS. Where attaining the Target Level is not achievable practically (for example, live programmes), a tolerance of ±1.0 LU is permitted. | {"target": -23.0, "tolerance": 1.0} | P | Design | 1 | なし |
| WY-34 | EBU R 128 | m） | 本文 | S | 音声 | true-peak | and that the True Peak Level of a programme shall not exceed −1 dBTP (dB True Peak) during production (linear audio), measured with a meter compliant with ITU-R BS.1770 and EBU Tech 3341. | {"max": -1.0} | P | Design | 1 | なし |
| WY-35 | ISO 24500 | 5 | 知識 | F | 音声 | なし | Temporal patterns of auditory signals | なし | H | Design | 0 | なし |
| WY-36 | ISO 24500 | 4.3 | 知識 | F | 音声 | なし | Fundamental frequency of auditory signals | なし | H | Design | 0 | なし |
| WY-37 | ISO 7731 | 4.2.3 | 知識 | F | 音声 | なし | Distinctiveness | なし | H | Design | 1 | なし |
| WY-38 | ISO 9241-112 | 4.5 | 知識 | F | 音声 | なし | Information presentation and aesthetics | なし | H | Design | 1 | なし |

判定者の列の P はプログラム、H は人間である。判定者が H の規則では、人間が、音声を再生し、聞いた音で判定する。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WY-33 | なし | ラウドネスが目標の範囲の外にある音声を、ユーザーは、ほかの音声と統一された大きさで聞けない。 | なし |
| WY-34 | なし | true-peak のレベルが −1 dBTP を超える音声は、配信の後にクリップし、ひずむことがある。 | なし |
| WY-35 | パターンに従うかは、音声を聞いて判定する。エディターは、音声を聞けない。そのため、判定者は人間である。 | 音声の大きさとひずみは、WY-33 と WY-34 で決定される。パターンの違いは、統一された大きさでひずみなく聞けるという意図した結果を損なわない。 | なし |
| WY-36 | 基本周波数は、音声のスペクトルを測定して確認する。エディターは、音声を聞けず、スペクトルを測定できない。推奨する範囲の値は本文にあるので、本文を買うまでテストを作成できない。そのため、判定者は人間である。 | 基本周波数が範囲の外にあっても、音声の大きさとひずみは変わらない。そのため、違反は、統一された大きさでひずみなく聞けるという意図した結果を損なわない。 | 1 個の WAV が有する報知音は 1 個なので、同じ違反が何件も出ない。 |
| WY-37 | 区別しやすさは、音声を聞いて判定する。エディターは、音声を聞けない。そのため、判定者は人間である。 | ほかの報知音と区別できない危険の音では、ユーザーが危険を聞き逃す。 | なし |
| WY-38 | 心地よさは、音声を聞いて判定する。エディターは、音声を聞けない。そのため、判定者は人間である。 | 評定が 5 より低い音を、ユーザーは心地よいと感じない。この音は、ユーザーが見た目と音を美しいと感じるという意図した結果を損なう（design-overview.md「Design の意図した結果」）。 | なし |

WY-35、WY-37、WY-38 の件数は、どれも「なし」である。人間は、この 3 個の規則について、1 個の成果物に判定の値を 1 個だけ出力する。

## パラメーターの値と根拠

### WY-33 と WY-34 の値

値は、EBU R 128 の勧告の値である。

- WY-33：h）の目標レベル −23.0 LUFS と、許容差 ±1.0 LU。パラメーターの target と tolerance に記載した。
- WY-34：m）の最大トゥルーピークレベル −1 dBTP。パラメーターの max に記載した。

h）は、目標レベルの達成が実用上で可能でないときに、±1.0 LU の許容差を設けてよいとする。音声のファイルは、送出の前に正規化できる。それでも、テストは、目標レベルとの差の許容値を一つ有する必要がある。そこで、h）の許容差を許容値に使用した。i）の ±0.2 LU と m）の ±0.3 dB は、測定の誤差である。この 2 個の値は、しきい値に追加しない（checks.md「loudness と true-peak」）。

R 128 の目標は、放送の番組の値である。この値を、画面の報知音にも適用する（仮説）。

### WY-38 の評定の段階

7 段階は、Luera ら（2025）の評定の段階である（[design/formalization.md](../../../waiso-auth/design/formalization.md)「判定者」、[design-standards](../../../waiso-auth/survey/design-standards.md)「人間か LLM が判断する量」）。評定の値は、人間が評定の記録に記載する 7 段階の値である。管理システムは、評定の値から判定の値を計算しない。人間は、評定の値が 5 以上のとき、判定の値を合格にする。7 段階の中点は 4 である。4 より上の値を、心地よいという評定の値と判断した（仮説）。

## 要求の内容と本文で確認する点

水準が知識の規則の要求の内容と、本文で確認する点は、次のとおりである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WY-35 | 報知音は、種類ごとに、ISO 24500 の 5 が規定する時間的なパターンに従う。 | 5.2〜5.4 が報知音の種類ごとに規定する時間的なパターン |
| WY-36 | 報知音の基本周波数は、ISO 24500 の 4.3 が推奨する範囲にある。 | 4.3 が推奨する基本周波数の範囲 |
| WY-37 | 危険を知らせる音とほかの報知音の違いは、ISO 7731 の 4.2.3 が区別しやすさに求める条件を満たす。 | 4.2.3 が区別しやすさに求める条件 |
| WY-38 | 音声は、7 段階の心地よさの評定で 5 以上を得る。 | 4.5 が、聴覚の提示の美しさも扱うこと |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文（EBU R 128 は勧告の項目 h）と m）の文、ISO の規格は目次の見出し）にした。WY-35、WY-37、WY-38 の判定者を LH から H にし、エディターが音声を聞けないという理由を記載した（決定 75）。節「本文で確認する点」を「要求の内容と本文で確認する点」にし、要求の内容の列を追加した。禁止の語を規定の語にした。 |
