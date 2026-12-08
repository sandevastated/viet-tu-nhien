# viet-tu-nhien

[![Release](https://img.shields.io/github/v/release/sandevastated/viet-tu-nhien)](https://github.com/sandevastated/viet-tu-nhien/releases/latest)
[![License: MIT](https://img.shields.io/github/license/sandevastated/viet-tu-nhien)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3-3776ab?logo=python&logoColor=white)
![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d97757)

viet-tu-nhien là skill cho Claude Code, dùng khi bạn nhờ Claude sửa email, report, spec tiếng Việt cho tự nhiên. Skill bỏ giọng dịch máy ("được thực hiện bởi", "một cách hiệu quả"), văn AI sáo rỗng ("Dưới đây là", "Hy vọng thông tin này hữu ích"), nhãn mở câu ("Cách làm:", "Lưu ý:") và tiêu đề cụt ("## Là gì"). Skill chỉ sửa câu hỏng và giữ khung bài gốc: số tiêu đề, cách chia đoạn, đoạn văn hay danh sách đều để như người viết đã chọn.

## Skill hợp với bài nào

Skill dành cho văn công việc viết bằng tiếng Việt: email, report, spec, ghi chú wiki, câu trả lời cho khách. Claude nạp skill khi bạn nhờ "sửa văn", "viết lại cho tự nhiên", "diễn đạt lại", hoặc chê bài "đọc như AI viết", "văn dịch".

Skill không dùng cho code, comment trong code hay văn bản tiếng Anh. Claude cũng không tự nạp skill khi viết bài mới; muốn bài mới theo cùng luật thì chép `references/luat-goc.md` vào `CLAUDE.md` của bạn.

## Cần Claude Code và Python 3.8 trở lên

| Công cụ | Phiên bản | Kiểm tra |
|---|---|---|
| Claude Code | bản đã có skill; đã thử trên 2.1.334 | `claude --version` |
| Python | 3.8 trở lên, chỉ dùng thư viện chuẩn | `python3 --version` |

## Cài bằng một lệnh git clone

```bash
git clone https://github.com/sandevastated/viet-tu-nhien.git ~/.claude/skills/viet-tu-nhien
```

Mở phiên Claude Code mới, rồi hỏi Claude "đang có những skill nào?" để chắc viet-tu-nhien đã có trong danh sách. Cập nhật bằng `git -C ~/.claude/skills/viet-tu-nhien pull`.

## Nhờ Claude sửa bài, hoặc chạy script riêng

Dán bài vào chat rồi nhờ sửa:

```text
Sửa lại cho tự nhiên giúp mình:

Trong tháng 11, việc so sánh số liệu giữa Shopify và Meta đã được thực hiện bởi team cho 12 cửa hàng đang sử dụng app.
```

Trong một lần chấm mù, Claude có skill sửa câu trên thành:

```text
Tháng 11, team so số liệu giữa Shopify và Meta ở 12 cửa hàng đang dùng app.
```

Sau bản sửa, Claude ghi tối đa 3 dòng về những chỗ đã đổi. Bài là file thì Claude sửa thẳng file.

Script chạy riêng được:

| Lệnh | Làm gì |
|---|---|
| `python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py bai.md` | Soát đủ 5 nhóm: dấu cấm, văn AI, dịch máy, từ cứng, câu quá dài |
| `python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py --only-punct bai.md` | Chỉ soát chấm giữa, gạch dài, gạch ngắn |
| `cat bai.md \| python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py -` | Đọc bài từ stdin |
| `python3 ~/.claude/skills/viet-tu-nhien/scripts/check_vi.py --hook` | Chạy làm hook PostToolUse, báo dấu cấm cho Claude ngay sau khi ghi file |

Chạy thường, script trả mã 0 khi sạch, mã 1 khi còn dấu cấm, mã 2 khi không đọc được file. Các nhóm khác chỉ là gợi ý và không đổi mã thoát. Ở chế độ `--hook`, script trả mã 2 và in dấu cấm ra stderr để Claude Code gửi lại cho Claude sửa; file có đuôi khác `.md`, `.txt`, `.html`, `.svg` thì bỏ qua.

Để dùng chế độ hook, gộp khối sau vào `~/.claude/settings.json`. File đã có khoá `hooks` thì chỉ thêm phần tử vào mảng `PostToolUse`. Khối này nằm ở cấp user nên chạy cho mọi project, kể cả file .md tiếng Anh; muốn giới hạn thì đặt vào `.claude/settings.json` của project tiếng Việt.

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

Sửa xong thì mở phiên Claude Code mới để hook có hiệu lực. Để thử hook, nhờ Claude ghi một file .md có gạch dài. Hook chạy đúng thì Claude nhận báo lỗi và tự sửa.

## Luật và script nằm ở đâu trong repo

```text
SKILL.md                 các bước sửa một bài, thứ tự ưu tiên khi luật va nhau
references/luat-goc.md   8 luật gốc áp cho mọi bài
references/vi-du.md      câu người dùng đã chê, kèm câu sửa
references/*.md          mẫu lỗi theo nhóm (dịch máy, văn AI, từ ngữ, dấu câu, thể loại) và danh sách nguồn người Việt viết trước 2022
scripts/check_vi.py      script soát chữ
evals/                   kết quả chấm mù bản có skill và bản không skill
```

## Muốn đóng góp thì đọc [CONTRIBUTING.md](CONTRIBUTING.md)

File đó ghi sửa file nào và chạy kiểm tra gì. Thay đổi theo từng bản nằm trong [CHANGELOG.md](CHANGELOG.md). Repo dùng giấy phép [MIT](LICENSE).
