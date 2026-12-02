
# Toolshop Automation Testing – SonSy

[![CI](https://github.com/vensson/toolshop-automation-SonSy/actions/workflows/ci.yml/badge.svg)](https://github.com/vensson/toolshop-automation-SonSy/actions)

Dự án kiểm thử tự động website Toolshop bằng Python, Pytest và Playwright.

**Nhóm:** SonSy  
**Giai đoạn:** Sprint 2B & Sprint 3  
**Repository:** https://github.com/vensson/toolshop-automation-SonSy

---

## 1. Giới thiệu dự án

Toolshop Automation Testing là dự án thực hành kiểm thử tự động website thương mại điện tử Toolshop.

Dự án áp dụng các kỹ thuật:

- Kiểm thử giao diện người dùng (UI Testing).
- Kiểm thử API (API Testing).
- Kiểm thử theo hành vi (BDD).
- Page Object Model (POM).
- Kiểm thử hồi quy (Regression Testing).
- Tích hợp liên tục (Continuous Integration).
- Phân tích lỗi bằng Playwright Trace và báo cáo HTML.

Trong Sprint 2B, nhóm tập trung xây dựng kịch bản BDD, triển khai CI và kiểm thử đa trình duyệt.

Trong Sprint 3, nhóm mở rộng quy trình bằng cách chạy cùng bộ kiểm thử trên hai môi trường PROD và BUGGY nhằm phát hiện và báo cáo các lỗi chức năng.

## 2. Thành viên và phân công

| Thành viên | Vai trò được phân công |
|---|---|
| Phan Văn Sơn | Phát triển test tự động, BDD, cấu hình CI, chạy kiểm thử PROD và BUGGY |
| Sỹ | Rà soát test case, phân tích lỗi nghiệp vụ, kiểm tra báo cáo và minh chứng |

Bảng trên thể hiện phân công trách nhiệm của nhóm. Tiến độ và đóng góp thực tế được ghi nhận thông qua Git và Pull Request.

## 3. Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Ngôn ngữ lập trình kiểm thử |
| Pytest | Framework kiểm thử |
| Playwright | Tự động hóa trình duyệt |
| pytest-bdd | Triển khai kịch bản BDD |
| Gherkin | Mô tả hành vi kiểm thử |
| Page Object Model | Tổ chức và tái sử dụng mã kiểm thử |
| Docker Compose | Khởi chạy môi trường Toolshop |
| GitHub Actions | Tự động hóa CI |
| pytest-html | Tạo báo cáo HTML |
| Playwright Trace Viewer | Phân tích quá trình thực thi test |
| Git và GitHub | Quản lý phiên bản và cộng tác |

---

# PHẦN I – SPRINT 2B

## 4. Mục tiêu Sprint 2B

Sprint 2B tập trung vào:

1. Xây dựng kịch bản kiểm thử theo cú pháp Gherkin.
2. Sử dụng pytest-bdd để liên kết kịch bản với Python.
3. Kiểm tra thành tiền sản phẩm với nhiều số lượng khác nhau.
4. Áp dụng Page Object Model.
5. Thiết lập môi trường bằng Docker Compose.
6. Chạy kiểm thử trên Chromium, Firefox và WebKit.
7. Thu thập báo cáo HTML và Playwright Trace.

## 5. Nội dung kiểm thử BDD

Nhóm sử dụng Scenario Outline để kiểm tra thành tiền của sản phẩm Claw Hammer trong giỏ hàng.

### Quy trình kiểm thử

1. Truy cập danh sách sản phẩm.
2. Chọn sản phẩm Claw Hammer.
3. Chọn số lượng sản phẩm.
4. Thêm sản phẩm vào giỏ hàng.
5. Kiểm tra tên, số lượng và giá.
6. So sánh thành tiền thực tế với giá trị mong đợi.

Công thức kiểm tra:

**Thành tiền = Đơn giá × Số lượng**

### Các trường hợp BDD

| Test case | Sản phẩm | Số lượng | Thành tiền mong đợi |
|---|---|---:|---:|
| BDD-01 | Claw Hammer | 1 | $11.48 |
| BDD-02 | Claw Hammer | 2 | $22.96 |

### Kết quả Sprint 2B

| Hạng mục | Kết quả |
|---|---|
| Bộ kiểm thử | 26 PASSED |
| Kịch bản BDD | 2 PASSED trong lần chạy toàn bộ |
| CI đa trình duyệt | Có minh chứng ba job thành công |

Một lần chạy riêng bộ BDD từng gặp timeout khi tải trang. Kết quả này được ghi nhận trong Pull Request để theo dõi.

### Minh chứng Sprint 2B

**GitHub Actions – Ba trình duyệt thành công**

![CI Green](docs/screenshots/ci-green.png)

**Playwright Trace Viewer**

![Trace Viewer](docs/screenshots/trace-viewer.png)

**Pull Request Sprint 2B:**

[PR #3 – BDD and CI Workflow](https://github.com/vensson/toolshop-automation-SonSy/pull/3)

---

# PHẦN II – SPRINT 3

## 6. Mục tiêu Sprint 3

Sprint 3 tập trung vào kiểm thử hồi quy và phát hiện lỗi trên phiên bản BUGGY của Toolshop.

Các mục tiêu chính:

1. Giữ nguyên bộ kiểm thử đã xây dựng.
2. Chạy bộ kiểm thử trên PROD.
3. Chạy cùng bộ kiểm thử trên BUGGY.
4. So sánh kết quả giữa hai môi trường.
5. Phân tích các trường hợp thất bại.
6. Ghi nhận lỗi và ảnh minh chứng.
7. Hoàn thiện tài liệu và minh chứng sử dụng AI.

Nguyên tắc đánh giá lỗi:

- Test tương ứng PASS trên PROD.
- Test FAIL trên BUGGY.
- Có bằng chứng thực tế.
- Lỗi phải phản ánh sai lệch chức năng hoặc quy tắc nghiệp vụ.
- Nhiều test phát hiện cùng một nguyên nhân chỉ được tính là một lỗi độc lập.

## 7. Hướng dẫn cài đặt và chạy kiểm thử

### Bước 1: Clone repository

```bash
git clone https://github.com/vensson/toolshop-automation-SonSy.git
cd toolshop-automation-SonSy
```

### Bước 2: Tạo môi trường Python

Trên macOS / Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Trên Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Bước 3: Cài đặt thư viện

```powershell
python -m pip install -r requirements.txt
```

### Bước 4: Cài đặt trình duyệt Playwright

```powershell
python -m playwright install
```

### Bước 5: Cấu hình môi trường

Sao chép `.env.example` thành `.env` (không commit `.env` chứa thông tin riêng tư hoặc token):

```bash
# macOS / Linux
cp .env.example .env
```

```powershell
# Windows PowerShell
copy .env.example .env
```

Dự án sử dụng các biến cấu hình:

- `BASE_URL`: Địa chỉ ứng dụng Toolshop.
- `API_URL`: Địa chỉ API.
- `SPRINT`: Phiên bản ứng dụng cần kiểm thử (`sprint5` cho PROD, `sprint5-with-bugs` cho BUGGY trên Docker/CI).
- `ROUTE_PREFIX`: Tiền tố đường dẫn của ứng dụng (trống với PROD, `/#` với BUGGY).

### Bước 6: Khởi động ứng dụng

Sử dụng Docker Compose theo cấu hình của repository để khởi động môi trường Toolshop.

Đảm bảo ứng dụng và API đã sẵn sàng trước khi chạy test.

### Bước 7: Chạy kiểm thử

Chạy toàn bộ:

```powershell
pytest -v
```

Chạy BDD:

```powershell
pytest tests/bdd -v
```

Chạy API:

```powershell
pytest tests/api -v
```

Chạy UI:

```powershell
pytest tests/ui -v
```

Chạy trên Chromium:

```powershell
pytest tests/ui --browser chromium -v
```

### Chạy PROD và BUGGY

**1. Chạy trên máy local với môi trường PROD (theo `.env` mặc định):**

```bash
pytest -v
```

**2. Chạy trên máy local với môi trường BUGGY:**

Trên macOS / Linux:

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -v
```

Trên Windows PowerShell:

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"; $env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"; $env:ROUTE_PREFIX="/#"; pytest -v
```

**3. Chạy trên CI (GitHub Actions + Docker Compose):**

Workflow `.github/workflows/ci.yml` khởi chạy Toolshop cục bộ qua Docker (`SPRINT=sprint5` cho PROD, `SPRINT=sprint5-with-bugs` và `ROUTE_PREFIX=/#` cho BUGGY) và chạy cùng bộ kiểm thử để đối chiếu kết quả giữa hai môi trường.

## 8. Continuous Integration – GitHub Actions

Workflow:

`.github/workflows/ci.yml`

Quy trình CI:

1. Checkout repository.
2. Chuẩn bị Python và thư viện.
3. Khởi động môi trường ứng dụng bằng Docker Compose.
4. Cài đặt Playwright.
5. Chạy kiểm thử.
6. Tạo báo cáo.
7. Lưu artifact.
8. Đối chiếu kết quả PROD và BUGGY.

### Các job kiểm thử

| Job | Môi trường | Vai trò |
|---|---|---|
| test (chromium) | PROD | Kiểm thử trên Chromium |
| test (firefox) | PROD | Kiểm thử trên Firefox |
| test (webkit) | PROD | Kiểm thử trên WebKit |
| regression on BUGGY | BUGGY | Phát hiện lỗi hồi quy |

Job BUGGY được thiết kế để phát hiện các test thất bại có chủ đích, không phải status check bắt buộc để bảo vệ nhánh main.

Ba job PROD là cơ sở đánh giá chất lượng bộ kiểm thử.

## 9. Kết quả CI Sprint 3

Kết quả từ GitHub Actions ngày 01/12/2026:

| Môi trường | Passed | Failed | Error |
|---|---:|---:|---:|
| PROD – Chromium | 26 | 0 | 0 |
| BUGGY | 15 | 10 | 1 |

Ba job PROD trên Chromium, Firefox và WebKit đều thành công.

Job BUGGY phát hiện 10 trường hợp FAIL và 1 ERROR.

Các kết quả thất bại được phân tích để xác định lỗi độc lập, tránh tính trùng nhiều test cùng nguyên nhân.

**Minh chứng:**

[GitHub Actions Run #46633084402](https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402)

## 10. Bảng test case Sprint 3

| ID | Chức năng | Nội dung kiểm thử | PROD | BUGGY |
|---|---|---|---|---|
| TC-01 | Shopping Cart | Kiểm tra thành tiền dòng sản phẩm | PASS | FAIL |
| TC-02 | Product Search | Tìm kiếm từ khóa wrench | PASS | FAIL |
| TC-03 | Shopping Cart | Kiểm tra Continue Shopping | PASS | FAIL |
| TC-04 | Login | Kiểm tra form đăng nhập trống | PASS | FAIL |
| TC-05 | Add to Cart | Kiểm tra thông báo thêm sản phẩm | PASS | FAIL |

### Các test tự động tương ứng

**TC-01**

`tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price`

**TC-02**

`tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`

**TC-03**

`tests/ui/test_regression.py::test_cart_continue_shopping_returns_home`

**TC-04**

`tests/ui/test_regression.py::test_login_empty_form_shows_required_errors`

**TC-05**

`tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart`

## 11. Báo cáo lỗi Sprint 3

Nhóm ghi nhận 5 lỗi ứng viên từ quá trình đối chiếu PROD và BUGGY.

| Mã lỗi | Mô tả | Mức độ dự kiến |
|---|---|---|
| BUG-001 | Thành tiền dòng sản phẩm hiển thị sai | High |
| BUG-002 | Tìm kiếm trả về sản phẩm không phù hợp | Medium |
| BUG-003 | Thiếu nút Continue Shopping | Medium |
| BUG-004 | Form đăng nhập trống báo lỗi không phù hợp | Medium |
| BUG-005 | Hiển thị thông báo lỗi khi thêm sản phẩm | Medium |

### BUG-001: Thành tiền dòng sản phẩm

Với Claw Hammer, đơn giá $11.48 và số lượng 2, thành tiền mong đợi là $22.96.

Trên BUGGY, cột thành tiền dòng sản phẩm hiển thị $00.00 trong khi tổng giỏ hàng vẫn là $22.96.

### BUG-002: Tìm kiếm sản phẩm

Tìm kiếm `wrench` trả về cả Phillips Screwdriver và Circular Saw.

Test kiểm tra điều kiện tên sản phẩm chứa từ khóa đã thất bại.

### BUG-003: Continue Shopping

Trang giỏ hàng không hiển thị nút Continue Shopping như test mong đợi.

### BUG-004: Login Validation

Khi gửi form đăng nhập trống, ứng dụng hiển thị `Invalid email or password` thay vì thông báo yêu cầu nhập các trường bắt buộc.

### BUG-005: Add to Cart

Khi thêm Claw Hammer vào giỏ, test ghi nhận thông báo `Oeps, something went wrong.` thay vì thông báo thành công.

Bằng chứng hiện tại phản ánh lỗi thông báo, chưa chứng minh thao tác thêm vào giỏ hoàn toàn thất bại.

### Báo cáo chi tiết

[BUG_REPORT.md – Xem các bước tái hiện và ảnh minh chứng](docs/BUG_REPORT.md)

Các lỗi được ghi nhận là ứng viên dựa trên kết quả kiểm thử và cần đối chiếu đặc tả nghiệp vụ trước khi xác nhận cuối cùng.

## 12. Minh chứng Sprint 3

### 12.1. Kết quả GitHub Actions

[GitHub Actions – PROD và BUGGY](https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402)

### 12.2. Ảnh minh chứng lỗi

**BUG-001 – Thành tiền dòng sản phẩm**

![BUG-001](docs/screenshots/bugs/BUG-001.png)

**BUG-002 – Tìm kiếm sản phẩm**

![BUG-002](docs/screenshots/bugs/BUG-002.png)

**BUG-003 – Continue Shopping**

![BUG-003](docs/screenshots/bugs/BUG-003.png)

**BUG-004 – Login Validation**

![BUG-004](docs/screenshots/bugs/BUG-004.png)

**BUG-005 – Add to Cart**

![BUG-005](docs/screenshots/bugs/BUG-005.png)

### 12.3. Playwright Trace

Các trace của test thất bại được lưu trong artifact `report-buggy`.

Trace Viewer hỗ trợ phân tích:

- Các thao tác trên giao diện.
- Trạng thái trang khi test thất bại.
- Thông báo lỗi.
- Quá trình thực thi test.

## 13. Sử dụng AI và đánh giá kết quả

Nhóm sử dụng ChatGPT để hỗ trợ:

- Phân tích log pytest.
- Đối chiếu kết quả PROD và BUGGY.
- Đề xuất cách phân loại lỗi.
- Soạn thảo nội dung báo cáo.
- Rà soát cách mô tả kết quả kiểm thử.

AI đóng vai trò hỗ trợ phân tích và soạn thảo. Kết quả được kiểm tra lại dựa trên test, log và ảnh minh chứng.

### Quy trình hai commit

**Commit 1 – Bản đề xuất ban đầu của AI**

[a3e8878 – Initial AI-generated README draft](https://github.com/vensson/toolshop-automation-SonSy/commit/a3e8878)

**Commit 2 – Bản rà soát và hiệu chỉnh**

[6a26f0a – Review and correct AI-generated README](https://github.com/vensson/toolshop-automation-SonSy/commit/6a26f0a)

### Bảng đánh giá và hiệu chỉnh AI

| Nội dung AI đề xuất | Vấn đề | Cách hiệu chỉnh |
|---|---|---|
| 10 test FAIL tương ứng 10 lỗi | Nhiều test có thể phát hiện cùng một lỗi | Gộp các test cùng nguyên nhân |
| Thành tiền giỏ hàng bằng $0.00 | Dễ hiểu nhầm toàn bộ tổng giỏ hàng sai | Xác định chỉ cột thành tiền dòng sản phẩm sai |
| Thêm sản phẩm vào giỏ thất bại | Chưa có đủ bằng chứng thao tác thất bại | Mô tả là lỗi thông báo phản hồi |
| 5 lỗi đều được xác nhận | Kết quả FAIL chưa đủ xác nhận lỗi nghiệp vụ | Ghi nhận lỗi ứng viên và tiếp tục đối chiếu đặc tả |

### Bài học từ việc sử dụng AI

AI giúp tiết kiệm thời gian phân tích log và chuẩn bị tài liệu, nhưng không thay thế quá trình xác minh.

Nhóm cần kiểm tra lại kết quả bằng chứng thực tế và không kết luận một lỗi chỉ dựa vào thông báo FAIL.

---

## 14. Pull Request và liên kết dự án

| Nội dung | Liên kết |
|---|---|
| Repository | [Toolshop Automation – SonSy](https://github.com/vensson/toolshop-automation-SonSy) |
| GitHub Actions | [Xem workflow](https://github.com/vensson/toolshop-automation-SonSy/actions) |
| Sprint 2B | [Pull Request #3](https://github.com/vensson/toolshop-automation-SonSy/pull/3) |
| Sprint 3 | [Pull Request #7](https://github.com/vensson/toolshop-automation-SonSy/pull/7) |
| Báo cáo lỗi | [BUG_REPORT.md](docs/BUG_REPORT.md) |

---

**Automation Testing – Sprint 2B & Sprint 3 | Nhóm SonSy**
