"""sw-test：JUnit XML の試験のうち、failure か error の要素を持つものを 1 件ずつ挙げる。"""
from waiso_auth.checks import MissingData, finding
from waiso_for_software.formats import junit


def sw_test(file, params):
    cases = junit(file)
    if not cases:
        raise MissingData("JUnit XML に testcase がない。")
    return [dict(finding("sw-test", file, f"試験が失敗した：{c.message}", f"{c.classname}::{c.name}", "failure"),
                 value="failed") for c in cases if c.failed]
