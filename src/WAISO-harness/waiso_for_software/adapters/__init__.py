"""言語のアダプター A_ℓ = (run_ℓ, conv_ℓ, map_ℓ)（docs/waiso-auth/software/languages.md）。

アダプターは、量の種類 ω ごとに段 Step(run, conv) を持つ。run はツールを呼んでツールの出力のファイルを返し、conv はその
ファイルを共通の形式に変える。conv が None の段は、ツールが共通の形式を直接出す。段が None の量は run_ℓ(ω) = ⊥ である。
map_ℓ は、ビルドの単位をディレクトリーかファイルのパスで持つ形に統一し、components.Record.files が計算する。

言語を追加するときは、このディレクトリーにモジュールを 1 個書き、Adapter を register() する。judge（checks/）は変えない。
"""
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from waiso_auth import tools
from waiso_auth.checks import MissingData

# 共通の形式のファイル名。checks はこの名前に依らず、拡張子と内容で型を決定する
OUTPUTS = {"test": "test.xml", "coverage": "coverage.info", "lint": "lint.sarif", "type": "type.sarif",
           "complexity": "complexity.sarif", "proof": "proof.sarif"}


class ToolMissing(Exception):
    """量を測定するツールが、この端末にない。その量の成果物はできず、規則の判定の値は情報不足になる。"""


@dataclass(frozen=True)
class Step:
    run: object
    conv: object = None


@dataclass(frozen=True)
class Adapter:
    name: str
    suffixes: frozenset
    cap: frozenset
    steps: dict


_adapters: dict = {}
ALIASES = {"c++": "c", "cpp": "c", "py": "python", "rs": "rust", "hs": "haskell", "js": "javascript"}


def register(adapter):
    _adapters[adapter.name] = adapter


def get(name):
    key = ALIASES.get(name.lower(), name.lower())
    if key not in _adapters:
        raise MissingData(f"言語 {name} のアダプターがない。登録した言語：{'、'.join(sorted(_adapters))}")
    return _adapters[key]


def all_suffixes():
    return frozenset().union(*(a.suffixes for a in _adapters.values()))


def languages():
    return dict(_adapters)


def require(*executables):
    """サブコマンドの実行ファイル（cargo llvm-cov の cargo-llvm-cov など）がなければ ToolMissing。"""
    if missing := [e for e in executables if shutil.which(e) is None]:
        raise ToolMissing(f"{'、'.join(missing)} が PATH にない。")


def locate(exe, env, patterns):
    """PATH の外のツール（Rocq Platform、Isabelle、cvc5 など）の実行ファイル。環境変数、PATH、tools.json の roots の順に探す。"""
    try:
        return tools.find(exe, env, patterns)
    except FileNotFoundError as e:
        raise ToolMissing(str(e))


def call(cmd, cwd, env=None):
    """ツールを呼ぶ。実行ファイルがなければ ToolMissing。終了コードは返すだけにする。試験の失敗でも出力は使うからである。"""
    require(cmd[0])
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          check=False)


def produce(language, project, out, only=None):
    """プロジェクトの全ての量の共通の形式のファイルを out に書く。量の種類 → 書いたパスか、書けなかった理由。"""
    adapter = get(language)
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    report = {}
    for omega, step in adapter.steps.items():
        if only and omega not in only:
            continue
        if step is None:
            report[omega] = "⊥（この言語に、この量を測定するツールがない）"
            continue
        try:
            native = step.run(Path(project).resolve(), out)
            if not Path(native).is_file():
                raise ToolMissing(f"ツールが結果のファイル {Path(native).name} を書かなかった。")
            report[omega] = native
            if step.conv:
                report[omega] = step.conv(native, out / OUTPUTS[omega])
        except ToolMissing as e:
            report[omega] = f"ツールがない：{e}"
    return report


from waiso_for_software.adapters import (  # noqa: F401  読み込むと register される
    c,
    haskell,
    isabelle,
    javascript,
    lean,
    lean_kernels,
    python,
    rocq,
    rust,
    smt,
    sos,
)
