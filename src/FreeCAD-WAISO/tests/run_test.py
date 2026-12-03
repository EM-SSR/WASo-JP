"""アドオンを入れて試験のモデルを書き出す。そして、書き出した STEP のファイルを 3 点で確かめる。

SFA は、NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer である。
GVP は検証用のプロパティー（Geometric Validation Properties）である。
STEP は ISO 10303（Standard for the Exchange of Product model data）で、AP242 はその応用規格 242（ISO 10303-242）である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。
OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
確かめる 4 点は、次のとおりである。
- counts_match：SFA が数えた PMI、GVP、CAMERA_MODEL_D3 の数が、FreeCAD の PMI、GVP、保存したビューの数と同じである。
- no_syntax_error：SFA の構文の検査の誤りが 0 件である。警告の数は記録する。
- read_back_match：OCCT 7.8.1 の STEPCAFControl_Reader で読み戻した XCAF のビューの名前と、
  各ビューの立体と PMI の数が、FreeCAD のビューと同じである（read_back.py）。
- pmi_validation_match：ファイルの PMI の検証用のプロパティーの値が、FreeCAD のドキュメントから数えた値と同じである。
  また、ハーネスの検査 pmi が、指摘を返さず、MissingData も送らない（pmi_validation.py）。

リポジトリーのルートで、次のコマンドを実行する。

    python src/FreeCAD-WAISO/tests/run_test.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe --sfa-cl D:/Programs/SFA/sfa-cl.exe --user-mod

--user-mod は、付けなくてもよい。

環境変数 FREECAD_USER_DATA に一時的なディレクトリーを指定し、FreeCAD がユーザーのデータを
置く場所を変えてから、アドオンを入れる。--user-mod を付けると、FreeCAD が普段使う
Mod にも入れて同じ試験をする。全ての回で 4 点が成り立ち、回同士の結果が同じなら、
終了コードは 0 である。
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from pmi_validation import pmi_validation
from sfa_counts import sfa_counts

ADDON_ROOT = Path(__file__).resolve().parents[1]
MODEL_SCRIPT = Path(__file__).resolve().with_name("box_with_hole.py")
READ_BACK_SCRIPT = Path(__file__).resolve().with_name("read_back.py")

# 読み戻しは、xcaf_writer と同じ uv の環境（同じ OCCT のバインディング）で動かす。
sys.path.insert(0, str(ADDON_ROOT))
from freecad_waiso.export.runner import OCP_REQUIREMENT, TIMEOUT_SECONDS, WRITER_PYTHON, find_uv, writer_environment

# FreeCADCmd を待つ時間の上限（秒）。FreeCADCmd は、中で xcaf_writer を待つ。
# そのため、runner.py の上限 900 秒に、モデルを作る時間を足して 1,200 秒にする。
FREECAD_TIMEOUT_SECONDS = 1200


def main():
    arguments = parse_arguments()
    targets = [Path(tempfile.mkdtemp(prefix="waiso_user_data_"))]
    if arguments.user_mod:
        targets.insert(0, None)
    results = [run_once(arguments, target) for target in targets]
    report = {"runs": results, "same_result": all(same(results[0], other) for other in results[1:])}
    print(json.dumps(report, ensure_ascii=False, indent=1))
    passed = report["same_result"] and all(all(result["checks"].values()) for result in results)
    sys.exit(0 if passed else 1)


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--freecad-cmd", required=True)
    parser.add_argument("--sfa-cl", required=True)
    parser.add_argument("--user-mod", action="store_true", help="ユーザーの本当の Mod でも試験する")
    return parser.parse_args()


def run_once(arguments, user_data):
    """1 回試験し、結果と 4 点の確かめの真偽を辞書で返す。

    user_data が None なら、FreeCAD が普段使うユーザーのデータのディレクトリーを使う。
    """
    environment = test_environment(user_data)
    install(arguments.freecad_cmd, environment)
    output = Path(tempfile.mkdtemp(prefix="waiso_test_output_"))
    environment["WAISO_TEST_OUTPUT"] = str(output)
    subprocess.run([arguments.freecad_cmd, str(MODEL_SCRIPT)], env=environment, check=True,
                   timeout=FREECAD_TIMEOUT_SECONDS, capture_output=True)
    freecad = json.loads((output / "freecad_result.json").read_text(encoding="utf-8"))
    sfa = sfa_counts(arguments.sfa_cl, output / "box_with_hole.step")
    read_back_views = read_back(output / "box_with_hole.step")
    validation = pmi_validation(output / "box_with_hole.step")
    return {
        "user_data": str(user_data) if user_data else "FreeCAD が普段使うユーザーのデータのディレクトリー",
        "output": str(output),
        "freecad": freecad,
        "sfa": sfa,
        "read_back": read_back_views,
        "pmi_validation": validation,
        "checks": {
            "counts_match": freecad["counts"] == sfa["counts"],
            "no_syntax_error": sfa["syntax_errors"] == 0,
            "read_back_match": by_name(freecad["views"]) == by_name(read_back_views),
            "pmi_validation_match": validation_matches(freecad["pmi_validation"], validation),
        },
    }


def validation_matches(expected, validation):
    """送り手の値が FreeCAD の値と同じで、検査 pmi の指摘がなく、MissingData もないかを返す。"""
    check = validation["check"]
    return validation["sent"] == expected and not check["findings"] and check["missing"] is None


def read_back(step_path):
    """read_back.py を uv で動かし、読み戻したビューの並びを返す。"""
    command = [
        find_uv(), "run", "--no-project", "--python", WRITER_PYTHON, "--with", OCP_REQUIREMENT,
        "python", str(READ_BACK_SCRIPT), str(step_path),
    ]
    completed = subprocess.run(command, env=writer_environment(), check=True, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_SECONDS)
    return json.loads(completed.stdout.strip().splitlines()[-1])["views"]


def by_name(views):
    return sorted(views, key=lambda view: view["name"])


def test_environment(user_data):
    environment = dict(os.environ)
    if user_data is not None:
        environment["FREECAD_USER_DATA"] = str(user_data)
    return environment


def install(freecad_cmd, environment):
    command = [sys.executable, str(ADDON_ROOT / "install.py"), "--freecad-cmd", freecad_cmd]
    subprocess.run(command, env=environment, check=True, stdout=sys.stderr)


def same(first, second):
    """2 回の結果が同じかを返す。

    比べるのは、次の結果である。
    - FreeCAD の結果（counts、gvp、views）
    - SFA の結果
    - 読み戻しの結果
    - PMI の検証用のプロパティーの結果
    """
    keys = ("counts", "pmi_validation", "gvp", "views")
    same_freecad = all(first["freecad"][key] == second["freecad"][key] for key in keys)
    same_files = all(first[key] == second[key] for key in ("sfa", "read_back", "pmi_validation"))
    return same_freecad and same_files


if __name__ == "__main__":
    main()
