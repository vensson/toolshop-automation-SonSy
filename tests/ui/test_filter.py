"""UI - price range slider filter (spec 3.2)."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_price_slider_max_20_shows_only_products_up_to_20(page):
    """Goal: verify the price slider limits displayed products by maximum price.
    Precondition: home page loads with default price range 1 to 100.
    Expected: after 4 x PageDown the slider value is 20 and all displayed prices are <= 20."""
    home = HomePage(page).open()
    expected_names = home.lower_max_price(presses=4)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    expect(home.product_names).to_have_text(expected_names)
    prices = home.prices()
    assert prices and all(p <= 20 for p in prices), prices
