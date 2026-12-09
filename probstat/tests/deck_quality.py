"""Cổng chất lượng cho deck walkthrough (chặt chẽ, không đệm chữ): mỗi slide nội dung phải có số hoặc bảng cần thiết; không có câu lặp giữa các slide;
không có cụm đệm; slide không quá dài (cuộn dọc) cũng không rỗng. Dùng: python3 tests/deck_quality.py vi/bai-mau-giua-ky vi/bai-mau-cuoi-ky vi/bai-mau-tu-luan"""
import re, sys, html, collections
FILLER = ['Chốt lại', 'Chỗ hay nhầm', 'Nói cách khác', 'Như đã nói', 'Điều này cho thấy rằng', 'Tóm lại là']
bad = []; tot = 0
for d in sys.argv[1:]:
    t = open(d + '/index.html', encoding='utf-8').read()
    slides = re.findall(r'<div class="mdeck-slide( part-divider)?">(.*?)</div>(?=<div class="mdeck-slide|</div><div class="mdeck-bar)', t, re.S)
    if not slides: bad.append((d, 'không tìm thấy slide')); continue
    sents = collections.Counter(); tot += len(slides)
    for i, (div, body) in enumerate(slides, 1):
        txt = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<span class="katex-mathml">.*?</span>', '', body, flags=re.S))); txt = re.sub(r'\s+', ' ', txt).strip()
        if div: continue
        nums = len(re.findall(r'\d+(?:[.,]\d+)?', txt)); has_tbl = '<table' in body
        if len(txt) < 60: bad.append((d, i, 'slide gần rỗng', txt[:50]))
        if len(txt) > 1900: bad.append((d, i, 'slide quá dài', len(txt)))
        if nums < 3 and not has_tbl and not any(k in txt for k in ('Cách học', 'Việc tiếp theo', 'Chuẩn bị cho kỳ thi')): bad.append((d, i, 'ít số liệu (nghi đệm chữ)', nums))
        for fphr in FILLER:
            if fphr in txt: bad.append((d, i, 'cụm đệm', fphr))
        for s in re.split(r'(?<=[.!?])\s+', txt):
            if len(s) > 70: sents[s] += 1
    for s, c in sents.items():
        if c > 2 and not re.search(r'Chép đề|tự làm|Tự làm|che lời giải|che phần lời giải|Bài tương tự', s): bad.append((d, 'câu lặp ≥ 3 slide', s[:70]))
print('đã kiểm', tot, 'slide ở', len(sys.argv) - 1, 'deck | VẤN ĐỀ:', len(bad)); [print(' ', b) for b in bad[:20]]
sys.exit(1 if bad else 0)
