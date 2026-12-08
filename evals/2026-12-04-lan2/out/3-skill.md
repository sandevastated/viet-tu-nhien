Tiêu đề: Store test gửi Purchase hai lần cho cùng một đơn, nhờ kiểm event_id trước [ngày]

Chào team,

Trên store test [tên store], Meta đang nhận hai event Purchase cho cùng một đơn, một từ pixel và một từ CAPI. Meta không gộp hai event này, nên Events Manager đếm thành hai đơn.

Mình đặt đơn test và thấy lỗi ở đơn này:

- Store: [tên store]
- Mã đơn: [mã đơn]
- Thời điểm đặt: [giờ, ngày]
- Pixel ID: [pixel ID]
- Trong Test Events, hai event Purchase cùng hiện ra, một dòng nguồn Browser, một dòng nguồn Server, không có dòng nào báo đã gộp.

Ảnh chụp Test Events mình gửi kèm.

Team kiểm giúp mình mấy chỗ này nhé. Pixel và CAPI có cùng gửi `event_id` cho Purchase không? Nếu có, giá trị hai bên có giống hệt nhau không? `event_id` ở mỗi bên đang lấy từ đâu? Tên event hai bên có cùng là `Purchase` không?

Nếu cần mình đặt thêm đơn test hoặc gửi thêm ảnh thì báo mình.

Cảm ơn team.
