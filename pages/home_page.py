
import re

from pages.base_page import BasePage

# PROD uses QUERY /products.
# BUGGY uses GET /products?... .
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)

        # Search
        self.search_box = page.get_by_test_id("search-query")
        self.search_result_count = page.get_by_test_id(
            "search-result-count"
        )
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.search_completed = page.get_by_test_id(
            "search_completed"
        )

        # Products
        self.product_names = page.get_by_test_id("product-name")
        self.product_prices = page.get_by_test_id("product-price")

        # No results
        self.no_results = page.get_by_test_id("no-results")

        # Sorting
        self.sort_select = page.get_by_test_id("sort")
        self.sorting_completed = page.get_by_test_id(
            "sorting_completed"
        )

        # Category filter and slider (spec 3.2)
        self.category_hammer = page.get_by_label(
            "Hammer", exact=True
        )
        self.filter_completed = page.get_by_test_id("filter_completed")
        self.price_slider_max = page.get_by_role("slider").nth(1)
        self.pagination_next = page.get_by_test_id("pagination-next")
        # Footer link opened in new tab: match by role because Docker 2.5 has no data-test on this link.
        self.footer_github = page.get_by_role("link", name=re.compile(r"^GitHub"))

    def open(self):
        """Open home and wait for the initial product API response."""
        with self.page.expect_response(
            lambda response:
                PRODUCT_LIST.search(response.url) is not None
        ):
            super().open()

        return self

    def search(self, keyword: str):
        self.search_box.fill(keyword)
        self.search_button.click()
        return self

    def sort_by(self, value: str):
        """Sort using name/price and asc/desc."""
        self.sort_select.select_option(value)
        return self

    def filter_hammers(self):
        """Select Hammer category and wait for the API response."""
        with self.page.expect_response(
            lambda response:
                PRODUCT_LIST.search(response.url) is not None
                and response.status == 200
        ):
            self.category_hammer.check()

        return self

    def filter_by_category(self, category: str):
        """Tick a category checkbox in the sidebar and wait for the product list API."""
        with self.page.expect_response(
            lambda response:
                PRODUCT_LIST.search(response.url) is not None
                and response.status == 200
        ):
            self.page.get_by_label(category, exact=True).check()
        return self

    def lower_max_price(self, presses: int) -> list[str]:
        """Press PageDown on the max price slider handle and return product names from the last API response."""
        self.price_slider_max.focus()
        for _ in range(presses):
            with self.page.expect_response(
                lambda response: PRODUCT_LIST.search(response.url) is not None
            ) as last:
                self.page.keyboard.press("PageDown")
        return [product["name"] for product in last.value.json()["data"]]

    def open_github_in_new_tab(self):
        """Click the GitHub link in the footer and return the newly opened Playwright Page."""
        with self.page.context.expect_page() as new_tab:
            self.footer_github.click()
        return new_tab.value

    def product_card(self, name: str):
        return self.product_names.filter(
            has_text=re.compile(
                rf"^\s*{re.escape(name)}\s*$"
            )
        )

    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()
        return ProductPage(self.page)

    def prices(self) -> list[float]:
        return [
            float(price.replace("$", "").replace(",", ""))
            for price in self.product_prices.all_inner_texts()
        ]
