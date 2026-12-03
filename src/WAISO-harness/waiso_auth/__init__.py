"""分野によらない審査（承認、検査の呼出し、取り消せない操作、工程の表の登録）。waiso だけを読み込む。

式は docs/waiso-auth/formalization/ に従う。
"""
from waiso import HARNESS, REPO  # noqa: F401  ほかのモジュールは、REPO を waiso_auth から読み込む

GUI = HARNESS / "gui" / "auth"
