# viet-tu-nhien

[![Release](https://img.shields.io/github/v/release/sandevastated/viet-tu-nhien)](https://github.com/sandevastated/viet-tu-nhien/releases/latest)
[![License: MIT](https://img.shields.io/github/license/sandevastated/viet-tu-nhien)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3-3776ab?logo=python&logoColor=white)
![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d97757)

viet-tu-nhien là skill cho Claude Code để sửa văn tiếng Việt cho tự nhiên. Skill bỏ giọng dịch máy ("được thực hiện bởi", "một cách hiệu quả"), văn AI sáo rỗng ("Dưới đây là", "Hy vọng thông tin này hữu ích"), nhãn mở câu ("Cách làm:", "Lưu ý:") và tiêu đề cụt ("## Là gì"). Skill chỉ sửa câu hỏng và giữ khung bài gốc: tiêu đề, cách chia đoạn, đoạn văn hay danh sách đều để như người viết đã chọn. Kèm theo là script `check_vi.py` soát dấu cấm và các cụm văn AI hay gặp.

## Skill hợp với bài nào

Skill dành cho văn công việc viết bằng tiếng Việt: email, report, spec, ghi chú wiki, câu trả lời cho khách. Claude nạp skill khi bạn nhờ "sửa văn", "viết lại cho tự nhiên", "diễn đạt lại", hoặc chê bài "đọc như AI viết", "văn dịch".

Skill không dùng cho code, comment trong code hay văn bản tiếng Anh. Skill cũng không tự nạp khi Claude viết bài mới; muốn bài mới theo cùng luật thì chép `references/luat-goc.md` vào `CLAUDE.md` của bạn.

## Cài đặt

```bash
git clone https://github.com/sandevastated/viet-tu-nhien.git ~/.claude/skills/viet-tu-nhien
```

Mở phiên Claude Code mới để skill có trong danh sách.

## Cách dùng

Dán bài vào chat rồi nhờ sửa:

```text
Sửa lại cho tự nhiên giúp mình:

Trong tháng 11, việc so sánh số liệu giữa Shopify và Meta đã được thực hiện bởi team cho 12 cửa hàng.
```

Claude trả bản đã sửa, rồi ghi tối đa 3 dòng về những chỗ đã đổi. Bài là file thì Claude sửa thẳng file.

Script soát chữ chạy riêng được:

```bash
python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py bai.md
```

| Lệnh | Việc làm |
|---|---|
| `check_vi.py FILE ...` | Soát đủ 5 nhóm: dấu cấm, văn AI, dịch máy, từ cứng, câu quá dài |
| `check_vi.py --only-punct FILE ...` | Chỉ soát chấm giữa, gạch dài, gạch ngắn |
| `cat bai.md \| check_vi.py -` | Đọc bài từ stdin |
| `check_vi.py --hook` | Chạy làm hook PostToolUse của Claude Code, chặn dấu cấm ngay khi Claude ghi file |

Script trả mã 1 khi còn dấu cấm, mã 0 khi sạch. Các nhóm khác chỉ là gợi ý và không đổi mã thoát.

Để dùng chế độ hook, thêm vào `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          { "type": "command", "command": "python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py --hook", "timeout": 5 }
        ]
      }
    ]
  }
}
```

## Cần có

| Công cụ | Phiên bản | Kiểm tra |
|---|---|---|
| Claude Code | bản có hỗ trợ skill | `claude --version` |
| Python | 3.8 trở lên, chỉ dùng thư viện chuẩn | `python3 --version` |

## Cấu trúc repo

```text
SKILL.md                 các bước sửa một bài, thứ tự ưu tiên khi luật va nhau
references/luat-goc.md   8 luật gốc áp cho mọi bài
references/vi-du.md      các cặp câu cũ và câu sửa người dùng đã chê
references/dich-may.md   giọng dịch máy và cách sửa
references/van-ai.md     văn AI sáo rỗng, nhãn mở câu, tiêu đề cụt
references/tu-ngu.md     từ cứng, từ sai nghĩa, thuật ngữ
references/dau-cau.md    dấu câu, viết hoa, cách viết số
references/the-loai.md   email, report, ghi chú wiki
references/nguon.md      danh sách nguồn người Việt viết trước 2022
scripts/check_vi.py      script soát chữ
evals/                   kết quả chấm mù bản có skill và bản không skill
```

Luật trong skill rút từ các bài hướng dẫn và bình luận về tiếng Việt đăng trước 2022 (xem `references/nguon.md`), cộng với các lần chấm mù trong `evals/`.

## Đóng góp

Xem [CONTRIBUTING.md](CONTRIBUTING.md) để biết sửa file nào và chạy kiểm tra gì. Thay đổi theo từng bản nằm trong [CHANGELOG.md](CHANGELOG.md).

## Giấy phép

[MIT](LICENSE)
