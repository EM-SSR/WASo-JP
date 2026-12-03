"""アドオン FreeCAD-WAISO を、FreeCAD のユーザーの Mod ディレクトリーに写す。

FreeCAD のインストール先のファイルは変えない。写す先は FreeCAD.getUserAppDataDir() の Mod である。
FreeCAD の外の Python で動かすときは、FreeCADCmd に写す先を聞く。

使い方は、次のとおりである。

    python install.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe
    python install.py --target <Mod ディレクトリー>
"""

import argparse
import os
import shutil
import subprocess
from pathlib import Path

ADDON_ROOT = Path(__file__).resolve().parent
ADDON_NAME = "FreeCAD-WAISO"

# 試験と、Python が作るキャッシュは、ユーザーの端末に要らない。
IGNORED = shutil.ignore_patterns("tests", "__pycache__", "*.pyc", ".git")

FREECAD_CMD_VARIABLE = "WAISO_FREECADCMD"
MARKER = "WAISO_USER_APP_DATA="


def main():
    arguments = parse_arguments()
    mod_directory = Path(arguments.target) if arguments.target else user_mod_directory(arguments.freecad_cmd)
    destination = install(mod_directory)
    print(f"アドオンを {destination} に入れた。FreeCAD を起動し直すと、FreeCAD はアドオンを読む。")


def parse_arguments():
    parser = argparse.ArgumentParser(description="FreeCAD-WAISO を FreeCAD のユーザーの Mod に入れる。")
    parser.add_argument("--target", help="写す先の Mod ディレクトリー。指定すると FreeCAD に聞かない")
    parser.add_argument(
        "--freecad-cmd", default=os.environ.get(FREECAD_CMD_VARIABLE),
        help=f"FreeCADCmd の実行ファイル。環境変数 {FREECAD_CMD_VARIABLE} でも指定できる",
    )
    return parser.parse_args()


def install(mod_directory):
    """前に入れたアドオンを消してから、アドオンのディレクトリーを写す。"""
    destination = Path(mod_directory) / ADDON_NAME
    if destination.resolve() == ADDON_ROOT:
        raise SystemExit("写す先が、アドオンのソースと同じディレクトリーである。")
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(ADDON_ROOT, destination, ignore=IGNORED)
    return destination


def user_mod_directory(freecad_cmd):
    return Path(user_app_data_directory(freecad_cmd)) / "Mod"


def user_app_data_directory(freecad_cmd):
    """FreeCAD の中で動くときは FreeCAD に、外で動くときは FreeCADCmd に聞く。"""
    try:
        import FreeCAD
        return FreeCAD.getUserAppDataDir()
    except ImportError:
        return ask_freecad_cmd(freecad_cmd)


def ask_freecad_cmd(freecad_cmd):
    if not freecad_cmd:
        raise SystemExit("--freecad-cmd か --target を指定する。")
    code = f"import FreeCAD; print('{MARKER}' + FreeCAD.getUserAppDataDir())"
    completed = subprocess.run([freecad_cmd, "-c", code], capture_output=True, text=True, check=True)
    for line in completed.stdout.splitlines():
        if line.startswith(MARKER):
            return line[len(MARKER):].strip()
    raise SystemExit(f"FreeCADCmd がユーザーのデータのディレクトリーを返さなかった。\n{completed.stdout}")


if __name__ == "__main__":
    main()
