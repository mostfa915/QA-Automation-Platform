import re
from playwright.sync_api import Page, expect


def test_home_page_is_visible(page: Page, live_server):
    page.goto(live_server)
    expect(page).to_have_title("QA Demo")
    expect(page.get_by_role("heading", name="QA Automation Demo")).to_be_visible()
    expect(page.locator("#status")).to_contain_text("running")


def test_registration_form_success(page: Page, live_server):
    page.goto(live_server)
    import uuid
    email = f"browser-{uuid.uuid4().hex[:10]}@example.com"
    page.get_by_placeholder("Email").fill(email)
    page.get_by_placeholder("Password").fill("BrowserPass123")
    page.get_by_role("button", name="Register").click()
    expect(page.locator("#result")).to_have_text("Registration successful")
