# 原文の和訳と書き起こし

docs/md-ref には、WASo-JP の元になる二つの資料を日本語の markdown で置いている。W3C COGA（Making Content Usable for People with Cognitive and Learning Disabilities）は英語からの和訳、「公用文作成の考え方」は PDF からの書き起こしである。和訳は翻訳エージェントが分担し、レビューエージェントが「公用文作成の考え方」のルールに照らしてレビューする。

このディレクトリーには、その作業の手順と根拠を置いている。

| ディレクトリー | 内容 |
|---|---|
| [survey](survey/README.md) | 先行研究。長い原文を分割して LLM（大規模言語モデル）で訳すときの入力の提供の方法と、誤りを指摘するレビューについて |
| [standard](standard/README.md) | 和訳の手順 |
| [prompts](prompts/README.md) | 各エージェントへの指示書 |
| [log](log/) | バッチごとの指摘、反論、判定のログ。和訳した資料ごとのサブディレクトリー（W3C-COGA-JP/、glossary/、official-docs/）にある |
