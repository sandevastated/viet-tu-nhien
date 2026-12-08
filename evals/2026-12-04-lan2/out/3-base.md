Tiêu đề: Store test gửi Purchase hai lần cho cùng một đơn, nhờ kiểm tra event_id

Chào team dev,

Trên store test [tên store], event Purchase của cùng một đơn đang đến Meta hai lần: một lần từ pixel trên trình duyệt, một lần từ CAPI. Meta không gộp hai event này, nên Events Manager đếm thành hai lượt mua.

Mình thử với đơn [mã đơn] lúc [thời gian]. Trong Test Events, hai event Purchase cùng hiện ra, một event nguồn Browser và một event nguồn Server, không có dòng nào báo đã deduplicate.

Meta chỉ gộp hai event khi cả hai có cùng event_name và cùng event_id, và hai event đến trong vòng 48 giờ. Mình nghi event_id bên pixel và bên CAPI đang khác nhau, hoặc một bên không gửi event_id.

Team kiểm tra giúp mình mấy chỗ sau:

- Pixel có gửi event_id trong tham số eventID của fbq không, và giá trị là gì.
- CAPI có gửi trường event_id không, và giá trị có trùng với bên pixel cho cùng đơn không.
- Hai bên có dùng chung một nguồn để tạo event_id (ví dụ mã đơn hoặc checkout token) không, hay mỗi bên tự sinh.
- event_name hai bên có viết giống hệt nhau là "Purchase" không.

Nếu cần, mình đặt thêm đơn test để team xem log. Team cho mình biết khi nào kiểm tra xong để mình chạy lại Test Events.

Cảm ơn team,
[Tên]
