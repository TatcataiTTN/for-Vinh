"""Đối chiếu độc lập đáp án đầy đủ giữa kỳ: chỉ đọc chữ trên trang, tính lại bằng math/statistics, so đáp số."""
import re, html, math, statistics as S, pathlib
src = pathlib.Path(__file__).parent.parent.joinpath('vi/bai-mau-giua-ky/index.html').read_text(encoding='utf-8')
blocks = re.findall(r'<details class="dapan"[^>]*>(.*?)</details>', src, re.S)
assert len(blocks) == 10
N = S.NormalDist(); bad = []; count = 0
def chk(code, name, got, want, tol):
    global count; count += 1
    if abs(got - want) > tol: bad.append((code, name, got, want))
def num(s): return float(s.replace('−', '-'))
for b in blocks:
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'</(p|li|tr|summary|h3|table)>', '\n', b)))
    t = re.sub(r'[ \t]+', ' ', t)
    code = re.search(r'Mã đề (Ak\d+)', t).group(1)
    q = {int(i): x for i, x in re.findall(r'Câu (\d) \. (.*?)(?=\n ?Câu \d \.|Tự luận \()', t.replace('.  ', ' . '), re.S)} if False else {}
    parts = re.split(r'\n\s*Câu (\d)\.', '\n' + t.split('Tự luận (Câu 9')[0])
    q = {int(parts[i]): parts[i+1] for i in range(1, len(parts), 2)}
    ans = {i: num(re.search(r'Đáp số:[^\d−-]*([−-]?\d+(?:\.\d+)?)', q[i]).group(1)) for i in q}
    assert sorted(ans) == list(range(1, 9)), (code, ans)
    a = int(re.search(r'α = (\d+)%', q[1]).group(1)) / 100
    chk(code, 'c1', ans[1], N.inv_cdf(1 - a), 0.002)
    nm, nu = map(int, re.search(r'lớp (\d+) nam, (\d+) nữ', q[2]).groups()); chk(code, 'c2', ans[2], math.comb(nm, 2) * math.comb(nu, 3), 0)
    pA = float(re.search(r'P\(A\) = ([\d.]+)\.', q[3]).group(1)); chk(code, 'c3', ans[3], 1 - pA, 1e-9)
    p = float(re.search(r'mỗi lần là ([\d.]+)\.', q[4]).group(1)); chk(code, 'c4', ans[4], p ** 3, 5.1e-5)
    pm, pf = map(float, re.search(r'nam ([\d.]+), nữ ([\d.]+);', q[5]).groups()); chk(code, 'c5', ans[5], .55 * pm + .45 * pf, 5.1e-5)
    ps = re.search(r'P = ([\d.]+), ([\d.]+), ([\d.]+), k', q[6]).groups(); chk(code, 'c6', ans[6], 1 - sum(map(float, ps)), 1e-9)
    mu, sg, up = map(float, re.search(r'μ = ([\d.]+), σ = ([\d.]+)\).*?≤ X ≤ ([\d.]+?)\)', q[7]).groups())
    chk(code, 'c7', ans[7], N.cdf((up - mu) / sg) - N.cdf((4 - mu) / sg), 0.0025)
    df = int(re.search(r'(\d+) bậc tự do', q[8]).group(1))
    def tq(F, n):  # phân vị Student bằng tích phân Simpson + chia đôi
        c = math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2)) / math.sqrt(n * math.pi)
        def cdf(x):
            m = 400; h = x / m; s = 0
            for i in range(m + 1): w = 1 if i in (0, m) else 4 if i % 2 else 2; s += w * c * (1 + (i * h) ** 2 / n) ** (-(n + 1) / 2)
            return .5 + s * h / 3
        lo, hi = 0, 10
        for _ in range(60):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if cdf(mid) < F else (lo, mid)
        return lo
    chk(code, 'c8', ans[8], tq(1 - a, df), 0.035)
    e = t.split('Tự luận (Câu 9')[1]
    fr = list(map(int, re.search(r'6–8: (\d+) bệnh nhân; 8–10: (\d+); 10–12: (\d+); 12–14: (\d+)', e).groups()))
    data = [m for m, k in zip((7, 9, 11, 13), fr) for _ in range(k)]; n = len(data); xb = S.mean(data); s = S.stdev(data)
    chk(code, 'xbar', num(re.search(r'x̄ = Σ\(f × m\)/n = [\d/]+ = ([\d.]+)', e).group(1)), xb, 5.1e-5)
    chk(code, 's2', num(re.search(r'= ([\d.]+) ; s = √s²', re.sub(r';\s+s', ' ; s', e).replace('  ', ' ')).group(1)), s * s, 5.1e-5)
    iv = re.findall(r'= \(([\d.]+); ([\d.]+)\) ngày', e); assert len(iv) == 2, (code, iv)
    for name, (lo, hi), eps, tol in (('b', iv[0], N.inv_cdf(.95) * .5 / math.sqrt(n), 0.002), ('c', iv[1], tq(.95, n - 1) * s / math.sqrt(n), 0.004)):
        chk(code, name + ' dưới', float(lo), xb - eps, tol); chk(code, name + ' trên', float(hi), xb + eps, tol)
print('so sánh:', count, 'lệch:', bad)
assert not bad
