import pytest
from playwright.sync_api import Page

from pages import LaunchpadPage, LoginPage


@pytest.mark.smoke
def test_user_can_sign_in(page: Page):
    LoginPage(page).open().sign_in("qe.learner", "Welcome@123")
    LaunchpadPage(page).expect_loaded()


def test_wrong_password_is_rejected_with_error(page: Page):
    login = LoginPage(page).open()
    login.sign_in("qe.learner", "WrongPassword!")
    login.expect_invalid_login()
