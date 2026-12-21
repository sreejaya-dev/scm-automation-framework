# capstone/conftest.py
import sys
from pathlib import Path

import pytest
from playwright.sync_api import Page

# Make capstone/ importable so tests can use the utils package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils.data_loader import load_materials  # noqa: E402

BASE_URL = "http://localhost:8000"


@pytest.fixture(scope="session")
def materials():
    """Load materials once per session. Bad rows are skipped by the loader, not fatal here."""
    items, _errors = load_materials()
    return items


@pytest.fixture
def signed_in(page: Page) -> Page:
    page.goto(BASE_URL)
    page.get_by_label("User").fill("qe.learner")
    page.get_by_label("Password").fill("Welcome@123")
    page.get_by_role("button", name="Sign in").click()
    return page