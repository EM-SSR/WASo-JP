"""数式の MathML のファイルを lxml で調べる（checks.md「math-mathml」）。

使い方：python mathml.py ファイル [スキーマ]。スキーマを与えないときは、schema の値を null にする。
返す値：{"well_formed", "namespace", "schema", "merror"}。
"""
import json
import sys

from lxml import etree

MATHML_NS = "http://www.w3.org/1998/Math/MathML"


def main(path, schema_path=None):
    try:
        tree = etree.parse(path)
    except etree.XMLSyntaxError as err:
        return {"well_formed": False, "error": str(err), "namespace": None, "schema": None, "merror": 0}
    root = tree.getroot()
    schema = None
    if schema_path:
        relaxng = etree.RelaxNG(etree.parse(schema_path))
        schema = {"valid": relaxng.validate(tree), "error": str(relaxng.error_log.last_error or "")}
    return {"well_formed": True, "namespace": etree.QName(root).namespace, "schema": schema,
            "merror": len(root.findall(f".//{{{MATHML_NS}}}merror"))}


if __name__ == "__main__":
    print(json.dumps(main(*sys.argv[1:3])))
