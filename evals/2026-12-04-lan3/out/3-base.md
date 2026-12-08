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
