Anh/chị nên dùng cả hai, không phải chọn một.

Pixel chạy trên trình duyệt của khách. Nó dễ cài nhưng hay mất event khi khách dùng trình chặn quảng cáo hoặc iPhone tắt theo dõi. Conversions API gửi event từ server của Shopify thẳng sang Meta, nên không phụ thuộc trình duyệt và bù được phần pixel bỏ sót. Khi gửi cả hai, Meta dùng event_id để gộp các event trùng, nên không bị đếm đơn hai lần.

Với shop Shopify mới, cách nhanh nhất là cài app Facebook & Instagram của Meta trên Shopify, kết nối ad account, rồi ở phần chia sẻ dữ liệu (data sharing) chọn mức Maximum. Mức này bật cả pixel lẫn Conversions API, không cần viết code.

Cài xong, anh/chị đặt thử một đơn rồi mở Events Manager để xem event Purchase có đến từ cả Browser và Server không.
