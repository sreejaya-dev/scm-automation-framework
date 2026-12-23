import pytest
from playwright.sync_api import Page

from config.settings import SCM_PASSWORD, SCM_USER
from pages import LaunchpadPage, LoginPage
from utils.data_loader import load_flow

SIGNIN = load_flow("signin")


@pytest.mark.smoke
def test_user_can_sign_in(page: Page):
    LoginPage(page).open().sign_in(SCM_USER, SCM_PASSWORD)
    LaunchpadPage(page).expect_loaded()


def test_wrong_password_is_rejected_with_error(page: Page):
    login = LoginPage(page).open()
    login.sign_in(SCM_USER, SIGNIN["wrong_password"])
    login.expect_invalid_login()
