# xcaf_writer の説明書

## 範囲

xcaf_writer は、アドオン FreeCAD-WAISO のうち、FreeCAD の外の Python で動く部分である。xcaf_writer は、交換のファイルから、OCCT の文書（XCAF のドキュメント）を組む。そして、STEP の AP242 のファイルを書く。最後に、書いたファイルのテキストを直し、保存したビューと PMI の検証用のプロパティーの実体を足す。

交換のファイルは、FreeCAD の中のアドオン（freecad_waiso/export/payload.py）が書く JSON のファイルと、立体ごとの BREP のファイルである。

## 略語

このファイルで使う略語の元の用語は、次のとおりである。

- OCCT：Open CASCADE Technology
- XCAF：Extended Common Application Framework（OCCT の、形状と属性を持つドキュメント）
- STEP：ISO 10303（Standard for the Exchange of Product model data）。AP242 は、その応用規格 242（ISO 10303-242）である
- PMI：製品と製造の情報（Product and Manufacturing Information）
- GVP：検証用のプロパティー（Geometric Validation Properties）
- CAx-IF：CAx Implementor Forum（STEP の実装の推奨手順を出す団体）
- JSON：JavaScript Object Notation
- BREP：境界表現（Boundary Representation）。OCCT の形状のファイル

## ファイルの一覧

| 名前 | 中身 |
|---|---|
| `__main__.py` | 最初に動くモジュール。`python -m xcaf_writer <交換のファイル> <出力の STEP>` |
| payload.py | 交換のファイルを読む |
| document.py | XCAF のドキュメントと、立体と部分形状のラベル |
| dimtol.py | 寸法、幾何公差、データムの XCAF のオブジェクト |
| presentation.py | 表示の PMI $a(p)$ の平面と引出線 |
| views.py | 保存したビューの XCAFView_Object と、part21_patch.py に渡すビューの値 |
| gvp.py | 立体のラベルの GVP の属性 |
| step_file.py | STEPCAFControl_Writer で書き、書いたファイルの実体を数える |
| model_fixes.py | OCCT 7.8.1 が作る STEP のモデルの誤りを、書く前に直す |
| part21_text.py | ISO 10303-21 のテキストの DATA 節を、実体の記録に分け、また書き戻す |
| part21_patch.py | 書いた後の STEP のファイルの属性を直し、保存したビューの実体を足す |
| pmi_validation.py | 書いた後の STEP のファイルに、PMI の検証用のプロパティーの実体を足す |

## 分け方

STEP を書く段ごとに、ファイルを分ける。段とファイルの対応は、次のとおりである。

| 段 | ファイル |
|---|---|
| 交換のファイルを読む | payload.py |
| ドキュメントと立体のラベルを作る | document.py |
| PMI を足す | dimtol.py |
| 表示の PMI を付ける | presentation.py |
| ビューを足す | views.py |
| GVP を付ける | gvp.py |
| STEP を書く | step_file.py、model_fixes.py |
| 書いた STEP のファイルを直し、保存したビューと PMI の検証用のプロパティーを足す | part21_text.py、part21_patch.py、pmi_validation.py |

## 書いた後のファイルを直す段

最後の段は、STEPCAFControl_Writer の後で、ファイルのテキストを書き換える。理由は 2 個ある。1 個目は、OCCT 7.8.1 が、保存したビューと PMI の検証用のプロパティーを STEP に書かないことである。2 個目は、OCCT 7.8.1 が書く誤りのうち 2 件を、書く前のモデルで直せないことである。Python で作った実体を StepData_StepModel に足すと、cadquery-ocp 7.8.1 は異常終了する。part21_patch.py の関数は、属性を直す関数と、実体を足す関数に分かれる。

| 関数 | すること |
|---|---|
| fix_runout_zones | 属性 orientation のない RUNOUT_ZONE_DEFINITION を、振れ公差では直し、ほかの幾何公差では消す |
| fix_tolerance_mappings | 1 個の型にまとまる幾何公差の複合の実体を、内部の写像にする |
| add_saved_views | ビューごとに、CAx-IF が出した PMI の推奨手順（版 4.1）の 9.4 節が定める実体を足す |
| add_pmi_validation_properties（pmi_validation.py） | 部品と幾何公差に、推奨手順の 10 章が定める PMI の検証用のプロパティーを足す |

足す実体は、[../README.md](../README.md) の「保存したビューの実体」と「PMI の検証用のプロパティー」の節にある。直す誤りと直し方は、同じファイルの「アドオンが直す OCCT 7.8.1 の誤り」の節にある。

## 動かす環境

runner.py は、次のコマンドで xcaf_writer を動かす。カレントディレクトリーは、アドオンのルートである。

```
uv run --no-project --python 3.12 --with cadquery-ocp==7.8.1.1.post1 python -m xcaf_writer payload.json out.step
```

| 項目 | 値 | 理由 |
|---|---|---|
| cadquery-ocp | 7.8.1.1.post1 | FreeCAD 1.1.4 と同じ OCCT 7.8.1 のバインディングである |
| Python | 3.12 | cadquery-ocp 7.8.1.1.post1 は CPython 3.10〜3.13 の wheel を持つ |
| `--no-project` | | 上のディレクトリーにある pyproject.toml を、uv に読ませない |

## 結果の JSON

標準出力の最後の行に、次のキーの JSON を書く。OCCT は、その前の行に変換の統計を書く。

| キー | 値 |
|---|---|
| step | 書いた STEP のパス |
| xcaf | XCAF に足した立体、寸法、幾何公差、データム、ビュー、GVP の数 |
| fixes | model_fixes.py が直した実体の数 |
| patches | part21_patch.py が直した実体の数（runout_zones、internal_mappings）と、足したビューの数（saved_views）と、PMI の検証用のプロパティーを付けた部品と幾何公差の数（pmi_validation） |
| file | 書いた STEP の FILE_SCHEMA と、実体の型ごとの数 |

## 参照するドキュメント

- [../README.md](../README.md)：アドオンの説明書。足す実体と、直す誤りの一覧がある
- [docs/waiso-auth/cad/addon.md](../../../docs/waiso-auth/cad/addon.md)：$W_{242}$ の式
- CAx-IF の PMI の推奨手順（版 4.1）：docs/sources/standards/mechanical/product-data/caxif-2024-pmi-v41-ap242.txt

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。XCAF のドキュメントを組み、STEP を書く段を書いた |
| 2026-11-24 | 書いた後のファイルを直す段（part21_text.py、part21_patch.py）を足した |
| 2026-11-24 | PMI の検証用のプロパティーを足す段（pmi_validation.py）を足した |
