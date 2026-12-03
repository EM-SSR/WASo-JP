"""強い規則の指摘の集合 V̂_Q(r) を作る。"""
from collections import Counter

from organize import lang_js, lang_python, tree

LANGS = {".py": lang_python.check, ".js": lang_js.check, ".mjs": lang_js.check}


def file_findings(root, path):
    """1 ファイルの F-1 とコードの検査。フックが書いたファイルに使う。"""
    checker = LANGS.get(path.suffix)
    if path.suffix != ".md" and checker is None:
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    if path.suffix == ".md":
        return tree.check_markdown(root, path, text)
    return checker(tree.rel(root, path), text)


def scan(root):
    root = tree.resolve(root)
    out = []
    for d, kids in tree.walk(root):
        out += tree.check_dir(root, d, kids)
        for k in kids:
            if k.is_file():
                out += file_findings(root, k)
    return {"root": str(root), "findings": out, "counts": dict(Counter(f["rule"] for f in out))}


def text(result, limit=200):
    lines = [f"{result['root']} の指摘：{len(result['findings'])} 件"]
    lines += [f"- {k}：{v} 件" for k, v in sorted(result["counts"].items())]
    for f in result["findings"][:limit]:
        where = f["path"] + (f":{f['line']}" if f["line"] else "")
        lines.append(f"[{f['rule']}] {where} {f['message']}")
    if len(result["findings"]) > limit:
        lines.append(f"（ほか {len(result['findings']) - limit} 件。管理 GUI の「構造」で全てを読める）")
    return "\n".join(lines)
