"""強いルールの検査 F_S(x)。式は docs/society/formalization.md の「強いルールの検査」にある。

指摘は lint（tools/check/lint.py）、data/prohibited.tsv の lex の語、rarity の珍しい語の 3 種類である。
珍しい語は統計による判定なので、ライターはジャッジに反論できる（rebuttable が true）。
"""
import csv
import json
import re
import subprocess
import sys
import tempfile
import threading
from functools import cache
from pathlib import Path

from society import rarity

HARNESS = Path(__file__).resolve().parents[1]
ROOT = HARNESS.parents[1]
LINT = ROOT / "tools" / "check" / "lint.py"
PROHIBITED = HARNESS / "data" / "prohibited.tsv"
LINT_LOCK = threading.Lock()


def check(text: str) -> list[dict]:
    findings = lint(text) + prohibited(text) + rare(text)
    return sorted(findings, key=lambda f: f["line"])


def usage_words() -> list[dict]:
    """用法で意味が変わる語。弱いルールのエディターに渡す。"""
    return [dict(row) for row in rows() if row["mode"] == "usage"]


@cache
def rows():
    with PROHIBITED.open(encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f, delimiter="\t"))


def finding(rule, quote, line, check, message, rebuttable=False):
    return {"rule": rule, "quote": quote, "line": line, "check": check,
            "message": message, "rebuttable": rebuttable}


def lint(text, chat=False):
    """chat が真のとき、人間に向けたチャットの文の設定（言い換えと二重敬語の辞書）で走らせる。"""
    # 同時に動く npx はパッケージの取得で競合し、出力なしで終わることがある。
    # サーバーの中では 1 本ずつ呼び、失敗したら 2 回までやり直す。
    with LINT_LOCK, tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "text.md"
        path.write_text(text, encoding="utf-8")
        for _ in range(3):
            proc = subprocess.run([sys.executable, str(LINT), "--json", *(["--chat"] if chat else []), str(path)], cwd=ROOT,
                                  capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
            # lint.py は指摘があると終了コード 1 を返す。実行の失敗も 1 なので、出力の有無で見分ける。
            if proc.returncode in (0, 1) and proc.stdout.strip():
                break
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        raise RuntimeError(f"lint.py の実行に失敗した：{proc.stderr.strip()}")
    return [joyo(f) if f["check"] == "joyo-kanji" else
            finding(f["rule"], f["quote"], f["line"], f["check"], f["message"])
            for f in json.loads(proc.stdout)]


def joyo(f):
    """常用漢字表の外の漢字。固有名詞は表の適用の外にある（公用文 Ⅰ-1 の解説）ので、反論できる。

    引用は、行の全体ではなく、表の外の漢字 1 字にする。keep の語がその字を含めば残せる。
    """
    m = re.search(r"「(.)」", f["message"])
    return finding(f["rule"], m.group(1) if m else f["quote"], f["line"], f["check"],
                   f["message"] + "固有名詞なら、keep に入れるかジャッジに反論する", rebuttable=True)


def prohibited(text):
    body = rarity.prose(text)
    taken = bytearray(len(text))
    # 書名は『』で囲んで、そのまま書く。『』の中は禁止の語の検査から外す。
    for m in re.finditer(r"『[^』\n]*』", body):
        taken[m.start():m.end()] = b"\x01" * (m.end() - m.start())
    # mode が allow の語（「見直し」「取り決め」など）は、禁止の語を含んでも正しい語なので、先に除く
    for row in (r for r in rows() if r["mode"] == "allow"):
        for m in re.finditer(re.escape(row["word"]), body):
            taken[m.start():m.end()] = b"\x01" * (m.end() - m.start())
    findings = []
    # 長い語から当て、「置き場所」の中の「置き場」を重ねて数えるのを防ぐ
    for row in sorted((r for r in rows() if r["mode"] == "lex"), key=lambda r: -len(r["word"])):
        for m in re.finditer(re.escape(row["word"]), body):
            if any(taken[m.start():m.end()]):
                continue
            taken[m.start():m.end()] = b"\x01" * (m.end() - m.start())
            findings.append(finding(row["rule"], m.group(0), text.count("\n", 0, m.start()) + 1,
                                    "prohibited", f"禁止の語「{m.group(0)}」がある。{row['note']}"))
    return findings


def rare(text):
    theta = rarity.theta()
    return [finding("珍しい語", quote, line, "rarity",
                    f"珍しい語である（s = {s:.2f}、θ = {theta:.2f}）。読み手に通じる語に替えるか、ジャッジに反論する",
                    rebuttable=True)
            for quote, s, line in rarity.rare_words(text, with_line=True)]
