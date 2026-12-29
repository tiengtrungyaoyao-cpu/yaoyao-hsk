"""Cô chốt 28/12/2026: slide KHÔNG ghi lời chỉ dẫn thao tác kiểu “(bấm để xem đáp án)”, “bấm thẻ để lật nghĩa”… chỉ giữ lời dặn của bài tập.
Hàm sach(slides) được finish() trong hsk2_khung.py gọi cho bài mới; chạy tay: python3 tools/bo_ghi_chu_bam.py content/hsk-1 content/hsk-2 content/hsk-3"""
import glob, json, re, sys
DOI = {'Bấm thẻ để lật nghĩa · bấm loa để nghe': '', 'Nghe bài nói trước, rồi bấm để hiện chữ Hán.': 'Nghe bài nói mẫu.', 'Bấm vào các từ theo đúng thứ tự để tạo thành câu.': 'Sắp xếp các từ thành câu đúng.',
       'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.': 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra.', 'Sắp xếp thành câu: đoán trước, rồi bấm để kiểm tra.': 'Sắp xếp các từ thành câu đúng.',
       'Bấm chọn đáp án đúng.': 'Chọn đáp án đúng.', 'Trật tự cơ bản: Chủ ngữ + Vị ngữ + Tân ngữ. Bấm để hiện tân ngữ.': 'Trật tự cơ bản: Chủ ngữ + Vị ngữ + Tân ngữ.',
       'Bấm từng ô để nghe, đọc theo, rồi đọc to cả hàng.': 'Nghe, đọc theo, rồi đọc to cả hàng.', 'Bấm từng ô để nghe, đọc theo.': 'Nghe và đọc theo.', 'Đọc to cả bảng. Bấm để nghe lại âm chưa chắc.': 'Đọc to cả bảng.', 'Bấm nghe, đọc theo; bấm chuột để xem nghĩa.': 'Nghe và đọc theo.',
       'Nhìn hình đoán chữ, bấm xem chữ Hán và nghĩa. Bấm chữ để nghe.': 'Nhìn hình, đoán chữ.', 'Bấm nghe, đọc theo; vừa đọc vừa giơ tay ra số.': 'Nghe, đọc theo; vừa đọc vừa giơ tay ra số.', 'Bấm để nghe, đọc theo.': 'Nghe và đọc theo.', 'Đọc to số, rồi bấm xem đáp án.': 'Đọc to các số.',
       'Đọc to trước, rồi bấm nghe để kiểm tra.': 'Đọc to trước, rồi nghe để kiểm tra.', 'Bấm nghe, đọc theo. Chú ý: qu, xu là q + ü, x + ü.': 'Nghe, đọc theo. Chú ý: qu, xu là q + ü, x + ü.', 'Bấm nghe. Vừa đọc vừa đưa tay theo hướng của thanh.': 'Vừa đọc vừa đưa tay theo hướng của thanh.',
       'Bấm nghe rồi đọc theo, chú ý hình miệng.': 'Nghe và đọc theo, chú ý hình miệng.', 'Âm môi. Bấm nghe rồi đọc theo.': 'Âm môi. Nghe và đọc theo.', 'Âm đầu lưỡi. Bấm nghe rồi đọc theo.': 'Âm đầu lưỡi. Nghe và đọc theo.', 'Âm cuống lưỡi. Bấm nghe rồi đọc theo.': 'Âm cuống lưỡi. Nghe và đọc theo.',
       'Bấm nghe rồi đọc theo.': 'Nghe và đọc theo.', 'Bấm nghe, đọc theo, rồi chào bạn bên cạnh.': 'Nghe, đọc theo, rồi chào bạn bên cạnh.'}


DOI.update({'Bấm thẻ để lật nghĩa': '', 'Động từ kết hợp được với những danh từ nào? Bấm hiện từng đáp án.': 'Động từ kết hợp được với những danh từ nào?',
       'Bấm từng từ theo đúng thứ tự để xếp câu. Bấm sai, từ sẽ lắc!': 'Sắp xếp các từ thành câu đúng.', 'Bấm câu hỏi để hiện câu trả lời.': 'Trả lời câu hỏi.',
       'Đọc to; bấm để xem cách nói thứ hai với 周.': 'Đọc to, rồi nói cách thứ hai với 周.', 'Điền vào bảng theo mẫu: bấm để xem từng hàng (月 yuè: tháng).': 'Điền vào bảng theo mẫu (月 yuè: tháng).',
       'Bấm từng thẻ để hiện câu mẫu · Hỏi bạn: 你几点起床？你几点睡觉？': 'Hỏi bạn: 你几点起床？你几点睡觉？'})
# đuôi câu kiểu “…, rồi bấm để xem đáp án.” / “… – bấm ô để hiện đáp án.”
DUOI = re.compile(r'(?:\s*[,:·–]\s*|\s+)(?:đoán trước, )?(?:rồi )?bấm (?:ô )?(?:để |xem |hiện )[^.]*\.?$')
def _t(e): return ''.join(r['t'] for p in (e.get('tx') or {}).get('p', []) for r in p['runs'])
def sach(slides):
    n = 0
    for s in slides:
        bo = set()
        for e in s['els']:
            t = _t(e)
            if 'ấm' not in t: continue
            m = DOI.get(t.strip())
            if m is None: m = re.sub(r'\s*\((B|b)ấm[^)]*\)\.?', '', t).replace(' .', '.'); m = m.strip() + ('.' if m != t.strip() and m.strip() and m.strip()[-1] not in '.?!:？。！…' else '')
            if m and DUOI.search(m):
                m = DUOI.sub('', m).rstrip(); m += '' if m[-1] in '.?!:？' or ' · ' in m or m.startswith('Ôn tổng hợp') else '.'
            if m == t.strip(): continue
            n += 1
            if not m: bo.add(e['id']); continue
            p = e['tx']['p'][0]; k = next((i for i, r in enumerate(p['runs']) if r['t'].strip()), 0); p['runs'] = [dict(p['runs'][k], t=m)]; e['tx']['p'] = [p]
        if bo: s['els'] = [e for e in s['els'] if e['id'] not in bo]
    return n


if __name__ == '__main__':
    for d in sys.argv[1:]:
        for f in sorted(glob.glob(d + '/slides-*.json')):
            D = json.load(open(f)); n = sach(D['slides'])
            if n: json.dump(D, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print(f, n)
