"""導体の幅の下限。IPC-2221 の式（水準は知識）から、ネットクラスごとの DRC の規則を作る。

I = k ΔT^0.44 A^0.725。I は電流 [A]、ΔT は許す温度上昇 [℃]、A は導体の断面積 [mil²] である。
k は外層で 0.048、内層で 0.024 である。銅の厚さ 1 oz は 1.378 mil に当たる。
IPC-2152 は、この式をチャートに置き換えた。本文を買ったら、チャートの値と照らして水準を上げる。
"""
from waiso_auth.checks import finding

COEF = {"外層": 0.048, "内層": 0.024}
MIL_PER_OZ = 1.378
MM_PER_MIL = 0.0254


def min_width_mm(current, rise, copper_oz, layer="外層"):
    area = (current / (COEF[layer] * rise ** 0.44)) ** (1 / 0.725)
    return area / (copper_oz * MIL_PER_OZ) * MM_PER_MIL


def rules(netclasses):
    """netclasses は [{"name", "current", "rise", "copper_oz", "layer"}]。DRC に渡す規則の列を返す。"""
    return [{"name": f"幅 {c['name']}", "netclass": c["name"], "constraint": "track_width",
             "min": round(min_width_mm(c["current"], c["rise"], c["copper_oz"], c.get("layer", "外層")), 3)}
            for c in netclasses]


def check(path, params):
    """ネットクラスの値が欠けていないかを確かめる。幅そのものは DRC が判定する。"""
    need = ("name", "current", "rise", "copper_oz")
    return [finding("conductor", path, f"ネットクラス {c.get('name', '?')} に {k} がない。", kind="parameter")
            for c in params.get("netclasses", []) for k in need if k not in c]
