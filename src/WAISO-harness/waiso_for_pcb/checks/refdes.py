"""参照指定の検査（IEC 81346-1、81346-2、決定 3）。

KiCad のネットリスト（.net）から参照指定を読み、次の二つを確かめる。
- 参照指定が、クラスのコード（英大文字 1〜2 字）と番号の形で、コードが classes の一覧にある。
- 参照指定が、回路図の中で一意である。
classes は規則のパラメーターで渡す。81346-2 のコード表は、本文を買うまで知識の水準である。
"""
import re
from collections import Counter
from pathlib import Path

from waiso_auth.checks import finding

REF = re.compile(r"^-?(?P<code>[A-Z]{1,2})(?P<number>\d+)$")


def refs(netlist_text):
    return re.findall(r'\(comp\s+\(ref\s+"?([^")\s]+)"?\)', netlist_text)


def check(path, params):
    classes = set(params.get("classes", []))
    found = refs(Path(path).read_text(encoding="utf-8"))
    out = [finding("refdes", path, f"参照指定 {r} が {n} 回ある。", r, "duplicate")
           for r, n in Counter(found).items() if n > 1]
    for r in sorted(set(found)):
        if r.startswith("#"):
            continue
        m = REF.match(r)
        if not m:
            out.append(finding("refdes", path, f"参照指定 {r} が、クラスのコードと番号の形でない。", r, "format"))
        elif classes and m["code"] not in classes:
            out.append(finding("refdes", path, f"参照指定 {r} のコード {m['code']} が、クラスの一覧にない。", r, "class"))
    return out
