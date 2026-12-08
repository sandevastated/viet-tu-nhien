# Giọng dịch máy

Lỗi hay gặp nhất khi câu Việt đi theo khuôn câu tiếng Anh. Các quy tắc dưới đây lấy từ biên tập viên, báo và hướng dẫn dịch thuật viết trước 2022 (mã nguồn A1 đến A12, xem `nguon.md`).

## 1. Bị động thừa

- Bỏ "được/bị" khi chữ đó không mang nghĩa có lợi, có hại hay được phép. Nhất là trước động từ nội động: xảy ra, xuất hiện, diễn ra, lộ ra, tồn tại. (A1, A3, A8, A9)
  - "Lỗi được xảy ra khi khách thanh toán" thành "Lỗi xảy ra khi khách thanh toán".
- Không dùng khung "được ... bởi X". Viết "do X + động từ", hoặc đưa X lên làm chủ ngữ. (A1, A12)
  - "Event được gửi bởi server" thành "Server gửi event" hoặc "Event do server gửi".
- Người viết giỏi vẫn dùng bị động khi cần, nhưng ít. Bị động hợp lý khi không biết hoặc không cần nói ai làm: "Đơn bị huỷ sau 30 phút".

## 2. Danh từ hoá

- "Việc + động từ", "sự + động từ" làm câu nặng. Viết thẳng động từ. (suy ra từ A1, A12)
  - "Việc cài đặt pixel là cần thiết" thành "Cần cài pixel".
  - "Sự sụt giảm doanh thu đã xảy ra từ tháng 3" thành "Doanh thu giảm từ tháng 3".
- "Thực hiện", "tiến hành" + danh từ: dùng động từ chính. "Tiến hành kiểm tra" thành "kiểm tra".
- "Một cách + tính từ": bỏ "một cách". "Xử lý một cách nhanh chóng" thành "xử lý nhanh".

## 3. Mệnh đề và trật tự câu kiểu Anh

- Mệnh đề quan hệ "mà nó...", "mà được..." dịch từ "that/which": dời hoặc tách câu. (A1, A8)
  - "Các tính năng mà chúng được phát triển trong quý trước" thành "Các tính năng làm trong quý trước".
- Câu dài nhiều tầng mệnh đề lồng nhau thì tách. Câu dài vì nối hai ý bằng vì, nên, nhưng thì cứ giữ: tách ra thành câu cụt còn khó đọc hơn. (A3, A8, A12; chấm mù lần 3)
- Trạng ngữ đặt sát chữ nó bổ nghĩa, không treo cuối câu; bổ ngữ đặt đúng chỗ. (A2, A4)
  - "Công cụ giúp tăng trưởng cho các shop nhỏ" thành "Công cụ giúp các shop nhỏ tăng trưởng".
- Câu tiếng Việt dựng theo Đề và Thuyết: nêu đề trước rồi nói về nó, nối bằng "thì/là/mà" khi cần. "Thời gian duyệt thì tuỳ từng app." Đây là cấu trúc gốc của tiếng Việt, không phải văn nói cẩu thả. (A6)

## 4. Chủ ngữ

- Câu phải có chủ ngữ thật. "Qua/Dựa vào/Theo... cho thấy" là câu thiếu chủ ngữ. (A1)
  - "Qua số liệu cho thấy khách quay lại ít" thành "Số liệu cho thấy khách quay lại ít".
- Chủ ngữ ngầm phải đúng người. "Sau khi cài pixel, đội hỗ trợ kiểm tra lại" sai nếu người cài là khách. (A4)
- Không mở câu bằng "Nó là..." kiểu "It is". (A2)

## 5. Lối nói dịch

| Lối dịch | Lối Việt | Nguồn |
|---|---|---|
| anh Minh đến từ công ty X | anh Minh, bên công ty X | A10 |
| Nó là một công cụ... | Công cụ này... | A2 |
| Câu mới mở bằng "Trong đó, ..." | Nối vào câu trước bằng dấu phẩy | A1 |
| các/những thêm vào vì tiếng Anh có số nhiều | bỏ "các/những" khi không cần nhấn số nhiều | A9 |
| cảm thấy bất lực để làm bất cứ điều gì | không làm được gì | A3 |
| tuy nhiên (lặp nhiều) | nhưng | A4 |
| Làm ơn, Xin hãy (trong giao diện) | Vui lòng | A9 |

## 6. Thì, mức độ, giới từ, chủ ngữ giả

- **Tính từ làm vị ngữ không cần "là".** "App này rất dễ dùng", không "là rất dễ dùng". (A44)
- **"Sẽ, đã, đang" bỏ được khi từ chỉ thời gian đã rõ.** "Tuần sau chúng tôi ra mắt tính năng mới", không "Chúng tôi sẽ ra mắt tính năng mới vào tuần sau". Chồng "có thể sẽ", "sẽ có thể được" là dấu hiệu dịch máy. (A13, A44)
- **Mức độ đặt trước động từ.** "Rất thích", "thích lắm", không "thích rất nhiều". (A44)
- **Giới từ theo thói quen Việt.** Bấm vào (không "click lên"), nâng cấp lên, cập nhật lên, đổi sang, kết nối với, trên menu, trên trang web. (A44)
- **Chủ ngữ giả "It is ... to" thì bỏ chủ ngữ.** "Khó theo dõi đơn khi khách dùng iPhone", không "Nó là khó để theo dõi...". (A44)
- **Khung cảnh (thời gian, nơi chốn) đặt đầu câu làm đề.** "7 ngày qua không có dữ liệu", không "Không có dữ liệu nào ở đây trong 7 ngày qua". (A18)
- **Không lặp đại từ sau chủ ngữ.** "Shop thường cài app cuối tuần", không "Các shop, chúng thường...". (A18)
- **"Bị/được" chọn theo góc nhìn của chủ ngữ, không chỉ theo lợi hay hại.** "Lạm phát bị đẩy lùi" là đúng vì người nói đứng về phía chống lạm phát. "Được" trung tính với hệ thống ("Tệp đã được chuyển") không sai, chỉ nặng; câu chủ động vẫn gọn hơn: "Đã chuyển tệp sang thư mục X". (A14, A44)
- **Vị trí "được" đổi nghĩa.** "Cài được pixel" là đã làm xong; "cài pixel được" là có khả năng. (A14)
- **"Tốt" không thay mọi lời khen.** "Tốt" chung chung thường dịch từ "good". Chọn từ cụ thể: nhanh, mượt, dễ dùng, đúng, ra đơn. (A15)
- **Thành ngữ, chơi chữ, tít: dịch ý, không dịch chữ.** (A29, A19)
- **Tiếng Việt không biến đổi theo số nhiều.** "2 phút", "1 phút" cùng một dạng; không thêm "các/những" cho có. "Các" là không xác định, "những" là xác định. (A46, A44)

## 7. Cách soát

Đọc lại bản Việt như một người đọc Việt chưa từng thấy bản tiếng Anh. Câu nào người Việt không nói ra miệng như thế thì viết lại. (A2, A5, A7)
