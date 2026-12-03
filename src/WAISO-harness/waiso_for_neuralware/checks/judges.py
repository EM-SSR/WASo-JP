"""LLM を判定者にした評価の記録の検査（決定 43、neuralware/artifact-checks.md）。

nw-judge-swap と nw-judge-reference は評価の記録（JSON）そのものを、nw-judge-consistency は記録を results.ID.records に
挙げた qmd を審査する（Q^∅ の規則）。
"""
from waiso_auth.checks import finding
from waiso_for_neuralware import records

KEYS = ("judge", "evaluated", "items", "judgments")
SWAP = {"first": "second", "second": "first", "tie": "tie"}


def _pairs(doc):
    return {(j["item"], j["first"], j["second"]): j for j in doc["judgments"]}


def _llm_record(file):
    """LLM を判定者にした記録か。キー judgments を持たない記録は、LLM が判定していないので、対比較の判定が 0 件である。"""
    doc = records.load(file)
    return records.load(file, *KEYS) if "judgments" in doc else None


def swap(file, params):
    if (doc := _llm_record(file)) is None:
        return []
    pairs = _pairs(doc)
    return [dict(finding("nw-judge-swap", file, f"設問 {i} で、{y} を先にした判定がない", f"{i}：{x}、{y}", "missing-swap"),
                 value="") for i, x, y in pairs if (i, y, x) not in pairs]


def reference(file, params):
    if (doc := _llm_record(file)) is None:
        return []
    answered = {it["id"] for it in doc["items"] if it.get("answer") not in (None, "")}
    return [dict(finding("nw-judge-reference", file, f"設問 {j['item']} の判定に参照の解答がない",
                         f"{j['item']}：{j['first']}、{j['second']}", "missing-reference"), value="")
            for j in doc["judgments"] if j["item"] in answered and not j.get("reference")]


def consistency(file, params):
    """n_inc：両方の順の判定がある順序のない組のうち、w(i, x, x') ≠ w̄(w(i, x', x)) の組の数。"""
    doc = records.first(params, *KEYS)
    pairs = _pairs(doc)
    # 順序のない組 {x, x'} を 1 回だけ数えるため、答えの名前の小さい方を先にした組だけを見る
    both = [(i, x, y) for i, x, y in pairs if (i, y, x) in pairs and str(x) < str(y)]
    inconsistent = sum(pairs[(i, x, y)]["winner"] != SWAP[pairs[(i, y, x)]["winner"]] for i, x, y in both)
    return [dict(finding("nw-judge-consistency", file, f"両方の順の判定がある {len(both)} 組のうち、2 回の判定が一致しない組は "
                         f"{inconsistent} 件", records.where(file, params), "inconsistent"), value=str(inconsistent))]
