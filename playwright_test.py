from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.google.com/maps")

    page.get_by_role("combobox").fill("software companies Karachi")
    page.get_by_role("combobox").press("Enter")

    input("Wait until results load, then press Enter...")

    print("Articles:", page.locator("article").count())
    print("Role=listitem:", page.get_by_role("listitem").count())
    print("Role=link:", page.get_by_role("link").count())
    print("Buttons:", page.get_by_role("button").count())

    input("Press Enter to close...")