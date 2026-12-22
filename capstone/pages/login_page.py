from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8000"


class LoginPage:
    def __init__(self, page: Page, base_url: str = BASE_URL):
        self.page = page
        self.base_url = base_url
        self.user = page.get_by_label("User")
        self.password = page.get_by_label("Password")
        self.sign_in_button = page.get_by_role("button", name="Sign in")
        self.invalid_login_message = page.get_by_text("Invalid user or password")

    def open(self) -> "LoginPage":
        self.page.goto(self.base_url)
        return self

    def sign_in(self, user: str, password: str) -> None:
        self.user.fill(user)
        self.password.fill(password)
        self.sign_in_button.click()

    def expect_invalid_login(self) -> None:
        expect(self.invalid_login_message).to_be_visible()
