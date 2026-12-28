"""Khung Giảng Đường HSK 1 (từ Bài 8, 22/12/2026) = tools/hsk2_khung.py + phiên âm dùng chung (lex_hsk1) + dựng trọn một bài khóa.
Script từng bài: os.environ['YY_KEY']=N; exec(open('tools/hsk1_khung.py').read()); khai báo V, SACH1.., K1.., BK..; ghép `out`; finish(out)."""
import os
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
from lex_hsk1 import LEX1, py, LA
NO_PY = False
LEX.clear(); LEX.update(LEX1)
SO = int(KEY) if KEY.isdigit() else int(os.environ.get('YY_SO', 15))


def lo(s, zh, vi, a):
    """một lời thoại: phiên âm tự sinh (soát lại với sách)"""
    zs = zh if isinstance(zh, list) else [zh]; ps = []
    for i, z in enumerate(zs): ps.append(py(z, True if i == 0 or zs[i - 1][-1] in '。？！' else 'tiep'))
    return dict(s=s, zh=zs, py=ps, vi=vi if isinstance(vi, list) else [vi], a=M + a + '.mp3')


def kiem_vd(thu_tu, bo=()):
    """ví dụ của từng từ chỉ dùng từ bài trước + từ đứng trước (bo: tên riêng, từ mở rộng đi kèm)"""
    for i, h in enumerate(thu_tu):
        if h not in V: continue
        for t in V[h][5] + V[h][6]:
            bad = kiem(t, SO, list(bo) + thu_tu[:i + 1])
            if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def kiem_noi(ds, bo=()):
    for t in ds:
        b = kiem(re.sub('|'.join(['……'] + list(bo)), '|', t), SO + 1)
        if b: print('!! câu vượt từ:', t, b)


def noi5(title, hs, seed, tab='sc'):
    rnd = random.Random(seed); ms = [V_MEAN[h] for h in hs]; o = ms[:]
    while any(a == b for a, b in zip(o, ms)): rnd.shuffle(o)
    return noi_tu(title, [(LEX.get(h) or py(h), h) for h in hs], o, tab=tab)


def day_tu(k, SACH, sau, thu_tu=None):
    """thẻ Từ mới + từng từ (sau[h] = các slide đặt ngay sau từ h)"""
    r = [word_cards_n(f'Từ mới ({k})', SACH, M + f'tm{k}.mp3')]
    for h in thu_tu or SACH:
        r.append(vocab_slide(h, f'Bài khóa {k} · 生词')); r += sau.get(h, [])
    return r


def bai_khoa(k, BK, K, cuts, SACH, sau, noi, hoi=None, chon=None, cuoi=(), thu_tu=None):
    t = f'Bài khóa {k}'
    r = bk(t, BK, K, cuts) + day_tu(k, SACH, sau, thu_tu) + list(cuoi)
    r.append(noi5(t + ' · Nối từ', noi, SO * 10 + k)); r += flash_slides(SACH, t, SO * 10 + k)
    if chon: r.append(nghe_chon(t, chon, BK[3], ins='Nghe hội thoại hai lượt và chọn đáp án đúng.'))
    if hoi: r.append(qa_slide(t, '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', hoi, audio=BK[3]))
    return r + bk('Đọc phân vai · ' + t, BK, K, cuts)


def noi_mau(TALK, de, tieu, tab='Luyện nói · 课堂活动'):
    n = (len(TALK) + 3) // 4
    kiem_noi([z for z, _ in TALK], ('阮文安', '越南'))
    return [speak_slide(f'{tab} ({i + 1}/{n})', 'Bài nói mẫu', de, TALK[i * 4:(i + 1) * 4], box_title=tieu, rh=12.4, y0=26.0, zsz=30) for i in range(n)]


def ket(SACHS, proper, grams, btvn, ke):
    """tổng kết → 生词表 → BTVN → tạm biệt"""
    a = SACHS[0] + SACHS[1]; allw = list(proper) + sum(SACHS, [])
    r = [tong_ket(a, SACHS[2], grams, 'Bài khóa 1–2', 'Bài khóa 3', ' · '.join(proper) or ' ')]
    per = 28; n = (len(allw) + per - 1) // per
    for i in range(n): r.append(vocab_table(f'生词表 · Tổng hợp từ vựng ({i + 1}/{n})' if n > 1 else '生词表 · Tổng hợp từ vựng', allw[i * per:(i + 1) * per], i * per + 1))
    r.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', f'2.  Làm SBT Bài {KEY}, chụp ảnh nộp Google Classroom', '3.  ' + btvn[0], '☆ Bài tập khuyến khích', '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  ' + btvn[1]]))
    r.append(tam_biet(ke if isinstance(ke, str) else f'Tan học! Hẹn gặp lại cả lớp ở Bài {ke}')); return r


def xong(out):
    if MISS: print('Chữ đọc bằng pypinyin (kiểm tay):', sorted(MISS))
    if LA: print('py():', sorted(LA))
    finish(out)
