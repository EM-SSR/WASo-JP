# Docs の規則の表（段落、手順の段、安全の指示、分かりやすさ）

## 範囲

このファイルは、Docs（ドキュメントのプロファイル）の規則のうち、12 個を有する。12 個は、次の事柄を判定する。

- 段落の構成
- 手順の段の書き方
- 安全の指示
- ドキュメントの分かりやすさ

1 個はプログラムが判定し、11 個はエディターが判定する。

Docs の規則を分割した 4 個のファイルと、重大を決定する意図した結果は、[README.md](README.md) にある。対象の列の 8 個の型は、$Y_{\text{Docs}}$ の型である。分野の列は、全て Docs である。STE は、ASD-STE100 が規定する Simplified Technical English である。

このファイルは、docs/waiso/rules/ のサブディレクトリー docs/ にある。この深さは、organize の規則 D-2 を満たすための例外である。例外の理由は、[docs/waiso/rules/README.md](../README.md)「ファイルの一覧」の後の段落にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso/rules/README.md](../README.md) | 表の形と、記述の規則 |
| [documentation/checks.md](../../../waiso-auth/documentation/checks.md) | テスト docs-paragraph の式としきい値 |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 判定者の扱い |
| [README.md](README.md) | Docs の規則のファイルの一覧、意図した結果、統合した候補 |

## 規格と、規則を立てた範囲

版は [src/WAISO-harness/data/standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| ASD-STE100 | Issue 9（2025-01） | 手順の段（5.2〜5.5）、段落（6.4〜6.6）、安全の指示（7.1〜7.3） |
| ISO 24495-1 | 2023（第 1 版） | 平易な言葉の定義（3.1） |
| IEC/IEEE 82079-1 | 2019（第 2.0 版） | 使用の情報に含める安全の情報 |

## 根拠にした原文のユニット

水準が本文と無料の規則では、次の原文のユニットから、根拠の箇条の文をそのまま規則の列に写した。STE の規則では、規則の列に、各ユニットの見出しの文か、本文の要求の文を写した。

- ASD-STE100：ユニット rule-5.2、rule-5.3、rule-5.4、rule-5.5、rule-6.4、rule-6.5、rule-6.6、rule-7.1、rule-7.2、rule-7.3（.work/units/waiso/units.jsonl。docs/md-ref/WAISO-JP/docs-writing/asd-ste100/ にも同じ本文がある。）。決定 52 で取った本文である。
- ISO 24495-1：ユニット 3.1（.work/units/waiso/units.jsonl）。試し読みの原文である。WI-39 の規則の列は、3.1 の定義の文と、その中の 3 個の項目を、ユニットの文字のまま写した。

IEC/IEEE 82079-1 の原文のユニットは、販売のページの概要だけである。そのため、WI-41 の水準は知識で、箇条は「全体」である。規則の列に写した資料の文は、「水準が知識の規則の資料」の節にある。原文の和訳は、既定では作成しない（WAISO-Auth の決定 64）ので、規則の列に訳文を添えていない。

## 候補から変えた点

- WI-28：候補の内容は、各節の最初の段落に結論を記載することであった。この内容は WASo-JP のルール Ⅲ-4-イ に統合した（README.md「既にある規則との統合」）。行は、STE の 6.4 を根拠に、段落を話題の文で開始する規則にした。
- WI-39：候補の水準は知識で、箇条は「全体」であった。ISO 24495-1 の 3.1 は、平易な言葉（plain language）を定義する。平易な言葉では、表現（wording、structure、design）が明確なので、想定した読み手が次の 3 個を容易にできる。
  - 必要な情報を探し出す
  - 探し出した情報を理解する
  - その情報を使用する

  この定義を含むユニットがあるので、箇条を 3.1 に、水準を無料にした。
- WI-28 と WI-39 の判定者：候補では LH であった。判定者を原則としてエディターにするユーザーの決定（2026-11-29）に従い、L にした。最終の確認は、人間が行える。
- WI-31：候補は 7.1、7.2、7.3 の 3 個の文の内容を有する。文ごとに規則を分割し、WI-31（7.1）、WI-52（7.2）、WI-53（7.3）にした。分割した規則の ID は、[sentences.md](sentences.md) の WI-51 の後に続けた。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WI-24 | ASD-STE100 | 5.2 | 知識 | N | 手順 | なし | Write only one instruction in each sentence unless two or more actions occur at the same time. | なし | L | Docs | 0 | 3 |
| WI-25 | ASD-STE100 | 5.3 | 知識 | N | 手順 | なし | Write instructions in the imperative (command) form. | なし | L | Docs | 0 | 3 |
| WI-26 | ASD-STE100 | 5.4 | 本文 | N | 手順 | なし | When there is a condition that the reader must know about first, start the instruction with a descriptive statement. | なし | L | Docs | 0 | 3 |
| WI-27 | ASD-STE100 | 5.5 | 本文 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | Notes must not give instructions, requirements, or limits. | なし | L | Docs | 0 | 3 |
| WI-28 | ASD-STE100 | 6.4 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | In STE, a paragraph starts with a "topic sentence" which tells the reader about the topic of that paragraph. | なし | L | Docs | 0 | 3 |
| WI-29 | ASD-STE100 | 6.5 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | Make sure that each paragraph has only one topic. | なし | L | Docs | 0 | 3 |
| WI-30 | ASD-STE100 | 6.6 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-paragraph | Make sure that no paragraph has more than six sentences. | {"kinds": ["sentences"], "max": {"sentences": 6}} | P | Docs | 0 | 3 |
| WI-31 | ASD-STE100 | 7.1 | 知識 | N | 手順、記述 | なし | Use an applicable word (for example, "warning" or "caution") to identify the level of risk. | なし | L | Docs | 1 | なし |
| WI-52 | ASD-STE100 | 7.2 | 知識 | N | 手順、記述 | なし | Start a safety instruction with a clear and accurate command or condition. | なし | L | Docs | 1 | なし |
| WI-53 | ASD-STE100 | 7.3 | 知識 | N | 手順、記述 | なし | Give an explanation to show the risk or possible result. | なし | L | Docs | 1 | なし |
| WI-39 | ISO 24495-1 | 3.1 | 無料 | F | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | communication in which wording, structure and design are so clear that intended readers (3.2) can easily - find what they need, - understand what they find, and - use that information | なし | L | Docs | 1 | なし |
| WI-41 | IEC/IEEE 82079-1 | 全体 | 知識 | F | 記述 | なし | IEC/IEEE 82079-1:2019 is jointly developed and published by IEC, IEEE, and ISO and provides general principles and detailed requirements for the design and formulation of all types of instructions for use that will be necessary or helpful for users of products of all kinds, ranging from a tin of paint to large or highly complex products, such as large industrial machinery, turnkey based plants or buildings. | なし | L | Docs | 1 | なし |

範囲が S の規則のテストは、[documentation/checks.md](../../../waiso-auth/documentation/checks.md)「検査の一覧」にある。WI-39 は、次の条件を判定する。範囲の節が記載する読み手は、範囲の節が記載する目的のための情報を、ドキュメントの中で探し出し、理解し、使用できる。WI-41 は、取扱説明書が、安全の情報を、その情報が関係する手順より前に置くかを判定する。

## 判定者、重大、件数の理由

判定者が L の規則は、エディターが成果物のファイルの文字を参照して判定できる規則である。最終の確認は、人間が行える。このファイルに、判定者が H の規則はない。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WI-24 | 段の文が述べる指示の数は、文を参照すれば判定できる。 | 読み手は、二つの指示を記載した段の指示も、二つとも実行できる。 | 3 件以上の違反は、段を分割する手順の誤りと見る。 |
| WI-25 | 文が動作を命じる形かは、文末を参照すれば判定できる。 | 命じる形でない段も、動作は読み手に伝わる。 | 同上。 |
| WI-26 | 条件の位置は、段の文を参照すれば判定できる。 | 条件が後ろにあっても、条件は読み手に伝わる。 | 3 件以上の違反は、段の文の書き方の誤りと見る。 |
| WI-27 | 注記の文が指示か情報かは、文を参照すれば判定できる。 | 注記の指示も、読み手は注記を参照すれば知れる。 | 3 件以上の違反は、指示と注記を分割する手順の誤りと見る。 |
| WI-28 | 段落の最初の文が話題を述べるかは、段落を参照すれば判定できる。 | 話題の文がなくても、段落の情報は失われない。 | 3 件以上の違反は、段落の書き方の癖と見る。 |
| WI-29 | 段落の話題の数は、段落を参照すれば判定できる。 | 二つの話題を述べた段落も、情報は失われない。 | 同上。 |
| WI-30 | テスト docs-paragraph が段落の文を計数する。 | 長い段落は読みにくいが、情報は失われない。 | 3 件以上の違反は、段落を分割する手順の誤りと見る。 |
| WI-31 | 安全の指示が危険の程度を表す語で開始するかは、指示の文を参照すれば判定できる。 | 危険の程度が伝わらないと、読み手が危険を避けられない。 | 1 件で重大なので、件数は要らない。 |
| WI-52 | 安全の指示が命令か条件で開始するかは、指示の文を参照すれば判定できる。 | 命令か条件が明確でないと、読み手が事故を防ぐ動作を知れない。 | 同上。 |
| WI-53 | 危険と、起こり得る結果の説明があるかは、指示の文を参照すれば判定できる。 | 結果が伝わらないと、読み手が危険の大きさを知れず、注意が足りなくなる。 | 同上。 |
| WI-39 | 情報を探し出し、理解し、使用できるかは、範囲の節の読み手と目的に照らして、本文を参照すれば判定できる。 | 読み手が情報を使用できないドキュメントは、意図した結果の一つ目を損なう。 | ドキュメントの全体を判定するので、違反は 1 件までである。 |
| WI-41 | 安全の情報と手順の位置は、見出しと本文を参照すれば判定できる。 | 安全の情報が手順の後にあると、読み手は危険を知る前に作業を開始する。 | 1 件で重大なので、件数は要らない。 |

## パラメーターの値と根拠

WI-30 の 6 は、STE の 6.6 が、段落の文を 6 個までとすることによる。パラメーターの形は、[sentences.md](sentences.md)「パラメーターの値と根拠」の形と同じである（仮説）。

## 水準が知識の規則の資料

WI-41 では、規則の列に、次の資料の文を写した。資料は、規格の発行元の販売のページの概要で、箇条の本文を含まない。規則が判定する事柄は、表の後の段落と、判定者の理由の節で決定した。

| ID | 資料 | 写した文の箇所 |
|---|---|---|
| WI-41 | docs/sources/standards/documentation/information-for-users/iec-ieee-2019-82079-1-information-for-use-catalog.md | 概要の第 1 文 |

## 要求の内容と本文で確認する点

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WI-39 | ISO 24495-1 4、5.4 | 四つの原則と、読み手による評価の方法。人間が最終の確認をするときの観点に使用できるか |
| WI-41 | IEC/IEEE 82079-1 | 安全の情報を置く位置の要求と、その箇条の番号。規則の列に写す要求の文 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WI-31 から WI-52 と WI-53 を分割した。WI-28 と WI-39 の判定者を L にした。水準が知識の規則の資料の節を追加した |
