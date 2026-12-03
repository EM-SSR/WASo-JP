"""共通の形式 F_ω の読み取り。F_test は JUnit XML、F_coverage は LCOV、ほかは SARIF 2.1.0 である。

判定 judge_ω はこのモジュールの戻り値だけを読む。言語ごとの違いは、adapters の conv が共通の形式に変える段階で消える。
"""
import json
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlparse

from waiso_auth.checks import MissingData

# LCOV の集計の記録。MCF と MCH は、lcov 2.2 から足された MC/DC の条件の数と、独立の影響を示した条件の数である
COUNTERS = ("LF", "LH", "BRF", "BRH", "MCF", "MCH")


@dataclass
class Case:
    classname: str
    name: str
    failed: bool
    message: str = ""


@dataclass
class Result:
    tool: str
    rule: str
    level: str
    file: str
    line: int
    message: str
    properties: dict = field(default_factory=dict)
    cwe: set = field(default_factory=set)


def junit(path):
    """試験ごとの Case。failure か error の子を持つ testcase が失敗である。"""
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        raise MissingData(f"JUnit XML を読めない：{e}")
    out = []
    for case in root.iter("testcase"):
        bad = case.find("failure") if case.find("failure") is not None else case.find("error")
        text = "" if bad is None else (bad.get("message") or (bad.text or "").strip()[:200])
        out.append(Case(case.get("classname", ""), case.get("name", ""), bad is not None, text))
    return out


def is_junit(path):
    try:
        return ET.parse(path).getroot().tag in ("testsuites", "testsuite")
    except (ET.ParseError, OSError):
        return False


def lcov(path):
    """ソースファイル（SF の値のまま）→ 集計の記録。記録のない集計は 0 にする。"""
    out, current = {}, None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        key, _, value = line.partition(":")
        if key == "SF":
            current = out.setdefault(value.strip(), dict.fromkeys(COUNTERS, 0))
        elif key in COUNTERS and current is not None:
            current[key] += int(value)
        elif key == "end_of_record":
            current = None
    if not out:
        raise MissingData("LCOV に SF の記録がない。")
    return out


def _uri_path(uri):
    parsed = urlparse(uri)
    if parsed.scheme == "file":
        # file:///D:/x/y.py は /D:/x/y.py になるので、Windows のドライブ名の前のスラッシュを外す
        p = unquote(parsed.path)
        return p[1:] if len(p) > 2 and p[2] == ":" else p
    return unquote(uri)


def sarif(path):
    """SARIF の全ての run の result。taxa の CWE の番号は、文字列の集合で持つ。"""
    try:
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise MissingData(f"SARIF を読めない：{e}")
    out = []
    for run in doc.get("runs", []):
        tool = run.get("tool", {}).get("driver", {}).get("name", "")
        for r in run.get("results", []):
            loc = (r.get("locations") or [{}])[0].get("physicalLocation", {})
            cwe = {t.get("id", "") for t in r.get("taxa", []) if t.get("toolComponent", {}).get("name", "").upper() == "CWE"}
            out.append(Result(tool, r.get("ruleId", ""), r.get("level", "warning"),
                              _uri_path(loc.get("artifactLocation", {}).get("uri", "")),
                              int(loc.get("region", {}).get("startLine", 0)),
                              r.get("message", {}).get("text", ""), r.get("properties", {}), cwe))
    return out


def write_sarif(path, tool, results):
    """results：dict(rule, level, file, line, message, properties) の列。adapters の conv が使う。"""
    doc = {"version": "2.1.0", "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
           "runs": [{"tool": {"driver": {"name": tool}}, "results": [
               {"ruleId": r["rule"], "level": r.get("level", "warning"), "message": {"text": r["message"]},
                "properties": r.get("properties", {}),
                "locations": [{"physicalLocation": {"artifactLocation": {"uri": Path(r["file"]).as_posix()},
                                                    "region": {"startLine": max(int(r.get("line", 1)), 1)}}}]}
               for r in results]}]}
    Path(path).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    return Path(path)


def write_junit(path, suite, cases):
    """cases：Case の列。試験の結果を JUnit XML で書かないツール（cabal、lake）の conv が使う。"""
    root = ET.Element("testsuite", name=suite, tests=str(len(cases)), failures=str(sum(c.failed for c in cases)))
    for c in cases:
        node = ET.SubElement(root, "testcase", classname=c.classname, name=c.name)
        if c.failed:
            ET.SubElement(node, "failure", message=c.message[:200]).text = c.message
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
    return Path(path)
