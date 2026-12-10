# 瑶瑶仙门 · YAOYAO HSK — sổ bàn giao dự án

Đọc hết file này trước khi sửa bất cứ thứ gì. Người dùng là **cô Phùng Thị Quỳnh Giao** (trung tâm YAOYAO Chinese / Tiếng Trung Quỳnh Giao). Cô không lập trình: cô nhắn yêu cầu, Claude sửa, commit, push; web (Cloudflare Pages) tự cập nhật. Trả lời cô bằng tiếng Việt, ngắn gọn, không thuật ngữ kỹ thuật thừa.

Web này là bản chép khung của web Boya **瑶瑶书院** (repo `tiengtrungyaoyao-cpu/yaoyao-shuyuan`, sổ bàn giao ở CLAUDE.md của repo đó). Mọi quy ước đã chốt ở web Boya áp dụng nguyên cho web HSK, trừ phần ghi riêng dưới đây. Sửa khung chung (presenter, games, skills) ở web nào thì cân nhắc chép sang web kia.

## Nguyên tắc cô đã chốt (không tự ý đổi)
- Web hiện chỉ dành cho học viên của cô. Bán cho người tự học: để sau.
- **Không đánh dấu "của cô / của sách"**, không thêm nhãn bản quyền. "Đừng đánh dấu hay chỉnh gì nữa hết."
- Giáo viên và học viên **không thấy link PPT gốc**. Bài giảng chỉ chiếu bằng trình chiếu web.
- Không thiết kế lại từ đầu. Sửa trên nền hiện có, giữ phong cách.
- Chấm AI (Gemini) cho Nói/Viết: **không** cần cờ "giáo viên chấm lại"; cô tự nghe.
- Lôi Đài: câu **nghe** thì có âm, không hiện chữ Hán; câu **chữ** thì không phát âm. Âm phải khớp đúng từ.
- Đề xuất bố cục/nội dung lớn → gửi cô duyệt trước khi dựng.

## Chốt riêng cho web HSK (10/12/2026)
- Tên: **瑶瑶仙门 · YAOYAO HSK**. Repo `tiengtrungyaoyao-cpu/yaoyao-hsk`, nhánh `main`.
- Giáo trình **新HSK教程 (HSK 3.0) + sách bài tập (学练手册)**. **Cô đổi ưu tiên (10/12/2026, tối): làm nội dung HSK 1 trước**, HSK 2 vẫn mở (đã có khung 15 bài), HSK 3–6 "Sắp mở". HSK 1: 15 bài, mỗi bài 3 bài khóa; Bài 1–3 có 跟读绕口令, Bài 4–15 có 热身; phiên âm ở 小语的彩蛋 Bài 1, chữ Hán ở Bài 7; nhân vật thêm 刘小雪, 刘小明, 杨同乐, 刘明. Cấu trúc 11 sảnh giữ như Boya; Khoa Cử theo dạng đề HSK 3.0 + HSKK.
- Phẩm cấp (cảnh giới) theo khóa: HSK 1 炼气境 Luyện Khí Cảnh · HSK 2 筑基境 Trúc Cơ Cảnh · HSK 3 金丹境 Kim Đan Cảnh · HSK 4 元婴境 Nguyên Anh Cảnh · HSK 5 化神境 Hóa Thần Cảnh · HSK 6 炼虚境 Luyện Hư Cảnh. Đang học khóa nào mang cảnh giới khóa đó; học xong trọn khóa là "đột phá" lên cảnh giới kế tiếp. Mai Viên giữ nguyên (cây mai), mục "境界 · Cảnh giới tu luyện" thay "Bảng công danh". Linh vật gọi học viên là "đạo hữu".
- Màu: giữ vàng logo như Boya (vàng chủ đạo, đỏ son điểm nhấn, ngọc phụ); slide thống nhất màu/phông Bài 1 Boya.
- **Ảnh nhân vật và minh hoạ** (cô chốt 10/12/2026): lấy từ file PPT gốc của cô; cái nào PPT không có thì cắt từ PDF sách.
- **Nhân vật**: trong bài dùng đúng nhân vật của sách 新HSK教程 (白家月, 安妮, 王一雪, 王一飞, 陈天中, 李文…; trợ giảng AI của sách là 小语). Bộ chibi cổ trang `img/nv/*` KHÔNG gán vai nhân vật sách; chỉ dùng cho phần mở rộng hoặc làm hình minh hoạ điểm ngữ pháp. YAOYAO (xanh) vẫn là linh vật.

## Triển khai
- **Cloudflare Pages miễn phí** (KHÔNG dùng Netlify): Create app → "Continue to Pages" → Import Git → repo `yaoyao-hsk`, framework None, build `python3 build.py`, output `dist`. Project `yaoyao-xianmen` → **https://yaoyao-xianmen.pages.dev** (đã chạy 10/12/2026, tạo bằng Pages: link `dash.cloudflare.com/?to=/:account/pages/new/provider/github`; menu "Create application → From Git repository" là Worker, không dùng). `build.py` ghi `dist/_headers` (no-cache), đọc `CF_PAGES_COMMIT_SHA`. Gom nhiều sửa rồi mới push.
- Chân trang hiện "Phiên bản <ngày> · <commit>". Commit message tiếng Việt.

## Kiến trúc (khác Boya)
- `page.html`: như Boya. **Nhiều cuốn trong một web**: `BOOKS_CFG` (hsk-1, hsk-2: vị trí trong RANKS, tên, số bài); `BOOK` lấy từ địa chỉ `#hsk-N`, không có thì từ localStorage `yy-hsk-book`, mặc định `hsk-1`; bấm cuốn khác trên giá sách → lưu lựa chọn và tải lại trang. Mỗi cuốn có tiến độ, Mai Viên, lớp (classes.book) riêng. Hằng theo cuốn: `BOOKI`, `BOOKZH`, `BOOKVI`, `TOTAL`, `PRE=[]` (không có buổi nhập môn), REV/XJS dùng chung cho cuốn 15 bài — `PRE=[]` (không có buổi nhập môn), `REV` = r1 Ôn tập sau Bài 10 (Bài 1–10), r2 Ôn tập sau Bài 15 (Bài 11–15) — cô chốt 10/12/2026 chỉ 2 buổi ôn; mỗi dòng `[mã,zh,tên,nhãn,bài cuối,bài đầu]`, `FINAL` kt (Thi cuối khóa · đề HSK 2 + HSKK). **学习小结** của sách: cô chốt (10/12/2026, tối) là **buổi riêng** sau Bài 3, 6, 9, 12, 15 — `XJS` (mã `x1`…`x5`, 学习小结一…五, "Tổng kết 1 · Bài 1–3"…), cùng dạng REV nên `revOf` trả cả hai, `xjOf` riêng cho tổng kết; ô màu vàng (`.les.rev.xjt`), ôn tập màu ngọc. Thứ tự: …3, x1, 4…6, x2, 7…9, x3, 10, r1, 11, 12, x4, 13…15, x5, r2, kt. Tổng 23 buổi. Thêm cấp khác sau này: đổi các hằng này + thư mục content (hiện web chỉ chạy một khóa; muốn nhiều khóa trong một web thì phải làm bộ chọn khóa).
- Định tuyến: `#hsk-1`, `#hsk-2` (danh sách bài của cuốn, thay `#so-cap-1`), `#bai-<key>`, `#bai-<key>-<sảnh>`, `#cam-nang`, `#mai-vien`, `#giao-vien`, `#tui-tong-hop`, `#tui-mo-rong`. localStorage `yaoyao-hsk-1` / `yaoyao-hsk-2`.
- Nội dung: `content/hsk-1/` và `content/hsk-2/`; `index.json` có `titles` (tên 15 bài + 3 điểm 小语讲堂 mỗi bài, lấy từ mục lục sách; trang bài hiện các điểm này) và `lessons` (buổi đã có nội dung, cùng định dạng Boya: `<key>.json`, `slides-<key>.json`, `media/<key>/*`, `skills-<key>.json`).
- `tools/form_chung.py`: ghi vào `content/hsk-2` (đổi bằng biến môi trường `YY_BOOK_DIR`), đọc khung mẫu Bài 1 Boya ở `tools/mau-boya/slides-1.json` (ảnh/âm của khung ở `tools/mau-boya/media/1`, kèm `cac-nuoc.webp`). Khi dựng bài HSK, ảnh/âm khung mẫu dùng tới phải chép vào `content/hsk-2/media/N`. `tools/mau_sua_slides_boya_bai2.py` là script mẫu của Boya Bài 2 (đường dẫn trong đó vẫn là Boya, chỉ để tham khảo cách làm). Bìa slide mẫu ghi 博雅汉语 → bài HSK đổi thành 新HSK教程 2.
- `tools/pptx2web.py`: `python3 tools/pptx2web.py <PPT> content/hsk-2 N`. PPT của cô làm theo skill `hsk-bai-giang-vang`.
- Font, hình sảnh `h/`, linh vật `m/`, Lôi Đài `g/`, presenter (bút + bảng trắng), games, skills: chép nguyên từ Boya 10/12/2026.

## Supabase (dùng chung dự án với web Boya)
- Cùng URL/khoá công khai với Boya (`https://faukbyxmsroukamtfiyk.supabase.co`, `sb_publishable_FK8f_hQBIHjab01i14EhUQ_LrdgliEE`). Một tài khoản đăng nhập được cả hai web. Admin tiengtrungyaoyao@gmail.com; giáo viên đăng ký bằng mã `GIAOVIEN`.
- **`supabase/6-dung-chung-nhieu-web.sql` cô đã chạy 10/12/2026** (Claude không tự kiểm được vì máy không vào được supabase.co): tạo bảng `progress_book(user_id, book, data)` để tiến độ HSK không đè tiến độ Boya (bảng `progress` cũ do web Boya ghi đè toàn bộ). Chưa chạy thì web vẫn mở nhưng tiến độ không lưu lên máy chủ.
- Web HSK: lớp tạo ở trang giáo viên có `classes.book='hsk-2'`; trang giáo viên chỉ hiện lớp có book = BOOK. Bài nộp và hạn nộp ghi mã buổi kèm sách (`lesson='hsk-2:1'`), đọc về thì lọc theo tiền tố và bỏ tiền tố (`LP`, `OWN`, `UNP` trong page.html). Tệp nộp lưu `<uid>/hsk-2-<bài>/...`.
- Hạn chế: mỗi học viên chỉ có một `class_code`; học viên học cả Boya lẫn HSK thì chỉ thuộc một lớp (chưa xử lý — hỏi cô khi cần). Trang giáo viên web Boya vẫn thấy cả lớp HSK (chưa lọc bên đó).
- BTVN kết hợp như Boya (web nhận phần tự chấm + gõ chữ; ảnh vở/video qua Google Classroom).

## Quy ước slide Giảng Đường (cô chốt 08/12/2026, áp dụng mọi bài)
- (Ở repo Boya) `slides-1.json` đã được sửa tay sau khi chuyển từ PPT bằng `tools/sua_slides_bai1.py` (chạy trên bản gốc vừa chuyển). Chuyển lại PPT Bài 1 thì phải chạy lại script này. Bài 2: `tools/sua_slides_bai2.py` (âm thanh từng từ/câu đã cắt sẵn trong media/2, kiểm bằng ASR paraformer; tên riêng không có trong audio sách thì TTS).
- Bài khóa (đọc phân vai): chữ to; chữ Hán, pinyin, nghĩa đều ẨN lúc đầu, 3 nút Hiện chữ Hán / Hiện pinyin / Hiện nghĩa; nghĩa là dòng riêng dưới pinyin (không chèn); KHÔNG có nút che lời đóng vai.
- Thẻ từ: từ nào cũng có loa (từ cùng âm như 他/她 dùng chung file; thiếu file thì tạo TTS và kiểm ASR).
- Slide từ vựng (sửa 10/12/2026): ô chữ Hán + GIF bút thuận + hình minh hoạ HIỆN SẴN (không cần bấm) → bấm hiện lần lượt các ô còn lại của thẻ từ (pinyin, từ loại, nghĩa) → bộ thủ → cụm từ → ví dụ, pinyin (`vocab_steps`). Chữ trong ô thẻ từ không chạm viền (`fit_pill`).
- Bài nhìn tranh điền: hiện tranh trước, đáp án sau. Bài viết lại câu: ô trống và đáp án là cả câu.
- Câu ví dụ, câu hỏi luôn có pinyin đặt đúng trên từng chữ. Chữ Latin/Việt trong ô KaiTi hiển thị bằng Calibri (presenter.js FONT).
- Không đặt trò chơi trong Giảng Đường (chuyển sang Lôi Đài). Không có thanh giờ/đồng hồ đếm ngược ở slide luyện nói. Slide mở rộng từ không có câu hỏi/gợi ý. Bỏ bảng ghép âm và 听写 trong bài chính khoá.
- Số trang ở chân slide = số trên thanh chọn slide.

## FORM CHUẨN MỖI BÀI (chốt sau Bài 1 + Bài 2, 10/12/2026) — bài 3 trở đi làm đúng như vậy
Quy trình: `python3 tools/pptx2web.py <PPT> content/hsk-2 N` → viết `tools/sua_slides_baiN.py` (chép `tools/mau_sua_slides_boya_bai2.py` làm khung, dùng `tools/form_chung.py`) → cắt âm, ảnh vào `media/N` → `N.json` + thêm vào `index.json` → xoá tệp media không dùng.
`form_chung.py` có sẵn: `recolor` (màu, phông về Bài 1), `cover`, `banner`, `dialogue` (bài khóa đọc phân vai), `word_cards` (thẻ Từ mới), `end_slide`, `label_pills`, `pinyin_over`, `fit_img`/`swap_img` (ảnh giữ tỉ lệ), `renumber`.
Thứ tự slide (web HSK: bìa ghi 新HSK教程 2 thay 博雅汉语; "nhân vật chibi theo vai" bên dưới đổi thành nhân vật của sách 新HSK教程, chibi chỉ dùng cho mở rộng/ngữ pháp; phần khởi động/热身 của sách HSK nếu khác form thì hỏi cô):
1. **Bìa** (ảnh thư phòng + YAOYAO + bảng 博雅汉语 · 第N课 · tên bài) → **tên bài** (dải vàng, số bài, ảnh nhóm nhân vật chibi của bài) → **Mục tiêu**.
2. **Ôn tập bài cũ** trên slide (nối từ, hỏi đáp với nhân vật chibi). TẤT CẢ trò chơi ôn tập đầu giờ trong PPT (hộp quà, chém quả, nhìn hình chọn từ…) → chuyển sang **Lôi Đài phần 复习 · Ôn tập** (dữ liệu `loiDai.onTap` trong `N.json`); trò của bài mới (过桥…) → `loiDai` (phần 新课 · Bài mới). Không để trò chơi trong Giảng Đường.
3. **Khởi động**: MỘT slide đoán nghĩa như slide 4 Bài 1 (`guess_slide`): TẤT CẢ danh từ của bài (cả danh từ riêng) với hình, chọn chữ tương ứng hình (A, B, C… hiện đáp án theo cú bấm); ≤6 từ một hàng hình, 7–8 từ hai hàng hình. Hình chung: 人 = YAOYAO chibi, 国 = ảnh các lá cờ (`media/2/cac-nuoc.webp`). Thiếu hình thì nhắn cô xin. → ngay sau đó **Danh từ riêng** (thẻ lật + slide từng từ), rồi mới đến bài khóa 1.
4. Mỗi bài khóa: **slide bài khóa** dạng Bài 1 (bài khóa dài/chữ bé thì TÁCH 2 slide (1/2), (2/2), slide nào cũng có Nghe cả bài; `dialogue` giới hạn chiều cao bong bóng, chữ Hán tới 42px, pinyin/nghĩa 20px) (cột trái: ảnh nhóm, tên, mô tả, Nghe cả bài; bên phải bong bóng theo vai, chữ Hán/pinyin/nghĩa ẨN, 3 nút Hiện; loa từng câu cắt từ audio sách) → **Từ mới (thẻ lật, loa từng từ, Nghe cả bảng, Lật hết, Ẩn pinyin)**; danh từ riêng là thẻ riêng → **slide từng từ**: thẻ từ (chữ, pinyin, từ loại, nghĩa) + GIF bút thuận; bước hiện: **ô chữ Hán + GIF + hình hiện sẵn → các ô còn lại của thẻ từ → bộ thủ → cụm từ (cột phải, chữ nâu #9a6b2f, mỗi dòng một cụm) → ví dụ 1 → pinyin 1 → ví dụ 2 → pinyin 2**; giải thích ngữ pháp đặt ngay sau từ của nó → nối từ → **thẻ lật ôn từ: TRỘN VỊ TRÍ** (không theo thứ tự từ vựng; `fix_flashcards`: thẻ thẳng hàng, giãn đều, mặt trước chữ Hán 56, mặt sau pinyin 26 / chữ 48 / từ loại 19 / nghĩa 21). Thẻ "Từ mới": cỡ chữ Hán đều nhau trong một slide → Luyện tập bài khóa (khung "Luyện nói theo cặp/nhóm") → 听后回答 (có nút Nghe bài khóa) → Đọc phân vai (slide bài khóa lặp lại) → Đến lượt bạn → Câu hỏi bài khóa.
5. **Phần luyện tập** (sửa 10/12/2026): bài tập tổng hợp → luyện nói (không thanh giờ/đồng hồ) → tất cả bài tập của phần ngữ pháp (mỗi slide có nhãn góc phải "Bài tập ngữ pháp", `corner_label`) → bộ thủ → tập viết → mở rộng từ (không câu hỏi/gợi ý) → từ vựng mở rộng.
6. Tổng kết → 生词表 → BTVN (ảnh YAOYAO xanh) → **Tạm biệt**: nền sáng (trắng ngà → vàng nhạt), hai cành hoa đào (`dao-trai/dao-phai.webp`), chữ 瑶 đỏ thư pháp (`yao-do.webp`, phông 志莽行书) góc dưới phải, câu động lực của bài.
Thống nhất: màu Bài 1 (vàng #b8862a, vàng nhạt #f6e4b0, kem #fff9ec, chữ #33230f, nâu #6e5534/#8a5a2b, đỏ #b02a22); phông KaiTi cho chữ Hán, Calibri cho chữ Việt/pinyin, Arial cho số trang; tiêu đề đầu trang Calibri; linh vật đầu trang `header.webp` (YAOYAO); nhãn nhỏ nền vàng nhạt chữ nâu. Mọi nhân vật hiện đại trong PPT đổi sang bộ chibi cổ trang theo vai; từ nào không có tranh thì đặt nhân vật chibi phù hợp. Ảnh không được kéo méo (dùng `fit_img`).
Lôi Đài: trò màn chiếu `hopqua` (hộp quà: câu hỏi hoặc hộp may mắn `{"star":n}` = cộng n sao, tích sao đổi quà, KHÔNG dùng "điểm"), `qieshuiguo` (chém quả, ảnh `g/fruit/*`), `kantu` (nhìn hình/nghĩa chọn từ), `guoqiao` (qua cầu).

## Sảnh Luyện kỹ năng (đã dựng mẫu Bài 1, 07/12/2026)
- `skills.js` + `skills.css` (YaoSkills), nội dung `content/hsk-2/skills-<bài>.json`. Thang 100 mỗi sảnh, đáp án + giải thích ngắn hiện NGAY sau mỗi câu. Điểm lưu ở `S.sk` (đồng bộ vào progress.data.sk); xong hết câu thì sảnh tự đánh dấu hoàn thành; ô sảnh hiện điểm cao nhất.
- Cô chốt: nghe chọn phiên âm/thanh điệu CHỈ ở 4 buổi phát âm (dạng `lpy` chưa làm). Câu/hội thoại nghe được TỰ SOẠN mới từ từ vựng + ngữ pháp bài, không cần y bài khoá. Thêm dạng đề nghe/đọc HSK nhưng dùng từ của sách. Nói: hội thoại hỏi–đáp tự do (không theo mẫu thay thế). Đọc: thêm trả lời câu hỏi (gõ chữ), đoạn văn có bật/tắt phiên âm + đọc mẫu + tự đọc. Viết: chỉ vài chữ tiêu biểu theo nét; viết câu theo tranh (gõ chữ).
- Dạng câu: nghe `lw` (từ → nghĩa, dùng audio của cô trong vocab), `ltf` (tranh đúng/sai), `lpic` (câu → tranh), `ldq` (hội thoại → chọn câu), `lfill` (hội thoại điền từ); nói `say` (nói theo), `chat` (YAOYAO hỏi, trả lời micro; `acc` câu chấp nhận, `prefix` cho câu tự do), `picsay`; đọc `passage`, `rtf`, `rq` (gõ, chấm theo `keys` nhóm từ khoá + `forbid`), `match`; viết `stroke` (Hanzi Writer, `lib/`), `order`, `picw`. Luyện Công trộn ngẫu nhiên câu tự chấm, có giờ.
- Chấm nói: Web Speech API (zh-CN, miễn phí; Chrome/Android/Safari). Nghe liên tục (continuous) để câu dài không bị cắt ở chỗ ngắt hơi, ghép các đoạn (Safari trả đoạn cộng dồn thì không lặp), tự dừng sau ~2,2 giây im lặng, giới hạn 8 giây + 0,7 giây/chữ (tối đa 40 giây). Máy không có thì ghi âm + tự chấm. Gemini để sau.
- Tranh: ghép nhân vật `img/nv/*` (cast trong JSON) + biểu tượng/bảng đen/thẻ tên. Cô có thể gửi tranh thật để thay.
- Âm thanh câu mới: `python3 tools/skills_audio.py content/hsk-2/skills-N.json` (TTS Matcha zh-baker, giọng nam = hạ cao độ); luôn kiểm bằng ASR. Pinyin viết tay/kiểm tay (theo sách: Nǐ hǎo, Bú shì, xuésheng).
- Chữ nét: `python3 tools/hz_data.py <thư mục hanzi-writer-data>` chép dữ liệu nét cho mọi chữ trong content/.
- Chưa làm: bảng điểm kỹ năng cho giáo viên; nội dung bài 2–30 và p1–p4.

## HSK 1 · tiến độ nội dung (10/12/2026)
- Cuốn HSK 1 có **4 buổi nhập môn p1–p4 như Boya** (Phát âm 1–3, Chữ Hán · Số đếm; `PRE` trong page.html chỉ cho hsk-1) → 27 buổi. p1–p4 chưa có nội dung (chờ cô).
- **Bài 1 (AI小语，你好！) đã dựng Giảng Đường theo FORM CHUẨN**: `python3 tools/pptx2web.py "bài 1.pptx" content/hsk-1 1` rồi `python3 tools/sua_slides_bai1.py` (mặc định YY_BOOK_DIR=content/hsk-1). Script có sẵn `vocab_slide` (dựng slide từng từ từ khung slide 18 Boya Bài 2), `flash_slides` (thẻ lật trộn vị trí), `spread` (pinyin không chồng); khung mẫu ở `tools/mau-boya/slides-2-mau.json` (tu, the, btvn, ket) + `tools/mau-boya/media/2`. Bài 2 trở đi: chép script này làm khung.
- Âm Bài 1: w-*.mp3 từng từ, k1-*/k2-*/k3-* từng câu (cắt từ 1-1…1-6 của PPT, kiểm ASR). PPT không có âm cho 4 bài luyện phát âm (slide 7–10 "听录音…") → xin cô file nghe.
- 1.json: vocab (13 từ có âm), Cẩm Nang (4 điểm ngữ pháp + ghi nhớ ngữ âm), Lôi Đài bài mới (hộp quà, chém quả, nhìn hình, qua cầu). Bài 1 chưa có Ôn tập (trước nó là p4). BTVN slide: mục SBT để chung "Bài tập SBT Bài 1", chờ cô cho số bài.

## Việc còn treo / cần hỏi cô
1. (Xong 10/12/2026) Repo, Cloudflare Pages, SQL file 6. Còn: cô thử đăng nhập + tạo lớp HSK 2 ở trang giáo viên.
2. (Đã chốt) Ôn tập 2 buổi sau Bài 10 và 15; 学习小结 là buổi riêng sau Bài 3/6/9/12/15; ảnh lấy từ PPT gốc, thiếu thì cắt PDF sách.
4. Nội dung HSK 1 (làm trước) rồi HSK 2: chờ PPT từng bài của cô; PDF HSK 1 sách (148 trang, bản tiếng Việt) + SBT (150 trang) cô gửi 10/12/2026; (skill `hsk-bai-giang-vang`); PDF sách + SBT cô đã gửi trong chat 10/12/2026 (Giáo_trình_HSK2.pdf 164 trang, New_HSK_Course_Workbook_2 175 trang) — Claude không giữ được tệp giữa các phiên, cần thì xin cô gửi lại.
5. Khoa Cử dạng đề HSK 3.0 + HSKK; Cẩm Nang, BTVN, sảnh kỹ năng HSK 2.

## Khóa bài và cấp quyền cuốn (cô chốt 10/12/2026, cả web Boya và HSK)
- Mở buổi sau khi buổi trước xong **ít nhất 3 gian bất kỳ** trong nhóm Luyện kỹ năng + Củng cố & kiểm tra (`NEED=3`, `PRAC`, `unlocked`, `lockPage` trong page.html). Gian Trên lớp không tính. Ô bài chưa mở mờ + 🔒; vào thẳng link cũng ra trang "chưa mở". Giáo viên/admin mở hết. Không có nút mở tay từng bài (cô không cần).
- Cấp quyền cuốn: Trang giáo viên có cột "Cuốn được mở" (ô tích Boya SC I…CC, HSK 1…6, lưu `profiles.books`); cuốn của lớp (`classes.book`) luôn mở sẵn. Chưa được cấp thì đăng nhập vẫn được nhưng mọi buổi khóa, nhắc liên hệ cô. `supabase/7-cap-quyen-cuon.sql` (cột books + guard_profile chặn học viên tự sửa) **cô đã chạy 10/12/2026**. Khóa cuốn (cô yêu cầu 10/12/2026): `profiles.books` chứa `'hsk-2'` = mở thêm, `'!hsk-1'` = khóa (khóa được cả cuốn của lớp; ô cuốn của lớp viền nét đứt '·lớp'); `booksOf`, `setBook`. Có thanh **"Cả lớp"** trên bảng học viên: chọn cuốn → Mở cho cả lớp / Khóa cả lớp (hỏi xác nhận). Cách cô chia lớp: mã kiểu `HY01-K01`, `HY01-K02`… (một nhóm học viên, mỗi khóa một mã lớp, lớp gắn với một cuốn); học xong khóa thì chuyển lớp ở cột "Lớp" — cùng một tài khoản, tiến độ từng cuốn giữ nguyên. Cô chốt (10/12/2026): học viên đăng ký bằng **mã lớp đầy đủ** (ví dụ `HY01-K01`, không viết thường/hoa cũng được); không làm kiểu chỉ gõ `HY01`; chưa làm chuyển lớp giữa web Boya và web HSK (muốn xem thêm cuốn thì tích ở "Cuốn được mở"). Web HSK: cột "Lớp" liệt kê mọi lớp HSK (`TV.allCls`) để chuyển HSK 1 → HSK 2.
- Luyện nói (10/12/2026): sửa lỗi câu thứ hai trở đi không nhận (mỗi lượt một bộ nghe, bấm câu khác thì đóng lượt cũ, hẹn giờ cứu, Safari nghe từng đoạn rồi mở lại). Cô đã duyệt thiết kế lại Luận Đạo: câu mẫu tô màu từng chữ (đúng xanh, sai đỏ, bấm chữ đỏ nghe lại), nghe Giọng mẫu / Giọng em (ghi âm tại máy, KHÔNG lưu lên máy chủ), chấm 1–3 sao, Nói lại / Câu tiếp; Trò chuyện với YAOYAO dạng nhắn tin, chấm đúng ý theo từ khóa.

## Thử nghiệm
- Chạy thử: `python3 build.py && cd dist && python3 -m http.server 8000`, chụp bằng Playwright.
- Không có Supabase thì web chạy chế độ offline (`CLOUD=false`), lưu localStorage.
