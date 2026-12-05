# Toolshop Automation Testing – SonSy

[![CI](https://github.com/vensson/toolshop-automation-SonSy/actions/workflows/ci.yml/badge.svg)](https://github.com/vensson/toolshop-automation-SonSy/actions)

Bộ kiểm thử tự động cho ứng dụng thương mại điện tử [Toolshop (Practice Software Testing)](https://practicesoftwaretesting.com) sử dụng **Python**, **Pytest**, **Playwright** và **pytest-bdd**, tổ chức theo mô hình **Page Object Model (POM)** và chạy CI/CD trên **GitHub Actions**.

- **Repository:** https://github.com/vensson/toolshop-automation-SonSy
- **Báo cáo lỗi BUGGY:** [docs/BUG_REPORT.md](docs/BUG_REPORT.md)

## 1. Phân công công việc

| Thành viên | Tài khoản GitHub | Phần phụ trách |
|---|---|---|
| Phan Văn Sơn | `vensson` | Khung dự án (`pages/`, `conftest.py`), Smoke/Regression/API/Route tests ban đầu, Cart BDD, Docker Compose (`toolshop/`), CI & BUGGY job (`ci.yml`), ảnh bằng chứng và báo cáo BUGGY ban đầu |
| Hoàng Văn Sỹ | `Hoangvasy` | Review & merge Pull Request (#1, #2, #3, #5, #6, #7), sửa encoding `BUG_REPORT.md`, bổ sung tài liệu chạy PROD/BUGGY, hoàn thiện các test còn thiếu (thanh trượt giá, upload file có kiểm chứng AI, tab mới GitHub, phân trang, chính tả header, mock 500, API `/status`, password leak, login token) và chuẩn hóa bảng test case |

## 2. Hướng dẫn cài đặt và chạy

### Cài đặt môi trường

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

### Chạy kiểm thử trên PROD (môi trường chuẩn theo `.env`)

```bash
pytest -n 2 -v                        # chạy toàn bộ 35 test song song (35 passed)
pytest -m smoke -v                    # chạy bộ smoke (5 passed)
pytest -m api -v                      # chạy toàn bộ API tests (13 passed)
pytest tests/bdd -v                   # chạy kịch bản BDD (2 passed)
pytest tests/ui -n 2 -v               # chạy toàn bộ UI & route tests (20 passed)
```

### Chạy kiểm thử trên BUGGY (tìm lỗi hồi quy)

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

### Lý do chọn cấu hình chạy song song và rerun

| Ở đâu | Cấu hình | Vì sao chọn |
|---|---|---|
| Máy cá nhân (site công khai) | `-n 2` (tối đa `-n 4`) | Nhanh hơn chạy tuần tự; tránh `-n auto` mở quá nhiều trình duyệt vào site công khai gây nghẽn / rate-limit hoặc `Page.goto: Timeout`. |
| CI, job `test` (PROD) | `-n 2 --reruns 1` | Runner GitHub có 2 nhân CPU (`-n 2`). Chạy lại 1 lần để vượt nhiễu mạng tạm thời; đỏ cả 2 lần mới là lỗi thật. |
| CI, job `buggy` (BUGGY) | `-n 2` (không rerun) | Lỗi thật trên BUGGY không tự biến mất khi chạy lại, bỏ rerun giúp job chạy nhanh và phản ánh đúng lỗi. |

## 3. Bảng test case (35 test cases)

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
| TC-BDD-01 | Giỏ hàng | Scenario Outline tính tiền `Claw Hammer` qty `1` | Mở `/` → mở `Claw Hammer` → thêm qty `1` → mở giỏ | `Claw Hammer`, qty `1` | Giỏ chứa `Claw Hammer`, tiền dòng và tổng = `đơn giá × 1` |
| TC-BDD-02 | Giỏ hàng | Scenario Outline tính tiền `Claw Hammer` qty `2` | Mở `/` → mở `Claw Hammer` → thêm qty `2` → mở giỏ | `Claw Hammer`, qty `2` | Giỏ chứa `Claw Hammer`, tiền dòng và tổng = `đơn giá × 2` |

## 4. Kết quả CI và Trace Viewer

**CI xanh cả 3 trình duyệt (`chromium`, `firefox`, `webkit`):**

![CI xanh](docs/screenshots/ci-green.png)

**Playwright Trace Viewer:**

![Trace Viewer](docs/screenshots/trace-viewer.png)

## 5. Sử dụng AI

Nhóm có sử dụng AI hỗ trợ viết test upload tệp đính kèm (`tests/ui/test_contact_upload.py`) và tổng hợp tài liệu, áp dụng quy trình 2 commit (commit bản AI sinh nguyên vẹn trước → soát lỗi theo bảng kiểm tra → sửa và commit lần hai):

| Test / Nội dung | Công cụ | AI viết gì | Sai ở đâu | Nhóm sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_attachment_with_content_is_rejected` (`tests/ui/test_contact_upload.py`) | Antigravity AI Agent | Sinh test gửi file `note.txt` có nội dung qua `ContactPage` | Thiếu `pytestmark` (`ui`, `regression`), thiếu docstring 3 ý, dùng `assert contact.errors.first.is_visible()` (không tự chờ và không kiểm tra chữ lỗi) | Thêm `pytestmark`, bổ sung docstring 3 ý (`Goal`, `Precondition`, `Expected`), siết assertion thành `expect(contact.errors).to_have_text(["File should be empty."])` | `dd47175` (AI draft) → `ed314be` (sửa) |
| Phân tích log & soạn thảo tài liệu Sprint 3 (`README.md`) | ChatGPT | Phân tích log pytest BUGGY, đề xuất phân loại lỗi và bản nháp README | Gộp nhầm 10 fail thành 10 lỗi; ghi dễ hiểu nhầm tổng giỏ hàng sai `$0.00`; chưa phân biệt lỗi thông báo toast với thất bại thêm giỏ | Gộp các test cùng nguyên nhân thành lỗi độc lập; phân tách rõ cột dòng `$00.00` vs tổng `$22.96`; mô tả đúng lỗi thông báo toast | `a3e8878` (AI draft) → `6a26f0a` (sửa) |

## 6. Báo cáo lỗi trên BUGGY

Chạy nguyên bộ 35 test trên hai môi trường (không sửa test và assertion):
- **PROD (`-n 2`)**: `35 passed, 0 failed`
- **BUGGY (`-n 2`)**: `19 passed, 15 failed, 1 error` → ghi nhận **11 lỗi thật độc lập** (`BUG-001`..`BUG-011`) kèm ảnh bằng chứng và bảng phân loại *Không tính* tại [docs/BUG_REPORT.md](docs/BUG_REPORT.md).
