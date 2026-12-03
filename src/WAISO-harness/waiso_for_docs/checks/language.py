"""docs-language：地の文の行のうち、lid.176 の言語が language_code と違う行（checks.md「Language Confusion」）。

規則 WI-36 の判定者は L である。この検査の行は候補で、エディターが判定する。
"""
from waiso_auth import thresholds
from waiso_auth.checks import MissingData, finding
from waiso_for_docs import prose, runner


def check(file, params):
    code = str(thresholds.header(file).get("language_code") or "")
    if not code:
        raise MissingData("YAML の欄 language_code がない。")
    want = code.split("-")[0].lower()
    rows = prose.lines(file)
    langs = runner.languages([text for _, text in rows])
    return [dict(finding("docs-language", file, f"行の言語 {lang} が {want} と違う：{text[:40]}", f"{file}:{line}",
                         "line"), value=lang)
            for (line, text), lang in zip(rows, langs) if lang != want]
