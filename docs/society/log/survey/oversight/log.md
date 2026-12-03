# 人間による監視とエージェントの相互監視の調査：作業のログ

docs/society/survey/oversight.md を書いた作業の経緯である。指示は docs/society/prompts/surveyor.md と docs/society/prompts/topics/oversight.md にある。

## 資料の取得と読んだ範囲

arXiv の論文と公開の PDF は curl で取り、PyMuPDF でテキストにした。読んだのは要旨、序論、主張に使った節と表である。要旨は、PubMed の E-utilities と arXiv の API で取った。Anthropic の記事と GitHub のドキュメントは WebFetch で取った。

| 範囲 | 資料 |
|---|---|
| 本文 | Parasuraman ら 2000、Bainbridge 1983、Parasuraman と Manzey 2010、EU AI 法 第14条、Greenblatt ら 2024、Baker ら 2025、Arnav ら 2025、Porter ら 1997、Bowman ら 2022、Irving ら 2018、Khan ら 2024、Saltzer と Schroeder 1975、NTSB 安全勧告 A-94-1〜5、Helmreich ら 1999、Laban ら 2025、Anthropic 2026（WebFetch） |
| 本文の一部 | Park ら 2026、Li ら 2026、Zeng ら 2026、Hua ら 2025、NIST SP 800-53 Rev. 5（AC-3(2)、AC-5、AC-6）、GitHub の保護ブランチ、15 U.S.C. 78j-1 |
| 要旨 | Onnasch ら 2014、Casner ら 2014、Kenton ら 2024、Mathew ら 2024（Motwani ら 2024 も読んだが、2回目のレビューの後にドキュメントから除いた） |
| 二次引用 | Sheridan と Verplank 1978、Sheridan 1992、Parasuraman ら 1993、Skitka ら 1999・2000、Mosier ら 2001、ISO 17100:2015 |

読んだが、ドキュメントに使わなかった資料は次のとおりである。

- Engels ら 2025（Scaling Laws For Scalable Oversight）の要旨。入れ子の監督の成功率は、Elo の差 400 で Debate 51.7 %、Backdoor Code 10.0 % などである。分量の上限のため、ドキュメントから外した。
- Bhatt ら 2025（Ctrl-Z）と Smit ら 2024（Should we be going MAD?）の要旨。監視のコストの節の候補として読んだ。
- Warm ら 2008 の要旨。vigilance の数値は Bainbridge の記述で足りた。

## 本文を取れなかった資料

| 資料 | 試したこと | ドキュメントでの扱い |
|---|---|---|
| ISO/IEC 27002:2022 の 5.3 | iTeh の見本の PDF は 3 章までで、5.3 の本文を含まない | 職務の分離は NIST SP 800-53 の AC-5 で書いた |
| ISO 17100:2015 | ANSI の見本は自動の取得を拒み、ISO の OBP は 403 を返した | Wikipedia の記述を二次引用として書いた |
| Onnasch ら 2014 の本文 | CORE は 403 を返した | PubMed の要旨を使った |
| Sheridan 1992 の本文 | 書籍で、公開の本文がない | Park ら 2026 の §3 の記述を二次引用として書いた |

## 検索した語

- trusted monitoring untrusted monitoring collusion auditing budget
- Sheridan supervisory control plan teach monitor intervene learn
- NTSB 1994 flightcrew-involved major accidents monitoring challenging
- Porter Siy Toman Votta 1997 code inspections team size sessions
- LLM multiple reviewer agents recall token cost code review
- Claude Code sandboxing approval fatigue permission prompts

## 書いたときの判断

- Greenblatt らの場面は 5,000 問で、結果は 1,500 問の応答から模擬している。ドキュメントには両方の数を書いた。
- Laban らの能力の低下は、要旨と図 1 で 15 %、§6.2 の本文で 16 % と書かれている。ドキュメントには、値の一致した 39 % と 112 % を書いた。
- Anthropic 2026 の分類器のモデル名（Sonnet 4.6）は WebFetch の要約に出たが、段ごとのモデルは記事に書かれていない。ドキュメントには書かなかった。
- 初稿は 12,885 字だった。lint は 13 件を出した。「最も」「正しく」「閾」「上」と「々」を言い換え、出典の行を「出典は次のとおりである。」にして、0 件にした。直した後の字数は 12,959 字である。

## レビュー

各回の指摘と対応は r{k}-{category}.json と r{k}-actions.json にある。

| 回 | 基本 | 表記 | 用語 | 文と構成 | 計 | 反論 | 直した件数 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 24 | 16 | 8 | 40 | 88 | 1（認める） | 87 |
| 2 | 12 | 5 | 10 | 16 | 43 | 0 | 43 |
| 3 | 6 | 13 | 3 | 8 | 30 | 0 | 30 |
| 4 | 5 | 4 | 6 | 4 | 19 | 0 | 19 |

- 反論は1件である。各節の終わりの「まとめると」の段落が Ⅲ-4-イ に外れるという指摘に、surveyor.md の決まった形と冒頭の結論を理由に反論し、判定は「認める」だった（r1-rebuttal-1.json）。
- 出典の記録にない主張の指摘の多くは、記録の行を足して直した。書誌の表、Park らの段階の対応、Greenblatt らの Table 6 の列と空欄、Hua らの比較の条件などである。
- 字数は上限の 1.4 万字に近づいた。2回目に Motwani らの文と SWR-Bench の費用の文を、3回目に Greenblatt らのしきい値の段落を除いた。4回目の後の字数は 13,981 字で、lint は 0 件である。
- 4回目でも指摘が残ったので、19 件を直してメインエージェントに渡す。
