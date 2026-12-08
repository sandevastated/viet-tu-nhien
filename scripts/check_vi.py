#!/usr/bin/env python3
"""Soát chữ tiếng Việt: dấu cấm, cụm văn AI, giọng dịch máy, từ cứng, câu quá dài.

Cách dùng:
  check_vi.py FILE [FILE ...]        soát đủ 5 nhóm, in từng dòng
  check_vi.py --only-punct FILE ...  chỉ soát dấu cấm (chấm giữa, gạch dài, gạch ngắn và dạng HTML)
  cat x.md | check_vi.py -            đọc từ stdin
  check_vi.py --hook                  dùng làm hook PostToolUse của Claude Code:
                                      đọc JSON từ stdin, chỉ soát phần chữ Claude vừa
                                      viết (content hoặc new_string), có dấu cấm thì
                                      in ra stderr và thoát mã 2.

Mã thoát (chế độ thường): 0 khi không có lỗi dấu, 1 khi có lỗi dấu,
2 khi không đọc được một file (các file khác vẫn được soát).
Nhóm khác chỉ là gợi ý, không làm hỏng mã thoát.
"""
import json
import re
import sys

# Nhóm 1: dấu cấm. Luôn là lỗi.
PUNCT = re.compile(r"[·—–―‒]|&(?:middot|mdash|ndash|#183|#8211|#8212|#x2014|#x2013|#xb7);", re.I)

# Nhóm 2: văn AI sáo rỗng. (mẫu, gợi ý)
AI = [
    (r"\b(Tuyệt vời|Câu hỏi (rất )?hay|Rất vui được)\b", "bỏ câu khen, vào thẳng nội dung"),
    (r"\bHãy cùng\b", "bỏ, nói thẳng nội dung"),
    (r"\bDưới đây là\b", "thường bỏ được, đưa thẳng nội dung"),
    (r"\bHy vọng (điều này|thông tin này|những thông tin này|bài viết này)", "bỏ câu chúc cuối bài"),
    (r"\bNếu (bạn )?(cần|có) (thêm )?(câu hỏi|thắc mắc|hỗ trợ)", "bỏ câu mời hỏi thêm"),
    (r"\b(Tóm lại|Nhìn chung|Nói tóm lại|Tổng kết lại)\b", "bỏ đoạn tổng kết nếu chỉ lặp ý trên"),
    (r"\bđóng (một )?vai trò (quan trọng|then chốt|chủ chốt)", "nói nó làm gì cụ thể"),
    (r"\bkhông (chỉ|những) [^.?!]{1,60} mà còn\b", "cấu trúc AI hay lạm dụng, tách thành hai ý"),
    (r"\btrong bối cảnh\b", "thường bỏ được"),
    (r"\b(hành trình|bức tranh toàn cảnh|chìa khoá|chìa khóa|nâng tầm|cánh cửa|kỷ nguyên mới)\b", "ẩn dụ sáo, dùng từ thường"),
    (r"\b(đa dạng và phong phú|vô cùng quan trọng|cực kỳ quan trọng|hết sức quan trọng)\b", "bỏ từ nhấn, đưa lý do cụ thể"),
    (r"\bliền mạch\b", "từ dịch từ seamless, nói cụ thể hơn"),
    (r"(^|[.!?]\s+)(\*\*)?(Cách làm|Cách bật|Cách sửa|Lý do|Kết quả|Kết luận|Câu trả lời( ngắn( gọn)?)?|Trả lời( ngắn( gọn)?)?|Nói ngắn gọn|Nói gọn|Tóm tắt|Lưu ý|Nguyên nhân|Giải pháp|Mẹo|Điểm chính|Ý chính|Vấn đề|Bước tiếp theo|Nói cách khác|Mấu chốt|Điểm mấu chốt|Thực tế|Quan trọng|Ngắn gọn)(\*\*)?\s*:(\*\*)?", "nhãn mở câu, viết thẳng câu"),
    (r"(như sau|sau đây|dưới đây)\s*:", "câu báo trước; chỉ giữ khi ngay sau là danh sách thật"),
    (r"^\s*\*\*(?!Tiêu đề|Người nhận|Gửi|Đồng gửi|Subject)[^*\n]{1,40}:\*\*", "nhãn in đậm đầu đoạn, viết thẳng câu"),
    (r"\bcó (một )?(giới hạn|hạn chế|lưu ý|điểm cần chú ý)( rõ| quan trọng| lớn)?\s*:[ \t]*\S", "câu báo trước rồi hai chấm, nói thẳng điều đó (đứng trước danh sách xuống dòng thì được)"),
    (r"^#{2,6}\s+(\*\*)?(Lý do( có thể)?|Nguyên nhân( có thể)?|Giới hạn|Hạn chế|Là gì|Đo cái gì|Số liệu|Lưu ý|Kết luận|Tổng quan|Bối cảnh|Giải pháp|Vì sao quan trọng|Cách làm|Kết quả|Tóm tắt|Ưu điểm|Nhược điểm|Ví dụ|Định nghĩa|Thông tin|Chi tiết)(\*\*)?\s*$", "tiêu đề phụ cụt, viết thành cụm trọn nghĩa"),
]

# Nhóm 3: giọng dịch máy. (gợi ý)
DICH = [
    (r"\bđược (thực hiện|tiến hành|sử dụng|cung cấp|tạo ra|xử lý|ghi nhận) (bởi|thông qua)\b", "bị động kiểu Anh, đưa người làm lên đầu câu"),
    (r"\b(bị|được) [^.?!,]{1,30} bởi\b", "\"bởi\" sau bị động là cấu trúc dịch, đảo lại câu chủ động"),
    (r"\bmột cách\b", "\"một cách + tính từ\" thường bỏ được"),
    (r"(^|[.!?]\s+)(Việc|Sự) ", "câu mở bằng \"Việc/Sự\" là danh từ hoá, viết thành động từ"),
    (r"\b(thực hiện việc|tiến hành việc|tiến hành)\b", "dùng thẳng động từ chính"),
    (r"\bĐiều này\b", "nói rõ \"điều này\" là gì"),
    (r"\bVới việc\b", "đổi thành \"Khi\" hoặc \"Nhờ\""),
    (r"\bnhằm mục đích\b", "dùng \"để\""),
    (r"\bcó thể được\b", "bị động kép, viết lại câu"),
    (r"\bmà (nó|bạn) \b", "mệnh đề quan hệ kiểu Anh, tách câu"),
    (r"\b(trong khi|trong lúc) đó, ", "thường bỏ được"),
    (r"\b(được|bị) (xảy ra|xuất hiện|diễn ra|lộ ra|tồn tại|phân bố)\b", "bỏ \"được/bị\" trước động từ nội động (A1)"),
    (r"(^|[.!?]\s+)Trong đó, ", "nối vào câu trước bằng dấu phẩy (A1)"),
    (r"(^|[.!?]\s+)Nó là ", "\"It is\" dịch thẳng, gọi tên chủ ngữ (A2)"),
    (r"(^|[.!?]\s+)(Qua|Dựa vào|Dựa trên|Theo) [^.!?]{1,80} cho thấy\b", "câu thiếu chủ ngữ, bỏ \"Qua/Dựa vào\" (A1)"),
    (r"\blà (rất|khá|hơi|cực kỳ|vô cùng) ", "tính từ làm vị ngữ không cần \"là\" (A44)"),
    (r"\b(có thể sẽ|sẽ có thể|sẽ được|sẽ bị)\b", "chồng thì và bị động, thường bỏ được \"sẽ\" (A13)"),
    (r"\b(thích|ghét|cảm ơn|mong) [^.!?,]{1,30} rất nhiều\b", "mức độ đặt trước động từ: \"rất thích\" (A44)"),
    (r"\b(click|nhấn|bấm) lên\b", "\"bấm vào\" (A44)"),
    (r"\b(Nó|Điều đó) là (khó|dễ|cần thiết|quan trọng) để\b", "chủ ngữ giả \"It is ... to\", bỏ chủ ngữ (A44)"),
    (r"\bĐã thất bại trong việc\b", "lỗi giao diện chỉ nói kết quả: \"Không ... được\" (A44)"),
    (r"\bViệt Nam đồng\b", "\"đồng\" (A35)"),
]

# Nhóm 4: từ cứng có từ thường thay. (gợi ý)
TU = [
    (r"\bsử dụng\b", "dùng"),
    (r"\bthực hiện\b", "làm, chạy, gửi... (động từ cụ thể)"),
    (r"\bnhằm\b", "để"),
    (r"\bthông qua\b", "qua"),
    (r"\btrong trường hợp\b", "nếu, khi"),
    (r"\bđối với\b", "với, ở"),
    (r"\bnhận được\b", "nhận"),
    (r"\bcung cấp cho\b", "đưa cho, cho"),
    (r"\bdựa trên cơ sở\b", "dựa vào"),
    (r"\btiềm năng\b", "nói rõ có thể đạt gì"),
    (r"\bmang lại\b", "nói rõ được gì"),
    (r"\bhy hữu\b", "hiếm"),
    (r"\bđa phần\b", "phần lớn"),
    (r"\btrợ giúp\b", "giúp"),
    (r"\bgiảm thiểu\b", "giảm, kèm con số"),
    (r"\bhiện hữu\b", "có, đang có"),
    (r"\bhữu ích\b", "có ích"),
    (r"\bkhiêm tốn\b", "nếu nghĩa là ít, thấp thì nói thẳng con số"),
    (r"\bbất cập\b", "nói rõ việc gì chưa ổn"),
    (r"\byếu điểm\b", "\"yếu điểm\" là điểm quan trọng; điểm yếu thì viết \"điểm yếu\""),
    (r"\b(xác minh làm rõ|âm thầm lặng lẽ|cấm không được|tương lai ngày mai)\b", "trùng nghĩa, bỏ một vế"),
    (r"\b(hàng đầu|đẳng cấp thế giới|hiện đại nhất|tân tiến nhất|đột phá)\b", "từ tâng bốc, thay bằng số liệu (A51)"),
    (r"\b(nhiều chuyên gia cho rằng|các chuyên gia cho rằng|nghiên cứu cho thấy)\b", "nêu nguồn cụ thể (A51)"),
    (r"\bNói không với\b", "viết thẳng việc cần làm (A34)"),
    (r"\bxử lý nghiêm\b", "nêu chế tài cụ thể (A33)"),
    (r"\b(ASAP|BTW|FYI)\b", "nêu thời hạn cụ thể hoặc viết tiếng Việt (A49)"),
    (r"(?<![\d.,])0\d (năm|tháng|ngày|tuần|giờ|lần)\b", "không viết 0 đầu: \"một năm\", \"1 năm\" (A38)"),
]

MAX_SYLL = 45  # Nhóm 5: câu dài hơn chừng này âm tiết thì nên tách

COMPILED = {
    "van-ai": [(re.compile(p, re.I | re.M), m) for p, m in AI],
    "dich-may": [(re.compile(p, re.M), m) for p, m in DICH],
    "tu-cung": [(re.compile(p, re.I), m) for p, m in TU],
}


def strip_code(lines):
    """Trả về (số dòng, dòng) bỏ code block, frontmatter, inline code, URL."""
    out, in_code, in_fm = [], False, False
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if i == 1 and s == "---":
            in_fm = True
            continue
        if in_fm:
            if s == "---":
                in_fm = False
            continue
        if s.startswith("```") or s.startswith("~~~"):
            in_code = not in_code
            continue
        if in_code:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"https?://\S+", "", line)
        line = re.sub(r"<[^>]+>", " ", line)
        out.append((i, line))
    return out


def check_text(text, only_punct=False):
    """Trả về list (dòng, nhóm, đoạn khớp, gợi ý)."""
    found = []
    raw_lines = text.splitlines()
    # Dấu cấm soát trên toàn bộ chữ, kể cả trong code và thẻ HTML.
    for i, line in enumerate(raw_lines, 1):
        for m in PUNCT.finditer(line):
            ctx = line[max(0, m.start() - 20): m.end() + 20].strip()
            found.append((i, "DAU-CAM", ctx, "thay bằng dấu phẩy, hai chấm, chữ \"đến\" hoặc xuống dòng"))
    if only_punct:
        return found
    for i, line in strip_code(raw_lines):
        for group, rules in COMPILED.items():
            for rx, hint in rules:
                for m in rx.finditer(line):
                    found.append((i, group, m.group(0).strip(), hint))
        for sent in re.split(r"(?<=[.!?])\s+", line):
            n = len(sent.split())
            if n > MAX_SYLL:
                found.append((i, "cau-dai", sent[:50] + "...", f"{n} âm tiết, tách thành 2 hoặc 3 câu"))
    return found


def report(name, found):
    seen = set()
    for ln, group, frag, hint in sorted(found):
        if (ln, group, frag) in seen:
            continue
        seen.add((ln, group, frag))
        print(f"{name}:{ln}: [{group}] \"{frag}\" -> {hint}")


def hook_mode():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    ti = data.get("tool_input") or {}
    path = ti.get("file_path", "")
    if not re.search(r"\.(md|markdown|html?|txt|svg)$", path, re.I) and "." in path.rsplit("/", 1)[-1]:
        return 0
    parts = []
    if "content" in ti:
        parts.append(ti["content"])
    if "new_string" in ti:
        parts.append(ti["new_string"])
    for e in ti.get("edits") or []:
        parts.append(e.get("new_string", ""))
    found = check_text("\n".join(p for p in parts if p), only_punct=True)
    if not found:
        return 0
    print(f"Chữ vừa viết vào {path} có {len(found)} dấu cấm (chấm giữa, gạch dài hoặc gạch ngắn). Sửa ngay, chỉ trong phần bạn vừa viết:", file=sys.stderr)
    for _, _, frag, _ in found[:20]:
        print(f"  \"{frag}\"", file=sys.stderr)
    return 2


def main(argv):
    if "--hook" in argv:
        return hook_mode()
    only_punct = "--only-punct" in argv
    files = [a for a in argv if not a.startswith("--")] or ["-"]
    bad = False
    broken = False
    for f in files:
        try:
            text = sys.stdin.read() if f == "-" else open(f, encoding="utf-8", errors="ignore").read()
        except OSError as e:
            print(f"{f}: không đọc được file ({e.strerror})", file=sys.stderr)
            broken = True
            continue
        found = check_text(text, only_punct)
        report(f, found)
        bad = bad or any(g == "DAU-CAM" for _, g, _, _ in found)
        if not found:
            print(f"{f}: sạch")
    if broken:
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
