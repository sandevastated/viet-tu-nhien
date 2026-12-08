# Phiếu chấm mù, lần 4: sửa văn

Mỗi đề là một bài nháp có lỗi. Hai bên cùng sửa bài đó: một bên có skill viet-tu-nhien, một bên chỉ có CLAUDE.md. Chọn bản sửa đọc tự nhiên hơn và vẫn giữ đúng ý bài gốc. Trả lời kiểu 1A 2B 3A, thêm lý do ngắn nếu muốn.

---

## Đề 1

### Bài nháp gốc

Câu hỏi rất hay! Dưới đây là giải thích chi tiết về Conversions API (API chuyển đổi, viết tắt là CAPI).

#### Là gì

Conversions API là một công cụ đóng vai trò vô cùng quan trọng trong hành trình đo lường quảng cáo. Nó là một cách để gửi các sự kiện từ máy chủ của bạn đến Meta một cách trực tiếp, thay vì việc phụ thuộc hoàn toàn vào trình duyệt.

#### Vì sao cần

- Trình duyệt: ngày càng chặn nhiều.
- iOS 14: hạn chế theo dõi.
- Kết quả: Meta bị mất dữ liệu.

Lưu ý: CAPI không thay thế pixel mà nên được sử dụng song song với pixel để mang lại hiệu quả tối ưu nhất.

Tóm lại, CAPI là chìa khoá giúp bạn nâng tầm hiệu quả quảng cáo. Hy vọng thông tin này hữu ích với bạn!

### Bản sửa 1A

Conversions API (CAPI) là cách gửi event thẳng từ server của bạn tới Meta, thay vì phụ thuộc hoàn toàn vào trình duyệt.

Trình duyệt ngày càng chặn nhiều, iOS 14 lại hạn chế theo dõi, nên Meta mất bớt dữ liệu nếu chỉ nhận event qua trình duyệt. CAPI giúp bù phần dữ liệu này.

CAPI không thay pixel. Bạn vẫn giữ pixel và chạy CAPI song song.

### Bản sửa 1B

### Conversions API (CAPI)

#### CAPI gửi event từ server thẳng tới Meta

Conversions API (CAPI) cho phép server của bạn gửi event thẳng tới Meta. Cách này không phải dựa hết vào trình duyệt.

#### Chỉ dựa vào trình duyệt thì Meta mất dữ liệu

Trình duyệt ngày càng chặn nhiều. iOS 14 hạn chế theo dõi. Hai thay đổi này làm Meta mất một phần dữ liệu.

CAPI không thay pixel. Bạn nên chạy CAPI song song với pixel.

---

## Đề 2

### Bài nháp gốc

### Báo cáo tỷ lệ khớp đơn tháng 11

#### Tổng quan

Trong tháng 11, việc so sánh số liệu giữa Shopify và Meta đã được thực hiện bởi team cho 12 cửa hàng đang sử dụng app. Kết quả cho thấy có sự chênh lệch đáng kể.

#### Số liệu

Tổng số đơn được ghi nhận trên Shopify là 4.820 đơn. Trong khi đó, số sự kiện Purchase được ghi nhận bởi Meta là 3.510, tương đương với tỷ lệ khớp là 72,8%. 3 cửa hàng có tỷ lệ khớp dưới 50%, cả 3 đều chưa bật CAPI.

#### Lý do có thể

Có thể nói rằng nguyên nhân chủ yếu là do pixel bị chặn bởi trình duyệt. Ngoài ra, cửa sổ phân bổ (attribution window, khoảng thời gian Meta tính đơn cho quảng cáo) cũng đóng vai trò nhất định. Bên cạnh đó, việc khử trùng lặp sự kiện (deduplication) chưa được cấu hình một cách chính xác cũng có thể dẫn đến sai lệch.

#### Kết luận

Kết luận: Cần tiến hành bật CAPI cho 3 cửa hàng có tỷ lệ khớp thấp nhằm cải thiện tỷ lệ khớp một cách đáng kể.

### Bản sửa 2A

### Báo cáo tỷ lệ khớp đơn tháng 11

Tháng 11, team so số liệu giữa Shopify và Meta ở 12 cửa hàng đang dùng app. Số đơn hai bên lệch nhau khá nhiều.

#### Meta chỉ ghi nhận 72,8% số đơn trên Shopify

Shopify ghi nhận 4.820 đơn, còn Meta ghi nhận 3.510 event Purchase, tức tỷ lệ khớp là 72,8%. Có 3 cửa hàng khớp dưới 50%, và cả 3 đều chưa bật CAPI.

#### Số đơn lệch có thể do 3 nguyên nhân

- Trình duyệt chặn pixel. Đây có lẽ là nguyên nhân chính.
- Attribution window, khoảng thời gian Meta dùng để tính đơn cho quảng cáo, cũng ảnh hưởng một phần.
- Deduplication cấu hình chưa đúng.

#### Cần bật CAPI cho 3 cửa hàng khớp thấp

Bật CAPI cho 3 cửa hàng có tỷ lệ khớp dưới 50% sẽ giúp tăng tỷ lệ khớp.

### Bản sửa 2B

### Báo cáo tỷ lệ khớp đơn tháng 11

#### Team so số liệu Shopify và Meta của 12 cửa hàng

Trong tháng 11, team so số đơn trên Shopify với số event Purchase trên Meta cho 12 cửa hàng đang dùng app. Hai bên lệch nhau khá xa.

#### Meta chỉ ghi nhận 72,8% số đơn

Shopify ghi nhận 4.820 đơn. Meta ghi nhận 3.510 event Purchase, tức tỷ lệ khớp 72,8%, thiếu 1.310 so với Shopify.

3 cửa hàng có tỷ lệ khớp dưới 50%, và cả 3 đều chưa bật CAPI.

#### Số liệu lệch có thể do 3 nguyên nhân

Nguyên nhân chính có lẽ là trình duyệt chặn pixel. Cửa sổ phân bổ (attribution window, khoảng thời gian Meta tính đơn cho quảng cáo) cũng góp một phần. Ngoài ra, nếu cấu hình khử trùng lặp event (deduplication) chưa đúng, số liệu cũng lệch.

#### Cần bật CAPI cho 3 cửa hàng dưới 50%

Team cần bật CAPI cho 3 cửa hàng có tỷ lệ khớp dưới 50% để kéo tỷ lệ khớp lên.

---

## Đề 3

### Bài nháp gốc

Tiêu đề: Vấn đề về sự kiện ViewContent

Chào team dev,

Hy vọng mọi người đều khoẻ. Em xin phép được báo cáo một vấn đề đã được phát hiện trong quá trình kiểm tra store test.

Vấn đề: Sự kiện ViewContent không được gửi khi khách hàng truy cập vào trang sản phẩm thông qua đường link từ quảng cáo Instagram (trình duyệt trong app). Khi mở cùng link đó bằng Safari thì sự kiện được gửi bình thường.

Nguyên nhân: Theo em tìm hiểu thì có thể là do trình duyệt trong app của Instagram chặn cookie bên thứ ba, vì vậy team nên chuyển sang gửi ViewContent qua CAPI bằng cách thêm một webhook ở phía server là sẽ giải quyết được vấn đề.

Rất mong team có thể xem xét và xử lý vấn đề này một cách sớm nhất có thể. Nếu có bất kỳ câu hỏi nào, đừng ngần ngại liên hệ với em.

Trân trọng,
[tên]

### Bản sửa 3A

Tiêu đề: ViewContent không gửi khi mở link quảng cáo trong trình duyệt của Instagram

Chào team dev,

Em kiểm tra store test và thấy một lỗi với event ViewContent.

Khi khách bấm link quảng cáo trên Instagram, trang sản phẩm mở trong trình duyệt của app Instagram và ViewContent không gửi đi. Mở cùng link đó bằng Safari thì ViewContent gửi bình thường.

Em đoán nguyên nhân là trình duyệt trong app Instagram chặn cookie bên thứ ba. Nếu đúng vậy, team chuyển sang gửi ViewContent qua CAPI (thêm một webhook phía server) thì sẽ xử lý được.

Team xem giúp em sớm nhé. Có gì chưa rõ thì mọi người cứ hỏi em.

Cảm ơn team,
[tên]

### Bản sửa 3B

Tiêu đề: ViewContent không gửi khi mở trang sản phẩm trong trình duyệt của Instagram

Chào team dev,

Lúc kiểm tra store test, em thấy ViewContent không gửi khi khách vào trang sản phẩm qua link quảng cáo Instagram, tức là trang mở bằng trình duyệt trong app Instagram. Cùng link đó mở bằng Safari thì ViewContent vẫn gửi bình thường.

Theo em tìm hiểu thì có thể trình duyệt trong app Instagram chặn cookie bên thứ ba, nhưng đây mới là phỏng đoán. Nếu đúng vậy, em nghĩ có thể chuyển sang gửi ViewContent qua CAPI, chẳng hạn thêm một webhook phía server. Team xem cách nào hợp hơn nhé.

Mong team xử lý sớm giúp em và báo lại khi có kết quả. Cần thêm thông tin gì thì team cứ nhắn em.

Trân trọng,
[tên]
