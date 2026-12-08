# Event Match Quality

Event Match Quality (EMQ) là điểm Meta chấm cho từng event gửi qua Conversions API, trên thang 0 đến 10. Điểm này cho biết thông tin khách hàng đi kèm event giúp Meta tìm ra đúng tài khoản Facebook hoặc Instagram của người đó tốt đến đâu. Meta xếp điểm thành bốn mức: Poor, OK, Good, Great. Điểm nằm trong Events Manager, tab Overview, cạnh từng event.

## EMQ đo lượng và chất lượng thông tin khách hàng

Meta nhìn vào các customer information parameter gửi kèm event, như email, số điện thoại, họ tên, thành phố, mã bưu chính, IP, user agent, fbp, fbc và external_id. Gửi càng nhiều trường, đúng định dạng và hash đúng cách, thì Meta càng dễ khớp event với một người dùng. Thiếu email và số điện thoại thường kéo điểm xuống nhiều nhất, vì đây là hai trường khớp chính xác nhất.

EMQ là ước tính của Meta, không phải tỷ lệ khớp thật. Meta cũng không công bố công thức tính.

## Điểm cao giúp quảng cáo có thêm dữ liệu để học

Event không khớp được với người dùng nào thì Meta không dùng được để quy đơn cho quảng cáo, cũng không dùng được để tối ưu phân phối. Khi nhiều event khớp hơn, Ads Manager ghi đủ đơn hơn, và thuật toán có thêm tín hiệu để tìm người dễ mua. Meta nói EMQ cao có thể giúp giảm chi phí mỗi kết quả, nhưng mức giảm tùy từng tài khoản.
