"""メッシュと結果のファイルを読み、節点、要素、結果の欄の数と、要素の品質の測度を JSON で書く。

使い方：python -m mesh_reader <ファイルのパス> [--freecad-cmd <FreeCADCmd のパス>]
カレントディレクトリーは、アドオンのルート（mesh_reader を持つディレクトリー）にする。
inp と frd は、FreeCADCmd で FreeCAD の feminout を動かして読む。vtk と vtu は、VTK の読み込みで読む。
結果は、標準出力の最後の行に JSON で書く。
"""

import argparse
import json
import sys
import tempfile
from pathlib import Path

from .runner import FREECAD_FORMATS, MeshReaderError, read_with_freecad, run_measure

VTK_FORMATS = (".vtk", ".vtu")


def main(arguments):
    options = parse_arguments(arguments)
    source = Path(options.path).resolve()
    if not source.is_file():
        raise MeshReaderError(f"ファイル {source} がない。")
    with tempfile.TemporaryDirectory(prefix="waiso_mesh_") as work:
        measure_input = prepare_measure_input(source, Path(work), options.freecad_cmd)
        result = run_measure(measure_input)
    print(json.dumps(dict(file=str(source), **result), ensure_ascii=False))


def parse_arguments(arguments):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path")
    parser.add_argument("--freecad-cmd", help="FreeCADCmd のパス。inp と frd を読むときに使う")
    return parser.parse_args(arguments)


def prepare_measure_input(source, work, freecad_cmd):
    """measure に渡すファイルを返す。inp と frd では、FreeCADCmd が書いた交換のファイルを返す。"""
    suffix = source.suffix.lower()
    if suffix in VTK_FORMATS:
        return source
    if suffix in FREECAD_FORMATS:
        return read_with_freecad(source, work / "exchange.json", freecad_cmd)
    raise MeshReaderError(f"形式 {suffix} は読まない。読む形式は inp、frd、vtk、vtu である。")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except MeshReaderError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
