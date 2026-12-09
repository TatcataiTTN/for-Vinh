"""Tính lại ĐỘC LẬP đáp số tự luận của 32 mã đề cuối kỳ từ CHÍNH văn bản đề hiển thị trên trang (regex), bằng statistics + tích phân số viết tay
(không dùng lại mã sinh đề, không dùng scipy.stats). Cũng kiểm các ô tra bảng và 8 mã đề thật so với PDF gốc.
Chạy từ thư mục probstat: python3 tests/verify_finalexam.py [PDF HK1.2] [PDF V2]"""
import re, json, math, statistics, subprocess, sys, html
from scipy.integrate import quad
page = open('vi/de-cuoi-ky-that/index.html', encoding='utf-8').read()
D = json.loads(html.unescape(re.search(r'<script type="application/json" id="finalexam-data">(.*?)</script>', page, re.S).group(1)).replace('<\\/', '</'))
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
def bis(f, lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return (lo + hi) / 2
def zq(p): return bis(lambda z: Phi(z) - p, -10, 10)
def tpdf(x, v): return math.exp(math.lgamma((v + 1) / 2) - math.lgamma(v / 2)) / math.sqrt(v * math.pi) * (1 + x * x / v) ** (-(v + 1) / 2)
def tcdf(x, v): return 0.5 + (quad(lambda t: tpdf(t, v), 0, x)[0] if x >= 0 else -quad(lambda t: tpdf(t, v), x, 0)[0])
def tq(p, v): return bis(lambda t: tcdf(t, v) - p, 0.0, 60.0)
bad = []; n = 0
def chk(code, k, got, exp, tol):
    global n; n += 1
    if abs(got - exp) > tol: bad.append((code, k, got, round(exp, 5)))
def parse_data(text):
    seg = re.search(r'Số liệu \(.*?\): (.*?)\.\s', text + ' ').group(1)
    items = [s.strip() for s in seg.split(';')]; mids = []; fr = []
    for s in items:
        lab, c = s.rsplit(':', 1); fr.append(int(c))
        m = re.match(r'(-?[\d.]+)–(-?[\d.]+)$', lab.strip())
        mids.append((float(m[1]) + float(m[2])) / 2 if m else float(lab))
    return mids, fr
for e in D:
    code = e['code']
    for ess in e['ess']:
        T = ess['text']; F = {f['k']: f for f in ess['fields']}
        if 'xb' in F:
            mids, fr = parse_data(T); N = sum(fr); xb = sum(m * k for m, k in zip(mids, fr)) / N; s2 = sum(k * (m - xb) ** 2 for m, k in zip(mids, fr)) / (N - 1)
            chk(code, 'x̄', F['xb']['a'], xb, 1e-5)
            if 's2' in F: chk(code, 's²', F['s2']['a'], s2, 1e-4)
            if 'lo' in F:     # khoảng tin cậy
                conf = int(re.search(r'Độ tin cậy (\d+)%', T)[1]) / 100; sg = re.search(r'σ = ([\d.]+) đã biết', T)
                if sg: c = zq(1 - (1 - conf) / 2); e_ = c * float(sg[1]) / math.sqrt(N)
                else: c = tq(1 - (1 - conf) / 2, N - 1); e_ = c * math.sqrt(s2 / N)
                chk(code, 'crit', F['crit']['a'], c, 0.0061 * c); chk(code, 'lo', F['lo']['a'], xb - e_, 0.012 * e_ + 0.005); chk(code, 'hi', F['hi']['a'], xb + e_, 0.012 * e_ + 0.005)
            else:             # kiểm định
                al = int(re.search(r'α = (\d+)%', T)[1]) / 100; mu0 = float(re.search(r'có (?:lớn hơn|nhỏ hơn|khác) ([\d.]+) hay không', T)[1]); side = re.search(r'có (lớn hơn|nhỏ hơn|khác)', T)[1]
                Tn = (xb - mu0) / math.sqrt(s2 / N); chk(code, 'T', F['T']['a'], Tn, 1e-4)
                p = 1 - al / 2 if side == 'khác' else 1 - al; c = tq(p, N - 1); cs = c if side != 'nhỏ hơn' else -c
                chk(code, 'crit', abs(F['crit']['a']), c, 0.0061 * c)
                rej = abs(Tn) > c if side == 'khác' else (Tn > c if side == 'lớn hơn' else Tn < -c)
                n += 1
                if (F['kl']['a'] == 'bác bỏ') != rej: bad.append((code, 'kết luận', F['kl']['a'], rej))
        else:
            pts = [(float(a), float(b)) for a, b in re.findall(r'\(([\d.\-]+); ([\d.\-]+)\)', T)]; xs, ys = zip(*pts); mx, my = statistics.fmean(xs), statistics.fmean(ys)
            sxy = sum((a - mx) * (b - my) for a, b in pts); sxx = sum((a - mx) ** 2 for a in xs); syy = sum((b - my) ** 2 for b in ys)
            if 'r' in F: chk(code, 'r', F['r']['a'], sxy / math.sqrt(sxx * syy), 1e-5)
            else:
                k1 = sxy / sxx; k0 = my - k1 * mx; x0 = float(re.search(r'khi x = ([\d.]+)', T)[1]); chk(code, 'k1', F['k1']['a'], k1, 1e-5); chk(code, 'k0', F['k0']['a'], k0, 1e-5); chk(code, 'ŷ', F['y0']['a'], k0 + k1 * x0, 1e-5)
print('32 mã đề, tự luận: phép so sánh', n, '| LỆCH', len(bad)); [print(' ', b) for b in bad[:15]]
# so 8 mã đề thật với PDF gốc: dữ liệu tự luận phải xuất hiện đúng trong văn bản PDF
if len(sys.argv) >= 3:
    pdf_n = 0
    for path, prefix in ((sys.argv[1], 'HK1.2'), (sys.argv[2], 'V2')):
        txt = re.sub(r'\s+', ' ', subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout)
        for e in [d for d in D if d['code'].startswith(prefix)]:
            for ess in e['ess']:
                seg = re.search(r'Số liệu \(.*?\): (.*?)\.\s', ess['text'] + ' ') or re.search(r'Số liệu: (.*?)\. ', ess['text'] + ' ')
                nums = re.findall(r'-?\d+(?:\.\d+)?', seg.group(1))
                pdf_n += 1
                for q in nums:
                    if not re.search(r'(?<![\d.])' + re.escape(q) + r'(?![\d])', txt): bad.append((e['code'], 'số không thấy trong PDF', q))
    print('đối chiếu số liệu tự luận 8 mã đề thật với PDF gốc:', pdf_n, 'khối | LỆCH tổng', len(bad))

# ── trắc nghiệm Câu 1: tính lại độc lập từ đề (cả 32 mã đề)
mb = []; mn_ = 0
def num(t): return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', t.replace('−', '-'))]
for e in D:
    for q in e['mcq']:
        S = q['stem']; ok = q['opts'][q['ans']]; k = None
        if m := re.search(r'Ước lượng điểm của .*?trung bình', S) and re.search(r': ([\d, ]+)\. Ước lượng', S):
            v = statistics.fmean(map(float, re.search(r': ([\d, ]+)\. Ước lượng', S)[1].split(','))); k = ('mean', abs(num(ok)[0] - v) < 1e-9)
        elif re.search(r'phương sai σ² là', S) and re.search(r': ([\d, ]+)\. Ước lượng', S):
            v = statistics.variance(map(float, re.search(r': ([\d, ]+)\. Ước lượng', S)[1].split(','))); k = ('var', abs(num(ok)[0] - v) < 1e-3)
        elif re.search(r'Hệ số hồi quy k₁', S) and re.search(r'x = ([\d., ]+); y = ([\d., ]+)\.', S):
            xs = list(map(float, re.search(r'x = ([\d., ]+); y', S)[1].split(','))); ys = list(map(float, re.search(r'; y = ([\d., ]+)\.', S)[1].split(',')))
            mx, my = statistics.fmean(xs), statistics.fmean(ys); v = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs); k = ('slope', abs(num(ok)[-1] - v) <= 0.0006 + 1e-9)
        elif m := re.search(r'là y = ([\d.]+) \+ ([\d.]+)x\. Khi x = ([\d.]+)', S):
            v = float(m[1]) + float(m[2]) * float(m[3]); k = ('predict', abs(num(ok)[0] - v) < 0.06)
        elif m := re.search(r'Miền bác bỏ của Z = .*kiểm định H₀: μ = [\d.]+ với H₁: μ ([<>]) [\d.]+ ở mức α = (\d+)%', S) or re.search(r'kiểm định H₀: μ = [\d.]+ với H₁: μ ([<>]) [\d.]+ ở mức α = (\d+)%\. Miền bác bỏ', S):
            z = zq(1 - int(m[2]) / 100); want = f'{{Z > {z:.3f}}}' if m[1] == '>' else f'{{Z < −{z:.3f}}}'; k = ('region', ok == want or ok == want.replace('Z', 'T'))
        elif m := re.search(r'Xác suất .*?loại A, biết rằng nó bị lỗi', S):
            a_, b_ = map(int, re.search(r'có (\d+) sản phẩm loại A và (\d+) sản phẩm loại B bị lỗi', S).groups()); k = ('cond', ok == f'{a_}/{a_+b_}' or abs(eval(ok) - a_ / (a_ + b_)) < 1e-12)
        if k:
            mn_ += 1
            if not k[1]: mb.append((e['code'], k[0], S[:50], ok))
print('trắc nghiệm Câu 1 tính lại độc lập:', mn_, 'câu | LỆCH', len(mb)); [print(' ', b) for b in mb[:10]]
bad += mb
sys.exit(1 if bad else 0)
