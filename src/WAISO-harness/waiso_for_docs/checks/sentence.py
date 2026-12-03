"""文と段落の量の検査 docs-sentence、docs-paragraph（checks.md「文の量」「しきい値」）。

文の言語は lid.176 で決める。lid(s) = en の文が英文で、ほかの文が和文である。
"""
import re

from waiso_auth.checks import finding
from waiso_for_docs import items, prose, runner

DEFAULTS = {"length-ja": 100, "comma": 3, "kanji-run": 6, "noun-run": 3, "length-en-step": 20, "length-en": 25,
            "semicolon": 0, "sentences": 6}
KANJI = re.compile(r"[一-鿿々〆ヵヶ]+")
# STE の 8.5〜8.7：数とその単位、連字符でつないだ語、略語は、それぞれ 1 語に数える
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’./-]*")
NAMES = {"length-ja": "文字", "comma": "読点", "kanji-run": "続く漢字", "noun-run": "続く名詞",
         "length-en": "語", "length-en-step": "語", "semicolon": "セミコロン"}


def limit(params, key):
    return int(params.get(key, DEFAULTS[key]))


def collect(file):
    """(行の番号, 文, 手順の段か) の列。"""
    step = items.doc_type(file) == "手順"
    return [(b["line"], s, step and b["kind"] == "list_item" and b["ordered"])
            for b in prose.prose(file) for s in prose.sentences(b)]


def measures(file):
    """文ごとの (行の番号, 文, 量の辞書, 英文か, 手順の段か)。"""
    rows = collect(file)
    langs = runner.languages([s for _, s, _ in rows])
    ja = [s for (_, s, _), lang in zip(rows, langs) if lang != "en"]
    runs = iter(runner.nouns(ja))
    out = []
    for (line, s, step), lang in zip(rows, langs):
        values = {"semicolon": s.count(";") + s.count("；")}
        if lang == "en":
            values["length-en"] = len(WORD.findall(s))
        else:
            values.update({"length-ja": len(s), "comma": s.count("、"),
                           "kanji-run": max((len(m) for m in KANJI.findall(s)), default=0), "noun-run": next(runs)})
        out.append((line, s, values, lang == "en", step))
    return out


def check_sentence(file, params):
    out = []
    for line, s, values, english, step in measures(file):
        for kind, value in values.items():
            # 手順の段の英文の語数は、kind を length-en-step にする（STE の 5.1。ほかの英文は 6.3 の length-en）
            kind = "length-en-step" if kind == "length-en" and step else kind
            bound = limit(params, kind)
            if value > bound:
                out.append(dict(finding("docs-sentence", file, f"{NAMES[kind]}の数 {value} が {bound} を超える：{s[:40]}",
                                        f"{file}:{line}", kind), value=str(value)))
    return out


def check_paragraph(file, params):
    bound = limit(params, "sentences")
    return [dict(finding("docs-paragraph", file, f"段落の文の数 {n} が {bound} を超える", f"{file}:{b['line']}",
                         "sentences"), value=str(n))
            for b in prose.paragraphs(file) if (n := len(prose.sentences(b))) > bound]
