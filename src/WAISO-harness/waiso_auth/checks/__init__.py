"""強いルールの検査の登録。分野によらない検査 K_0 をここに持ち、プロファイルが K'_d を register() で足す。

検査は (対象のファイル, パラメーター) を受け取り、指摘の列を返す。指摘は finding() の形である。
規則の表（docs/waiso/rules/）の「検査」の列が、ここに登録した名前を指す。
"""

_profiles: dict = {}
_owner: dict = {}


class MissingData(Exception):
    """判定に要る値が成果物にない。検査がこれを送ると、規則の判定の値は「情報不足」になる。"""


def finding(check, path, message, location=None, kind=None):
    return {"check": check, "path": str(path), "location": location, "kind": kind, "message": message}


def register(checks, domain):
    """プロファイルの検査を足す。名前が K_0 か、ほかのプロファイルの検査と重なれば拒む。"""
    taken = set(_profiles) | set(_base())
    if clash := taken & set(checks):
        raise ValueError(f"検査の名前が重なる：{sorted(clash)}")
    _profiles.update(checks)
    _owner.update({name: domain for name in checks})


def names_by_domain():
    """分野 → 検査の名前の列。分野 0 は K_0 である。"""
    out = {"0": sorted(_base())}
    for name, d in _owner.items():
        out.setdefault(d, []).append(name)
    return out


def _base():
    from waiso_auth.checks import document, requirement

    return {"titleblock": document.titleblock, "doctype": document.doctype, "requirement": requirement.check}


def registry():
    return {**_base(), **_profiles}
