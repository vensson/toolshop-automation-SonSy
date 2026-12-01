
# BĂO CĂO Lá»–I â€“ SPRINT 3

## 1. ThĂ´ng tin chung

- **Dá»± Ă¡n:** Toolshop Automation â€“ SonSy
- **CĂ´ng cá»¥:** Python, Pytest, Playwright, pytest-bdd
- **MĂ´i trÆ°á»ng kiá»ƒm thá»­:** PROD vĂ  BUGGY
- **NgĂ y kiá»ƒm thá»­:** 01/12/2026
- **Nguá»“n báº±ng chá»©ng:** GitHub Actions, pytest-html, Playwright Trace vĂ  screenshot

### Káº¿t quáº£ kiá»ƒm thá»­

| MĂ´i trÆ°á»ng | Passed | Failed | Error |
|---|---:|---:|---:|
| PROD (Chromium) | 26 | 0 | 0 |
| BUGGY (Chromium) | 15 | 10 | 1 |

CĂ¡c trÆ°á»ng há»£p dÆ°á»›i Ä‘Ă¢y Ä‘Æ°á»£c phĂ¡t hiá»‡n thĂ´ng qua viá»‡c cháº¡y cĂ¹ng bá»™ kiá»ƒm thá»­ trĂªn hai mĂ´i trÆ°á»ng.

## 2. Danh sĂ¡ch lá»—i

| MĂ£ lá»—i | Chá»©c nÄƒng | MĂ´ táº£ | Má»©c Ä‘á»™ dá»± kiáº¿n |
|---|---|---|---|
| BUG-001 | Shopping Cart | ThĂ nh tiá»n dĂ²ng sáº£n pháº©m hiá»ƒn thá»‹ sai | High |
| BUG-002 | Product Search | TĂ¬m kiáº¿m tráº£ vá» sáº£n pháº©m khĂ´ng phĂ¹ há»£p | Medium |
| BUG-003 | Shopping Cart | KhĂ´ng hiá»ƒn thá»‹ nĂºt Continue Shopping | Medium |
| BUG-004 | Login | Form trá»‘ng hiá»ƒn thá»‹ thĂ´ng bĂ¡o lá»—i khĂ´ng phĂ¹ há»£p | Medium |
| BUG-005 | Add to Cart | Hiá»ƒn thá»‹ thĂ´ng bĂ¡o lá»—i khi thĂªm sáº£n pháº©m | Medium |

---

## BUG-001: ThĂ nh tiá»n dĂ²ng sáº£n pháº©m hiá»ƒn thá»‹ sai

**Chá»©c nÄƒng:** Shopping Cart
**Má»©c Ä‘á»™:** High
**Test phĂ¡t hiá»‡n:** `tests/ui/test_regression.py::test_cart_line_price_matches_quantity_times_unit_price`

### CĂ¡c bÆ°á»›c tĂ¡i hiá»‡n

1. Truy cáº­p á»©ng dá»¥ng Toolshop BUGGY.
2. TĂ¬m kiáº¿m sáº£n pháº©m `Claw Hammer`.
3. Má»Ÿ trang chi tiáº¿t sáº£n pháº©m.
4. Chá»n sá»‘ lÆ°á»£ng 2.
5. ThĂªm sáº£n pháº©m vĂ o giá» hĂ ng.
6. Má»Ÿ giá» hĂ ng vĂ  kiá»ƒm tra cá»™t thĂ nh tiá»n.

### Káº¿t quáº£ mong Ä‘á»£i

ÄÆ¡n giĂ¡ $11.48, sá»‘ lÆ°á»£ng 2, thĂ nh tiá»n dĂ²ng sáº£n pháº©m pháº£i lĂ  $22.96.

### Káº¿t quáº£ thá»±c táº¿

Cá»™t thĂ nh tiá»n cá»§a dĂ²ng sáº£n pháº©m hiá»ƒn thá»‹ `$00.00`, máº·c dĂ¹ tá»•ng giá» hĂ ng phĂ­a dÆ°á»›i váº«n hiá»ƒn thá»‹ `$22.96`.

### Äá»‘i chiáº¿u

- PROD: PASS
- BUGGY: FAIL

### Báº±ng chá»©ng

![BUG-001: ThĂ nh tiá»n dĂ²ng sáº£n pháº©m sai](screenshots/bugs/BUG-001.png)

**Ghi chĂº:** CĂ¡c test BDD vá»›i sá»‘ lÆ°á»£ng 1 vĂ  2 cÅ©ng phĂ¡t hiá»‡n cĂ¹ng hiá»‡n tÆ°á»£ng. Chá»‰ tĂ­nh Ä‘Ă¢y lĂ  má»™t lá»—i Ä‘á»™c láº­p.

---

## BUG-002: TĂ¬m kiáº¿m tráº£ vá» sáº£n pháº©m khĂ´ng phĂ¹ há»£p

**Chá»©c nÄƒng:** Product Search API
**Má»©c Ä‘á»™:** Medium
**Test phĂ¡t hiá»‡n:** `tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`

### CĂ¡c bÆ°á»›c tĂ¡i hiá»‡n

1. Truy cáº­p mĂ´i trÆ°á»ng BUGGY.
2. Gá»­i yĂªu cáº§u tĂ¬m kiáº¿m sáº£n pháº©m qua API `/products/search` vá»›i tá»« khĂ³a `wrench`.
3. Kiá»ƒm tra danh sĂ¡ch tĂªn sáº£n pháº©m tráº£ vá».

### Káº¿t quáº£ mong Ä‘á»£i

Theo Ä‘iá»u kiá»‡n kiá»ƒm thá»­, cĂ¡c tĂªn sáº£n pháº©m tráº£ vá» pháº£i chá»©a tá»« khĂ³a `wrench`.

### Káº¿t quáº£ thá»±c táº¿

API tráº£ vá»:

- Adjustable Wrench
- Angled Spanner
- Phillips Screwdriver
- Circular Saw

Trong Ä‘Ă³ cĂ³ nhá»¯ng sáº£n pháº©m khĂ´ng phĂ¹ há»£p vá»›i tá»« khĂ³a tĂ¬m kiáº¿m, Ä‘áº·c biá»‡t lĂ  `Phillips Screwdriver` vĂ  `Circular Saw`.

### Äá»‘i chiáº¿u

- PROD: PASS
- BUGGY: FAIL

### Báº±ng chá»©ng

![BUG-002: API tĂ¬m kiáº¿m tráº£ vá» sáº£n pháº©m khĂ´ng phĂ¹ há»£p](screenshots/bugs/BUG-002.png)

**LÆ°u Ă½:** Cáº§n Ä‘á»‘i chiáº¿u Ä‘áº·c táº£ tĂ¬m kiáº¿m Ä‘á»ƒ xĂ¡c nháº­n quy táº¯c khá»›p tá»« khĂ³a chĂ­nh xĂ¡c.

---

## BUG-003: Thiáº¿u nĂºt Continue Shopping trong giá» hĂ ng

**Chá»©c nÄƒng:** Shopping Cart
**Má»©c Ä‘á»™:** Medium
**Test phĂ¡t hiá»‡n:** `tests/ui/test_regression.py::test_cart_continue_shopping_returns_home`

### CĂ¡c bÆ°á»›c tĂ¡i hiá»‡n

1. Truy cáº­p Toolshop BUGGY.
2. ThĂªm sáº£n pháº©m `Claw Hammer` vĂ o giá» hĂ ng.
3. Má»Ÿ trang giá» hĂ ng.
4. Kiá»ƒm tra nĂºt `Continue Shopping`.

### Káº¿t quáº£ mong Ä‘á»£i

Trang giá» hĂ ng hiá»ƒn thá»‹ nĂºt `Continue Shopping`, cho phĂ©p ngÆ°á»i dĂ¹ng quay láº¡i trang chá»§ Ä‘á»ƒ tiáº¿p tá»¥c mua sáº¯m.

### Káº¿t quáº£ thá»±c táº¿

Trang giá» hĂ ng hiá»ƒn thá»‹ nĂºt `Proceed to checkout` nhÆ°ng khĂ´ng tĂ¬m tháº¥y nĂºt `Continue Shopping` nhÆ° test mong Ä‘á»£i.

### Äá»‘i chiáº¿u

- PROD: PASS
- BUGGY: FAIL

### Báº±ng chá»©ng

![BUG-003: Thiáº¿u nĂºt Continue Shopping](screenshots/bugs/BUG-003.png)

---

## BUG-004: Form Ä‘Äƒng nháº­p trá»‘ng hiá»ƒn thá»‹ lá»—i khĂ´ng phĂ¹ há»£p

**Chá»©c nÄƒng:** Login Validation
**Má»©c Ä‘á»™:** Medium
**Test phĂ¡t hiá»‡n:** `tests/ui/test_regression.py::test_login_empty_form_shows_required_errors`

### CĂ¡c bÆ°á»›c tĂ¡i hiá»‡n

1. Truy cáº­p trang Ä‘Äƒng nháº­p Toolshop BUGGY.
2. Äá»ƒ trá»‘ng trÆ°á»ng Email.
3. Äá»ƒ trá»‘ng trÆ°á»ng Password.
4. Nháº¥n nĂºt `Login`.
5. Quan sĂ¡t thĂ´ng bĂ¡o lá»—i.

### Káº¿t quáº£ mong Ä‘á»£i

Há»‡ thá»‘ng hiá»ƒn thá»‹ thĂ´ng bĂ¡o yĂªu cáº§u nháº­p Email vĂ  Password táº¡i cĂ¡c trÆ°á»ng báº¯t buá»™c.

### Káº¿t quáº£ thá»±c táº¿

Há»‡ thá»‘ng hiá»ƒn thá»‹ thĂ´ng bĂ¡o chung:

`Invalid email or password`

KhĂ´ng tháº¥y thĂ´ng bĂ¡o lá»—i báº¯t buá»™c tÆ°Æ¡ng á»©ng vá»›i cĂ¡c trÆ°á»ng cĂ²n trá»‘ng.

### Äá»‘i chiáº¿u

- PROD: PASS
- BUGGY: FAIL

### Báº±ng chá»©ng

![BUG-004: Form Ä‘Äƒng nháº­p trá»‘ng bĂ¡o lá»—i khĂ´ng phĂ¹ há»£p](screenshots/bugs/BUG-004.png)

---

## BUG-005: Hiá»ƒn thá»‹ thĂ´ng bĂ¡o lá»—i khi thĂªm sáº£n pháº©m vĂ o giá» hĂ ng

**Chá»©c nÄƒng:** Add to Cart
**Má»©c Ä‘á»™:** Medium
**Test phĂ¡t hiá»‡n:** `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart[chromium]`

### CĂ¡c bÆ°á»›c tĂ¡i hiá»‡n

1. Truy cáº­p Toolshop BUGGY.
2. Má»Ÿ trang chi tiáº¿t sáº£n pháº©m `Claw Hammer`.
3. Nháº¥n `Add to cart`.
4. Quan sĂ¡t thĂ´ng bĂ¡o xuáº¥t hiá»‡n.

### Káº¿t quáº£ mong Ä‘á»£i

Há»‡ thá»‘ng hiá»ƒn thá»‹ thĂ´ng bĂ¡o:

`Product added to shopping cart`

### Káº¿t quáº£ thá»±c táº¿

Playwright ghi nháº­n thĂ´ng bĂ¡o:

`Oeps, something went wrong.`

áº¢nh chá»¥p giao diá»‡n cho tháº¥y biá»ƒu tÆ°á»£ng giá» hĂ ng cĂ³ sá»‘ lÆ°á»£ng sáº£n pháº©m. VĂ¬ váº­y, lá»—i Ä‘Æ°á»£c mĂ´ táº£ lĂ  thĂ´ng bĂ¡o pháº£n há»“i khĂ´ng phĂ¹ há»£p, chÆ°a káº¿t luáº­n thao tĂ¡c thĂªm vĂ o giá» hoĂ n toĂ n tháº¥t báº¡i.

### Äá»‘i chiáº¿u

- PROD: PASS
- BUGGY: FAIL

### Báº±ng chá»©ng

![BUG-005: ThĂ´ng bĂ¡o lá»—i khi thĂªm sáº£n pháº©m](screenshots/bugs/BUG-005.png)

---

## 3. Tá»•ng káº¿t

Qua quĂ¡ trĂ¬nh cháº¡y kiá»ƒm thá»­ tá»± Ä‘á»™ng trĂªn PROD vĂ  BUGGY, nhĂ³m Ä‘Ă£ ghi nháº­n 5 trÆ°á»ng há»£p lá»—i á»©ng viĂªn thuá»™c cĂ¡c chá»©c nÄƒng:

- Giá» hĂ ng vĂ  tĂ­nh thĂ nh tiá»n.
- TĂ¬m kiáº¿m sáº£n pháº©m.
- Äiá»u hÆ°á»›ng tiáº¿p tá»¥c mua sáº¯m.
- Kiá»ƒm tra dá»¯ liá»‡u Ä‘Äƒng nháº­p.
- ThĂ´ng bĂ¡o khi thĂªm sáº£n pháº©m vĂ o giá» hĂ ng.

CĂ¡c trÆ°á»ng há»£p Ä‘á»u cĂ³ test tÆ°Æ¡ng á»©ng PASS trĂªn PROD vĂ  FAIL trĂªn BUGGY. Báº±ng chá»©ng Ä‘Æ°á»£c lÆ°u trong thÆ° má»¥c `docs/screenshots/bugs/`.

NhĂ³m cáº§n tiáº¿p tá»¥c Ä‘á»‘i chiáº¿u Ä‘áº·c táº£ nghiá»‡p vá»¥ Ä‘á»ƒ xĂ¡c nháº­n tĂ­nh Ä‘á»™c láº­p vĂ  tĂ­nh há»£p lá»‡ cá»§a tá»«ng lá»—i trÆ°á»›c khi chá»‘t bĂ¡o cĂ¡o.

## 4. Tham chiáº¿u CI

- Pull Request: https://github.com/vensson/toolshop-automation-SonSy/pull/7
- GitHub Actions: https://github.com/vensson/toolshop-automation-SonSy/actions/runs/46633084402
- Artifact: `report-buggy`, `report-chromium`
