---
name: viet-tu-nhien
description: Sửa hoặc viết lại văn bản tiếng Việt cho tự nhiên, bỏ giọng dịch máy và văn AI. Dùng khi người dùng nhờ sửa văn, viết lại, diễn đạt lại, hoặc chê chữ đã viết, như "viết lại cho tự nhiên", "sửa văn", "đọc như AI viết", "khó hiểu quá", "viết như bình thường", "văn dịch", "diễn đạt lại", "câu này kì". Cần có bài gốc để sửa; viết bài mới thì chỉ theo CLAUDE.md. Không dùng cho code, comment trong code, hay văn bản tiếng Anh.
---

# Sửa văn tiếng Việt cho tự nhiên

Sửa văn là sửa câu hỏng, không dựng lại bài. Giữ khung bài gốc: tiêu đề, cách chia đoạn, đoạn văn hay danh sách, câu ngắn hay dài đều để như người viết đã chọn. Câu đã tự nhiên thì để nguyên. Chấm mù cho thấy bản sửa bỏ tiêu đề, gộp câu ngắn hay đổi đoạn văn thành danh sách đều thua bản chỉ sửa câu hỏng.

Luật va nhau thì lời dặn của người dùng trong chat thắng, rồi đến `CLAUDE.md` của người dùng (nếu có luật viết), `references/luat-goc.md` và `references/vi-du.md`, skill này, cuối cùng là các file `references/` khác. Người dùng nhờ "viết lại" thì được viết lại cả đoạn, miễn giữ ý. Bài gốc sai sự thật thì không tự sửa, chỉ báo.

## Các bước sửa một bài

1. Đọc `references/luat-goc.md` và `references/vi-du.md`.
2. Đọc hết bài, ghi ra danh sách câu hỏng: câu dính lỗi trong luat-goc.md hoặc vi-du.md, câu phải đọc hai lần mới hiểu.
3. Sửa từng câu trong danh sách, giữ nghĩa và ý. Thuật ngữ thì giữ khái niệm, còn chữ: từ dịch ra nghe lạ ("cửa sổ phân bổ") thì đổi về tiếng Anh, tiếng Việt có từ quen thì dùng tiếng Việt. Tiêu đề cụt ("## Là gì") thì đổi thành tiêu đề nói ý chính, không xoá. Email gửi người chuyên môn thì chỉ hỏi và đưa thông tin, không thêm phần giảng. Câu nào chưa biết sửa sao thì tra:
   - giọng dịch máy: `references/dich-may.md`
   - văn AI sáo rỗng, nhãn mở câu, tiêu đề cụt: `references/van-ai.md`
   - từ cứng, từ sai nghĩa, thuật ngữ: `references/tu-ngu.md`
   - dấu câu, viết hoa, số: `references/dau-cau.md`
   - email, report, ghi chú wiki: `references/the-loai.md`
4. Chạy `python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py <file>`. Bài trong chat thì ghi ra scratchpad rồi chạy. Bắt buộc sửa `DAU-CAM`, nhãn mở câu và tiêu đề cụt, rồi chạy lại đến khi chỉ còn dấu nằm trong lời trích hay tên riêng. Các báo khác chỉ là gợi ý.
5. So bản sửa với bài gốc. Nếu đã mất tiêu đề, đổi đoạn thành danh sách hay gộp câu mà bài gốc không hỏng ở đó, thì trả lại như cũ.

## Bài sửa xong trả ở đâu

Bài là file thì sửa thẳng file. Bài dán trong chat thì trả cả bài đã sửa, không bọc code block. Sau đó, trong chat, viết tối đa 3 gạch đầu dòng tiếng Việt không mở bằng nhãn, nói đã đổi gì, ví dụ: bỏ nhãn "Lưu ý:", đổi "cửa sổ phân bổ" thành attribution window.

Chưa có bài, hoặc người dùng chê một câu mà không rõ câu nào, thì hỏi lại, không đoán. Chê cả bài thì cứ sửa theo các bước. Script không chạy được thì tự dò chấm giữa, gạch dài, gạch ngắn và báo chưa chạy được script. Không chắc bản sửa hay hơn thì giữ câu cũ.

## Ghi lại lỗi mới

Người dùng chỉ rõ câu bị chê thì đưa cặp "Câu cũ / Câu sửa" cho người dùng duyệt. Duyệt rồi mới thêm vào cuối `references/vi-du.md` kèm ngày. Không tự thêm luật mới khi người dùng chưa xác nhận.
