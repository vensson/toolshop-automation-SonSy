# BÁO CÁO LỖI – SPRINT 3

## 1. Thông tin chung

- **Dự án:** Toolshop Automation – SonSy
- **Công cụ:** Python, Pytest, Playwright, pytest-bdd
- **Môi trường kiểm thử:** PROD và BUGGY
- **Ngày kiểm thử:** 01/12/2026 (cập nhật bộ test đầy đủ ngày 05/12/2026)
- **Nguồn bằng chứng:** GitHub Actions, `pytest-html`, Playwright Trace và screenshot

### Kết quả kiểm thử

| Môi trường | Tổng test | Passed | Failed | Error |
|---|---:|---:|---:|---:|
| PROD (Chromium, `-n 2`) | 35 | 35 | 0 | 0 |
| BUGGY (Chromium, `-n 2`) | 35 | 19 | 15 | 1 |

Các trường hợp dưới đây được phát hiện thông qua việc chạy cùng bộ kiểm thử trên hai môi trường (không sửa test hay assertion giữa hai lượt chạy).

## 2. Danh sách lỗi thật (tính điểm)

| Mã lỗi | Chức năng | Mô tả | Mức độ |
|---|---|---|---|
| BUG-001 | Shopping Cart | Thành tiền dòng sản phẩm hiển thị `$00.00` | High |
| BUG-002 | Product Search API | Tìm kiếm `wrench` trả về sản phẩm không phù hợp | Medium |
| BUG-003 | Shopping Cart | Thiếu nút `Continue Shopping` trong giỏ hàng | Medium |
| BUG-004 | Login Validation | Form đăng nhập trống hiển thị lỗi chung `Invalid email or password` | Medium |
| BUG-005 | Add to Cart | Thêm sản phẩm vào giỏ hiển thị toast lỗi `Oeps, something went wrong.` | Medium |
| BUG-006 | Navigation & Search UI | Sai chính tả nhãn giao diện (`Contakt`, `Serch`) | Low |
| BUG-007 | Price Slider Filter | Kéo thanh trượt tối đa `$20` vẫn hiển thị sản phẩm giá trên `$20` | High |
| BUG-008 | Pagination | Thiếu nút chuyển trang tiếp theo (`pagination-next`) khi danh sách nhiều hơn 1 trang | Medium |
| BUG-009 | Product Search UI | Không hiển thị thông báo `There are no products found.` khi không có sản phẩm | Medium |
| BUG-010 | Users Register API | API `POST /users/register` trả về trường `password` trong phản hồi JSON | High |
| BUG-011 | Contact Attachment | Form Contact báo `Subject is required` dù đã chọn `webmaster` và không báo lỗi file không rỗng | Medium |

---

## BUG-001: Thành tiền dòng sản phẩm hiển thị sai

- **Chức năng:** Shopping Cart
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price`
- **Các bước tái hiện:**
  1. Truy cập ứng dụng Toolshop BUGGY.
  2. Mở trang chi tiết sản phẩm `Claw Hammer` (đơn giá `$11.48`).
  3. Chọn số lượng `2` và bấm `Add to cart`.
  4. Mở giỏ hàng và kiểm tra cột thành tiền của dòng sản phẩm.
- **Kết quả mong đợi:** Đơn giá `$11.48`, số lượng `2`, thành tiền dòng sản phẩm phải là `$22.96`.
- **Kết quả thực tế:** Cột thành tiền dòng sản phẩm hiển thị `$00.00`, dù tổng giỏ hàng phía dưới vẫn hiển thị `$22.96`.
- **Bằng chứng:** `docs/screenshots/bugs/BUG-001.png`, trace trong artifact `report-buggy`
- **Ghi chú:** Hai kịch bản BDD trong `tests/bdd/test_cart_bdd.py` (`Claw Hammer-1`, `Claw Hammer-2`) cũng thất bại vì cùng nguyên nhân. Chỉ tính 1 lỗi độc lập.

![BUG-001: Thành tiền dòng sản phẩm sai](screenshots/bugs/BUG-001.png)

---

## BUG-002: Tìm kiếm trả về sản phẩm không phù hợp

- **Chức năng:** Product Search API
- **Môi trường:** https://api-with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`
- **Các bước tái hiện:**
  1. Gửi request `GET /products/search?q=wrench` tới API BUGGY.
  2. Kiểm tra danh sách tên sản phẩm trả về trong `data`.
- **Kết quả mong đợi:** Các tên sản phẩm trả về phải liên quan/chứa từ khóa `wrench`.
- **Kết quả thực tế:** API trả về `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` (bao gồm cả tua-vít và cưa tròn).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-002.png`, log trong `report-buggy.html`

![BUG-002: API tìm kiếm trả về sản phẩm không phù hợp](screenshots/bugs/BUG-002.png)

---

## BUG-003: Thiếu nút Continue Shopping trong giỏ hàng

- **Chức năng:** Shopping Cart
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_regression.py::test_cart_continue_shopping_returns_home`
- **Các bước tái hiện:**
  1. Truy cập Toolshop BUGGY.
  2. Thêm sản phẩm `Claw Hammer` vào giỏ hàng.
  3. Mở trang giỏ hàng (`#/checkout`).
  4. Quan sát các nút điều hướng ở giỏ hàng.
- **Kết quả mong đợi:** Trang giỏ hàng hiển thị nút `Continue Shopping` (`data-test="continue-shopping"`) để quay lại trang chủ.
- **Kết quả thực tế:** Chỉ thấy nút `Proceed to checkout`, không có nút `Continue Shopping` (lỗi `get_by_test_id("continue-shopping")` không tồn tại).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-003.png`, trace trong artifact `report-buggy`

![BUG-003: Thiếu nút Continue Shopping](screenshots/bugs/BUG-003.png)

---

## BUG-004: Form đăng nhập trống hiển thị lỗi không phù hợp

- **Chức năng:** Login Validation
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_regression.py::test_login_empty_form_shows_required_errors`
- **Các bước tái hiện:**
  1. Truy cập `#/auth/login` trên Toolshop BUGGY.
  2. Để trống cả Email và Password.
  3. Nhấn nút `Login`.
- **Kết quả mong đợi:** Hiển thị lỗi bắt buộc từng trường `Email is required` và `Password is required`.
- **Kết quả thực tế:** Hệ thống hiển thị thông báo chung `Invalid email or password`, không hiển thị thông báo `Email is required`.
- **Bằng chứng:** `docs/screenshots/bugs/BUG-004.png`, trace trong artifact `report-buggy`

![BUG-004: Form đăng nhập trống báo lỗi không phù hợp](screenshots/bugs/BUG-004.png)

---

## BUG-005: Hiển thị thông báo lỗi khi thêm sản phẩm vào giỏ hàng

- **Chức năng:** Add to Cart
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart`
- **Các bước tái hiện:**
  1. Truy cập Toolshop BUGGY.
  2. Mở chi tiết sản phẩm `Claw Hammer`.
  3. Nhập số lượng `3` và nhấn `Add to cart`.
  4. Quan sát thông báo toast xuất hiện.
- **Kết quả mong đợi:** Toast hiển thị `Product added to shopping cart.`.
- **Kết quả thực tế:** Toast hiển thị `Oeps, something went wrong.` (mặc dù badge giỏ hàng vẫn tăng lên `3`).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-005.png`, trace trong artifact `report-buggy`

![BUG-005: Thông báo lỗi khi thêm sản phẩm](screenshots/bugs/BUG-005.png)

---

## BUG-006: Sai chính tả nhãn giao diện trên Header và nút tìm kiếm

- **Chức năng:** Navigation & Search UI
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`
- **Các bước tái hiện:**
  1. Truy cập trang chủ Toolshop BUGGY (`#/`).
  2. Quan sát menu điều hướng phía trên bên phải và nút tìm kiếm ở thanh bên trái.
- **Kết quả mong đợi:** Liên kết menu ghi `Contact` và nút tìm kiếm ghi `Search`.
- **Kết quả thực tế:** Liên kết menu bị sai chính tả thành `Contakt` (`Actual value: Contakt`) và nút tìm kiếm bị sai thành `Serch` (tiêu đề lọc sắp xếp cũng sai thành `Sorth`).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-006.png`, trace trong `test-results/`

![BUG-006: Sai chính tả Contakt và Serch](screenshots/bugs/BUG-006.png)

---

## BUG-007: Thanh trượt lọc giá tối đa $20 vẫn hiển thị sản phẩm giá trên $20

- **Chức năng:** Price Slider Filter
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop BUGGY (thanh trượt giá mặc định `1 - 100`).
  2. Focus vào nút bên phải thanh trượt giá (`ngx-slider-max`) và nhấn phím `PageDown` 4 lần để giảm giá tối đa xuống `20`.
  3. Kiểm tra giá các sản phẩm hiển thị trên lưới.
- **Kết quả mong đợi:** Tất cả sản phẩm hiển thị phải có giá `<= 20`.
- **Kết quả thực tế:** Thanh trượt đã hiển thị `1 - 20`, nhưng lưới sản phẩm vẫn hiển thị sản phẩm có giá vượt mức như `$48.41` (`[14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...]`).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-007.png`, trace trong `test-results/`

![BUG-007: Lọc thanh trượt giá vẫn trả sản phẩm $48.41](screenshots/bugs/BUG-007.png)

---

## BUG-008: Thiếu nút phân trang tiếp theo khi danh sách vượt quá 1 trang

- **Chức năng:** Pagination
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_navigation.py::test_catalogue_larger_than_one_page_shows_next_page_button`
- **Các bước tái hiện:**
  1. Kiểm tra API `GET /products?page=1` xác nhận `total > per_page` (danh mục có nhiều hơn 1 trang).
  2. Mở trang chủ Toolshop BUGGY và cuộn xuống cuối danh sách sản phẩm.
- **Kết quả mong đợi:** Hiển thị nút chuyển trang tiếp theo (`data-test="pagination-next"`).
- **Kết quả thực tế:** Không tìm thấy nút `pagination-next` trên giao diện (`Actual value: None`).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-008.png`, trace trong `test-results/`

![BUG-008: Thiếu nút phân trang](screenshots/bugs/BUG-008.png)

---

## BUG-009: Không hiển thị thông báo khi tìm kiếm không ra sản phẩm

- **Chức năng:** Product Search UI
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_regression.py::test_search_unknown_keyword_shows_no_results`
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop BUGGY.
  2. Nhập từ khóa không tồn tại `xyznonexistent123` vào ô tìm kiếm và bấm tìm kiếm.
  3. Quan sát vùng hiển thị kết quả sản phẩm.
- **Kết quả mong đợi:** Hiển thị phần tử `data-test="no-results"` với nội dung `There are no products found.`.
- **Kết quả thực tế:** Lưới sản phẩm trống nhưng không có phần tử `data-test="no-results"` hay câu thông báo `There are no products found.`.
- **Bằng chứng:** `docs/screenshots/bugs/BUG-009.png`, trace trong `test-results/`
- **Ghi chú:** Test `tests/ui/test_network.py::test_home_empty_product_list_shows_no_results` cũng thất bại vì cùng nguyên nhân. Chỉ tính 1 lỗi độc lập.

![BUG-009: Thiếu thông báo There are no products found.](screenshots/bugs/BUG-009.png)

---

## BUG-010: API đăng ký trả về trường `password` trong phản hồi JSON

- **Chức năng:** Users Register API (Bảo mật)
- **Môi trường:** https://api-with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- **Các bước tái hiện:**
  1. Gửi request `POST /users/register` hợp lệ tạo tài khoản mới trên API BUGGY.
  2. Kiểm tra các khóa (keys) trong JSON phản hồi HTTP `201`.
- **Kết quả mong đợi:** Phản hồi không được chứa khóa `password`.
- **Kết quả thực tế:** JSON trả về có chứa trường `'password'` (`AssertionError: the response returns the password field: '0c1406ade8b27a43551156c5ebe6cd27cf862b9cd30e7dd33049d120f74ee57e'`).
- **Bằng chứng:** `docs/screenshots/bugs/BUG-010.png` (chụp từ `report-buggy.html`)

![BUG-010: API register trả về trường password](screenshots/bugs/BUG-010.png)

---

## BUG-011: Form Contact báo `Subject is required` dù đã chọn Subject và không kiểm tra file đính kèm không rỗng

- **Chức năng:** Contact Form & File Upload
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Test phát hiện:** `tests/ui/test_contact_upload.py::test_contact_attachment_with_content_is_rejected`
- **Các bước tái hiện:**
  1. Truy cập `#/contact` trên Toolshop BUGGY.
  2. Điền đầy đủ `First name`, `Last name`, `Email`, chọn Subject `webmaster`, nhập `Message` hợp lệ.
  3. Đính kèm tệp `note.txt` có nội dung (`not empty`) và bấm `Send`.
- **Kết quả mong đợi:** Hệ thống chỉ báo lỗi tệp đính kèm `File should be empty.`.
- **Kết quả thực tế:** Giao diện báo lỗi `Subject is required` dù đã chọn `webmaster`, và không hiện thông báo từ chối tệp không rỗng `File should be empty.`.
- **Bằng chứng:** `docs/screenshots/bugs/BUG-011.png`, trace trong `test-results/`

![BUG-011: Form Contact lỗi chọn Subject và bỏ sót kiểm tra file rỗng](screenshots/bugs/BUG-011.png)

---

## 3. Các test đỏ KHÔNG tính là lỗi mới (Phân loại theo mục 3.13)

| Test đỏ / lỗi trên BUGGY | Phân loại | Lý do không tính lỗi mới |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (`ERROR` 404) | Khác môi trường | BUGGY không hỗ trợ API `/carts` (được ghi chú sẵn trong đặc tả môi trường). |
| `tests/ui/test_regression.py::test_logged_in_account_displays_user_menu` (`FAIL` ở `/#/auth/login`) | Khác môi trường | BUGGY lưu token xác thực ở `sessionStorage`, trong khi `storage_state` của Playwright chỉ lưu cookie và `localStorage`. |
| `tests/bdd/test_cart_bdd.py::test_calculate_the_price_of_a_product_in_the_cart[Claw Hammer-1]` & `[Claw Hammer-2]` | Trùng lỗi | Cùng nguyên nhân với `BUG-001` (tiền dòng `$00.00`). |
| `tests/ui/test_network.py::test_home_empty_product_list_shows_no_results` | Trùng lỗi | Cùng nguyên nhân với `BUG-009` (thiếu phần tử `no-results`). |

## 4. Tham chiếu CI

- Pull Request Sprint 3 (bản đầu): https://github.com/vensson/toolshop-automation-SonSy/pull/7
- GitHub Actions Run: https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402
- Artifact: `report-buggy`, `report-chromium`, `report-firefox`, `report-webkit`
