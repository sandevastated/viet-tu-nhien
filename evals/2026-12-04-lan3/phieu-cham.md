# Phiếu chấm mù, lần 3

Mỗi đề có hai bài A và B, một bài viết có skill (bản mới), một bài không. Chọn bài đọc tự nhiên hơn, giống người Việt viết hơn. Trả lời kiểu 1A 2B 3A 4B 5A, thêm lý do ngắn nếu muốn.

---

## Đề 1

Giải thích ROAS cho chủ shop mới chạy quảng cáo Meta, khoảng 150 chữ.

### Bài 1A

ROAS là doanh thu quảng cáo mang về chia cho số tiền bạn chi cho quảng cáo đó. Bạn chi 1 triệu đồng chạy Meta và có 4 triệu đồng doanh thu từ các đơn đến qua quảng cáo, thì ROAS là 4. Nói cách khác, mỗi đồng bỏ ra thu về 4 đồng doanh thu.

ROAS tính trên doanh thu, chưa trừ giá vốn, phí ship hay phí thanh toán. Vì vậy ROAS 4 chưa chắc đã có lãi. Nếu mỗi đơn bạn lãi gộp 25% giá bán, 4 triệu doanh thu chỉ còn 1 triệu lãi gộp, vừa đủ bù 1 triệu tiền quảng cáo. Với shop đó, ROAS 4 mới là hòa vốn. Bạn tự tính mức hòa vốn của mình bằng cách lấy 1 chia cho tỷ lệ lãi gộp: lãi gộp 40% thì hòa vốn ở ROAS 2,5.

ROAS trong Ads Manager là số Meta tự ghi nhận, thường lệch với doanh thu thật trên Shopify. Khi quyết định tăng hay cắt ngân sách, bạn nên đối chiếu cả hai nguồn.

### Bài 1B

ROAS (return on ad spend) là số tiền bán được trên mỗi đồng chi cho quảng cáo. Bạn lấy doanh thu từ quảng cáo chia cho tiền quảng cáo. Ví dụ bạn chi 2 triệu cho một campaign, Meta ghi 8 triệu doanh thu từ campaign đó, thì ROAS là 4.

Trong Ads Manager, bạn xem ROAS ở cột Purchase ROAS. Con số này do Meta tự tính. Meta chỉ cộng những đơn gắn được với một lần khách bấm hoặc xem quảng cáo trong attribution window (mặc định 7 ngày sau khi bấm và 1 ngày sau khi xem). Vì vậy doanh thu trong ROAS thường lệch với doanh thu trên Shopify.

ROAS tính trên doanh thu, chưa trừ giá vốn, phí ship hay phí cổng thanh toán. Muốn biết ROAS bao nhiêu thì hoà vốn, bạn lấy 1 chia cho biên lãi gộp. Shop lãi gộp 40% thì hoà vốn ở ROAS 2,5. Cao hơn mới có lời.

---

## Đề 2

Viết một report ngắn khoảng 200 chữ: sau 14 ngày bật CAPI, Event Match Quality của Purchase tăng từ 5,8 lên 7,9. Meta ghi 248 đơn Purchase, 14 ngày trước đó ghi 210 đơn. Shopify ghi 305 đơn và 300 đơn ở hai kỳ tương ứng. Nêu nhận xét và giới hạn của số liệu.

### Bài 2A

### Kết quả 14 ngày đầu bật CAPI

Sau 14 ngày bật CAPI, Event Match Quality (EMQ, điểm Meta chấm mức khớp thông tin khách trong event, thang 10) của Purchase tăng từ 5,8 lên 7,9.

| | 14 ngày trước | 14 ngày sau | Chênh |
|---|---|---|---|
| Đơn Meta ghi | 210 | 248 | +38 (+18%) |
| Đơn Shopify ghi | 300 | 305 | +5 (+2%) |
| Meta so với Shopify | 70% | 81% | +11 điểm % |

Số đơn thật trên Shopify gần như đứng yên, chỉ thêm 5 đơn. Meta lại ghi thêm 38 đơn. Phần tăng này nhiều khả năng do Meta gắn được thêm đơn với quảng cáo, không phải do shop bán được nhiều hơn. Khoảng hụt giữa hai bên giảm từ 90 đơn xuống 57 đơn.

Số liệu này chưa đủ để nói CAPI là nguyên nhân duy nhất. Mỗi kỳ chỉ có 14 ngày và không có nhóm đối chứng, nên khuyến mãi, ngân sách hay ngày lễ trong kỳ sau đều có thể làm số đổi. Meta chỉ đếm đơn trong attribution window, còn Shopify đếm mọi đơn, kể cả đơn không qua quảng cáo, nên tỷ lệ 81% không phải tỷ lệ Meta đo được trên số đơn thật từ quảng cáo. Trong 38 đơn tăng thêm cũng có thể có đơn đếm đôi nếu pixel và CAPI chưa gộp đúng (deduplication), nên cần xem lại trong Events Manager. EMQ là điểm Meta tự chấm, Meta không công bố cách tính chi tiết.

### Bài 2B

### Kết quả 14 ngày sau khi bật CAPI

Sau 14 ngày bật CAPI, Event Match Quality (EMQ) của event Purchase tăng từ 5,8 lên 7,9.

| Kỳ | Đơn Meta ghi | Đơn Shopify ghi | Meta so với Shopify |
|---|---|---|---|
| 14 ngày trước khi bật | 210 | 300 | 70% |
| 14 ngày sau khi bật | 248 | 305 | 81% |

Số đơn Meta ghi tăng 38 đơn (khoảng 18%), còn số đơn Shopify chỉ tăng 5 đơn (dưới 2%). Lượng đơn thật gần như đứng yên, nên phần tăng ở Meta chủ yếu là những đơn trước đây Meta bỏ sót, nay đã ghi nhận được. Khoảng cách giữa hai nguồn giảm từ 90 đơn xuống 57 đơn. Kết quả này khớp với hướng tăng của EMQ: Meta khớp được nhiều đơn hơn với người dùng của mình.

Số liệu trên có bốn giới hạn:

- Mỗi kỳ chỉ 14 ngày, vài trăm đơn. Dao động ngẫu nhiên giữa hai kỳ có thể lên tới vài chục đơn.
- Không có nhóm đối chứng. Thay đổi ngân sách, campaign hay mùa vụ trong cùng kỳ cũng có thể làm số Meta đổi.
- Meta đếm theo attribution window và gán đơn cho ngày click hoặc xem quảng cáo, Shopify đếm mọi đơn theo ngày đặt. Hai con số không cùng định nghĩa.
- Báo cáo chưa kiểm tra deduplication giữa Pixel và CAPI. Nếu dedup lỗi, một phần đơn tăng có thể là đơn đếm trùng.

---

## Đề 3

Viết email ngắn cho team dev: trên store test, event AddToCart không bắn ở trang sản phẩm khi dùng theme mới, theme cũ vẫn bắn bình thường. Nhờ team kiểm tra.

### Bài 3A

Tiêu đề: AddToCart không bắn ở trang sản phẩm khi store test dùng theme mới

Chào team,

Trên store test, event AddToCart không bắn ở trang sản phẩm khi store dùng theme mới. Đổi về theme cũ thì event bắn bình thường. Team kiểm giúp mình nguyên nhân nhé.

Thông tin để team tái hiện:
- Store: [link store]
- Theme mới, không bắn: [tên theme mới]
- Theme cũ, bắn bình thường: [tên theme cũ]
- Trang sản phẩm đã thử: [link trang sản phẩm]
- Công cụ mình dùng để xem event: [tên công cụ]
- Thời điểm thử: [ngày giờ]

Mình mở trang sản phẩm, bấm nút thêm vào giỏ rồi xem event gửi về. Với theme cũ thì thấy AddToCart, với theme mới thì không thấy.

Team xem giúp mình mấy chỗ này:
- Với theme mới, app có bắt được lượt bấm nút thêm vào giỏ không?
- Lỗi chỉ xảy ra với theme này, hay cả với theme khác có trang sản phẩm dựng tương tự?
- Các event khác trên theme mới, như ViewContent hay InitiateCheckout, có bị ảnh hưởng không?

Nếu cần, mình quay màn hình lại các bước hoặc cấp quyền vào store test cho team.

Cảm ơn team,
[tên người gửi]

### Bài 3B

Tiêu đề: AddToCart không bắn ở trang sản phẩm khi dùng theme mới (store test)

Chào team,

Trên store test [link store], event AddToCart không bắn ở trang sản phẩm khi store dùng theme [tên theme mới]. Mình chuyển store về theme [tên theme cũ] và làm lại đúng các bước thì event bắn bình thường.

Các bước mình làm:

1. Mở trang sản phẩm [link sản phẩm].
2. Bấm nút Add to cart.
3. Kiểm tra bằng [Meta Pixel Helper hoặc Test Events trong Events Manager].

Kết quả với theme mới: không thấy AddToCart. Các event khác trên trang: [ghi kết quả].
Kết quả với theme cũ: AddToCart bắn bình thường.

Mình đoán theme mới đổi cách thêm sản phẩm vào giỏ (ví dụ nút có class khác, hoặc thêm vào giỏ qua AJAX mà không tải lại trang), nên app không bắt được hành động bấm nút. Đây chỉ là phỏng đoán, mình chưa kiểm tra code.

Nhờ team kiểm tra giúp nguyên nhân và báo lại cho mình. Nếu được, team xem luôn các theme khác dùng cùng cách thêm vào giỏ có bị như vậy không.

Cảm ơn team,
[tên]

---

## Đề 4

Viết một ghi chú wiki ngắn về deduplication event của Meta: nó là gì, hoạt động thế nào, khi nào hay bị lỗi.

### Bài 4A

### Deduplication event của Meta

Deduplication là bước Meta gộp hai bản của cùng một event thành một. Bước này cần khi shop gửi event qua cả pixel (gửi từ trình duyệt của khách) lẫn CAPI (Conversions API, gửi từ server). Khi đó một đơn hàng về Meta hai lần, và nếu không gộp thì Meta đếm thành hai đơn.

#### Meta gộp hai event khi trùng tên và trùng event_id

Pixel và CAPI gửi cùng tên event, ví dụ Purchase, kèm một mã chung. Trên pixel, mã này là tham số `eventID`. Trên CAPI, mã là trường `event_id`. Meta thấy hai event cùng tên, cùng mã, đến cách nhau không quá 48 giờ thì giữ một, bỏ một. Mã thường lấy từ thứ cả hai phía đều có, như mã đơn hàng với Purchase.

Meta còn cách gộp phụ dựa vào `fbp` hoặc `external_id`, nhưng tài liệu của Meta khuyên dùng `event_id`.

#### Hai bản lệch tên hoặc lệch mã thì Meta đếm đôi

Hay gặp nhất là mấy trường hợp này:
- Một bên không gửi mã, thường là pixel.
- Hai bên gửi mã khác nhau, như pixel sinh mã ngẫu nhiên còn server dùng mã đơn hàng, hoặc một bên thêm tiền tố vào mã.
- Tên event lệch nhau, như `Purchase` và `purchase`.
- Server gửi event trễ hơn 48 giờ.
- Hai nguồn cùng gửi Purchase cho một pixel, như kênh Facebook & Instagram của Shopify và một app pixel khác, mỗi nguồn một mã.

#### Số đơn Meta cao hơn Shopify là dấu hiệu dễ thấy nhất

Meta ghi nhiều Purchase hơn số đơn thật trên Shopify, hoặc số Purchase tăng vọt ngay sau khi bật CAPI, thì nên nghi deduplication đang lỗi. Tab Diagnostics trong Events Manager có cảnh báo khi event đến từ hai nguồn mà thiếu thông tin để gộp. Để kiểm một đơn cụ thể, dùng Test Events trong Events Manager, xem event từ trình duyệt và từ server rồi so tên event và mã hai bên.

### Bài 4B

### Deduplication event của Meta

Deduplication (dedup) là cách Meta gộp hai bản của cùng một event thành một. Nhiều store gửi event qua hai đường cùng lúc: Pixel trên trình duyệt và Conversions API (CAPI) từ server. Một lần mua hàng khi đó đến Meta hai lần. Nếu không gộp, Meta sẽ đếm 2 đơn Purchase thay vì 1.

#### Meta nhận ra hai event trùng nhờ event_name và event_id

Meta coi hai event là một nếu chúng có cùng `event_name` (ví dụ `Purchase`) và cùng `event_id`. Phía Pixel gửi mã này qua tham số `eventID`, phía CAPI gửi qua trường `event_id`. Hai bản phải đến Meta trong vòng 48 giờ. Meta giữ một bản và bỏ bản còn lại.

Meta còn một cách dự phòng là khớp theo `fbp` hoặc `external_id`, nhưng cách này kém chắc chắn hơn. Tài liệu của Meta khuyên dùng `event_id`.

#### Dedup hay lỗi trong 5 trường hợp

- Hai phía tạo `event_id` theo cách khác nhau. Ví dụ Pixel dùng chuỗi ngẫu nhiên, CAPI dùng mã đơn hàng. Hai bản không khớp nên Meta đếm cả hai.
- Một phía không gửi `event_id`.
- `event_name` lệch nhau, ví dụ `Purchase` và `purchase`.
- CAPI gửi trễ hơn 48 giờ sau Pixel.
- Store cài hai nguồn cùng gửi event cho một pixel, như kênh Facebook của Shopify và một app tracking khác. Mỗi nguồn tạo `event_id` riêng nên Meta đếm mỗi đơn hai lần.

Lỗi ngược lại cũng có: nếu code dùng chung một `event_id` cho nhiều event khác nhau, Meta có thể gộp nhầm và làm mất event.

#### Kiểm tra dedup trong Events Manager

Vào Events Manager, chọn pixel, mở chi tiết từng event để xem tỷ lệ dedup và cảnh báo từ Meta. Cách kiểm tra nhanh khác là so số event Purchase trên Meta với số đơn trên Shopify. Nếu Meta cao hơn Shopify rõ rệt, nhiều khả năng dedup đang lỗi.

---

## Đề 5

Chủ shop hỏi: "Sao số đơn trên Meta khác số đơn trên Shopify vậy?" Trả lời ngắn gọn trong chat.

### Bài 5A

Vì hai bên đếm khác nhau. Shopify đếm mọi đơn khách đặt. Meta chỉ đếm đơn gắn được với một lần khách bấm hoặc xem quảng cáo, trong attribution window (mặc định 7 ngày sau khi bấm và 1 ngày sau khi xem).

Số trên Meta thường thấp hơn vì mấy lý do:
- Khách vào shop qua Google, email hay gõ thẳng tên shop, không qua quảng cáo, nên Meta không tính.
- Trình duyệt hoặc iPhone chặn pixel, Meta không thấy đơn.
- Khách mua sau khi attribution window đã hết.

Số trên Meta cũng có thể cao hơn nếu một đơn bị gửi hai lần, ví dụ pixel và CAPI cùng gửi mà Meta không gộp được.

Ngày cũng hay lệch. Ads Manager mặc định ghi đơn vào ngày khách thấy quảng cáo, còn Shopify ghi vào ngày khách đặt.

Bạn gửi mình số đơn hai bên trong cùng một khoảng ngày, mình xem mức lệch có bất thường không nhé.

### Bài 5B

Hai bên đếm theo cách khác nhau nên số gần như không bao giờ khớp. Thường do mấy lý do này:

1. Shopify đếm mọi đơn, từ mọi nguồn (Google, khách quen, đơn nhập tay...). Meta chỉ đếm đơn mà nó cho là đến từ quảng cáo của mình.
2. Meta chỉ tính đơn trong một khoảng thời gian sau khi khách click hoặc xem quảng cáo (mặc định 7 ngày sau click, 1 ngày sau xem). Khách click rồi 2 tuần sau mới mua thì Meta không tính.
3. Một phần đơn Meta không theo dõi được, vì khách dùng iPhone tắt tracking hoặc chặn quảng cáo trên trình duyệt.
4. Meta gán đơn vào ngày khách thấy quảng cáo, Shopify gán vào ngày đặt hàng. Xem theo ngày thì hai bên lệch nhau.

Meta thấp hơn Shopify là bình thường. Nếu Meta lại cao hơn Shopify thì nhiều khả năng Meta đang đếm trùng đơn, bạn báo mình để mình kiểm tra nhé.
