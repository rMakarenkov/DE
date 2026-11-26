from playwright.sync_api import sync_playwright, Page, expect


def test_pwd():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, channel='chrome')
        context = browser.new_context()
        page = context.new_page()

        search_locator = page.get_by_role("button", name="Поиск в Google")
        page.goto("https://www.google.com")
        expect(search_locator).to_be_visible()

        browser.close()