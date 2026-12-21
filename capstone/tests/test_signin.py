import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
def test_user_can_sign_in(page: Page):
    page.goto("http://localhost:8000")
    page.get_by_label("User").fill("qe.learner")
    page.get_by_label("Password").fill("Welcome@123")
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_role("heading", name="SCM Launchpad")).to_be_visible()

def test_wrong_password_shows_error(page: Page):
    page.goto("http://localhost:8000")
    page.get_by_label("User").fill("qe.learner")
    page.get_by_label("Password").fill("WrongPassword!")
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_text("Invalid user or password")).to_be_visible()