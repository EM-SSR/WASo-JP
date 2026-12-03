"""ユーザー設定（~/.claude/settings.json）のフックの入口。

WASo-JP で始めたセッションのイベントは、.claude/settings.json のフックが hook.py へ渡す。
この入口は、ほかのディレクトリーで始めたセッションのイベントを hook.py へ渡す。
"""
import os
import sys
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
REPO = HOOKS.parents[2]


def main():
    project = os.environ.get("CLAUDE_PROJECT_DIR")
    if project and Path(project).resolve() == REPO:
        return
    sys.path.insert(0, str(HOOKS))
    import hook
    hook.main()


if __name__ == "__main__":
    main()
