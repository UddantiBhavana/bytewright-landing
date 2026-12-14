"""Screenshots, overflow check, keyboard-focus walk and accessibility-tree dump."""
import pathlib, json
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
url = (root / "dist" / "index.html").as_uri()
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(320, 700), (768, 900), (1280, 800)]:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto(url)
        sw = pg.evaluate("document.documentElement.scrollWidth")
        print(f"{w}px: scrollWidth={sw} overflow={'YES' if sw > w else 'no'}")
        pg.screenshot(path=str(root / "screenshots" / f"landing-{w}.png"), full_page=True)
    pg = b.new_page(viewport={"width": 160, "height": 700}); pg.goto(url)  # ~200% zoom of 320
    print("160px (≈200% zoom of 320): scrollWidth=", pg.evaluate("document.documentElement.scrollWidth"))
    pg = b.new_page(viewport={"width": 1280, "height": 800}); pg.goto(url)
    order = []
    for _ in range(12):
        pg.keyboard.press("Tab")
        order.append(pg.evaluate("(()=>{const e=document.activeElement;const o=getComputedStyle(e).outlineStyle;return (e.tagName+' '+(e.innerText||e.id||'').slice(0,30).replace(/\\n/g,' ')+' | outline:'+o)})()"))
    print("Tab order:"); [print("  ", o) for o in order]
    snap = pg.locator("body").aria_snapshot()
    (root / "screenshots" / "accessibility-tree.txt").write_text(snap)
    print(snap)
    b.close()
