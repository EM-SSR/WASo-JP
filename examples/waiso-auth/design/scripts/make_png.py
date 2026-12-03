"""画面（screens/notification-settings.html）を描画して、ラスター画像（images/notification-settings.png）を作る。

ビューポートは、評価の報告書（evr.qmd）の欄 screens と同じ幅 390、高さ 844 である。単位は、Cascading Style Sheets（CSS）の px である。
CSS の 1 px は、画像の 1 画素に当たる。
描画の後に、評価の報告書の欄 regions に書く要素の位置を、CSS px で表示する。

実行の仕方は、scripts/README.md にある。
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SCREEN = ROOT / "screens" / "notification-settings.html"
OUT = ROOT / "images" / "notification-settings.png"
WIDTH, HEIGHT = 390, 844
SELECTORS = {"title": "h1", "receive-note": ".item .note", "save-label": ".save",
             "switch-off": ".switch[aria-checked=false]", "switch-on": ".switch[aria-checked=true]"}


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.goto(SCREEN.as_uri())
        page.wait_for_load_state("load")
        page.screenshot(path=str(OUT), full_page=False)
        for name, selector in SELECTORS.items():
            box = page.locator(selector).first.bounding_box()
            print(name, [round(box[k], 1) for k in ("x", "y", "width", "height")])
        browser.close()


if __name__ == "__main__":
    main()
