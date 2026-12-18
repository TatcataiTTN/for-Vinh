"""Giải thích thêm cho các câu trắc nghiệm cuối kỳ khó: cách làm đầy đủ và vì sao từng phương án còn lại sai.
Lý do sai được suy từ chính số liệu trong đề (tính lại), không gán đoán; phương án không ứng với lỗi nào thì ghi đúng như vậy."""
import re, math
from fractions import Fraction as Fr
import numpy as np
from scipy import stats as st

def _num(s): return float(s.replace('−', '-'))
def _g(x): return (str(int(round(x))) if abs(x - round(x)) < 1e-9 else f'{x:.6g}').replace('-', '−')
def _p(x): return f'({_g(x)})' if x < 0 else _g(x)
CHI_F = [0.005, 0.01, 0.025, 0.05, 0.95, 0.975, 0.99, 0.995]

def _wrong(q, why):
    groups = {}
    for j, o in enumerate(q['opts']):
        if j != q['ans']: groups.setdefault(why(j, o), []).append('ABCD'[j])
    return '<br>Vì sao không chọn phương án khác. ' + '<br>'.join(', '.join(ls) + ': ' + r for r, ls in groups.items())

def _hypo(q):
    pat = r'H₀: μ (\S) ([\d.]+), H₁: μ (\S) ([\d.]+)'
    good = re.match(pat, q['opts'][q['ans']]).group(3)
    def why(j, o):
        h0, _, h1, _ = re.match(pat, o).groups()
        if h0 != '=': return f'H₀ phải chứa dấu “=”, phương án này đặt H₀ với dấu “{h0}”.'
        return f'H₁ phải là μ {good} μ₀ đúng như điều đề muốn kiểm tra; phương án này viết μ {h1} μ₀.'
    return ('<br>Cách chọn: điều cần chứng minh (từ khoá “nhỏ hơn”, “lớn hơn”, “khác”) là đối thiết H₁; H₀ là phần còn lại và giữ dấu “=”.' + _wrong(q, why))

def _reject(q):
    pat = r'\{(\|?)[ZT]\|? ([<>]) (−?[\d.]+)\}'
    ab, op, v = re.match(pat, q['opts'][q['ans']]).groups(); v = _num(v)
    chi = 'σ²' in q['stem'].split('H₁:')[1]
    def why(j, o):
        a2, o2, v2 = re.match(pat, o).groups(); v2 = _num(v2); r = []
        if a2 and not ab: r.append('đây là miền hai phía (trị tuyệt đối) trong khi H₁ chỉ một phía')
        elif ab and not a2: r.append('đây là miền một phía trong khi H₁ là “≠” (hai phía)')
        elif o2 != op: r.append('sai chiều dấu so với H₁')
        if abs(abs(v2) - abs(v)) > 0.006:
            if chi:
                F = float(st.chi2.cdf(v2, 14)); F = min(CHI_F, key=lambda c: abs(c - F))
                r.append(f'{_g(v2)} là ô F = {F:g} của bảng A10 (14 bậc tự do), không phải ô cần tra')
            else:
                r.append(f'{abs(v2):.3f} là giá trị của hàng {round(100*float(st.norm.cdf(abs(v2))),1):g}% trong A8, không đúng mức của đề')
        elif (v2 < 0) != (v < 0) and o2 == op: r.append('sai dấu của giá trị tới hạn')
        if not r: r.append('sai dấu của giá trị tới hạn')
        return '; '.join(r) + '.'
    return _wrong(q, why)

def _variance(q):
    data = [float(x) for x in re.search(r'((?:\d+(?:\.\d+)?, ){4}\d+(?:\.\d+)?)', q['stem']).group(1).split(', ')]
    xb = sum(data) / len(data); ss = sum((x - xb) ** 2 for x in data); n = len(data)
    terms = ' + '.join(f'({_g(x)} − {_g(xb)})²' for x in data)
    def why(j, o):
        try: v = float(o)
        except ValueError: return 'chỉ chọn “đáp án khác” khi không số nào khớp; ở đây có phương án đúng.'
        for val, msg in ((ss / n, f'chia n = {n} thay vì n − 1 = {n-1}'), (math.sqrt(ss / (n - 1)), 'đó là độ lệch chuẩn s, chưa bình phương'), (ss, 'mới là tổng bình phương, chưa chia cho n − 1')):
            if abs(v - val) < 1e-3: return msg + '.'
        return 'không khớp công thức s² với số liệu của đề.'
    return f'x̄ = {_g(sum(data))}/{n} = {_g(xb)}; s² = [{terms}]/{n-1} = {_g(ss)}/{n-1} = {_g(ss/(n-1))}.' + _wrong(q, why)

def _conditional(q):
    N, nA, nB, dA, dB = [int(x) for x in re.findall(r'\d+', q['stem'])][:5]
    assert nA + nB == N, q['stem']
    table = [(Fr(dA, N), 'đó là xác suất vừa thuộc nhóm A vừa có tính chất đang xét, chưa chia cho xác suất của điều kiện'), (Fr(dA, nA), 'đảo chiều điều kiện: đó là xác suất có tính chất đang xét khi đã biết thuộc nhóm A'),
             (Fr(nA, N), 'đó là xác suất thuộc nhóm A khi chưa dùng điều kiện'), (Fr(dA + dB, N), 'đó là xác suất của điều kiện'), (Fr(dB, dA + dB), 'đó là của nhóm còn lại khi biết điều kiện'), (Fr(dA, nB), 'lấy nhầm mẫu số là số phần tử của nhóm còn lại')]
    def why(j, o):
        v = Fr(o)
        for val, msg in table:
            if v == val: return msg + '.'
        return 'không bằng đại lượng nào tính đúng từ số liệu.'
    return _wrong(q, why)

def _slope(q):
    xs = [float(t) for t in re.search(r'x = ((?:\d+(?:\.\d+)?, )+\d+(?:\.\d+)?)', q['stem']).group(1).split(', ')]
    ys = [float(t) for t in re.search(r'y = ((?:\d+(?:\.\d+)?, )+\d+(?:\.\d+)?)', q['stem']).group(1).split(', ')]
    assert len(xs) == len(ys)
    mx, my = float(np.mean(xs)), float(np.mean(ys))
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys)); sxx = sum((a - mx) ** 2 for a in xs); syy = sum((b - my) ** 2 for b in ys); k1 = sxy / sxx
    rows = ''.join(f'<br>x = {_g(a)}, y = {_g(b)}: (x − x̄)(y − ȳ) = {_p(a-mx)}·{_p(b-my)} = {_g((a-mx)*(b-my))}; (x − x̄)² = {_g((a-mx)**2)}' for a, b in zip(xs, ys))
    def why(j, o):
        t = re.search(r'\d+(?:\.\d+)?$', o)
        if not t: return 'chỉ chọn “đáp án khác” khi không số nào khớp; ở đây có phương án đúng.'
        v = float(t.group(0)); dig = len(t.group(0).split('.')[-1]); tol = 0.5 * 10 ** -dig + 1e-12
        if abs(v - sxy / syy) <= tol: return 'đó là S<sub>xy</sub>/S<sub>yy</sub>, tức hồi quy x theo y (đảo vai).'
        return 'không bằng S<sub>xy</sub>/S<sub>xx</sub>; tính lại hai tổng ở trên.'
    return (f'x̄ = {_g(mx)}, ȳ = {_g(my)}.' + rows +
            f'<br>Cộng lại: S<sub>xy</sub> = {_g(sxy)}, S<sub>xx</sub> = {_g(sxx)}; k₁ = {_g(sxy)}/{_g(sxx)} = {_g(k1)}; k₀ = ȳ − k₁x̄ = {_g(my)} − {_g(k1)}·{_g(mx)} = {_g(my - k1 * mx)}.' + _wrong(q, why))

def more(q):
    s = q['stem']
    if 'giả thiết và đối thiết' in s: return _hypo(q)
    if 'Miền bác bỏ' in s: return _reject(q)
    if 'phương sai σ² là' in s or 'phương sai mẫu s²' in s: return _variance(q)
    if 'biết rằng nó bị lỗi' in s or 'biết rằng em tham gia' in s: return _conditional(q)
    if 'Hệ số hồi quy' in s: return _slope(q)
    if 'mật độ f(x)' in s:
        return '<br>Đầy đủ: E(X) = ∫x·f(x)dx = (6/343)∫₀⁷(7x² − x³)dx = (6/343)·(7·343/3 − 2401/4) = (6/343)·(2401/12) = 3.5. Mật độ đối xứng quanh giữa đoạn (0; 7) nên có thể đọc ngay 3.5.'
    if 'Bắn 6 viên' in s:
        return '<br>Đầy đủ: chọn 3 viên trúng trong 6 có C(6,3) = 20 cách; mỗi cách có xác suất 0.6³·0.4³ = 0.216·0.064 = 0.013824; nhân lại được 0.27648. Quên hệ số 20 thì chỉ còn 0.013824.'
    if 'đồng xu cân đối 2 lần' in s:
        return '<br>Bốn kết quả đồng khả năng SS, SN, NS, NN; “sấp 2 lần” chỉ là SS. 1/2 là xác suất của một lần tung; 3/4 là xác suất có ít nhất một lần sấp.'
    if 'tên Thanh' in s:
        return '<br>“Với điều kiện là bạn nữ” nên mẫu số là 17 bạn nữ. 1/10 = 3/30 là P(tên Thanh) khi chưa có điều kiện; 1/13 lấy nhầm mẫu số là số bạn nam; 2/3 là tỉ lệ nam trong số các bạn tên Thanh.'
    if 'Cận dưới' in s or 'Cận trên' in s:
        return '<br>Đầy đủ: σ = √9 = 3 (đề cho phương sai, phải khai căn); khoảng tin cậy là x̄ ∓ 1.960·σ/√n = 5 ∓ 0.588, tức (4.412; 5.588). Cận dưới lấy dấu trừ, cận trên lấy dấu cộng.'
    return ''

def enrich(q):
    out = dict(q); extra = more(q); s = q['stem']
    replace = 'phương sai σ² là' in s or 'phương sai mẫu s²' in s or 'Hệ số hồi quy' in s      # lời giải đầy đủ thay cho dòng tóm tắt
    out['expl'] = extra if replace and extra else q['expl'] + extra
    return out
