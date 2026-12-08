# Event Match Quality

## Event Match Quality là gì

Event Match Quality (EMQ) là điểm từ 0 đến 10 Meta chấm cho một event. Điểm này cho biết Meta ghép event đó với đúng tài khoản Facebook hay Instagram dễ hay khó. Điểm hiện trong Events Manager, theo từng event như Purchase hay AddToCart.

Cứ hình dung Meta là shipper đi tìm nhà người nhận. Đơn chỉ ghi tên thành phố thì tìm không ra. Có thêm số nhà, số điện thoại thì tìm ngay.

## Meta chấm điểm dựa trên thông tin nào

Meta xem mỗi event gửi kèm những thông tin khách nào, và thông tin đó khớp được bao nhiêu với tài khoản trên Meta. Thông tin hay dùng gồm email, số điện thoại, họ tên, thành phố, mã bưu chính, quốc gia, địa chỉ IP, user agent (thông tin trình duyệt), cookie `fbp` và mã lượt bấm `fbc`. Thông tin cá nhân như email, số điện thoại, họ tên phải hash bằng SHA-256 trước khi gửi.

## Điểm thấp thì quảng cáo chịu thiệt gì

Event không ghép được với ai thì Meta không biết đơn đó đến từ quảng cáo nào. Đơn ấy không hiện trong Ads Manager, và Meta cũng không dùng nó để tìm thêm người giống khách đã mua. Điểm EMQ thấp vì vậy thường đi cùng số đơn Meta ghi thấp hơn số đơn thật.
