from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'docs' / 'art-style-npcs' / 'render.html'
out = ROOT / 'docs' / 'art-style-npcs'
styles = ['current','pbr','lowpoly','outline','ps2','neon','noir','war','pastel','silhouette']

def launch(p):
    for opts in ({}, {'executable_path': '/usr/bin/chromium'}, {'channel': 'chrome'}):
        try:
            return p.chromium.launch(**opts)
        except Exception:
            pass
    raise RuntimeError('No Chromium browser available')

with sync_playwright() as p:
    browser = launch(p)
    page = browser.new_page(viewport={'width': 640, 'height': 640}, device_scale_factor=1)
    for style in styles:
        page.goto(source.as_uri() + '?style=' + style, wait_until='networkidle')
        page.wait_for_function('() => window.__ready && window.__ready.key')
        page.screenshot(path=str(out / f'{style}.png'))
        print(f'created {style}.png')
    browser.close()
