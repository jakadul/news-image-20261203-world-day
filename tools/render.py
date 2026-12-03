"""Build the page and render it at 1024x1024. Usage: python3 tools/render.py [out.png]"""
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
html = root / "src" / "page.html"
out = Path(sys.argv[1] if len(sys.argv) > 1 else root / "entry.png")
subprocess.run([sys.executable, str(root / "src" / "build.py"), str(html)], check=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1024, "height": 1024})
    page.goto(html.as_uri())
    page.wait_for_timeout(300)
    page.screenshot(path=str(out))
    # report anything that runs off the page or out of its box
    print("page height:", page.evaluate("document.documentElement.scrollHeight"))
    print("clipped:", page.evaluate("""[...document.querySelectorAll('.p, .box, .notday')]
        .filter(el => el.scrollHeight > el.clientHeight + 1).map(el => el.innerText.slice(0, 40))"""))
    browser.close()
