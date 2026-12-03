"""spacing と target：画面の文字の間隔（WCAG 2.2 の 1.4.12）とポインターの的の大きさ（2.5.8）。

spacing は、checks.md のスタイルを足す前と後で、内容が切れた要素の集合 O_0、O_1 を比べ、O_1 ∖ O_0 を違反にする。
スタイルシートの検査は、そのスタイルシートを読む画面を検査し、行の file をスタイルシートにする。
"""
from waiso_auth.checks import finding
from waiso_for_design import pages


def _targets(file):
    if file.suffix.lower() == ".css":
        return [(page, file) for page in pages.pages_using(file)]
    return [(file, file)]


def spacing(file, params):
    rows = []
    for page, origin in _targets(file):
        for viewport, result in pages.opened(page):
            before = {c["selector"] for c in result["cut_before"]}
            for c in result["cut_after"]:
                if c["selector"] not in before:
                    where = pages.where(page, viewport, c["selector"])
                    rows.append(dict(finding("spacing", origin, f"{where} の内容が、文字の間隔を広げると切れる", where, "clipped"),
                                     value=f"{c['sw']}、{c['cw']}、{c['sh']}、{c['ch']}"))
            rows += _axe(origin, page, viewport, result, "avoid-inline-spacing", "spacing", "inline-spacing",
                         "の文字の間隔が style 属性で固定されている")
    return rows


def target(file, params):
    rows = []
    for page, origin in _targets(file):
        for viewport, result in pages.opened(page):
            rows += _axe(origin, page, viewport, result, "target-size", "target", "target-size", "の的が 24 CSS px より小さい")
    return rows


def _axe(origin, page, viewport, result, rule, check, kind, text):
    rows = []
    for outcome, _, node in pages.axe_nodes(result, (rule,), ("violations", "incomplete")):
        where = pages.where(page, viewport, " ".join(node["target"]))
        if outcome == "violations":
            rows.append(dict(finding(check, origin, f"{where} {text}", where, kind), value=node.get("html", "")[:120]))
        else:
            key = ((node.get("any") or [{}])[0].get("data") or {}).get("messageKey", "")
            rows.append(dict(finding(check, origin, f"{where} を人が確認する", where, "needs-review"), value=key, z="人の確認"))
    return rows
