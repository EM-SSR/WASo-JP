"""管理システムのサーバーを起動するだけのコマンド c_ens（docs/society/design-guard.md「集合 Ξ」）。

使い方：py -3.12 hooks/ensure.py ポート 状態のディレクトリー
サーバーが動いていれば何もしない。起動したか、動いていれば終了コード 0、起動しなければ 1 を返す。
人間だけが実行できる操作の API、/hook、/mcp には要求を送らない。
"""
import os
import sys
from pathlib import Path

HARNESS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS))


def main():
    port, state_dir = sys.argv[1], sys.argv[2]
    env = dict(os.environ, WASO_PORT=port, WASO_STATE_DIR=state_dir)
    from society import launch
    sys.exit(0 if launch.ensure_server(env=env) else 1)


if __name__ == "__main__":
    main()
