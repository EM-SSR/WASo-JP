# software

Software のアダプターを試す、5 言語の小さなプロジェクトである。試験は、プロジェクトを一時のディレクトリーに写してから、`python -m waiso_for_software.adapters` で共通の形式のファイルを作る。

| ディレクトリー | 言語 | 試験で見る値 |
|---|---|---|
| python | Python | 命令 5/6、分岐 1/2 の網羅。重要度の分類の記録（components.qmd） |
| c | C（CMake、CTest） | 命令 4/5、分岐 2/6、MC/DC の条件 2/6 |
| rust | Rust | 試験 1 件の失敗、clippy の needless_return、Kani のハーネスの失敗（加算のオーバーフロー） |
| haskell | Haskell（cabal） | 式 10/11、真偽の方向 2/4 |
| haskell-liquid | Haskell と LiquidHaskell | 篩型を満たさない関数 decr の違反 |
| lean | Lean 4（lake） | sorry を使う定理 add_comm' の違反。標準の公理だけを使う定理 em' は合格 |
