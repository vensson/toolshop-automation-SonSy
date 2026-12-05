# Toolshop Automation Testing – SonSy

[![CI](https://github.com/vensson/toolshop-automation-SonSy/actions/workflows/ci.yml/badge.svg)](https://github.com/vensson/toolshop-automation-SonSy/actions)

Dự án kiểm thử tự động website thương mại điện tử [Practice Software Testing (Toolshop)](https://practicesoftwaretesting.com) bằng **Python**, **Pytest**, **Playwright** và **pytest-bdd**, tổ chức theo mô hình **Page Object Model (POM)** và tích hợp CI/CD trên **GitHub Actions**.

- **Repository:** https://github.com/vensson/toolshop-automation-SonSy
- **Báo cáo lỗi BUGGY (11 lỗi thật):** [docs/BUG_REPORT.md](docs/BUG_REPORT.md)

---

## 1. Phân công công việc

| Thành viên | Tài khoản GitHub | Phụ trách chính |
|---|---|---|
| Phan Văn Sơn | `vensson` | Khởi tạo khung POM (`pages/`, `conftest.py`), Smoke/Regression/API/Network tests ban đầu, Cart BDD, Docker Compose, GitHub Actions CI & BUGGY job, thu thập minh chứng và báo cáo BUGGY |
| Hoàng Văn Sỹ | `Hoangvasy` | Review & merge Pull Request (#1, #2, #3, #5, #6, #7), sửa encoding `BUG_REPORT.md`, bổ sung tài liệu chạy PROD/BUGGY, hoàn thiện các test còn thiếu (thanh trượt giá, upload file có kiểm chứng AI, tab mới GitHub, phân trang, chính tả header, mock 500, API `/status`, password leak, login token) và bảng test case |

---

## 2. Cấu trúc thư mục

```text
toolshop-automation-SonSy/
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml          # CI 3 trình duyệt (PROD) + job BUGGY
├── data/search_keywords.json     # Dữ liệu JSON cho test API data-driven
├── docs/
│   ├── BUG_REPORT.md             # Báo cáo 11 lỗi thật trên BUGGY + bảng phân loại
│   └── screenshots/              # Ảnh CI xanh, Trace Viewer và ảnh lỗi BUGGY
├── pages/                        # Page Object Model (BasePage + 7 trang con)
├── tests/
│   ├── api/                      # APIRequestContext tests (products, users, carts)
│   ├── bdd/                      # Feature Gherkin + pytest-bdd step definitions
│   └── ui/                       # Smoke, regression, filter, navigation, upload, network
├── toolshop/                     # Docker Compose dựng Toolshop cho CI
├── conftest.py                   # Fixtures: api, test_user, auth_token, auth_state, logged_in_page
├── pytest.ini                    # Markers & cấu hình pytest-bdd
├── requirements.txt              # Phiên bản thư viện cố định
└── .env.example                  # Mẫu biến môi trường (không commit .env)
```

---

## 3. Hướng dẫn cài đặt và chạy kiểm thử

### 3.1 Cài đặt môi trường

```bash
git clone https://github.com/vensson/toolshop-automation-SonSy.git
cd toolshop-automation-SonSy
```

**macOS / Linux:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

### 3.2 Chạy kiểm thử trên PROD (môi trường chuẩn theo `.env`)

```bash
pytest -n 2 -v                        # chạy toàn bộ 35 test song song (35 passed)
pytest -m smoke -v                    # chạy nhanh bộ smoke (5 passed)
pytest -m api -v                      # chạy toàn bộ API tests (13 passed)
pytest tests/bdd -v                   # chạy kịch bản BDD (2 passed)
pytest tests/ui -n 2 -v               # chạy toàn bộ UI & route tests (20 passed)
```

### 3.3 Chạy kiểm thử trên BUGGY (tìm lỗi hồi quy)

**macOS / Linux:**

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX=/# \
pytest -n 2 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

**Windows PowerShell:**

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -n 2 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

### 3.4 Lý do chọn cấu hình chạy song song & rerun

| Môi trường | Cấu hình | Vì sao chọn |
|---|---|---|
| Máy cá nhân (site công khai) | `-n 2` (tối đa `-n 4`) | Nhanh hơn chạy tuần tự; tránh `-n auto` mở quá nhiều trình duyệt cùng lúc gây nghẽn / rate-limit hoặc `Page.goto: Timeout` trên site công khai. |
| CI, job `test` (PROD) | `-n 2 --reruns 1` | Runner GitHub có 2 nhân CPU (`-n 2`). Chạy lại tối đa 1 lần để vượt nhiễu mạng tạm thời; đỏ cả 2 lần là lỗi thật. |
| CI, job `buggy` (BUGGY) | `-n 2` (không `--reruns`) | Lỗi thật trên BUGGY không tự biến mất khi chạy lại, bỏ rerun để job chạy nhanh và báo kết quả rõ ràng. |

---

## 4. Bảng Test Case (mỗi test một dòng – 35 test cases)

### 4.1 Giao diện & Mạng (`tests/ui/`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-UI-01 | Tìm kiếm | Smoke: tìm sản phẩm `pliers` | Mở `/` → nhập `pliers` và bấm Search → kiểm tra caption và tên SP | `pliers` | Mọi tên sản phẩm hiển thị chứa `pliers` |
| TC-UI-02 | Giỏ hàng | Smoke: thêm 3 `Claw Hammer` vào giỏ | Mở `/` → mở `Claw Hammer` → nhập qty `3` → bấm Add to cart | `Claw Hammer`, qty `3` | Toast báo thành công và badge giỏ hàng hiện `3` |
| TC-UI-03 | Xác thực | Smoke: đăng nhập sai bằng email không tồn tại | Mở `/auth/login` → nhập email lạ + mật khẩu sai → bấm Login | `nobody-here@example.com` | Hiện `Invalid email or password`, giữ URL `/auth/login` |
| TC-UI-04 | Liên hệ | Smoke: gửi form liên hệ trống | Mở `/contact` → không điền gì → bấm Send | *(trống)* | Hiện lỗi `Subject is required` và `Message is required` |
| TC-UI-05 | Tìm kiếm | Tìm từ khóa không tồn tại | Mở `/` → tìm `xyznonexistent123` → kiểm tra thông báo | `xyznonexistent123` | Hiện `There are no products found.` và 0 thẻ sản phẩm |
| TC-UI-06 | Sắp xếp | Sắp xếp sản phẩm theo giá tăng dần | Mở `/` → chọn `price,asc` → đọc danh sách giá | `price,asc` | Danh sách giá hiển thị theo thứ tự tăng dần |
| TC-UI-07 | Bộ lọc | Lọc theo danh mục `Hammer` | Mở `/` → tích checkbox `Hammer` → kiểm tra tên SP | `Hammer` | Mọi tên sản phẩm hiển thị chứa `hammer` |
| TC-UI-08 | Bộ lọc (Thanh trượt) | Thanh trượt giá tối đa `$20` | Mở `/` → nhấn `PageDown` 4 lần ở nút phải slider → kiểm tra giá | `presses=4` (`max=20`) | Slider ghi `20` và mọi sản phẩm hiển thị có giá `<= 20` |
| TC-UI-09 | Chi tiết SP | Kiểm tra tên và đơn giá sản phẩm | Mở `/` → mở `Claw Hammer` → kiểm tra tên và giá | `Claw Hammer` | Tên đúng `Claw Hammer`, đơn giá `> 0` |
| TC-UI-10 | Giỏ hàng | Kiểm tra thành tiền dòng sản phẩm | Mở `Claw Hammer` → thêm qty `2` → mở `/checkout` | `Claw Hammer`, qty `2` | Thành tiền dòng bằng `đơn giá × 2` |
| TC-UI-11 | Giỏ hàng | Điều hướng nút `Continue Shopping` | Thêm `Claw Hammer` → chờ badge `1` → mở giỏ → bấm Continue Shopping | `Claw Hammer` | Quay lại `/` và hiển thị lưới sản phẩm |
| TC-UI-12 | Xác thực | Form đăng nhập trống | Mở `/auth/login` → bấm Login khi để trống | *(trống)* | Hiện `Email is required` và `Password is required` |
| TC-UI-13 | Tài khoản | Tái sử dụng phiên đăng nhập (`storage_state`) | Dùng fixture `logged_in_page` mở `/account` | `auth_state` (`test_user`) | Tiêu đề `My account`, menu hiện `QA Bot` |
| TC-UI-14 | Điều hướng | Kiểm tra chính tả nhãn Header và nút Search | Mở `/` → kiểm tra text link Contact và nút Search | *(không)* | Link menu ghi `Contact`, nút tìm kiếm ghi `Search` |
| TC-UI-15 | Điều hướng (Tab mới) | Link GitHub chân trang mở tab mới | Mở `/` → bấm link `GitHub` ở footer | *(không)* | Tab mới mở repo `practice-software-testing`, tab cũ còn nguyên |
| TC-UI-16 | Phân trang | Hiển thị nút sang trang khi danh mục > 1 trang | Gọi API kiểm tra `total > per_page` → mở `/` | *(không)* | Nút `pagination-next` hiển thị |
| TC-UI-17 | Liên hệ (Tải tệp lên) | Từ chối tệp đính kèm không rỗng | Mở `/contact` → điền đủ form → đính kèm `note.txt` có chữ → bấm Send | `note.txt` (`"not empty"`) | Hiện đúng 1 lỗi `File should be empty.` |
| TC-UI-18 | Route / Mock | Chặn tải ảnh nhưng trang vẫn hiển thị SP | Dùng `page.route` abort request ảnh → mở `/` | Regex đuôi ảnh | Lưới sản phẩm vẫn hiện và đã chặn request ảnh |
| TC-UI-19 | Route / Mock | Giả lập danh sách sản phẩm rỗng | Mock `/products` trả `EMPTY_PAGE` → mở `/` | `EMPTY_PAGE` (`total: 0`) | Hiện `There are no products found.` và 0 thẻ sản phẩm |
| TC-UI-20 | Route / Mock | Giả lập API `/products` lỗi `500` | Mock `/products` trả HTTP `500` → mở `/` | `status=500` | 0 thẻ sản phẩm và ô tìm kiếm vẫn nhập được |

### 4.2 API (`tests/api/`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-API-01 | Health | Smoke: kiểm tra API hoạt động | Gọi `GET /status` | *(không)* | HTTP `200`, `app_name == "Toolshop"` |
| TC-API-02 | Products | Kiểm tra cấu trúc JSON danh sách SP | Gọi `GET /products?page=1` | `page=1` | HTTP `200`, đủ khóa phân trang, mỗi SP có `id`, `name`, `price > 0` |
| TC-API-03 | Search API | Tìm kiếm từ khóa `pliers` (JSON data-driven) | Đọc `data/search_keywords.json` → gọi `GET /products/search?q=pliers` | `pliers` | HTTP `200`, có kết quả và mọi tên chứa `pliers` |
| TC-API-04 | Search API | Tìm kiếm từ khóa `hammer` (JSON data-driven) | Đọc `data/search_keywords.json` → gọi `GET /products/search?q=hammer` | `hammer` | HTTP `200`, có kết quả và mọi tên chứa `hammer` |
| TC-API-05 | Search API | Tìm kiếm từ khóa `saw` (JSON data-driven) | Đọc `data/search_keywords.json` → gọi `GET /products/search?q=saw` | `saw` | HTTP `200`, có kết quả và mọi tên chứa `saw` |
| TC-API-06 | Search API | Tìm kiếm từ khóa `wrench` (JSON data-driven) | Đọc `data/search_keywords.json` → gọi `GET /products/search?q=wrench` | `wrench` | HTTP `200`, có kết quả và mọi tên chứa `wrench` |
| TC-API-07 | Error 4xx | Truy cập endpoint cần quyền không có token | Gọi `GET /users/me` không gửi header token | `/users/me` | HTTP `401` |
| TC-API-08 | Error 4xx | Truy cập sản phẩm không tồn tại | Gọi `GET /products/does-not-exist` | `/products/does-not-exist` | HTTP `404` |
| TC-API-09 | Users | Validation khi đăng ký body rỗng | Gọi `POST /users/register` với `{}` | `{}` | HTTP `422`, có lỗi `email` và `password` |
| TC-API-10 | Users | Phản hồi đăng ký không lộ mật khẩu | Gọi `POST /users/register` bằng tài khoản ngẫu nhiên | `new_email()`, `strong_password()` | HTTP `201`, không có khóa `password` trong JSON |
| TC-API-11 | Auth | Đăng nhập lấy bearer token | Gọi `POST /users/login` bằng `test_user` | `test_user` | HTTP `200`, `token_type == "bearer"`, có `access_token` |
| TC-API-12 | Users | Lấy thông tin cá nhân bằng token | Gọi `GET /users/me` kèm `auth_headers` | `auth_headers` | HTTP `200`, email trùng `test_user["email"]` |
| TC-API-13 | Cart | Thêm sản phẩm số lượng 2 vào giỏ qua API | Tạo giỏ `POST /carts` → `POST /carts/{id}` → `GET /carts/{id}` | Product đầu tiên, qty `2` | Lưu đúng 1 item với `quantity == 2` |

### 4.3 BDD (`tests/bdd/`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-BDD-01 | Giỏ hàng | Scenario Outline tính tiền `Claw Hammer` qty `1` | Mở `/` → mở `Claw Hammer` → thêm qty `1` → mở giỏ | `Claw Hammer`, qty `1` | Giỏ chứa `Claw Hammer`, tiền dòng và tổng = `đơn giá × 1` |
| TC-BDD-02 | Giỏ hàng | Scenario Outline tính tiền `Claw Hammer` qty `2` | Mở `/` → mở `Claw Hammer` → thêm qty `2` → mở giỏ | `Claw Hammer`, qty `2` | Giỏ chứa `Claw Hammer`, tiền dòng và tổng = `đơn giá × 2` |

---

## 5. Minh chứng CI/CD & Trace Viewer

**GitHub Actions – 3 trình duyệt PROD thành công (`chromium`, `firefox`, `webkit`):**

![CI Green](docs/screenshots/ci-green.png)

**Playwright Trace Viewer:**

![Trace Viewer](docs/screenshots/trace-viewer.png)

- Workflow CI: [.github/workflows/ci.yml](.github/workflows/ci.yml) (gồm job `test` ma trận 3 trình duyệt trên PROD và job `buggy` với `continue-on-error: true`, `SPRINT=sprint5-with-bugs`, `ROUTE_PREFIX=/#`).
- Chi tiết 11 lỗi thật phát hiện trên BUGGY cùng ảnh minh chứng và bảng phân loại xem tại: [docs/BUG_REPORT.md](docs/BUG_REPORT.md).

---

## 6. Sử dụng AI

Nhóm có sử dụng AI hỗ trợ viết test tải tệp đính kèm (`tests/ui/test_contact_upload.py`) và tổng hợp bảng đối chiếu tài liệu, tuân thủ quy trình 2 commit (commit bản AI sinh nguyên vẹn trước → soát lỗi theo bảng kiểm tra → sửa và commit lại):

| Test / Nội dung | Công cụ | AI viết gì | Sai ở đâu | Nhóm sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_attachment_with_content_is_rejected` (`tests/ui/test_contact_upload.py`) | Antigravity AI Agent | Sinh test gửi file `note.txt` có nội dung qua `ContactPage` | Thiếu `pytestmark` (`ui`, `regression`), thiếu docstring 3 ý, và dùng `assert contact.errors.first.is_visible()` (không tự chờ và không kiểm tra chữ lỗi) | Thêm `pytestmark`, bổ sung docstring 3 dòng (`Goal`, `Precondition`, `Expected`), siết assertion thành `expect(contact.errors).to_have_text(["File should be empty."])` | `dd47175` (AI draft) → `ed314be` (sửa) |
| Phân tích log & soạn thảo tài liệu Sprint 3 (`README.md`) | ChatGPT | Phân tích log pytest BUGGY, đề xuất phân loại lỗi và bản nháp README | Gộp nhầm 10 fail thành 10 lỗi; ghi dễ hiểu nhầm tổng giỏ hàng sai `$0.00`; chưa phân biệt lỗi thông báo toast với thất bại thêm giỏ hàng | Gộp các test cùng nguyên nhân thành lỗi độc lập; phân tách rõ cột dòng `$00.00` vs tổng `$22.96`; mô tả đúng lỗi thông báo toast | `a3e8878` (AI draft) → `6a26f0a` (sửa) |

---

## 7. Liên kết nhanh

- **Repository:** [vensson/toolshop-automation-SonSy](https://github.com/vensson/toolshop-automation-SonSy)
- **Báo cáo lỗi BUGGY:** [docs/BUG_REPORT.md](docs/BUG_REPORT.md)
- **GitHub Actions:** [Workflow CI](https://github.com/vensson/toolshop-automation-SonSy/actions)
- **Pull Requests:** [PR #3 (Sprint 2B)](https://github.com/vensson/toolshop-automation-SonSy/pull/3) | [PR #7 (Sprint 3)](https://github.com/vensson/toolshop-automation-SonSy/pull/7) | [PR #8 (Fix Docs)](https://github.com/vensson/toolshop-automation-SonSy/pull/8)
