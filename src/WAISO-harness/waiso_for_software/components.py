"""重要度の分類の記録（docs/waiso-auth/software/formalization.md「重要度の分類」）。

記録は qmd で、YAML のヘッダーに type「重要度の分類の記録」、sources、components の欄を持つ。欄 root は、プロジェクトの
ルートを、記録のファイルのディレクトリーからの相対パスで書く（省くと「.」）。sources と units のパスと、LCOV と SARIF に
アダプターが書くパスは、全てプロジェクトのルートからの相対パスである。検査が LCOV や SARIF の成果物から記録を探す規則は、
find() の docstring にある。
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from waiso_auth.checks import MissingData
from waiso_auth.thresholds import before
from waiso_for_software import adapters

RECORD_TYPE = "重要度の分類の記録"
# 分類の順序 A ≻ B ≻ C ≻ D。文字列の index が大きいほど高い分類である
ORDER = "DCBA"


@dataclass
class Component:
    id: str
    language: str
    units: list
    c0: str
    c: str
    status: str
    interferes: list = field(default_factory=list)
    thresholds: dict = field(default_factory=dict)
    justified: dict = field(default_factory=dict)


@dataclass
class Record:
    path: Path
    sources: list
    components: dict
    base: str = "."

    @property
    def root(self):
        """プロジェクトのルート。記録を docs/ などに置いても、アダプターの出力のパスと同じ基準で読む。"""
        return (self.path.parent / self.base).resolve()

    def files(self, comp):
        """files(x) = ⋃ map_ℓ(u)。ビルドの単位 u はディレクトリーかファイルのパスである。ディレクトリーは、その下の
        言語 ℓ の拡張子のファイルの全てに写す（CMake のターゲットのように、ディレクトリーで表せない単位はファイルを並べる）。"""
        suffixes = adapters.get(comp.language).suffixes
        out = set()
        for unit in comp.units:
            p = (self.root / unit).resolve()
            out |= {f for f in p.rglob("*") if f.suffix in suffixes} if p.is_dir() else {p}
        return out

    def sources_all(self):
        """Src(δ)：sources の欄のディレクトリーの下の、登録した言語の拡張子のファイルの全て。"""
        suffixes = adapters.all_suffixes()
        out = set()
        for s in self.sources:
            p = (self.root / s).resolve()
            out |= {f for f in p.rglob("*") if f.suffix in suffixes} if p.is_dir() else {p}
        return out

    def owner(self, file):
        """ソースファイルを持つコンポーネント。SF や SARIF の uri は、絶対パスかプロジェクトのルートからの相対パスである。"""
        target = (self.root / file).resolve()
        return next((c for c in self.components.values() if target in self.files(c)), None)

    def classification(self, comp_id):
        """c(x) = max_≻ {c0(y) : (x, y) ∈ I*}。I は interferes の欄で、x が y の故障を起こせる組である。"""
        seen, stack = set(), [comp_id]
        while stack:
            x = stack.pop()
            if x in seen or x not in self.components:
                continue
            seen.add(x)
            stack += self.components[x].interferes
        return max((self.components[y].c0 for y in seen), key=ORDER.index)


def header(path):
    m = re.match(r"^\ufeff?---\n(.*?)\n---", Path(path).read_text(encoding="utf-8"), re.DOTALL)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def load(path):
    head = header(path)
    if RECORD_TYPE not in str(head.get("type", "")):
        raise MissingData(f"{Path(path).name} は重要度の分類の記録ではない。")
    if not head.get("sources") or not head.get("components"):
        raise MissingData("重要度の分類の記録に、sources か components の欄がない。")
    comps = {}
    for c in head["components"]:
        if c.get("c0") not in tuple(ORDER):
            raise MissingData(f"コンポーネント {c.get('id')} の c0 が A〜D でない。")
        comps[str(c["id"])] = Component(str(c["id"]), str(c["language"]).lower(), list(c.get("units") or []),
                                        c["c0"], str(c.get("c", "")), str(c.get("status", "案")),
                                        [str(y) for y in c.get("interferes") or []], c.get("thresholds") or {},
                                        c.get("justified") or {})
    return Record(Path(path).resolve(), list(head["sources"]), comps, str(head.get("root") or "."))


def find(artifact):
    """LCOV、SARIF、JUnit XML の成果物から、重要度の分類の記録を探す。

    成果物のディレクトリーから親へ順にたどり、YAML の type に「重要度の分類の記録」を持つ qmd を最初に見付けた
    ディレクトリーの記録を使う。同じディレクトリーに 2 個あれば、どちらを使うかが決まらないので情報不足にする。
    """
    for d in Path(artifact).resolve().parents:
        found = [q for q in d.glob("*.qmd") if RECORD_TYPE in str(header(q).get("type", ""))]
        if len(found) == 1:
            return load(found[0])
        if len(found) > 1:
            raise MissingData(f"{d} に重要度の分類の記録が {len(found)} 個ある。")
    raise MissingData("成果物の上のディレクトリーに、重要度の分類の記録（qmd）がない。")


def threshold(record, comp, metric, defaults, evaluated):
    """θ_q(c(x))。出典の値 defaults[c] がなければ、コンポーネントの thresholds の欄の値を使う（決定 42）。

    欄の値は、評価の前に書く。thresholds.written が evaluated（評価の時刻）より前でなければ、値がない扱いにする。
    前後の決め方は waiso_auth.thresholds.before にある。
    """
    cls = record.classification(comp.id)
    if comp.status != "承認":
        raise MissingData(f"コンポーネント {comp.id} の分類を、人間がまだ承認していない。")
    if cls in defaults:
        return float(defaults[cls])
    value, written = comp.thresholds.get(metric), comp.thresholds.get("written")
    if value is None or written is None or not before(written, evaluated):
        raise MissingData(f"コンポーネント {comp.id}（分類 {cls}）の {metric} のしきい値が、評価の前に書かれていない。"
                          "評価と同じ日に書いたときは、written に時刻まで書く。")
    return float(value)
