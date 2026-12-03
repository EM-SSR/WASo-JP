# モデルの重み

society/rarity.py は、語の珍しさを KenLM の言語モデルで求める。重みは kenlm/ に置く。出典は [mrorii/kenlm](https://huggingface.co/mrorii/kenlm) の wikipedia/ で、日本語版 Wikipedia で学習した 5-gram のモデルと、その前に文を区切る SentencePiece のモデルである。

| ファイル | 大きさ（バイト） | 中身 |
|---|---:|---|
| ja.arpa.bin | 2,988,523,030 | KenLM の 5-gram のモデル（KenLM のバイナリー形式） |
| ja.sp.model | 982,338 | SentencePiece のモデル |
| ja.sp.vocab | 780,322 | SentencePiece のピースの一覧 |

## 取り方

リポジトリーのルートで次のコマンドを実行する。ja.arpa.bin は約 3 GB ある。取った後、各ファイルの大きさが上の表と同じかを確かめる。

```
mkdir -p src/WASo-JP-harness/models/kenlm
cd src/WASo-JP-harness/models/kenlm
curl -L -O https://huggingface.co/mrorii/kenlm/resolve/main/wikipedia/ja.arpa.bin
curl -L -O https://huggingface.co/mrorii/kenlm/resolve/main/wikipedia/ja.sp.model
curl -L -O https://huggingface.co/mrorii/kenlm/resolve/main/wikipedia/ja.sp.vocab
```

kenlm/ はリポジトリーのルートの .gitignore に入れてある。重みは各自の環境で上のコマンドで取る。

重みを取り替えたら、src/WASo-JP-harness で `python -m society.rarity calibrate` を実行し、data/rarity.json のしきい値 θ を求め直す。
