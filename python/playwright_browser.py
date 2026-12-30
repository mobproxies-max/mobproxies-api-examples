"""Open a page in Google Chrome through your proxy with Playwright."""
from playwright.sync_api import sync_playwright

from mobproxies import MobProxies

proxy = MobProxies().first()

with sync_playwright() as p:
    browser = p.chromium.launch(
        channel="chrome",  # Google Chrome installed on this computer
        proxy={
            "server": f"http://{proxy['host']}:{proxy['port']}",
            "username": proxy["user"],
            "password": proxy["password"],
        },
    )
    page = browser.new_page()
    page.goto("https://api.ipify.org")
    print("Websites see:", page.inner_text("body"))
    browser.close()
