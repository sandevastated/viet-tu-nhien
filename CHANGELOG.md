# Changelog

Mọi thay đổi đáng kể của dự án ghi ở đây. Định dạng theo [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), số phiên bản theo [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.1] - 2026-12-08

### Changed

- `check_vi.py` trả mã 2 khi không đọc được file, thay cho lỗi Python và mã 1 trùng với mã báo dấu cấm.
- README ghi lệnh đầy đủ cho từng chế độ của script, phiên bản Claude Code đã thử, cách kiểm skill đã nạp và cách thử hook.

## [1.0.0] - 2026-12-08

### Added

- Skill sửa văn tiếng Việt cho tự nhiên: sửa câu hỏng, giữ khung bài gốc, trả tối đa 3 dòng ghi những chỗ đã đổi.
- 8 luật gốc trong `references/luat-goc.md`, dùng được mà không cần `CLAUDE.md` riêng.
- Mẫu lỗi và cách sửa theo nhóm: giọng dịch máy, văn AI, từ cứng, dấu câu, thể loại email, report và ghi chú wiki.
- Các cặp câu cũ và câu sửa rút từ lời chê thật và từ 4 lần chấm mù.
- Danh sách nguồn người Việt viết trước 2022.
- Script `check_vi.py` soát dấu cấm, văn AI, dịch máy, từ cứng và câu quá dài; chạy được làm hook PostToolUse của Claude Code.

[Unreleased]: https://github.com/sandevastated/viet-tu-nhien/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/sandevastated/viet-tu-nhien/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/sandevastated/viet-tu-nhien/releases/tag/v1.0.0
