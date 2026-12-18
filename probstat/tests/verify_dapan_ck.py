"""Kiểm lời giải đầy đủ cuối kỳ (8 mã thật + 24 mã mới): đủ kết luận, phép thay số tự tính lại được, không còn ký hiệu thô hay số 0 âm."""
import re, html, math, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'build'))
import final_exam as F
bad = []; n_eq = n_ess = n_mcq = 0
def num(s): return float(s.replace('−', '-'))
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
def chk(code, what, a, b, tol):
    global n_eq; n_eq += 1
    if abs(a - b) > tol: bad.append((code, what, a, b))
for p in F.payload():
    code = p['code']
    for q in p['mcq']:
        n_mcq += 1
        if re.search(r'_\{|−0\.0+\b', q['expl']): bad.append((code, 'ký hiệu thô', q['expl'][:60]))
    for e in p['ess']:
        n_ess += 1; t = txt(e['sol']); keys = [f['k'] for f in e['fields']]
        if 'Kết luận' not in t: bad.append((code, e['title'], 'thiếu kết luận'))
        if re.search(r'−0\.0+(?!\d)|_\{', t): bad.append((code, e['title'], 'số 0 âm hoặc ký hiệu thô'))
        for a, b, n, m, num_, v in re.findall(r'\(([\d.]+) − ([\d.]+)²/(\d+)\)/(\d+) = ([\d.]+)/\d+ = ([\d.]+)', t):
            a, b, n, m = float(a), float(b), int(n), int(m)
            chk(code, 'tử s²', a - b * b / n, float(num_), 6e-5 * max(1, 1)); chk(code, 's²', (a - b * b / n) / m, float(v), 6e-5)
        for a, b, v in re.findall(r'k₁ = S xy /S xx = ([−\d.]+)/([\d.]+) = ([−\d.]+)', re.sub(r'\s+', ' ', t)):
            chk(code, 'k₁', num(a) / num(b), num(v), 2e-4)
        if 'k1' in keys:
            rows = re.findall(r'<tr><td>([−\d.]+)</td><td>([−\d.]+)</td><td>[−\d.]+</td><td>[−\d.]+</td><td>([−\d.]+)</td><td>([−\d.]+)</td></tr>', e['sol'])
            tot = re.search(r'<td colspan="4"><b>Tổng</b></td><td><b>([−\d.]+)</b></td><td><b>([−\d.]+)</b>', e['sol'])
            assert rows and tot, (code, 'thiếu bảng hồi quy')
            xs = [num(r[0]) for r in rows]; ys = [num(r[1]) for r in rows]; mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
            chk(code, 'Sxy', sum((x - mx) * (y - my) for x, y in zip(xs, ys)), num(tot[1]), 6e-4); chk(code, 'Sxx', sum((x - mx) ** 2 for x in xs), num(tot[2]), 6e-4)
assert n_eq == 2 * 62 + 3 * 2, n_eq      # 62 bài cần s² (tử + kết quả) và 2 bài hồi quy (k₁, Sxy, Sxx): không bài nào lọt mẫu dò
print(f'{n_ess} bài tự luận, {n_mcq} câu trắc nghiệm, {n_eq} phép tính lại | lỗi:', len(bad))
for b in bad[:15]: print(' ', b)
sys.exit(1 if bad else 0)
