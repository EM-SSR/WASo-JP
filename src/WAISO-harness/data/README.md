# data

WAISO が読む表である。式は docs/waiso/formalization.md にある。

| ファイル | 中身 |
|---|---|
| standards.tsv | 規格 $s$ の一覧。版は IEC、ISO、IPC の最新版で、2026-11-21 に発行元のカタログで確かめた |
| tools.json | 外部のツールを探すディレクトリー roots。環境変数と PATH で見付からないとき、この下を探す。端末ごとに書き換える |

standards.tsv の列は次のとおりである。

| 列 | 中身 |
|---|---|
| id | 規格の番号 |
| title | 発行元のカタログか、原文の表紙にある題名 |
| group | 群。document はドキュメントと工程、electrotechnical は電気技術のドキュメント、pcb はプリント基板と組立て |
| edition | 版 |
| publisher | 発行元 |
| jis、jis_relation | 対応する JIS と、一致の程度（IDT、MOD、古い版） |
| sources | 無料で入手した原文のディレクトリー。docs/sources/standards/ からの相対パス。規格の番号がほかの規格のファイル名にも含まれるときは、ファイル名の glob の形まで書く（CAD の規格の行） |

IPC-7352 は要件の 20 本の外にあるが、ランドパターンの基準にする（docs/waiso/decisions.md の決定 2）ので、表に入れた。JIS C 0617、C 1082、C 0452 は、IEC の行の jis の列に置いた。
