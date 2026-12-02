# BÁO CÁO LỖI – SPRINT 3

## 1. Thông tin chung

- **Dự án:** Toolshop Automation – SonSy
- **Công cụ:** Python, Pytest, Playwright, pytest-bdd
- **Môi trường kiểm thử:** PROD và BUGGY
- **Ngày kiểm thử:** 01/12/2026
- **Nguồn bằng chứng:** GitHub Actions, pytest-html, Playwright Trace và screenshot

### Kết quả kiểm thử

| Môi trường | Passed | Failed | Error |
|---|---:|---:|---:|
| PROD (Chromium) | 26 | 0 | 0 |
| BUGGY (Chromium) | 15 | 10 | 1 |

Các trường hợp dưới đây được phát hiện thông qua việc chạy cùng bộ kiểm thử trên hai môi trường.

## 2. Danh sách lỗi

| Mã lỗi | Chức năng | Mô tả | Mức độ dự kiến |
|---|---|---|---|
| BUG-001 | Shopping Cart | Thành tiền dòng sản phẩm hiển thị sai | High |
| BUG-002 | Product Search | Tìm kiếm trả về sản phẩm không phù hợp | Medium |
| BUG-003 | Shopping Cart | Không hiển thị nút Continue Shopping | Medium |
| BUG-004 | Login | Form trống hiển thị thông báo lỗi không phù hợp | Medium |
| BUG-005 | Add to Cart | Hiển thị thông báo lỗi khi thêm sản phẩm | Medium |

---

## BUG-001: Thành tiền dòng sản phẩm hiển thị sai

**Chức năng:** Shopping Cart
**Mức độ:** High
**Test phát hiện:** `tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price`

### Các bước tái hiện

1. Truy cập ứng dụng Toolshop BUGGY.
2. Tìm kiếm sản phẩm `Claw Hammer`.
3. Mở trang chi tiết sản phẩm.
4. Chọn số lượng 2.
5. Thêm sản phẩm vào giỏ hàng.
6. Mở giỏ hàng và kiểm tra cột thành tiền.

### Kết quả mong đợi

Đơn giá $11.48, số lượng 2, thành tiền dòng sản phẩm phải là $22.96.

### Kết quả thực tế

Cột thành tiền của dòng sản phẩm hiển thị `$00.00`, mặc dù tổng giỏ hàng phía dưới vẫn hiển thị `$22.96`.

### Đối chiếu

- PROD: PASS
- BUGGY: FAIL

### Bằng chứng

![BUG-001: Thành tiền dòng sản phẩm sai](screenshots/bugs/BUG-001.png)

**Ghi chú:** Các test BDD với số lượng 1 và 2 cũng phát hiện cùng hiện tượng. Chỉ tính đây là một lỗi độc lập.

---

## BUG-002: Tìm kiếm trả về sản phẩm không phù hợp

**Chức năng:** Product Search API
**Mức độ:** Medium
**Test phát hiện:** `tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`

### Các bước tái hiện

1. Truy cập môi trường BUGGY.
2. Gửi yêu cầu tìm kiếm sản phẩm qua API `/products/search` với từ khóa `wrench`.
3. Kiểm tra danh sách tên sản phẩm trả về.

### Kết quả mong đợi

Theo điều kiện kiểm thử, các tên sản phẩm trả về phải chứa từ khóa `wrench`.

### Kết quả thực tế

API trả về:

- Adjustable Wrench
- Angled Spanner
- Phillips Screwdriver
- Circular Saw

Trong đó có những sản phẩm không phù hợp với từ khóa tìm kiếm, đặc biệt là `Phillips Screwdriver` và `Circular Saw`.

### Đối chiếu

- PROD: PASS
- BUGGY: FAIL

### Bằng chứng

![BUG-002: API tìm kiếm trả về sản phẩm không phù hợp](screenshots/bugs/BUG-002.png)

**Lưu ý:** Cần đối chiếu đặc tả tìm kiếm để xác nhận quy tắc khớp từ khóa chính xác.

---

## BUG-003: Thiếu nút Continue Shopping trong giỏ hàng

**Chức năng:** Shopping Cart
**Mức độ:** Medium
**Test phát hiện:** `tests/ui/test_regression.py::test_cart_continue_shopping_returns_home`

### Các bước tái hiện

1. Truy cập Toolshop BUGGY.
2. Thêm sản phẩm `Claw Hammer` vào giỏ hàng.
3. Mở trang giỏ hàng.
4. Kiểm tra nút `Continue Shopping`.

### Kết quả mong đợi

Trang giỏ hàng hiển thị nút `Continue Shopping`, cho phép người dùng quay lại trang chủ để tiếp tục mua sắm.

### Kết quả thực tế

Trang giỏ hàng hiển thị nút `Proceed to checkout` nhưng không tìm thấy nút `Continue Shopping` như test mong đợi.

### Đối chiếu

- PROD: PASS
- BUGGY: FAIL

### Bằng chứng

![BUG-003: Thiếu nút Continue Shopping](screenshots/bugs/BUG-003.png)

---

## BUG-004: Form đăng nhập trống hiển thị lỗi không phù hợp

**Chức năng:** Login Validation
**Mức độ:** Medium
**Test phát hiện:** `tests/ui/test_regression.py::test_login_empty_form_shows_required_errors`

### Các bước tái hiện

1. Truy cập trang đăng nhập Toolshop BUGGY.
2. Để trống trường Email.
3. Để trống trường Password.
4. Nhấn nút `Login`.
5. Quan sát thông báo lỗi.

### Kết quả mong đợi

Hệ thống hiển thị thông báo yêu cầu nhập Email và Password tại các trường bắt buộc.

### Kết quả thực tế

Hệ thống hiển thị thông báo chung:

`Invalid email or password`

Không thấy thông báo lỗi bắt buộc tương ứng với các trường còn trống.

### Đối chiếu

- PROD: PASS
- BUGGY: FAIL

### Bằng chứng

![BUG-004: Form đăng nhập trống báo lỗi không phù hợp](screenshots/bugs/BUG-004.png)

---

## BUG-005: Hiển thị thông báo lỗi khi thêm sản phẩm vào giỏ hàng

**Chức năng:** Add to Cart
**Mức độ:** Medium
**Test phát hiện:** `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart[chromium]`

### Các bước tái hiện

1. Truy cập Toolshop BUGGY.
2. Mở trang chi tiết sản phẩm `Claw Hammer`.
3. Nhấn `Add to cart`.
4. Quan sát thông báo xuất hiện.

### Kết quả mong đợi

Hệ thống hiển thị thông báo:

`Product added to shopping cart`

### Kết quả thực tế

Playwright ghi nhận thông báo:

`Oeps, something went wrong.`

Ảnh chụp giao diện cho thấy biểu tượng giỏ hàng có số lượng sản phẩm. Vì vậy, lỗi được mô tả là thông báo phản hồi không phù hợp, chưa kết luận thao tác thêm vào giỏ hoàn toàn thất bại.

### Đối chiếu

- PROD: PASS
- BUGGY: FAIL

### Bằng chứng

![BUG-005: Thông báo lỗi khi thêm sản phẩm](screenshots/bugs/BUG-005.png)

---

## 3. Tổng kết

Qua quá trình chạy kiểm thử tự động trên PROD và BUGGY, nhóm đã ghi nhận 5 trường hợp lỗi ứng viên thuộc các chức năng:

- Giỏ hàng và tính thành tiền.
- Tìm kiếm sản phẩm.
- Điều hướng tiếp tục mua sắm.
- Kiểm tra dữ liệu đăng nhập.
- Thông báo khi thêm sản phẩm vào giỏ hàng.

Các trường hợp đều có test tương ứng PASS trên PROD và FAIL trên BUGGY. Bằng chứng được lưu trong thư mục `docs/screenshots/bugs/`.

Nhóm cần tiếp tục đối chiếu đặc tả nghiệp vụ để xác nhận tính độc lập và tính hợp lệ của từng lỗi trước khi chốt báo cáo.

## 4. Tham chiếu CI

- Pull Request: https://github.com/vensson/toolshop-automation-SonSy/pull/7
- GitHub Actions: https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402
- Artifact: `report-buggy`, `report-chromium`
