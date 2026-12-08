# Deduplication event của Meta

Deduplication là bước Meta gộp hai bản của cùng một event thành một. Bước này cần khi shop gửi event qua cả pixel (gửi từ trình duyệt của khách) lẫn CAPI (Conversions API, gửi từ server). Khi đó một đơn hàng về Meta hai lần, và nếu không gộp thì Meta đếm thành hai đơn.

## Meta gộp hai event khi trùng tên và trùng event_id

Pixel và CAPI gửi cùng tên event, ví dụ Purchase, kèm một mã chung. Trên pixel, mã này là tham số `eventID`. Trên CAPI, mã là trường `event_id`. Meta thấy hai event cùng tên, cùng mã, đến cách nhau không quá 48 giờ thì giữ một, bỏ một. Mã thường lấy từ thứ cả hai phía đều có, như mã đơn hàng với Purchase.

Meta còn cách gộp phụ dựa vào `fbp` hoặc `external_id`, nhưng tài liệu của Meta khuyên dùng `event_id`.

## Hai bản lệch tên hoặc lệch mã thì Meta đếm đôi

Hay gặp nhất là mấy trường hợp này:
- Một bên không gửi mã, thường là pixel.
- Hai bên gửi mã khác nhau, như pixel sinh mã ngẫu nhiên còn server dùng mã đơn hàng, hoặc một bên thêm tiền tố vào mã.
- Tên event lệch nhau, như `Purchase` và `purchase`.
- Server gửi event trễ hơn 48 giờ.
- Hai nguồn cùng gửi Purchase cho một pixel, như kênh Facebook & Instagram của Shopify và một app pixel khác, mỗi nguồn một mã.

## Số đơn Meta cao hơn Shopify là dấu hiệu dễ thấy nhất

Meta ghi nhiều Purchase hơn số đơn thật trên Shopify, hoặc số Purchase tăng vọt ngay sau khi bật CAPI, thì nên nghi deduplication đang lỗi. Tab Diagnostics trong Events Manager có cảnh báo khi event đến từ hai nguồn mà thiếu thông tin để gộp. Để kiểm một đơn cụ thể, dùng Test Events trong Events Manager, xem event từ trình duyệt và từ server rồi so tên event và mã hai bên.
