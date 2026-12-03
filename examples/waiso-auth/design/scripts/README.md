# 音声と画像を作るスクリプト（scripts）

このディレクトリーには、Python のスクリプトを 2 個置く。1 個は通知の音を作り、もう 1 個は画面の画像を作る。画像の形式は、Portable Network Graphics（PNG）である。どちらも、uv の一時的な環境でライブラリーを入れて走らせる。次のライブラリーの版は、Design の検査が使う版（docs/waiso-auth/design/checks.md の「ツール」）にそろえた。

- soundfile
- pyebur128
- Playwright

NumPy の版は固定していない。

| ファイル | 作るファイル | 使うライブラリー |
|---|---|---|
| make_sound.py | sounds/notify.wav | NumPy、soundfile 0.14.0、pyebur128 0.1.1 |
| make_png.py | images/notification-settings.png | Playwright 1.65.2 |

## 走らせ方

examples/waiso-auth/design/ で、次のコマンドを走らせる。

```
uv run --no-project --with numpy --with soundfile==0.14.0 --with pyebur128==0.1.1 python scripts/make_sound.py
uv run --no-project --with playwright==1.65.2 python scripts/make_png.py
```

make_png.py は、Playwright の Chromium を使う。Chromium は、次のコマンドで入れる。

```
uv run --no-project --with playwright==1.65.2 python -m playwright install chromium
```

作り直したファイルの内容が変わると、ファイルの SHA-256（Secure Hash Algorithm 2 の 256 ビット版）の値も変わる。そのため、作り直した後は、評価の報告書（[evr.qmd](../evr.qmd)）の欄 targets の SHA-256 を書き直し、検査し直す。
