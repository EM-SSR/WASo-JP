"""Playwright の Chromium で画面（HTML）か SVG を開き、検査 contrast、spacing、target に使う値を集める。

waiso_for_design/runner.py が、Playwright を入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
入力は標準入力の JSON {"path", "kind": "html" か "svg", "viewport": [w, h], "axe": axe.min.js のパス}、出力は標準出力の JSON。
集めるのは生の値だけで、コントラスト比としきい値の判定は waiso_for_design/checks が行う（design/checks.md）。
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AXE_RULES = ["color-contrast", "color-contrast-enhanced", "target-size", "avoid-inline-spacing"]
SPACING_CSS = ("* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }"
               " p { margin-bottom: 2em !important; }")

# checks.md「画面の非テキストの対」。前景は border-top-color、なければ background-color、背景は不透明な先祖の background-color
NON_TEXT = """() => {
  const roles = ['button','checkbox','radio','switch','slider','tab','textbox','combobox'];
  const opaque = c => { const m = c.match(/rgba?\\(([^)]+)\\)/); if (!m) return 0; const p = m[1].split(',');
                        return p.length > 3 ? parseFloat(p[3]) : 1; };
  const out = [];
  for (const e of document.querySelectorAll('*')) {
    const tag = e.tagName.toLowerCase();
    const hit = ['button','select','textarea'].includes(tag) || (tag === 'input' && e.type !== 'hidden')
                || roles.includes(e.getAttribute('role'));
    if (!hit || e.disabled || e.getAttribute('aria-disabled') === 'true') continue;
    const box = e.getBoundingClientRect();
    if (box.width === 0 || box.height === 0) continue;
    const s = getComputedStyle(e);
    let fg = null;
    if (parseFloat(s.borderTopWidth) > 0 && !['none','hidden'].includes(s.borderTopStyle)) fg = s.borderTopColor;
    else if (opaque(s.backgroundColor) > 0) fg = s.backgroundColor;
    if (fg === null) continue;
    let bg = null, p = e.parentElement;
    while (p) { const c = getComputedStyle(p).backgroundColor; if (opaque(c) === 1) { bg = c; break; } p = p.parentElement; }
    out.push({selector: cssPath(e), fg, bg: bg || 'rgb(255, 255, 255)', appearance: s.appearance});
  }
  function cssPath(el) { const parts = []; while (el && el.nodeType === 1 && el !== document.documentElement) {
    let i = 1, s = el; while ((s = s.previousElementSibling)) if (s.tagName === el.tagName) i++;
    parts.unshift(el.tagName.toLowerCase() + ':nth-of-type(' + i + ')'); el = el.parentElement; } return parts.join(' > '); }
  return out;
}"""

CUT = """() => {
  const out = [];
  for (const e of document.querySelectorAll('*')) {
    const s = getComputedStyle(e);
    const hidden = ['hidden','clip'].includes(s.overflowX) || ['hidden','clip'].includes(s.overflowY);
    if (!hidden || !(e.textContent || '').trim()) continue;
    if (e.scrollWidth > e.clientWidth || e.scrollHeight > e.clientHeight) {
      let path = [], el = e; while (el && el.nodeType === 1 && el !== document.documentElement) {
        let i = 1, x = el; while ((x = x.previousElementSibling)) if (x.tagName === el.tagName) i++;
        path.unshift(el.tagName.toLowerCase() + ':nth-of-type(' + i + ')'); el = el.parentElement; }
      out.push({selector: path.join(' > '), sw: e.scrollWidth, cw: e.clientWidth, sh: e.scrollHeight, ch: e.clientHeight});
    }
  }
  return out;
}"""

# checks.md「形式ごとの色の対」のベクター画像の行と、非テキストの対
SVG = """() => {
  const xpath = el => { const parts = []; while (el && el.nodeType === 1) { let i = 1, s = el;
    while ((s = s.previousElementSibling)) if (s.tagName === el.tagName) i++;
    parts.unshift(el.tagName + '[' + i + ']'); el = el.parentNode; } return '/' + parts.join('/'); };
  const under = e => { const b = e.getBoundingClientRect();
    const hits = document.elementsFromPoint(b.x + b.width / 2, b.y + b.height / 2)
      .filter(h => h !== e && !e.contains(h) && h.tagName !== 'svg');
    const shape = hits.find(h => ['rect','circle','ellipse','path','polygon','polyline','image'].includes(h.tagName));
    if (!shape) return {bg: null};
    if (shape.tagName === 'image') return {bg: null, review: 'image'};
    return {bg: getComputedStyle(shape).fill}; };
  const scale = e => { const m = e.getScreenCTM(); return m ? Math.hypot(m.a, m.b) : 1; };
  const out = [];
  for (const e of document.querySelectorAll('text')) {
    const s = getComputedStyle(e);
    out.push({xpath: xpath(e), use: 'text', fg: s.fill, opacity: parseFloat(s.fillOpacity),
              size: parseFloat(s.fontSize) * scale(e), weight: parseInt(s.fontWeight), ...under(e)});
  }
  for (const e of document.querySelectorAll('[role=img],[role=graphics-symbol],[role=graphics-object]')) {
    const s = getComputedStyle(e);
    const stroke = s.stroke !== 'none' && parseFloat(s.strokeWidth) > 0;
    out.push({xpath: xpath(e), use: 'non-text', fg: stroke ? s.stroke : s.fill, opacity: 1, ...under(e)});
  }
  return out;
}"""


def axe(page, path):
    page.add_script_tag(path=path)
    return page.evaluate("rules => axe.run(document, {runOnly: {type: 'rule', values: rules}, resultTypes: []})",
                         AXE_RULES)


def main():
    data = json.load(sys.stdin)
    w, h = data.get("viewport") or (1280, 720)
    out = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": w, "height": h})
        page.goto(Path(data["path"]).resolve().as_uri())
        page.wait_for_load_state("load")
        if data["kind"] == "svg":
            out["svg"] = page.evaluate(SVG)
        else:
            result = axe(page, data["axe"])
            out["axe"] = {k: result[k] for k in ("violations", "incomplete", "passes")}
            out["non_text"] = page.evaluate(NON_TEXT)
            out["cut_before"] = page.evaluate(CUT)
            page.add_style_tag(content=SPACING_CSS)
            out["cut_after"] = page.evaluate(CUT)
        browser.close()
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
