"""SFA で STEP のファイルを読み、実体の数を数える。

数えるのは、次の数である。
- PMI の型ごとの数
- GVP の数
- CAMERA_MODEL_D3 の数

構文の検査の誤りと警告も数える。SFA は、NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。
GVP は検証用のプロパティー（Geometric Validation Properties）である。
CSV は、コンマで区切った値のファイル（Comma-Separated Values）である。
STEP は ISO 10303（Standard for the Exchange of Product model data）である。

Excel のない端末では、SFA は実体の型ごとの CSV を書く。各 CSV の 1 行目は「型の名前 (数)」である。
この 1 行目の数を読む。GVP だけは、property_definition の CSV の行を、名前で選んで数える。
"""

import csv
import re
import subprocess
from pathlib import Path

SFA_TIMEOUT_SECONDS = 600

# ISO 10303-242 の寸法の型。
DIMENSION_TYPES = (
    "dimensional_size", "dimensional_location", "angular_size", "angular_location",
    "dimensional_size_with_path", "dimensional_location_with_path",
)

# ISO 10303-242 の幾何公差の末端の型。
TOLERANCE_TYPES = (
    "angularity_tolerance", "circular_runout_tolerance", "coaxiality_tolerance",
    "concentricity_tolerance", "cylindricity_tolerance", "flatness_tolerance",
    "line_profile_tolerance", "parallelism_tolerance", "perpendicularity_tolerance",
    "position_tolerance", "roundness_tolerance", "straightness_tolerance",
    "surface_profile_tolerance", "symmetry_tolerance", "total_runout_tolerance",
)

# 検証用のプロパティーの PROPERTY_DEFINITION が持つ名前。CAx Implementor Forum が出した GVP の推奨手順が決める。
GVP_NAME = "geometric validation property"


def run_sfa(sfa_cl, step_path):
    """SFA を動かし、構文の検査の行と CSV のディレクトリーを返す。"""
    completed = subprocess.run(
        [str(sfa_cl), str(step_path), "noopen", "csv"],
        capture_output=True, text=True, errors="replace", timeout=SFA_TIMEOUT_SECONDS,
    )
    output = completed.stdout + completed.stderr
    syntax = [line.strip() for line in output.splitlines() if re.search(r"\(\d+\): (error|warning)", line)]
    return syntax, Path(step_path).with_name(Path(step_path).stem + "-sfa-csv")


def count_rows(csv_directory, entity_type):
    """CSV の 1 行目「型の名前 (数)」の数を返す。CSV がなければ 0 である。"""
    path = csv_directory / f"{entity_type}.csv"
    if not path.exists():
        return 0
    first_line = path.read_text(encoding="utf-8", errors="replace").splitlines()[0]
    return int(re.search(r"\((\d+)\)", first_line).group(1))


def tolerance_csv_names(csv_directory):
    """幾何公差の CSV の名前を返す。

    複合の実体の CSV は、型の名前を "_and_" でつないだ名前を持つ
    （例：geometric_tolerance_with_datum_reference_and_position_tolerance）。
    """
    names = []
    for path in csv_directory.glob("*.csv"):
        if any(part in TOLERANCE_TYPES for part in path.stem.split("_and_")):
            names.append(path.stem)
    return names


def count_gvp(csv_directory):
    path = csv_directory / "property_definition.csv"
    if not path.exists():
        return 0
    rows = list(csv.reader(path.read_text(encoding="utf-8", errors="replace").splitlines()[1:]))
    header, records = rows[0], rows[1:]
    name_column = header.index("name")
    return sum(1 for record in records if record[name_column] == GVP_NAME)


def sfa_counts(sfa_cl, step_path):
    """addon.md の n_SFA の値を型ごとの辞書で返す。構文の検査の誤りと警告の数も返す。

    保存したビューの数は、CAMERA_MODEL_D3 の数である。xcaf_writer は、ビューごとに 1 個のカメラを書く。
    """
    syntax, csv_directory = run_sfa(sfa_cl, step_path)
    counts = {
        "dimension": sum(count_rows(csv_directory, name) for name in DIMENSION_TYPES),
        "geometric_tolerance": sum(count_rows(csv_directory, name) for name in tolerance_csv_names(csv_directory)),
        "datum": count_rows(csv_directory, "datum"),
        "gvp": count_gvp(csv_directory),
        "saved_view": count_rows(csv_directory, "camera_model_d3"),
    }
    return {
        "counts": counts,
        "syntax": syntax,
        "syntax_errors": sum(1 for line in syntax if ": error" in line),
        "syntax_warnings": sum(1 for line in syntax if ": warning" in line),
    }
