# Phiếu chấm mù, lần 2

Mỗi đề có hai bài A và B, một bài viết có skill (bản mới), một bài không. Chọn bài đọc tự nhiên hơn, giống người Việt viết hơn. Trả lời kiểu 1A 2B 3A 4B 5A, thêm lý do ngắn nếu muốn.

---

## Đề 1

Giải thích attribution window của Meta cho người mới học chạy quảng cáo, khoảng 150 chữ.

### Bài 1A

### Attribution window là gì

Khách bấm vào quảng cáo của bạn hôm thứ Hai, đến thứ Năm mới quay lại mua. Đơn đó có tính cho quảng cáo không? Meta trả lời câu này bằng attribution window.

Attribution window là khoảng thời gian Meta dùng để quyết định một đơn có tính cho quảng cáo hay không. Giống luật nhận công ở cửa hàng: khách mua trong mấy ngày sau khi gặp nhân viên tư vấn thì nhân viên đó mới được tính hoa hồng. Quá hạn thì đơn vẫn có, chỉ là không ai nhận công.

Mặc định, Meta tính đơn nếu khách mua trong 7 ngày sau khi bấm vào quảng cáo, hoặc trong 1 ngày sau khi chỉ xem mà không bấm. Khách ở trên bấm quảng cáo rồi mua sau ba ngày, nên Meta tính.

Bạn đổi được window trong phần cài đặt của ad set. Window càng ngắn, Meta ghi càng ít đơn, dù số đơn thật của cửa hàng vẫn vậy.

### Bài 1B

Attribution window là khoảng thời gian Meta dùng để quyết định một đơn hàng có tính cho quảng cáo hay không. Nếu khách bấm hoặc xem quảng cáo rồi mua trong khoảng thời gian này, Meta ghi đơn đó cho quảng cáo. Mua sau khoảng đó thì Meta bỏ qua, dù khách từng thấy quảng cáo.

Mặc định Meta dùng 7 ngày sau khi bấm và 1 ngày sau khi xem (7-day click, 1-day view). Ví dụ, khách bấm quảng cáo sáng thứ Hai, tối thứ Năm quay lại mua. Đơn này nằm trong 7 ngày nên Ads Manager tính cho quảng cáo. Nếu khách chỉ lướt qua quảng cáo mà không bấm, rồi hai ngày sau mới mua, Meta không tính, vì đã quá 1 ngày sau khi xem.

Window càng dài thì Ads Manager càng ghi nhiều đơn, nên cùng một campaign có thể trông tốt hay kém tùy window. Khi so hai campaign hoặc so số liệu giữa các tuần, hãy để cùng một window. Trong Ads Manager, mục "Compare attribution settings" cho xem số đơn theo từng window cạnh nhau.

---

## Đề 2

Viết một report ngắn khoảng 200 chữ: trong 7 ngày, Shopify ghi 120 đơn, Meta Ads Manager ghi 95 đơn Purchase cho cùng store. Nêu các lý do có thể và giới hạn của phép so sánh này.

### Bài 2A

### Shopify ghi 120 đơn, Meta ghi 95 đơn trong cùng 7 ngày

Trong 7 ngày, Shopify ghi 120 đơn, Ads Manager ghi 95 đơn Purchase cho cùng store. Meta thấp hơn 25 đơn, khoảng 21%.

#### Khoảng lệch có thể đến từ bốn nguồn

Shopify ghi đơn từ mọi kênh (Google, email, khách quen, đơn tạo tay). Ads Manager chỉ ghi đơn Meta quy cho quảng cáo Meta, và chỉ trong attribution window.

Một phần event Purchase không đến được Meta, vì trình chặn quảng cáo, người dùng iOS từ chối theo dõi, hoặc lỗi cài pixel và CAPI.

Hai bên có thể lệch múi giờ. Ads Manager còn gán đơn theo ngày khách thấy hoặc bấm quảng cáo, còn Shopify gán theo ngày đặt.

Shopify có thể chứa đơn test, đơn hủy hoặc hoàn tiền.

#### Phép so sánh này có ba giới hạn

Hai con số đo hai thứ khác nhau: tổng đơn và đơn quy cho quảng cáo. Vì vậy 25 đơn lệch không có nghĩa pixel làm mất 25 đơn.

Muốn biết pixel và CAPI gửi thiếu bao nhiêu, cần so tổng event Purchase trong Events Manager với số đơn Shopify, cùng múi giờ và cùng khoảng ngày.

7 ngày là mẫu ngắn, một đợt khuyến mãi có thể làm tỷ lệ lệch đổi nhiều giữa các tuần.

### Bài 2B

### Meta ghi ít hơn Shopify 25 đơn trong 7 ngày

Trong 7 ngày, Shopify ghi 120 đơn. Ads Manager ghi 95 đơn Purchase cho cùng store, tức khoảng 79%. Khoảng hụt là 25 đơn.

#### Số đơn lệch có thể do 4 nguyên nhân

1. Shopify đếm mọi đơn. Meta chỉ đếm đơn gắn được với một lần bấm hoặc xem quảng cáo trong attribution window, nên đơn từ Google, email hay khách vào thẳng không có trong số của Meta.
2. Trình duyệt chặn pixel, hoặc khách dùng iPhone từ chối cho theo dõi. Meta không nhận event Purchase của những đơn này, trừ khi store gửi thêm qua Conversions API.
3. Ads Manager xếp đơn vào ngày khách bấm hoặc xem quảng cáo, còn Shopify xếp vào ngày đặt. Khách bấm quảng cáo trước kỳ rồi mua trong kỳ thì Meta không tính đơn đó vào 7 ngày này.
4. Đơn tạo tay trong admin hoặc đơn bán tại quầy không đi qua checkout trên web, nên pixel không gửi event.

#### Phép so sánh này chưa cho biết điều gì

Hai con số đo hai thứ khác nhau, nên không so thẳng được. 95 đơn của Meta chưa chắc nằm trọn trong 120 đơn của Shopify, vì Meta có thể đếm một đơn hai lần. Múi giờ hai bên cũng có thể khác nhau. Muốn biết 25 đơn hụt thuộc nguyên nhân nào thì phải đối chiếu theo mã đơn, nguồn truy cập và thiết bị.

---

## Đề 3

Viết email ngắn cho team dev: trên store test, event Purchase bị gửi hai lần cho cùng một đơn (một lần từ pixel, một lần từ CAPI) mà Meta không gộp lại. Nhờ team kiểm tra event_id.

### Bài 3A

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

### Bài 3B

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

---

## Đề 4

Viết một ghi chú wiki ngắn về Event Match Quality của Meta: nó là gì, đo cái gì, vì sao quan trọng.

### Bài 4A

### Event Match Quality

Event Match Quality (EMQ) là điểm Meta chấm cho từng event gửi qua Conversions API, trên thang 0 đến 10. Điểm này cho biết thông tin khách hàng đi kèm event giúp Meta tìm ra đúng tài khoản Facebook hoặc Instagram của người đó tốt đến đâu. Meta xếp điểm thành bốn mức: Poor, OK, Good, Great. Điểm nằm trong Events Manager, tab Overview, cạnh từng event.

#### EMQ đo lượng và chất lượng thông tin khách hàng

Meta nhìn vào các customer information parameter gửi kèm event, như email, số điện thoại, họ tên, thành phố, mã bưu chính, IP, user agent, fbp, fbc và external_id. Gửi càng nhiều trường, đúng định dạng và hash đúng cách, thì Meta càng dễ khớp event với một người dùng. Thiếu email và số điện thoại thường kéo điểm xuống nhiều nhất, vì đây là hai trường khớp chính xác nhất.

EMQ là ước tính của Meta, không phải tỷ lệ khớp thật. Meta cũng không công bố công thức tính.

#### Điểm cao giúp quảng cáo có thêm dữ liệu để học

Event không khớp được với người dùng nào thì Meta không dùng được để quy đơn cho quảng cáo, cũng không dùng được để tối ưu phân phối. Khi nhiều event khớp hơn, Ads Manager ghi đủ đơn hơn, và thuật toán có thêm tín hiệu để tìm người dễ mua. Meta nói EMQ cao có thể giúp giảm chi phí mỗi kết quả, nhưng mức giảm tùy từng tài khoản.

### Bài 4B

### Event Match Quality

#### Event Match Quality là gì

Event Match Quality (EMQ) là điểm từ 0 đến 10 Meta chấm cho một event. Điểm này cho biết Meta ghép event đó với đúng tài khoản Facebook hay Instagram dễ hay khó. Điểm hiện trong Events Manager, theo từng event như Purchase hay AddToCart.

Cứ hình dung Meta là shipper đi tìm nhà người nhận. Đơn chỉ ghi tên thành phố thì tìm không ra. Có thêm số nhà, số điện thoại thì tìm ngay.

#### Meta chấm điểm dựa trên thông tin nào

Meta xem mỗi event gửi kèm những thông tin khách nào, và thông tin đó khớp được bao nhiêu với tài khoản trên Meta. Thông tin hay dùng gồm email, số điện thoại, họ tên, thành phố, mã bưu chính, quốc gia, địa chỉ IP, user agent (thông tin trình duyệt), cookie `fbp` và mã lượt bấm `fbc`. Thông tin cá nhân như email, số điện thoại, họ tên phải hash bằng SHA-256 trước khi gửi.

#### Điểm thấp thì quảng cáo chịu thiệt gì

Event không ghép được với ai thì Meta không biết đơn đó đến từ quảng cáo nào. Đơn ấy không hiện trong Ads Manager, và Meta cũng không dùng nó để tìm thêm người giống khách đã mua. Điểm EMQ thấp vì vậy thường đi cùng số đơn Meta ghi thấp hơn số đơn thật.

---

## Đề 5

Shop Shopify mới mở thì nên dùng pixel hay Conversions API? Trả lời ngắn gọn cho chủ shop.

### Bài 5A

Nên dùng cả hai. Trên Shopify, bật cùng lúc cũng dễ.

Pixel chạy trên trình duyệt của khách, nên dễ mất event khi khách chặn quảng cáo hoặc dùng iPhone từ chối cho theo dõi. Conversions API (CAPI) gửi event từ server của Shopify sang Meta, không qua trình duyệt, nên bù được phần pixel bỏ sót. Shop mới thì đơn còn ít, mất đơn nào Meta học thiếu đơn đó.

Bạn cài app Facebook & Instagram của Meta trên Shopify, kết nối tài khoản quảng cáo và pixel, rồi chọn mức chia sẻ dữ liệu cao nhất (Maximum). Mức này bật cả pixel lẫn CAPI. Shopify tự gắn cùng một mã cho event từ hai phía, nên Meta không đếm một đơn thành hai.

### Bài 5B

Anh/chị nên dùng cả hai, không phải chọn một.

Pixel chạy trên trình duyệt của khách. Nó dễ cài nhưng hay mất event khi khách dùng trình chặn quảng cáo hoặc iPhone tắt theo dõi. Conversions API gửi event từ server của Shopify thẳng sang Meta, nên không phụ thuộc trình duyệt và bù được phần pixel bỏ sót. Khi gửi cả hai, Meta dùng event_id để gộp các event trùng, nên không bị đếm đơn hai lần.

Với shop Shopify mới, cách nhanh nhất là cài app Facebook & Instagram của Meta trên Shopify, kết nối ad account, rồi ở phần chia sẻ dữ liệu (data sharing) chọn mức Maximum. Mức này bật cả pixel lẫn Conversions API, không cần viết code.

Cài xong, anh/chị đặt thử một đơn rồi mở Events Manager để xem event Purchase có đến từ cả Browser và Server không.
