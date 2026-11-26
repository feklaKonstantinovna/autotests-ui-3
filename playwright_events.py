from playwright.sync_api import sync_playwright, Request, Response

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    def log_request():
        ...

    def log_response():
        ...

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login")

    page.on('request')
    page.on("response")