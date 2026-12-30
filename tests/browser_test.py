"""Run a local Chromium check with Python 3.12 and Playwright."""
import os
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


def check(page):
    errors = []
    page.on('pageerror', lambda exception: errors.append(str(exception)))
    page.set_default_timeout(10000)
    page.route('https://**/*', lambda route: route.abort())
    page.route('http://**/*', lambda route: route.abort())
    page.goto((Path(__file__).resolve().parents[1] / 'index.html').as_uri())
    expect(page.locator('#pads button')).to_have_count(8)
    before = int(page.locator('#tempo').inner_text())
    page.locator('#more').click()
    expect(page.locator('#tempo')).to_have_text(str(before + 1))
    page.locator('#less').click()
    expect(page.locator('#tempo')).to_have_text(str(before))
    assert not errors, errors


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=os.getenv('CHROMIUM_PATH') or None)
        try:
            check(browser.new_page(viewport={'width': 1280, 'height': 850}))
        finally:
            browser.close()
    print('Passed: Check the sampler pads and tempo controls')
