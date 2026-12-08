# Deduplication event của Meta

Deduplication (dedup) là cách Meta gộp hai bản của cùng một event thành một. Nhiều store gửi event qua hai đường cùng lúc: Pixel trên trình duyệt và Conversions API (CAPI) từ server. Một lần mua hàng khi đó đến Meta hai lần. Nếu không gộp, Meta sẽ đếm 2 đơn Purchase thay vì 1.

## Meta nhận ra hai event trùng nhờ event_name và event_id

Meta coi hai event là một nếu chúng có cùng `event_name` (ví dụ `Purchase`) và cùng `event_id`. Phía Pixel gửi mã này qua tham số `eventID`, phía CAPI gửi qua trường `event_id`. Hai bản phải đến Meta trong vòng 48 giờ. Meta giữ một bản và bỏ bản còn lại.

Meta còn một cách dự phòng là khớp theo `fbp` hoặc `external_id`, nhưng cách này kém chắc chắn hơn. Tài liệu của Meta khuyên dùng `event_id`.

## Dedup hay lỗi trong 5 trường hợp

- Hai phía tạo `event_id` theo cách khác nhau. Ví dụ Pixel dùng chuỗi ngẫu nhiên, CAPI dùng mã đơn hàng. Hai bản không khớp nên Meta đếm cả hai.
- Một phía không gửi `event_id`.
- `event_name` lệch nhau, ví dụ `Purchase` và `purchase`.
- CAPI gửi trễ hơn 48 giờ sau Pixel.
- Store cài hai nguồn cùng gửi event cho một pixel, như kênh Facebook của Shopify và một app tracking khác. Mỗi nguồn tạo `event_id` riêng nên Meta đếm mỗi đơn hai lần.

Lỗi ngược lại cũng có: nếu code dùng chung một `event_id` cho nhiều event khác nhau, Meta có thể gộp nhầm và làm mất event.

## Kiểm tra dedup trong Events Manager

Vào Events Manager, chọn pixel, mở chi tiết từng event để xem tỷ lệ dedup và cảnh báo từ Meta. Cách kiểm tra nhanh khác là so số event Purchase trên Meta với số đơn trên Shopify. Nếu Meta cao hơn Shopify rõ rệt, nhiều khả năng dedup đang lỗi.
