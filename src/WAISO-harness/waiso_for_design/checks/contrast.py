"""contrast：色の対のコントラスト比 κ と、用途ごとのしきい値 θ_κ(u)（design/checks.md「contrast」）。

規則のパラメーターは {"thresholds": {"text": 4.5, "large-text": 3}} の形で、規則 contrast-aa、contrast-aaa、contrast-nontext が
同じ検査を違う値で呼ぶ。大きな文字は 24 CSS px 以上か、18.67 CSS px 以上で太さが 700 以上の文字である（axe-core の値）。
"""
import re

from waiso_auth.checks import finding
from waiso_for_design import color, pages, reports, runner, tokens

RGB = re.compile(r"rgba?\(([^)]+)\)")


def use_of(px, weight):
    return "large-text" if px >= 24 or (px >= 18.67 and weight >= 700) else "text"


def css_rgb(text):
    """'rgb(r, g, b)' か 'rgba(r, g, b, a)' を (0〜1 の成分, 不透明度) にする。読めなければ None。"""
    m = RGB.search(text or "")
    if not m:
        return None
    parts = [float(p) for p in m.group(1).replace("/", ",").split(",")]
    return [c / 255 for c in parts[:3]], parts[3] if len(parts) > 3 else 1.0


def row(file, kind, location, value, message, z="違反"):
    return dict(finding("contrast", file, message, location, kind), value=str(value), z=z)


def judged(file, location, fg, bg, use, theta):
    """前景と背景（sRGB の成分）の κ を、用途のしきい値と比べる。"""
    if use not in theta:
        return []
    k = color.ratio(color.luminance(fg), color.luminance(bg))
    if k < theta[use]:
        return [row(file, "contrast", location, f"{k:.3f}、{use}", f"{location} のコントラスト比 {k:.3f} が {theta[use]} を下回る")]
    return []


def from_tokens(file, theta):
    tree = tokens.load(file)
    items = [(name, tokens.reference(c["against"]), c["use"]) for name in tree.tokens if tree.type_of(name) == "color"
             for c in tree.waiso(name).get("contrast") or []]
    if not items:
        count = sum(tree.type_of(n) == "color" for n in tree.tokens)
        return [row(file, "no-pairs", str(file), count, "色の対がない", "情報不足")]
    colors = {n: tree.color(n) for name, other, _ in items for n in (name, other)}
    rows = []
    for name, other, use in items:
        if float(colors[other].get("alpha", 1)) < 1:
            rows.append(row(file, "translucent-background", f"{name}、{other}", colors[other]["alpha"], "背景の色が半透明である",
                            "情報不足"))
    return rows + _judge_tokens(file, items, colors, theta)


def _srgb(colors):
    """sRGB の色は値のまま使い、ほかの色空間の色は colour-science で sRGB にする。"""
    if all(c["colorSpace"] == "srgb" for c in colors.values()):
        return {n: c["components"] for n, c in colors.items()}
    return runner.run("colors", stdin={"colors": colors})["srgb"]


def _judge_tokens(file, items, colors, theta):
    srgb = _srgb(colors)
    rows = []
    for name, other, use in items:
        if float(colors[other].get("alpha", 1)) < 1:
            continue
        fg = color.composite(srgb[name], float(colors[name].get("alpha", 1)), srgb[other])
        rows += judged(file, f"{name} / {other}", fg, srgb[other], use, theta)
    return rows


def from_png(file, theta):
    found = reports.evaluation(file)
    regions = [] if found is None else [r for item in found[1].get("regions") or []
                                        if (found[0].parent / item["path"]).resolve() == file.resolve()
                                        for r in item.get("regions") or []]
    if not regions:
        return [row(file, "no-regions", str(file), 0 if found is None else 1, "領域を書いた評価の報告書がない", "情報不足")]
    measured = runner.run("png", stdin={"path": str(file), "regions": regions})
    rows = []
    for region, m in zip(regions, measured):
        if m["transparent"]:
            rows.append(row(file, "transparent", region["id"], m["transparent"], "領域に透明な画素がある", "情報不足"))
        elif not m["foreground_found"]:
            rows.append(row(file, "foreground-not-found", region["id"], region["fg"], "前景の色の画素が領域にない", "人の確認"))
        else:
            rows += judged(file, region["id"], color.hex_rgb(region["fg"]), color.hex_rgb(m["background"]), region["use"], theta)
    return rows


def from_svg(file, theta):
    rows = []
    for viewport, result in pages.opened(file):
        for item in result["svg"]:
            fg, bg = css_rgb(item["fg"]), css_rgb(item.get("bg"))
            if item.get("review") or (item["fg"] or "").startswith("url(") or (item.get("bg") or "").startswith("url("):
                rows.append(row(file, "needs-review", item["xpath"], item.get("review", "url"), "背景の色を決められない", "人の確認"))
            elif bg is None:
                rows.append(row(file, "no-background", item["xpath"], "", "要素の下に背景の図形がない", "情報不足"))
            elif fg is not None:
                front = color.composite(fg[0], fg[1] * item.get("opacity", 1), bg[0])
                rows += judged(file, item["xpath"], front, bg[0], _svg_use(item), theta)
    return rows


def _svg_use(item):
    if item["use"] == "non-text":
        return "non-text"
    return use_of(item["size"], item.get("weight", 400))


def font_px(font_size):
    """axe-core の fontSize（例 '12.0pt (16px)'）の CSS px の値。"""
    m = re.search(r"\(([\d.]+)px\)", font_size or "")
    if m is None:
        return 0.0
    return float(m.group(1))


def font_weight(value):
    """axe-core の fontWeight（'normal'、'bold'、数）の数の値。"""
    text = str(value or "")
    if text in ("bold", "bolder"):
        return 700
    if text.isdigit():
        return int(text)
    return 400


def from_page(file, theta, origin=None):
    """画面の検査。origin はスタイルシートの検査のとき、行の file にするスタイルシートである。"""
    target, rows, seen = origin or file, [], set()
    for viewport, result in pages.opened(file):
        for kind, _, node in pages.axe_nodes(result, ("color-contrast", "color-contrast-enhanced")):
            where = pages.where(file, viewport, " ".join(node["target"]))
            if where in seen:
                continue
            seen.add(where)
            data = (node.get("any") or [{}])[0].get("data") or {}
            if kind == "incomplete" or not data.get("fgColor"):
                if set(theta) & {"text", "large-text"}:
                    rows.append(row(target, "needs-review", where, data.get("messageKey", ""), f"{where} の背景の色を決められない",
                                    "人の確認"))
                continue
            use = use_of(font_px(data.get("fontSize")), font_weight(data.get("fontWeight")))
            rows += judged(target, where, color.hex_rgb(data["fgColor"]), color.hex_rgb(data["bgColor"]), use, theta)
        for item in result["non_text"]:
            where = pages.where(file, viewport, item["selector"])
            # appearance が none でない要素は、ブラウザーの既定の外観を持つことがある（1.4.11 の例外）
            if item.get("appearance") not in (None, "none"):
                rows.append(row(target, "needs-review", where, item["appearance"], f"{where} を人が確認する", "人の確認"))
                continue
            fg, bg = css_rgb(item["fg"]), css_rgb(item["bg"])
            if fg and bg:
                rows += judged(target, where, color.composite(fg[0], fg[1], bg[0]), bg[0], "non-text", theta)
    return rows


def check(file, params):
    theta = params["thresholds"]
    suffix = file.name.lower()
    if suffix.endswith((".tokens.json", ".tokens")):
        return from_tokens(file, theta)
    if suffix.endswith(".png"):
        return from_png(file, theta)
    if suffix.endswith(".svg"):
        return from_svg(file, theta)
    if suffix.endswith(".css"):
        using = pages.pages_using(file)
        if not using:
            return [row(file, "no-page", str(file), "", "このスタイルシートを読む画面がない", "情報不足")]
        return [r for page in using for r in from_page(page, theta, origin=file)]
    return from_page(file, theta)
