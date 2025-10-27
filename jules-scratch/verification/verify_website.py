
import os
from playwright.sync_api import sync_playwright, Page, expect

def verify_website(page: Page):
    # Navigate to the local HTML file
    path = os.path.abspath('website/index.html')
    page.goto(f'file://{path}')

    # Check for the presence of the "Hello, World!" heading
    heading = page.locator('h1')
    expect(heading).to_have_text('Hello, World!')

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    verify_website(page)
    browser.close()
