# 瑶瑶仙门 · YAOYAO HSK

Web học tiếng Trung giáo trình 新HSK教程 (HSK 3.0) của lớp cô Quỳnh Giao. Khung chép từ web Boya 瑶瑶书院.
Web: Cloudflare Pages (build `python3 build.py`, thư mục xuất `dist`).

## Cấu trúc
- `page.html`: khung web (giao diện, đăng nhập, nộp bài, Mai Viên, trang giáo viên)
- `content/hsk-2/`: nội dung HSK 2 (`index.json` = tên 15 bài + các buổi đã có nội dung)
- `presenter.js`, `games.js`, `skills.js`: trình chiếu, Lôi Đài, sảnh luyện kỹ năng
- `tools/`: chuyển PPT sang web, khung mẫu bài giảng (`tools/mau-boya`)
- `supabase/`: SQL (dùng chung dự án Supabase với web Boya; web HSK cần chạy thêm file 6)
