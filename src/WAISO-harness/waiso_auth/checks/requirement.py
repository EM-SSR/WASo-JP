"""要求の文の検査（ISO/IEC/IEEE 29148）。2 段の判定の 1 段目で、候補を広く拾う（決定 6）。

要求の行は「- REQ-ID：文」の形とし、次を確かめる。
- ID が id_pattern に合い、一意である。
- 文が、規定の種類「要求」の文末の形（endings。docs/md-ref/WAISO-JP/forms.md の V）で終わる。
- 弱い語（weak_words）を含む文は、候補として弱いルールのエディターに渡す（kind="candidate"）。
"""
import re
from collections import Counter
from pathlib import Path

from waiso_auth.checks import finding

LINE = re.compile(r"^\s*[-*]\s*(?P<id>[A-Z][A-Z0-9-]*\d)\s*[：:]\s*(?P<text>.+?)\s*$")


def check(path, params):
    pattern = re.compile(params.get("id_pattern", r"REQ-\d+"))
    endings = tuple(params.get("endings", []))
    weak = params.get("weak_words", [])
    reqs = [(n, m) for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1) if (m := LINE.match(line))]
    out = [finding("requirement", path, f"要求 {i} の ID が {c} 回ある。", i, "duplicate")
           for i, c in Counter(m["id"] for _, m in reqs).items() if c > 1]
    for n, m in reqs:
        where = f"{n} 行 {m['id']}"
        if not pattern.fullmatch(m["id"]):
            out.append(finding("requirement", path, f"ID {m['id']} が形に合わない。", where, "id"))
        if endings and not m["text"].rstrip("。").endswith(endings):
            out.append(finding("requirement", path, "文末が、要求の形でない。", where, "ending"))
        out += [finding("requirement", path, f"弱い語「{w}」がある。", where, "candidate")
                for w in weak if w in m["text"]]
    return out
