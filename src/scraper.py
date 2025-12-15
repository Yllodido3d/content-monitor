from playwright.sync_api import sync_playwright


def scrape(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url, timeout=60000)
        page.wait_for_selector("body")

        text = page.inner_text("body")

        browser.close()

    return text
