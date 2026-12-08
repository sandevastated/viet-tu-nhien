# Meta ghi ít hơn Shopify 25 đơn trong 7 ngày

Trong 7 ngày, Shopify ghi 120 đơn. Ads Manager ghi 95 đơn Purchase cho cùng store, tức khoảng 79%. Khoảng hụt là 25 đơn.

## Số đơn lệch có thể do 4 nguyên nhân

1. Shopify đếm mọi đơn. Meta chỉ đếm đơn gắn được với một lần bấm hoặc xem quảng cáo trong attribution window, nên đơn từ Google, email hay khách vào thẳng không có trong số của Meta.
2. Trình duyệt chặn pixel, hoặc khách dùng iPhone từ chối cho theo dõi. Meta không nhận event Purchase của những đơn này, trừ khi store gửi thêm qua Conversions API.
3. Ads Manager xếp đơn vào ngày khách bấm hoặc xem quảng cáo, còn Shopify xếp vào ngày đặt. Khách bấm quảng cáo trước kỳ rồi mua trong kỳ thì Meta không tính đơn đó vào 7 ngày này.
4. Đơn tạo tay trong admin hoặc đơn bán tại quầy không đi qua checkout trên web, nên pixel không gửi event.

## Phép so sánh này chưa cho biết điều gì

Hai con số đo hai thứ khác nhau, nên không so thẳng được. 95 đơn của Meta chưa chắc nằm trọn trong 120 đơn của Shopify, vì Meta có thể đếm một đơn hai lần. Múi giờ hai bên cũng có thể khác nhau. Muốn biết 25 đơn hụt thuộc nguyên nhân nào thì phải đối chiếu theo mã đơn, nguồn truy cập và thiết bị.
