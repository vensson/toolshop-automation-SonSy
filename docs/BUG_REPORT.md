# BUG_REPORT - Toolshop BUGGY

Một lỗi được tính khi: **xanh trên PROD, đỏ trên BUGGY**, có bằng chứng đính kèm (trace hoặc screenshot), và chỉ ra được kết quả mong đợi so với kết quả thực tế. Nhiều test cùng đỏ vì một nguyên nhân chỉ tính 1 lỗi.

- **Môi trường PROD:** `https://practicesoftwaretesting.com` (`35 passed, 0 failed` với `-n 2`)
- **Môi trường BUGGY:** `https://with-bugs.practicesoftwaretesting.com` (`19 passed, 15 failed, 1 error` với `-n 2`)
- **Lệnh chạy BUGGY local:** `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -n 2 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html`
- **Tham chiếu CI:** [GitHub Actions Run #46633084402](https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402) | [PR #7](https://github.com/vensson/toolshop-automation-SonSy/pull/7) | Artifact: `report-buggy`, `report-chromium`, `report-firefox`, `report-webkit`

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Cart | Line price displays `$00.00` instead of `unit_price * quantity` | High | `tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price` |
| BUG-002 | Product Search API | Search for `wrench` returns unrelated tools (`Phillips Screwdriver`, `Circular Saw`) | Medium | `tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]` |
| BUG-003 | Cart | Missing `Continue Shopping` button on cart page | Medium | `tests/ui/test_regression.py::test_cart_continue_shopping_returns_home` |
| BUG-004 | Login | Empty login form shows generic `Invalid email or password` instead of field errors | Medium | `tests/ui/test_regression.py::test_login_empty_form_shows_required_errors` |
| BUG-005 | Product / Cart | Add-to-cart toast shows error `Oeps, something went wrong.` | Medium | `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart` |
| BUG-006 | Navigation & Search | Header link and search button contain typos (`Contakt`, `Serch`) | Low | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly` |
| BUG-007 | Price Slider | Max price slider set to `$20` still displays items above `$20` (`$48.41`) | High | `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20` |
| BUG-008 | Pagination | Missing next-page pagination button (`pagination-next`) when `total > per_page` | Medium | `tests/ui/test_navigation.py::test_catalogue_larger_than_one_page_shows_next_page_button` |
| BUG-009 | Product Search UI | Empty search result omits `"There are no products found."` (`no-results`) | Medium | `tests/ui/test_regression.py::test_search_unknown_keyword_shows_no_results` |
| BUG-010 | Users Register API | `POST /users/register` exposes `password` in the JSON response | High | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` |
| BUG-011 | Contact Form | Contact form displays `Subject is required` when `webmaster` is selected and misses `File should be empty.` | Medium | `tests/ui/test_contact_upload.py::test_contact_attachment_with_content_is_rejected` |

---

## BUG-001 - Line price displays `$00.00` instead of `unit_price * quantity`

- **Feature:** Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open Toolshop BUGGY and navigate to product `Claw Hammer` (unit price `$11.48`).
  2. Set quantity to `2` and click `Add to cart`.
  3. Open the cart (`#/checkout`) and check the `Total` column of the product row.
- **Expected:** Line price shows `$22.96` (`$11.48 × 2`).
- **Actual:** Line price column shows `$00.00`, while the cart total below still shows `$22.96`.
- **Detected by:** `tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price`
- **Evidence:** `docs/screenshots/bugs/BUG-001.png`, trace in artifact `report-buggy`
- **Notes:** `tests/bdd/test_cart_bdd.py` (`Claw Hammer-1`, `Claw Hammer-2`) fails for the same reason. Counted once.

![BUG-001](screenshots/bugs/BUG-001.png)

---

## BUG-002 - Search for `wrench` returns unrelated tools

- **Feature:** Product Search API
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send `GET /products/search?q=wrench` to the BUGGY API.
  2. Inspect product names in `response.json()["data"]`.
- **Expected:** Every returned product name matches the search keyword `wrench`.
- **Actual:** API returns `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` (includes unrelated products).
- **Detected by:** `tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`
- **Evidence:** `docs/screenshots/bugs/BUG-002.png`, log in `report-buggy.html`
- **Notes:** Reproducible on both local BUGGY run and CI `report-buggy`.

![BUG-002](screenshots/bugs/BUG-002.png)

---

## BUG-003 - Missing `Continue Shopping` button on cart page

- **Feature:** Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open Toolshop BUGGY and add `Claw Hammer` to the cart.
  2. Open the cart page (`#/checkout`).
  3. Look for the `Continue Shopping` navigation button.
- **Expected:** Button `Continue Shopping` (`data-test="continue-shopping"`) is visible to return to the product list.
- **Actual:** Only `Proceed to checkout` is displayed; `get_by_test_id("continue-shopping")` is missing.
- **Detected by:** `tests/ui/test_regression.py::test_cart_continue_shopping_returns_home`
- **Evidence:** `docs/screenshots/bugs/BUG-003.png`, trace in artifact `report-buggy`
- **Notes:** None.

![BUG-003](screenshots/bugs/BUG-003.png)

---

## BUG-004 - Empty login form shows `Invalid email or password` instead of required field errors

- **Feature:** Login Validation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `#/auth/login` on Toolshop BUGGY.
  2. Leave Email and Password empty.
  3. Click `Login`.
- **Expected:** Field validation errors `Email is required` and `Password is required` are displayed.
- **Actual:** Generic message `Invalid email or password` is displayed instead of `Email is required`.
- **Detected by:** `tests/ui/test_regression.py::test_login_empty_form_shows_required_errors`
- **Evidence:** `docs/screenshots/bugs/BUG-004.png`, trace in artifact `report-buggy`
- **Notes:** None.

![BUG-004](screenshots/bugs/BUG-004.png)

---

## BUG-005 - Add-to-cart toast shows `Oeps, something went wrong.`

- **Feature:** Product / Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `Claw Hammer` on Toolshop BUGGY.
  2. Set quantity to `3` and click `Add to cart`.
  3. Observe the alert toast notification.
- **Expected:** Toast shows `Product added to shopping cart.`.
- **Actual:** Toast shows `Oeps, something went wrong.` even though the cart badge updates to `3`.
- **Detected by:** `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart`
- **Evidence:** `docs/screenshots/bugs/BUG-005.png`, trace in artifact `report-buggy`
- **Notes:** None.

![BUG-005](screenshots/bugs/BUG-005.png)

---

## BUG-006 - Header navigation and search button contain typos (`Contakt`, `Serch`)

- **Feature:** Navigation & Search UI
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page (`#/`) on Toolshop BUGGY.
  2. Inspect the top navigation bar and the search submit button in the sidebar.
- **Expected:** Top menu link reads `Contact` and search button reads `Search`.
- **Actual:** Menu link reads `Contakt` (`Actual value: Contakt`) and search button reads `Serch` (sort heading also reads `Sorth`).
- **Detected by:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`
- **Evidence:** `docs/screenshots/bugs/BUG-006.png`, trace in `test-results/`
- **Notes:** None.

![BUG-006](screenshots/bugs/BUG-006.png)

---

## BUG-007 - Max price slider set to `$20` still displays items above `$20`

- **Feature:** Price Slider Filter
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page (`#/`) on Toolshop BUGGY (price slider defaults to `1 - 100`).
  2. Focus the max handle (`ngx-slider-max`) and press `PageDown` 4 times so the slider reads `1 - 20`.
  3. Inspect the prices of displayed products in the grid.
- **Expected:** All displayed products have prices `<= 20`.
- **Actual:** Slider reads `1 - 20` (`aria-valuenow="20"`), yet the product grid includes items priced over `$20`, such as `$48.41` (`[14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...]`).
- **Detected by:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Evidence:** `docs/screenshots/bugs/BUG-007.png`, trace in `test-results/`
- **Notes:** None.

![BUG-007](screenshots/bugs/BUG-007.png)

---

## BUG-008 - Missing next-page pagination button (`pagination-next`) when `total > per_page`

- **Feature:** Pagination
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Confirm `GET /products?page=1` returns `total > per_page`.
  2. Open the home page (`#/`) on Toolshop BUGGY and check the pagination bar below the product grid.
- **Expected:** Next-page button (`data-test="pagination-next"`) is visible.
- **Actual:** `get_by_test_id("pagination-next")` is not present on the page (`Actual value: None`).
- **Detected by:** `tests/ui/test_navigation.py::test_catalogue_larger_than_one_page_shows_next_page_button`
- **Evidence:** `docs/screenshots/bugs/BUG-008.png`, trace in `test-results/`
- **Notes:** None.

![BUG-008](screenshots/bugs/BUG-008.png)

---

## BUG-009 - Empty search result omits `"There are no products found."` message

- **Feature:** Product Search UI
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page (`#/`) on Toolshop BUGGY.
  2. Search for a non-existent keyword `xyznonexistent123`.
  3. Check the empty-state message in the product grid area.
- **Expected:** Element `data-test="no-results"` is visible with text `There are no products found.`.
- **Actual:** Product grid is empty without any `data-test="no-results"` element or `There are no products found.` message.
- **Detected by:** `tests/ui/test_regression.py::test_search_unknown_keyword_shows_no_results`
- **Evidence:** `docs/screenshots/bugs/BUG-009.png`, trace in `test-results/`
- **Notes:** `tests/ui/test_network.py::test_home_empty_product_list_shows_no_results` fails for the same reason. Counted once.

![BUG-009](screenshots/bugs/BUG-009.png)

---

## BUG-010 - `POST /users/register` exposes `password` in the JSON response

- **Feature:** Users Register API (Security)
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send a valid `POST /users/register` request with a unique email and strong password to the BUGGY API.
  2. Inspect the keys in the HTTP `201` JSON response body.
- **Expected:** Response body does not include a `password` key.
- **Actual:** Response JSON returns `'password': '0c1406ade8b27a43551156c5ebe6cd27cf862b9cd30e7dd33049d120f74ee57e'`.
- **Detected by:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- **Evidence:** `docs/screenshots/bugs/BUG-010.png` (captured from `report-buggy.html`)
- **Notes:** None.

![BUG-010](screenshots/bugs/BUG-010.png)

---

## BUG-011 - Contact form falsely reports `Subject is required` and misses `File should be empty.`

- **Feature:** Contact Form & File Upload
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `#/contact` on Toolshop BUGGY.
  2. Fill `First name`, `Last name`, `Email`, select subject `webmaster`, and enter a valid `Message`.
  3. Attach a non-empty `note.txt` file (`"not empty"`) and click `Send`.
- **Expected:** Form rejects the non-empty attachment with validation error `File should be empty.`.
- **Actual:** Form displays `Subject is required` despite `webmaster` being selected, and does not show `File should be empty.`.
- **Detected by:** `tests/ui/test_contact_upload.py::test_contact_attachment_with_content_is_rejected`
- **Evidence:** `docs/screenshots/bugs/BUG-011.png`, trace in `test-results/`
- **Notes:** None.

![BUG-011](screenshots/bugs/BUG-011.png)

---

## Không tính (Phân loại theo mục 3.13)

| Test đỏ / Error trên BUGGY | Phân loại | Lý do |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (`ERROR` 404) | Khác môi trường | BUGGY API không có endpoint `POST /carts` (đặc tả mục 2). |
| `tests/ui/test_regression.py::test_logged_in_account_displays_user_menu` (`FAIL` ở `/#/auth/login`) | Khác môi trường | BUGGY lưu token đăng nhập ở `sessionStorage`, `storage_state` của Playwright không lưu `sessionStorage` giữa các context. |
| `tests/bdd/test_cart_bdd.py::test_calculate_the_price_of_a_product_in_the_cart[Claw Hammer-1]` | Trùng lỗi | Cùng nguyên nhân với `BUG-001` (tiền dòng `$00.00`). |
| `tests/bdd/test_cart_bdd.py::test_calculate_the_price_of_a_product_in_the_cart[Claw Hammer-2]` | Trùng lỗi | Cùng nguyên nhân với `BUG-001` (tiền dòng `$00.00`). |
| `tests/ui/test_network.py::test_home_empty_product_list_shows_no_results` | Trùng lỗi | Cùng nguyên nhân với `BUG-009` (thiếu phần tử `no-results`). |
