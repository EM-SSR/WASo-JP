"""成果物の型 type(δ) と分野 d(δ)。式は docs/waiso-auth/formalization/tree.md「成果物の型と、当てる規則」に従う。

型は拡張子で決め、qmd では YAML のヘッダーの type の値で決める。拡張子と型の対応は、プロファイルが register() で足す。
qmd の分野は、YAML のヘッダーの domain の値で決める。ドキュメントの型は全ての分野の型なので、型からは分野が決まらない。
"""
import re
from collections.abc import Callable, Iterable
from pathlib import Path

_by_suffix: dict[str, list] = {}
_domain_of_type: dict[str, str] = {}
_parents: dict[str, str] = {}


class Detector:
    """中身で型を決める関数と、関数が返しうる型の集合 types_of_domain の組。"""

    def __init__(self, fn: Callable, types: Iterable[str]):
        self.fn = fn
        self.types_of_domain = frozenset(types)

    def __call__(self, path):
        return self.fn(path)


def register(suffixes, domain):
    """suffixes：拡張子（小文字、ドット付き）→ 型の集合か、パスから型の集合を返す関数。domain：PCB、CAD などの分野。

    中身で型が決まるファイル（STEP、JSON）は、関数を渡し、関数が返しうる型を types_of_domain に並べる。
    同じ拡張子には、中身で型を決める関数だけを複数のプロファイルが並べられる（.json は Design のトークンと
    Neuralware の評価の記録）。関数が返す型は互いに素なので、分野の型は互いに素のままである。
    """
    for suffix, rule in suffixes.items():
        held = _by_suffix.setdefault(suffix, [])
        if (held and not callable(rule)) or any(not callable(r) for r in held):
            raise ValueError(f"拡張子 {suffix} の型が重なる。同じ拡張子は、中身で型を決める関数どうしだけが並べられる。")
        held.append(rule if callable(rule) else frozenset(rule))
        for t in getattr(rule, "types_of_domain", () if callable(rule) else rule):
            _domain_of_type[t] = domain


def register_types(kinds, domain):
    """qmd の YAML の type で決まる型（解析の報告書など）を、分野の型として登録する。

    分野の型の集合 Y_d は互いに素である（tree.md）。ほかの分野に登録した型の名前は、ValueError で拒む。
    """
    if clash := sorted(t for t in kinds if _domain_of_type.get(t, domain) != domain):
        raise ValueError(f"型 {'、'.join(clash)} は、ほかの分野に登録してある。")
    _domain_of_type.update({t: domain for t in kinds})


def header(path):
    m = re.match(r"^\ufeff?---\n(.*?)\n---", Path(path).read_text(encoding="utf-8"), re.DOTALL)
    return dict(re.findall(r"^([\w-]+):\s*(.*?)\s*$", m.group(1), re.MULTILINE)) if m else {}


def _apply(rule, path):
    if callable(rule):
        return rule(path)
    return rule


def types(path, given=None):
    suffix = Path(path).suffix.lower()
    if suffix in (".qmd", ".md"):
        # type には、型を「、」で並べられる（部品表のドキュメントは「部品表、ドキュメント」）
        value = header(path).get("type", "").strip("\"'")
        found = frozenset(t.strip() for t in value.split("、") if t.strip())
    else:
        found = frozenset().union(*(_apply(rule, path) for rule in _by_suffix.get(suffix, [])))
    if found:
        return found
    return frozenset({given}) if given else frozenset()


def depends(child, parent):
    """E_Π の辺。子の分野の審査は、親の分野の検査、型、規則も使う（tree.md「プロファイルの祖先と型の制約」）。"""
    _parents[child] = parent


def lineage(d):
    """anc*(d)：分野 d とその祖先。分野 0 は空集合である。"""
    out = set()
    while d and d != "0" and d not in out:
        out.add(d)
        d = _parents.get(d)
    return out


def fits(d, kinds):
    """ok(d, δ)：型が全て Y*_d か Y_0 にある。Y_0 の型（ドキュメント、要求仕様）は、どの分野にも登録しない。"""
    return all(_domain_of_type.get(t, "0") in lineage(d) | {"0"} for t in kinds)


def domain(path, kinds, given=None):
    """d(δ)。YAML の domain、審査に渡した分野 given、型の分野の順に見る。どれもなければ 0（全ての分野）である。

    given があるので、neuralware で審査する Python のソースは、型が SW の型でも分野が NW になる。
    """
    if Path(path).suffix.lower() in (".qmd", ".md"):
        declared = header(path).get("domain", "").strip("\"'")
        if declared and fits(declared, kinds):
            return declared
    if given and fits(given, kinds):
        return given
    return domain_of_types(kinds)


def domain_of_types(kinds):
    """d_type(δ)（tree.md）：型の分野のうち、ほかの全てを祖先に持つ分野。なければ 0（2 本の枝にまたがる型を含む）。"""
    found = {_domain_of_type[t] for t in kinds if t in _domain_of_type}
    return next((d for d in found if found - {d} <= lineage(d)), "0")


def domains():
    """登録された分野と、その型の一覧。管理 GUI のプロファイルのビューが使う。"""
    out = {}
    for t, d in _domain_of_type.items():
        out.setdefault(d, []).append(t)
    return out
