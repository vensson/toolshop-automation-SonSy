"""UI - header labels, pagination, and footer external link opening in a new tab (spec 3.2)."""

import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_header_labels_are_spelled_correctly(page):
    """Goal: verify primary navigation and search controls are spelled correctly.
    Precondition: home page is open.
    Expected: Contact menu link reads 'Contact' and Search button reads 'Search'."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


def test_footer_github_link_opens_in_new_tab(page):
    """Goal: verify footer GitHub link opens a new tab while keeping the shop open.
    Precondition: home page is open with products visible.
    Expected: new tab navigates to the Toolshop GitHub repository and original tab stays on home."""
    home = HomePage(page).open()
    github_tab = home.open_github_in_new_tab()
    expect(github_tab).to_have_url(
        re.compile(r"github\.com/testsmith-io/practice-software-testing")
    )
    expect(home.product_names.first).to_be_visible()
    github_tab.close()


def test_catalogue_larger_than_one_page_shows_next_page_button(page, api):
    """Goal: verify pagination controls appear when catalogue exceeds one page.
    Precondition: GET /products reports total > per_page.
    Expected: the next-page pagination button is visible."""
    meta = api.get("/products", params={"page": 1}).json()
    assert meta["total"] > meta["per_page"], "precondition: catalogue fits on one page"
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    expect(home.pagination_next).to_be_visible()
