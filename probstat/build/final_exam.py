"""Đề CUỐI KỲ: 4 mã đề HK1.2 2026–2027 + 4 mã đề mẫu V2 (nhập từ PDF) + 24 mã đề mới cùng khung.
Mọi đáp số tính bằng NumPy/SciPy/Fraction và có assert; giá trị tới hạn tra theo quy ước bảng A8/A9 của giáo trình."""
import math, random, html as _h
from fractions import Fraction as Fr
import numpy as np
from scipy import stats as st
from mcq_notes import enrich

# ───────── tra bảng theo đúng cách in
def z_tab(P):            # A8: z(Φ) tại hàng P%, 3 chữ số
    return round(float(st.norm.ppf(P / 100)) + 1e-12, 3)
def t_tab(F, df):        # A9: 2 chữ số (1 chữ số khi ≥ 10)
    v = float(st.t.ppf(F, df)) + 1e-12
    return round(v, 1) if v >= 10 else round(v, 2)
A9_DF = list(range(1, 21)) + [22, 24, 26, 28, 30, 40, 50, 100, 200]
def fd(x, d=3):
    s = f'{x:.{d}f}'
    if float(s) == 0: s = s.lstrip('-')          # không in “−0.000”
    return s.replace('-', '−')
def fi(x): return str(int(round(x))) if abs(x - round(x)) < 1e-9 else fd(x, 1 if abs(x * 10 - round(x * 10)) < 1e-9 else 2)
def fq(fr):              # phân số tối giản dạng a/b
    fr = Fr(fr).limit_denominator(10000); return str(fr.numerator) if fr.denominator == 1 else f'{fr.numerator}/{fr.denominator}'
def stat_grp(cls, f):
    m = [(a + b) / 2 for a, b in cls]; n = sum(f); xb = sum(x * k for x, k in zip(m, f)) / n
    return m, n, xb, sum(k * (x - xb) ** 2 for x, k in zip(m, f)) / (n - 1)
def stat_vals(v, f):
    d = np.repeat(v, f); return list(map(float, v)), len(d), float(d.mean()), float(d.var(ddof=1))

# ───────── thể loại tự luận
def ess_ci(title, intro, cls=None, vals=None, f=None, conf=0.95, sigma=None, unit='', topic=''):
    m, n, xb, s2 = stat_grp(cls, f) if cls else stat_vals(vals, f)
    a = 1 - conf
    if sigma is not None: crit = z_tab(100 * (1 - a / 2)); lab = f'U<sub>{fd(a/2,3).rstrip("0")}</sub>'; exact = float(st.norm.ppf(1 - a / 2)); e = crit * sigma / math.sqrt(n); eex = exact * sigma / math.sqrt(n)
    else: df = n - 1; assert df in A9_DF, df; crit = t_tab(1 - a / 2, df); lab = f't<sub>{fd(a/2,3).rstrip("0")}</sub>({df})'; exact = float(st.t.ppf(1 - a / 2, df)); e = crit * math.sqrt(s2 / n); eex = exact * math.sqrt(s2 / n)
    assert abs(crit - exact) < 0.0061 * max(1, exact), (crit, exact)
    lo, hi = xb - e, xb + e
    return dict(kind='ci', title=title, intro=intro, cls=cls, vals=vals, f=f, conf=conf, sigma=sigma, m=m, n=n, xb=xb, s2=s2, crit=crit, lab=lab, e=e, lo=lo, hi=hi, exact=(xb - eex, xb + eex), unit=unit, topic=topic or 'trung bình cần ước lượng')
def ess_test(title, intro, mu0, side, alpha, cls=None, vals=None, f=None, unit=''):
    m, n, xb, s2 = stat_grp(cls, f) if cls else stat_vals(vals, f)
    df = n - 1; assert df in A9_DF, df
    T = (xb - mu0) / math.sqrt(s2 / n)
    if side == '≠': crit = t_tab(1 - alpha / 2, df); rej = abs(T) > crit; ex = float(st.t.ppf(1 - alpha / 2, df))
    elif side == '>': crit = t_tab(1 - alpha, df); rej = T > crit; ex = float(st.t.ppf(1 - alpha, df))
    else: crit = -t_tab(1 - alpha, df); rej = T < crit; ex = -float(st.t.ppf(1 - alpha, df))
    assert abs(crit - ex) < 0.0061 * max(1, abs(ex))
    return dict(kind='test', title=title, intro=intro, cls=cls, vals=vals, f=f, mu0=mu0, side=side, alpha=alpha, m=m, n=n, xb=xb, s2=s2, T=T, crit=crit, rej=rej, df=df, unit=unit)
def ess_corr(title, intro, x, y, xn='X', yn='Y'):
    r = float(np.corrcoef(x, y)[0, 1]); return dict(kind='corr', title=title, intro=intro, x=x, y=y, r=r, xn=xn, yn=yn)
def ess_reg(title, intro, x, y, x0, xn='x', yn='y'):
    b, a = np.polyfit(x, y, 1); return dict(kind='reg', title=title, intro=intro, x=x, y=y, x0=x0, k0=float(a), k1=float(b), y0=float(a + b * x0), xn=xn, yn=yn)

def tblhtml(head, rows): return '<table class="t"><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def cls_labels(cls): return [f'{a}–{b}' for a, b in cls]

def ess_payload(e):
    """Văn bản đề + ô nhập + lời giải từng bước (HTML) + thang điểm gợi ý."""
    k = e['kind']; fields = []; sol = ''
    def num(key, lab, a, tol, pts): fields.append(dict(k=key, lab=lab, a=round(a, 6), tol=tol, pts=pts, t='num'))
    if k in ('ci', 'test'):
        labs = cls_labels(e['cls']) if e['cls'] else [fd(v, 0) if float(v).is_integer() else str(v) for v in e['vals']]
        data = ('; '.join(f'{l}: {c}' for l, c in zip(labs, e['f'])))
        txt = e['intro'] + f' Số liệu (giá trị: số lượng): {data}.'
        mid = e['m']; n = e['n']
        rows = ''.join(f'<tr><td>{l}</td><td>{c}</td><td>{fi(mm)}</td><td>{fi(c*mm)}</td><td>{fi(c*mm*mm)}</td></tr>' for l, c, mm in zip(labs, e['f'], mid))
        sxm = sum(c * mm for c, mm in zip(e['f'], mid)); sxm2 = sum(c * mm * mm for c, mm in zip(e['f'], mid))
        sol = (f'<p><b>Bước 1 · thống kê mẫu.</b> {"Dùng trung điểm lớp" if e["cls"] else "Dùng giá trị rời"}:</p><table class="t"><tr><th>{"Lớp" if e["cls"] else "Giá trị"}</th><th>f</th><th>m</th><th>f·m</th><th>f·m²</th></tr>{rows}'
               f'<tr><td><b>Tổng</b></td><td><b>{n}</b></td><td></td><td><b>{fi(sxm)}</b></td><td><b>{fi(sxm2)}</b></td></tr></table>'
               f'<p>x̄ = Σf·m/n = {fi(sxm)}/{n} = <b>{fd(e["xb"],4)}</b>.</p>')
        if not (k == 'ci' and e['sigma'] is not None):
            num_s2 = sxm2 - sxm * sxm / n
            assert abs(num_s2 / (n - 1) - e['s2']) < 1e-9
            sol += (f'<p>s² = [Σf·m² − (Σf·m)²/n]/(n − 1) = ({fi(sxm2)} − {fi(sxm)}²/{n})/{n-1} = {fd(num_s2,4)}/{n-1} = <b>{fd(e["s2"],4)}</b>; '
                    f's = √{fd(e["s2"],4)} = <b>{fd(math.sqrt(e["s2"]),4)}</b>.</p>')
        else:
            sol += '<p>Ý này đã cho σ nên chỉ cần x̄, không cần tính s².</p>'
        num('xb', 'x̄ =', e['xb'], 0.01 * max(1, abs(e['xb'])) * 0.1, 0.5)
        if k == 'ci':
            a = 1 - e['conf']; pc = int(round(e['conf'] * 100))
            if e['sigma'] is not None:
                txt += f' Độ tin cậy {pc}%, σ = {e["sigma"]:g} đã biết: tìm khoảng ước lượng cho trung bình.'
                sol += (f'<p><b>Bước 2 · giá trị tới hạn (σ đã biết ⇒ dùng U).</b> α/2 = {fd(a/2,3)} ⇒ Φ(U) = {100*(1-a/2):g}% ⇒ bảng A8 hàng {100*(1-a/2):g}%: <b>{e["crit"]:.3f}</b>.</p>'
                        f'<p><b>Bước 3 · khoảng.</b> e = U·σ/√n = {e["crit"]:.3f}·{e["sigma"]:g}/√{n} = {fd(e["e"],4)}; khoảng <b>({fd(e["lo"],3)}; {fd(e["hi"],3)})</b>.</p>')
            else:
                txt += f' Độ tin cậy {pc}%, σ chưa biết: tìm khoảng ước lượng cho trung bình.'
                sol += (f'<p><b>Bước 2 · giá trị tới hạn (σ chưa biết ⇒ dùng t, n − 1 = {n-1} bậc tự do).</b> F = 1 − α/2 = {1-a/2:g} ⇒ bảng A9 cột {n-1}, hàng {1-a/2:g}: <b>{e["crit"]}</b>.</p>'
                        f'<p><b>Bước 3 · khoảng.</b> e = t·s/√n = {e["crit"]}·{fd(math.sqrt(e["s2"]),4)}/√{n} = {fd(e["e"],4)}; khoảng <b>({fd(e["lo"],3)}; {fd(e["hi"],3)})</b>.</p>')
                num('s2', 's² =', e['s2'], 0.02 * max(1, e['s2']) * 0.5, 0.25)
            u_ = (' ' + e['unit']) if e['unit'] else ''
            sol += f'<p><b>Kết luận.</b> Với độ tin cậy {pc}%, {e["topic"]} nằm trong khoảng ({fd(e["lo"],3)}; {fd(e["hi"],3)}){u_}.</p>'
            fields[0]['pts'] = 0.5
            num('crit', 'giá trị tới hạn =', e['crit'], 0.011, 0.25 if e['sigma'] is None else 0.5)
            tol = max(0.011, 0.012 * e['e'])
            num('lo', 'cận dưới =', e['lo'], tol, 0.5); num('hi', 'cận trên =', e['hi'], tol, 0.5)
        else:
            sd = {'>': 'lớn hơn', '<': 'nhỏ hơn', '≠': 'khác'}[e['side']]; pc = int(round(e['alpha'] * 100))
            txt += f' Với mức ý nghĩa α = {pc}%, kiểm định xem trung bình thực tế có {sd} {e["mu0"]:g} hay không.'
            H1 = f'μ {e["side"]} {e["mu0"]:g}'
            if e['side'] == '≠': cr = f'±t<sub>α/2</sub>({e["df"]}) = ±{e["crit"]}'; rg = f'|T| = {fd(abs(e["T"]),3)} {">" if e["rej"] else "≤"} {e["crit"]}'; F = 1 - e['alpha'] / 2
            elif e['side'] == '>': cr = f't<sub>α</sub>({e["df"]}) = {e["crit"]}'; rg = f'T = {fd(e["T"],3)} {">" if e["rej"] else "≤"} {e["crit"]}'; F = 1 - e['alpha']
            else: cr = f'−t<sub>α</sub>({e["df"]}) = {fd(e["crit"],2)}'; rg = f'T = {fd(e["T"],3)} {"<" if e["rej"] else "≥"} {fd(e["crit"],2)}'; F = 1 - e['alpha']
            sol += (f'<p><b>Bước 2 · giả thuyết.</b> H₀: μ = {e["mu0"]:g}; H₁: {H1}. σ chưa biết ⇒ thống kê T = (x̄ − μ₀)/(s/√n) ~ t({e["df"]}).</p>'
                    f'<p><b>Bước 3 · T.</b> T = ({fd(e["xb"],4)} − {e["mu0"]:g})/({fd(math.sqrt(e["s2"]),4)}/√{e["n"]}) = <b>{fd(e["T"],3)}</b>.</p>'
                    f'<p><b>Bước 4 · tới hạn.</b> Bảng A9 cột {e["df"]}, hàng F = {F:g}: {cr}.</p>'
                    f'<p><b>Kết luận.</b> {rg} ⇒ <b>{"bác bỏ H₀" if e["rej"] else "chưa đủ cơ sở bác bỏ H₀"}</b>. ' + (f'Có đủ căn cứ để kết luận trung bình {sd} {e["mu0"]:g}.' if e['rej'] else f'Chưa đủ căn cứ để kết luận trung bình {sd} {e["mu0"]:g}.') + '</p>')
            if (e['side'] == '>' and e['xb'] < e['mu0']) or (e['side'] == '<' and e['xb'] > e['mu0']):
                sol += f'<p class="note">Bẫy: x̄ = {fd(e["xb"],3)} nằm về phía NGƯỢC với H₁ nên T có dấu sai chiều và không thể bác bỏ H₀, dù đề hỏi theo chiều đó.</p>'
            fields[0]['pts'] = 0.25
            num('s2', 's² =', e['s2'], 0.02 * max(1, e['s2']) * 0.5, 0.25); num('T', 'T =', e['T'], 0.02 + 0.004 * abs(e['T']), 0.5)
            num('crit', 'giá trị tới hạn =', e['crit'], 0.011, 0.5)
            fields.append(dict(k='kl', lab='kết luận', a=('bác bỏ' if e['rej'] else 'chưa bác bỏ'), pts=0.5, t='sel', opts=['bác bỏ', 'chưa bác bỏ']))
    elif k == 'corr':
        xs, ys = e['x'], e['y']; n = len(xs); mx, my = np.mean(xs), np.mean(ys)
        rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{fd(a-mx,2)}</td><td>{fd(b-my,2)}</td><td>{fd((a-mx)*(b-my),3)}</td><td>{fd((a-mx)**2,3)}</td><td>{fd((b-my)**2,3)}</td></tr>' for a, b in zip(xs, ys))
        sxy = float(sum((a - mx) * (b - my) for a, b in zip(xs, ys))); sxx = float(sum((a - mx) ** 2 for a in xs)); syy = float(sum((b - my) ** 2 for b in ys))
        txt = e['intro'] + ' Số liệu: ' + '; '.join(f'({a}; {b})' for a, b in zip(xs, ys)) + f'. Hãy tính hệ số tương quan mẫu giữa {e["xn"]} và {e["yn"]}.'
        sol = (f'<p>x̄ = ({" + ".join(f"{a:g}" for a in xs)})/{n} = <b>{fd(mx,3)}</b>; ȳ = ({" + ".join(f"{b:g}" for b in ys)})/{n} = <b>{fd(my,3)}</b>.</p><table class="t"><tr><th>x</th><th>y</th><th>x − x̄</th><th>y − ȳ</th><th>(x−x̄)(y−ȳ)</th><th>(x−x̄)²</th><th>(y−ȳ)²</th></tr>{rows}<tr><td colspan="4"><b>Tổng</b></td><td><b>{fd(sxy,3)}</b></td><td><b>{fd(sxx,3)}</b></td><td><b>{fd(syy,3)}</b></td></tr></table>'
               f'<p>r = S<sub>xy</sub>/√(S<sub>xx</sub>·S<sub>yy</sub>) = {fd(sxy,3)}/√({fd(sxx,3)}·{fd(syy,3)}) = <b>{fd(e["r"],4)}</b>.</p>'
               f'<p><b>Kết luận.</b> r = {fd(e["r"],4)} {"dương" if e["r"] > 0 else "âm"} và |r| {"gần 1" if abs(e["r"]) >= 0.9 else "khá lớn" if abs(e["r"]) >= 0.7 else "không lớn"}: {e["xn"]} và {e["yn"]} có tương quan tuyến tính {"thuận" if e["r"] > 0 else "nghịch"} {"rất mạnh" if abs(e["r"]) >= 0.9 else "mạnh" if abs(e["r"]) >= 0.7 else "yếu đến trung bình"}.</p>')
        assert abs(sxy / math.sqrt(sxx * syy) - e['r']) < 1e-12
        num('r', 'r =', e['r'], 0.0012, 2.0)
    else:
        xs, ys = e['x'], e['y']; mx, my = np.mean(xs), np.mean(ys); sxy = float(sum((a - mx) * (b - my) for a, b in zip(xs, ys))); sxx = float(sum((a - mx) ** 2 for a in xs))
        txt = e['intro'] + ' Số liệu: ' + '; '.join(f'({a}; {b})' for a, b in zip(xs, ys)) + f'. (a) Tìm đường hồi quy tuyến tính của {e["yn"]} theo {e["xn"]}. (b) Ước lượng {e["yn"]} khi {e["xn"]} = {e["x0"]:g}.'
        n = len(xs)
        rows = ''.join(f'<tr><td>{a:g}</td><td>{b:g}</td><td>{fd(a-mx,2)}</td><td>{fd(b-my,2)}</td><td>{fd((a-mx)*(b-my),3)}</td><td>{fd((a-mx)**2,3)}</td></tr>' for a, b in zip(xs, ys))
        k1, k0, y0 = e['k1'], e['k0'], e['y0']
        sol = (f'<p><b>Bước 1 · trung bình.</b> x̄ = ({" + ".join(f"{a:g}" for a in xs)})/{n} = <b>{fd(mx,3)}</b>; ȳ = ({" + ".join(f"{b:g}" for b in ys)})/{n} = <b>{fd(my,3)}</b>.</p>'
               f'<p><b>Bước 2 · bảng tổng.</b></p><table class="t"><tr><th>x</th><th>y</th><th>x − x̄</th><th>y − ȳ</th><th>(x−x̄)(y−ȳ)</th><th>(x−x̄)²</th></tr>{rows}'
               f'<tr><td colspan="4"><b>Tổng</b></td><td><b>{fd(sxy,3)}</b></td><td><b>{fd(sxx,3)}</b></td></tr></table>'
               f'<p><b>Bước 3 · hệ số.</b> k₁ = S<sub>xy</sub>/S<sub>xx</sub> = {fd(sxy,3)}/{fd(sxx,3)} = <b>{fd(k1,4)}</b>; k₀ = ȳ − k₁x̄ = {fd(my,3)} − {fd(k1,4)}·{fd(mx,3)} = <b>{fd(k0,4)}</b>.</p>'
               f'<p><b>(a)</b> Đường hồi quy: y = {fd(k0,4)} + {fd(k1,4)}x.</p>'
               f'<p><b>(b)</b> ŷ({e["x0"]:g}) = {fd(k0,4)} + {fd(k1,4)}·{e["x0"]:g} = <b>{fd(y0,3)}</b>.</p>'
               f'<p><b>Kết luận.</b> {e["xn"]} tăng 1 đơn vị thì {e["yn"]} {"tăng" if k1 > 0 else "giảm"} trung bình {fd(abs(k1),4)}; khi {e["xn"]} = {e["x0"]:g} thì {e["yn"]} dự đoán khoảng {fd(y0,3)}.</p>')
        num('k0', 'k₀ =', e['k0'], 0.012 + 0.003 * abs(e['k0']), 0.75); num('k1', 'k₁ =', e['k1'], 0.0012 + 0.003 * abs(e['k1']), 0.75); num('y0', 'ŷ =', e['y0'], 0.02 + 0.003 * abs(e['y0']), 0.5)
    tot = round(sum(f['pts'] for f in fields), 3)
    return dict(title=e['title'], text=txt, fields=fields, sol=sol, total=tot)

# ───────── 8 mã đề thật
def tb(lab, vals): return lab + ': ' + ', '.join(str(v) for v in vals)
H = lambda i: f'HK1.2 2026–2027, đề {i}'
V = lambda i: f'đề mẫu cuối kỳ V2, đề {i}'
def mcq(stem, opts, ans, expl): return dict(stem=stem, opts=opts, ans=ans, expl=expl)

def hk12_mcq(i):
    L = []
    if i == 1:
        L.append(mcq('Một lô hàng gồm 50 sản phẩm: 30 loại A và 20 loại B; có 6 sản phẩm loại A và 4 sản phẩm loại B bị lỗi. Chọn ngẫu nhiên một sản phẩm. Xác suất sản phẩm thuộc loại A, biết rằng nó bị lỗi, là', ['3/25', '3/5', '1/5', '3/10'], 1, 'P(A | lỗi) = 6/(6 + 4) = 6/10 = 3/5 (thu hẹp không gian mẫu về 10 sản phẩm lỗi).'))
        L.append(mcq('Một nhóm có 12 học sinh: 7 học sinh câu lạc bộ âm nhạc và 5 học sinh câu lạc bộ thể thao (mỗi em chỉ tham gia một câu lạc bộ). Chọn ngẫu nhiên một học sinh. Xác suất học sinh đó tham gia câu lạc bộ âm nhạc là', ['5/12', '7/12', '1/2', '5/7'], 1, 'P = 7/12.'))
        L.append(mcq('Số tiền thanh toán (nghìn đồng) của 5 khách hàng A–E: 120, 135, 150, 145, 125. Ước lượng điểm của số tiền chi tiêu trung bình μ là', ['125 nghìn đồng', '130 nghìn đồng', '135 nghìn đồng', '140 nghìn đồng'], 2, 'x̄ = (120 + 135 + 150 + 145 + 125)/5 = 675/5 = 135.'))
        L.append(mcq('Thời gian xử lý (phút) của 5 đơn hàng A–E: 10, 12, 14, 16, 18. Ước lượng điểm của phương sai σ² là', ['8', '12', '10', '16'], 2, 'x̄ = 14; Σ(x − x̄)² = 16 + 4 + 0 + 4 + 16 = 40; s² = 40/(5 − 1) = 10 (chia n − 1).'))
        L.append(mcq('Một công ty vận chuyển tuyên bố thời gian giao hàng trung bình không dưới 48 giờ. Muốn kiểm định xem thời gian thực tế có nhỏ hơn 48 giờ hay không, cặp giả thiết và đối thiết phù hợp là', ['H₀: μ = 48, H₁: μ ≠ 48', 'H₀: μ = 48, H₁: μ > 48', 'H₀: μ = 48, H₁: μ < 48', 'H₀: μ < 48, H₁: μ ≥ 48'], 2, 'Điều muốn chứng minh (nhỏ hơn 48) là đối thiết H₁: μ < 48; H₀ luôn có dấu bằng.'))
        L.append(mcq('X chuẩn với σ² = 36, mẫu n = 36, kiểm định H₀: μ = 80 với H₁: μ > 80 ở mức α = 2%. Miền bác bỏ của Z = (X̄ − μ₀)/(σ/√n) là', ['{|Z| > 2.326}', '{Z > 2.326}', '{Z < −2.054}', '{Z > 2.054}'], 3, 'Một phía phải: Z > U<sub>α</sub> với Φ(U) = 98% ⇒ bảng A8 hàng 98: 2.054. (2.326 là hàng 99, ứng với α = 1% hoặc α/2.)'))
        L.append(mcq('Đo thời gian gia nhiệt x (phút) và độ nở dài y (mm): x = 5, 10, 15, 20; y = 1.1, 1.5, 2.2, 2.6. Hệ số hồi quy k₁ của y theo x là', ['0.094', '0.104', '0.116', '0.16'], 1, 'x̄ = 12.5, ȳ = 1.85; S<sub>xy</sub> = 13, S<sub>xx</sub> = 125 ⇒ k₁ = 13/125 = 0.104.'))
        L.append(mcq('Đường hồi quy mẫu của lượng điện tiêu thụ y theo thời gian vận hành máy x là y = 9.5 + 2.7x. Khi x = 10 giờ, dự đoán y là', ['34.5 kWh', '36.5 kWh', '39.2 kWh', '38.2 kWh'], 1, 'ŷ = 9.5 + 2.7·10 = 36.5.'))
    else:
        L.append(mcq('80 sinh viên: 45 năm nhất và 35 năm hai; có 18 sinh viên năm nhất và 14 sinh viên năm hai tham gia câu lạc bộ thể thao. Chọn ngẫu nhiên một sinh viên. Xác suất đó là sinh viên năm nhất, biết rằng em tham gia câu lạc bộ thể thao, là', ['9/40', '2/5', '9/20', '9/16'], 3, 'P = 18/(18 + 14) = 18/32 = 9/16.'))
        L.append(mcq('Một chương trình rút thăm có 25 lá phiếu: 5 lá trúng thưởng và 20 lá không. Rút ngẫu nhiên một lá. Xác suất rút được lá trúng thưởng là', ['1/5', '1/4', '4/5', '1/25'], 0, 'P = 5/25 = 1/5.'))
        L.append(mcq('Thời gian di chuyển (phút) của 5 sinh viên A–E: 20, 25, 30, 35, 40. Ước lượng điểm của thời gian di chuyển trung bình μ là', ['25 phút', '30 phút', '35 phút', '40 phút'], 1, 'x̄ = 150/5 = 30.'))
        L.append(mcq('Thời gian giao hàng (phút) của 5 đơn hàng A–E: 24, 27, 30, 33, 36. Ước lượng điểm của phương sai σ² là', ['18', '27', '30', '22.5'], 3, 'x̄ = 30; Σ(x − x̄)² = 36 + 9 + 0 + 9 + 36 = 90; s² = 90/4 = 22.5.'))
        L.append(mcq('Một nghiên cứu cho rằng thời gian dùng điện thoại trung bình của sinh viên là 4 giờ/ngày. Muốn kiểm định xem thời gian thực tế có khác 4 giờ hay không, cặp giả thiết và đối thiết là', ['H₀: μ = 4, H₁: μ ≠ 4', 'H₀: μ = 4, H₁: μ > 4', 'H₀: μ = 4, H₁: μ < 4', 'H₀: μ ≠ 4, H₁: μ = 4'], 0, '“Khác” là hai phía: H₁: μ ≠ 4; H₀ có dấu bằng.'))
        six = {2: ('σ² = 49, n = 49, kiểm định H₀: μ = 100 với H₁: μ < 100 ở mức α = 3%', ['{Z > 1.881}', '{Z < −1.881}', '{|Z| > 2.170}', '{Z < −2.170}'], 1, 'Một phía trái: Z < −U<sub>α</sub>; Φ(U) = 97% ⇒ A8 hàng 97: 1.881.'),
               3: ('σ² = 25, n = 25, kiểm định H₀: μ = 50 với H₁: μ > 50 ở mức α = 5%', ['{|Z| > 1.645}', '{Z > 1.960}', '{Z < −1.645}', '{Z > 1.645}'], 3, 'Một phía phải: Z > 1.645 (A8 hàng 95); 1.960 dành cho hai phía.'),
               4: ('σ² = 36, n = 36, kiểm định H₀: μ = 50 với H₁: μ < 50 ở mức α = 5%', ['{Z > 1.645}', '{Z < −1.645}', '{|Z| > 1.960}', '{Z < −1.960}'], 1, 'Một phía trái: Z < −1.645.')}[i]
        L.append(mcq('X chuẩn với ' + six[0] + '. Miền bác bỏ của Z = (X̄ − μ₀)/(σ/√n) là', six[1], six[2], six[3]))
        L.append(mcq('Đo quãng đường x (km) và nhiên liệu y (lít) của ô tô: x = 10, 20, 30, 40; y = 0.8, 1.4, 2.1, 2.9. Hệ số hồi quy k₁ của y theo x là', ['0.06', '0.08', '0.07', '0.09'], 2, 'x̄ = 25, ȳ = 1.8; S<sub>xy</sub> = 21, S<sub>xx</sub> = 500 ⇒ k₁ = 0.07 (k₀ = 0.05).'))
        if i == 2: L.append(mcq('Đường hồi quy mẫu của số sản phẩm tiêu thụ y theo số giờ bán x là y = 6 + 3.9x. Khi x = 10 giờ, dự đoán y là', ['42', '48', '45', '39'], 2, 'ŷ = 6 + 3.9·10 = 45.'))
        else: L.append(mcq('Số giờ bán x = 2, 4, 6, 8; số sản phẩm y = 14, 22, 28, 38. Đường hồi quy mẫu là y = 6 + 3.9x. Khi x = 10 giờ, dự đoán y là', ['42', '48', '45', '39'], 2, 'ŷ = 6 + 3.9·10 = 45 (đã kiểm: hồi quy tính từ số liệu cho đúng k₀ = 6, k₁ = 3.9).'))
    return L

def hk12_ess(i):
    C5 = lambda a, w, n=5: [(a + w * j, a + w * (j + 1)) for j in range(n)]
    if i == 1: return [ess_ci('Câu 2 (2 điểm)', 'Khảo sát thời gian đọc sách hằng tuần (giờ) của sinh viên, biết phân phối chuẩn.', C5(2, 2), None, [11, 22, 37, 23, 8], 0.95, unit='giờ', topic='thời gian đọc sách trung bình hằng tuần'),
                       ess_test('Câu 3 (2 điểm)', 'Công ty vận chuyển công bố thời gian giao hàng trung bình là 40 phút; nghi ngờ thực tế dài hơn. Giả sử phân phối chuẩn.', 40, '>', 0.05, C5(35, 2), None, [3, 5, 10, 14, 9]),
                       ess_corr('Câu 4 (2 điểm)', 'Quãng đường X (km) từ nhà đến nơi làm việc và thời gian di chuyển Y (phút).', [2, 4, 6, 8, 10], [12, 19, 18, 29, 34], 'quãng đường', 'thời gian di chuyển')]
    if i == 2: return [ess_ci('Câu 2 (2 điểm)', 'Khảo sát thời gian tập thể dục hằng ngày (phút) của người dân một khu dân cư, phân phối chuẩn.', C5(20, 4), None, [12, 26, 34, 20, 9], 0.95, unit='phút', topic='thời gian tập thể dục trung bình hằng ngày'),
                       ess_test('Câu 3 (2 điểm)', 'Trung tâm ngoại ngữ đặt mục tiêu điểm Tiếng Anh trung bình là 70; sau khi áp dụng phương pháp mới, kiểm định xem điểm trung bình có lớn hơn 70 hay không. Giả sử phân phối chuẩn.', 70, '>', 0.05, C5(60, 4), None, [3, 6, 10, 13, 9]),
                       ess_corr('Câu 4 (2 điểm)', 'Nhiệt độ môi trường X (°C) và số lượng kem bán ra mỗi ngày Y trong 5 ngày.', [20, 22, 24, 26, 28], [31, 36, 34, 42, 49], 'nhiệt độ', 'số lượng kem')]
    if i == 3: return [ess_ci('Câu 2 (2 điểm)', 'Khảo sát mức chi tiêu hằng tháng (triệu đồng) của sinh viên khu ký túc xá, phân phối chuẩn.', C5(2, 2), None, [2, 4, 10, 6, 3], 0.95, unit='triệu đồng', topic='mức chi tiêu trung bình hằng tháng'),
                       ess_test('Câu 3 (2 điểm)', 'Nhà máy công bố trọng lượng trung bình mỗi gói là 50 gram; nghi ngờ thực tế lớn hơn. Giả sử phân phối chuẩn.', 50, '>', 0.05, C5(45, 2), None, [1, 3, 10, 8, 3]),
                       ess_corr('Câu 4 (2 điểm)', 'Nhiệt độ môi trường X (°C) và số lượng kem bán ra mỗi ngày Y trong 5 ngày.', [20, 22, 24, 26, 28], [31, 36, 34, 42, 49], 'nhiệt độ', 'số lượng kem')]
    return [ess_ci('Câu 2 (2 điểm)', 'Khảo sát mức lương hằng tháng (triệu đồng) của nhân viên một khu công nghiệp, phân phối chuẩn.', C5(10, 4), None, [2, 6, 10, 5, 2], 0.95, unit='triệu đồng', topic='mức lương trung bình hằng tháng'),
            ess_test('Câu 3 (2 điểm)', 'Công ty công bố định mức nguyên liệu là 100 gram mỗi sản phẩm; nghi ngờ mức tiêu hao thực tế lớn hơn. Giả sử phân phối chuẩn.', 100, '>', 0.05, C5(96, 2), None, [1, 4, 10, 7, 3]),
            ess_corr('Câu 4 (2 điểm)', 'Số năm kinh nghiệm X và năng suất lao động Y (sản phẩm/ngày) của một số công nhân.', [2, 4, 6, 8, 10], [15, 20, 25, 30, 38], 'số năm kinh nghiệm', 'năng suất lao động')]

def v2_mcq(i):
    a = mcq('Tung một đồng xu cân đối 2 lần. Xác suất của biến cố “mặt sấp xuất hiện 2 lần” là', ['1/2', '1/4', '3/4', 'Đáp án khác'], 1, 'P = (1/2)·(1/2) = 1/4.')
    b = mcq('Lớp có 30 bạn: 17 nữ và 13 nam. Có ba bạn tên Thanh (1 nữ, 2 nam). Gọi ngẫu nhiên 1 bạn. Xác suất bạn đó tên Thanh với điều kiện là bạn nữ là', ['1/10', '1/17', '1/13', '2/3'], 1, 'P(Thanh | nữ) = 1/17 (trong 17 bạn nữ có 1 bạn tên Thanh).')
    ex = mcq('Một biến ngẫu nhiên liên tục X (vòng đời côn trùng, ngày) có mật độ f(x) = (6/343)·x(7 − x) với x ∈ (0; 7), bằng 0 nơi khác. Giá trị trung bình E(X) là', ['3.5', '3.12', '4.25', '4.75'], 0, 'Mật độ đối xứng quanh x = 3.5 nên E(X) = 3.5 (kiểm: ∫₀⁷ x·(6/343)x(7−x)dx = 3.5).')
    bn = mcq('Bắn 6 viên đạn vào bia, xác suất trúng mỗi viên p = 0.6. Xác suất có đúng 3 viên trúng là', ['0.2765', '0.2701', '0.2065', '0.2'], 0, 'P = C(6,3)·0.6³·0.4³ = 20·0.216·0.064 = 0.27648 ≈ 0.2765.')
    pe = mcq('Khối lượng (kg) của 5 con gà: 2.1, 1.9, 2.3, 2.0, 2.2. Ước lượng điểm của khối lượng trung bình μ là', ['2.0 kg', '2.1 kg', '2.2 kg', '2.5 kg'], 1, 'x̄ = 10.5/5 = 2.1.')
    sv = mcq('Với 5 con gà có khối lượng 2.1, 1.9, 2.3, 2.0, 2.2 (kg), giá trị ước lượng phương sai mẫu s² bằng', ['0.02', '0.025', '0.05', 'Đáp án khác'], 1, 'x̄ = 2.1; Σ(x − x̄)² = 0.1; s² = 0.1/4 = 0.025 (đơn vị đúng là kg²).')
    lo = mcq('Cận dưới của khoảng tin cậy γ = 95% cho kỳ vọng μ của phân bố chuẩn với σ² = 9, n = 100, x̄ = 5 là', ['5.018', '4.201', '5.588', '4.412'], 3, 'U = 1.960 (A8 hàng 97.5); e = 1.960·3/10 = 0.588; cận dưới = 5 − 0.588 = 4.412.')
    up = mcq('Cận trên của khoảng tin cậy γ = 95% cho kỳ vọng μ của phân bố chuẩn với σ² = 9, n = 100, x̄ = 5 là', ['6.412', '6.812', '5.001', '5.588'], 3, 'U = 1.960; e = 0.588; cận trên = 5 + 0.588 = 5.588.')
    t2 = mcq('X chuẩn với σ² = 9, mẫu n = 10, kiểm định H₀: μ = 24 với H₁: μ ≠ 24 ở mức α = 5%. Miền bác bỏ của T = (X̄ − μ₀)/(σ/√n) là', ['{T > 1.645}', '{|T| > 1.960}', '{|T| > 1.645}', '{T > 1.960}'], 1, 'Hai phía: |T| > U<sub>α/2</sub> = 1.960 (A8 hàng 97.5).')
    t1 = mcq('X chuẩn với σ² = 16, mẫu n = 25, kiểm định H₀: μ = 50 với H₁: μ > 50 ở mức α = 1%. Miền bác bỏ của T = (X̄ − μ₀)/(σ/√n) là', ['{|T| > 2.576}', '{T > 2.326}', '{T > 2.576}', '{T < −2.326}'], 1, 'Một phía phải: T > U<sub>α</sub> = 2.326 (A8 hàng 99).')
    c1 = mcq('Mẫu n = 15 từ tập nền chuẩn, kiểm định H₀: σ² = 10 với H₁: σ² > 10 ở mức α = 5%. Miền bác bỏ của T = (n − 1)S²/σ₀² là', ['{T > 26.11}', '{T < 23.68}', '{T > 23.68}', '{T < 6.57}'], 2, 'Một phía phải: T > χ²<sub>0.05</sub>(14) = 23.68 (bảng A10, F = 0.95, 14 bậc tự do).')
    c2 = mcq('Mẫu n = 15 từ tập nền chuẩn, kiểm định H₀: σ² = 10 với H₁: σ² < 10 ở mức α = 1%. Miền bác bỏ của T = (n − 1)S²/σ₀² là', ['{T < 4.07}', '{T > 29.14}', '{T < 4.66}', '{T > 4.66}'], 2, 'Một phía trái: T < χ²<sub>0.99</sub>(14) = 4.66 (bảng A10, F = 0.01, 14 bậc tự do).')
    g1 = mcq('Đo sự giảm thể tích y (%) của tấm da dưới áp lực x (atm): x = 4000, 6000, 8000, 10000; y = 2.3, 4.1, 5.7, 6.9. Hệ số hồi quy của y theo x là', ['k₁ = 0.22', 'k₁ = 0.00077', 'k₁ = 0.0077', 'Đáp án khác'], 1, 'S<sub>xy</sub> = 15400, S<sub>xx</sub> = 2·10⁷ ⇒ k₁ = 0.00077.')
    g2 = mcq('Đo thời gian gia nhiệt x (phút) và độ nở dài y (mm): x = 10, 20, 30, 40; y = 1.2, 1.8, 2.6, 3.2. Hệ số hồi quy k₁ của y theo x là', ['k₁ = 0.1068', 'k₁ = 0.068', 'k₁ = 0.92', 'Đáp án khác'], 1, 'S<sub>xy</sub> = 34, S<sub>xx</sub> = 500 ⇒ k₁ = 0.068 (k₀ = 0.5).')
    h1 = mcq('Chi phí quảng cáo x = 2, 5, 8, 11 (triệu) và doanh thu y = 15, 38, 52, 72. Đường hồi quy là y = 25/6 + (37/6)x. Khi x = 15 triệu, doanh thu xấp xỉ', ['292/3', '290/3', '87.923', '91.23'], 1, 'ŷ = 25/6 + (37/6)·15 = 580/6 = 290/3 ≈ 96.667 (đường cho sẵn khớp hồi quy tính từ số liệu).')
    h2 = mcq('Chi phí quảng cáo x = 2, 5, 8, 11 và doanh thu y = 16, 27, 42, 63. Đường hồi quy là y = 16/5 + (26/5)x. Khi x = 15 triệu, doanh thu là', ['92.6', '71.5', '81.2', 'Đáp án khác'], 2, 'ŷ = 3.2 + 5.2·15 = 81.2.')
    return {1: [a, b, pe, lo, t2, c1, g1, h1], 2: [ex, bn, sv, up, t1, c2, g2, h2], 3: [a, ex, pe, lo, t2, c1, g1, h1], 4: [b, bn, sv, up, t1, c2, g2, h2]}[i]

def v2_ess(i):
    C5 = lambda a, w, n=5: [(a + w * j, a + w * (j + 1)) for j in range(n)]
    if i == 1: return [ess_ci('Câu 2 (2 điểm)', 'Tuổi thọ bóng đèn (giờ) tuân theo phân phối chuẩn, σ = 120 giờ.', C5(800, 100), None, [5, 7, 9, 6, 3], 0.95, 120, unit='giờ', topic='tuổi thọ trung bình của bóng đèn'),
                       ess_test('Câu 3 (2 điểm)', 'Nhà máy gạo công bố trọng lượng trung bình mỗi bao là 50 kg; nghi ngờ thiếu cân, lấy 41 bao. Giả sử phân phối chuẩn.', 50, '<', 0.05, C5(47, 1), None, [5, 9, 14, 8, 5]),
                       ess_reg('Câu 4 (2 điểm)', 'Khảo sát chi phí quảng cáo x và doanh thu y (triệu đồng).', [2, 5, 8, 11], [16, 27, 42, 60], 15, 'x', 'y')]
    if i == 2: return [ess_ci('Câu 2 (2 điểm)', 'Thời gian sinh viên dùng internet (giờ/tuần) tuân theo phân phối chuẩn, σ = 4.', [(18, 20), (21, 23), (24, 26), (27, 29), (30, 32)], None, [4, 6, 9, 7, 3], 0.90, 4, unit='giờ', topic='thời gian dùng internet trung bình mỗi tuần'),
                       ess_test('Câu 3 (2 điểm)', 'Công ty pin công bố thời gian dùng trung bình 500 giờ; kiểm tra 51 viên, kiểm định xem trung bình thực tế có lớn hơn 500 giờ hay không. Giả sử phân phối chuẩn.', 500, '>', 0.01, C5(470, 10), None, [6, 10, 20, 10, 5]),
                       ess_corr('Câu 4 (2 điểm)', 'Số giờ học X và điểm kiểm tra cuối kỳ Y của học sinh.', [5, 8, 12, 15, 18], [5.5, 6.0, 7.2, 8.0, 8.5], 'số giờ học', 'điểm kiểm tra')]
    if i == 3: return [ess_ci('Câu 2 (2 điểm)', 'Tuổi thọ (tuần) của một giống cá, phân phối chuẩn, σ chưa biết.', None, [11, 14, 17, 20, 23], [2, 4, 6, 5, 3], 0.95, unit='tuần', topic='tuổi thọ trung bình của giống cá'),
                       ess_test('Câu 3 (2 điểm)', 'Nhà sản xuất sữa bột công bố khối lượng trung bình mỗi hộp là 400 g; nghi ngờ có thể không đúng mức công bố, lấy 25 hộp. Giả sử phân phối chuẩn.', 400, '≠', 0.05, C5(390, 5, 4), None, [4, 6, 9, 6]),
                       ess_reg('Câu 4 (2 điểm)', 'Khảo sát chi phí quảng cáo x và doanh thu y (triệu đồng).', [2, 5, 7, 13], [18, 29, 46, 69], 15, 'x', 'y')]
    return [ess_ci('Câu 2 (2 điểm)', 'Tuổi thọ (tuần) của một giống cá, phân phối chuẩn, σ chưa biết.', None, [12, 15, 18, 21, 24], [4, 6, 7, 5, 3], 0.95, unit='tuần', topic='tuổi thọ trung bình của giống cá'),
            ess_test('Câu 3 (2 điểm)', 'Hãng dược công bố đường huyết trung bình sau khi dùng thuốc là 100 mg/dL; nghi ngờ không đúng mức công bố, kiểm tra 101 bệnh nhân. Giả sử phân phối chuẩn.', 100, '≠', 0.05, C5(90, 5, 4), None, [15, 35, 35, 16]),
            ess_corr('Câu 4 (2 điểm)', 'Số giờ học X và điểm kiểm tra cuối kỳ Y của học sinh.', [5, 8, 12, 15, 18], [5.5, 6.0, 7.2, 8.1, 9.5], 'số giờ học', 'điểm kiểm tra')]

# ───────── mã đề mới (cùng khung HK1.2)
SCEN = [('thời gian chờ phục vụ (phút)', 'khách hàng'), ('chiều dài sản phẩm (cm)', 'sản phẩm'), ('thời gian tự học mỗi tuần (giờ)', 'sinh viên'), ('lượng điện tiêu thụ mỗi ngày (kWh)', 'hộ gia đình'), ('thời gian sạc đầy pin (phút)', 'thiết bị'), ('điểm kiểm tra giữa kỳ', 'sinh viên')]
def gen_new(i, seed=2027):
    rng = random.Random(seed * 100 + i); L = []
    nA, nB = rng.choice([30, 40, 60]), rng.choice([20, 25, 40]); dA, dB = rng.randint(3, 9), rng.randint(2, 7)
    ans = Fr(dA, dA + dB); c = [ans, Fr(dA, nA), Fr(nA, nA + nB), Fr(dA, nA + nB), Fr(dB, dA + dB)]
    ds = []
    for x in c[1:]:
        if x != ans and x not in ds: ds.append(x)
    opts = [ans] + ds[:3]; rng.shuffle(opts)
    L.append(mcq(f'Một lô hàng gồm {nA + nB} sản phẩm: {nA} loại A và {nB} loại B; có {dA} sản phẩm loại A và {dB} sản phẩm loại B bị lỗi. Chọn ngẫu nhiên một sản phẩm. Xác suất sản phẩm thuộc loại A, biết rằng nó bị lỗi, là', [fq(o) for o in opts], opts.index(ans), f'P(A | lỗi) = {dA}/({dA} + {dB}) = {fq(ans)}.'))
    a, b = rng.randint(3, 12), rng.randint(5, 18)
    while a == b or a + b < 9: b = rng.randint(5, 18)
    ans = Fr(a, a + b); ds = []
    for x in [Fr(b, a + b), Fr(a, b), Fr(1, 2), Fr(a + 1, a + b), Fr(a - 1, a + b), Fr(a, a + b + 1)]:
        if x != ans and x not in ds: ds.append(x)
    opts = [ans] + ds[:3]; rng.shuffle(opts)
    L.append(mcq(f'Một nhóm có {a + b} học sinh: {a} em câu lạc bộ âm nhạc và {b} em câu lạc bộ thể thao (mỗi em chỉ tham gia một câu lạc bộ). Chọn ngẫu nhiên một học sinh. Xác suất học sinh đó thuộc câu lạc bộ âm nhạc là', [fq(o) for o in opts], opts.index(ans), f'P = {a}/{a + b} = {fq(ans)}.'))
    x5 = [rng.randint(100, 160) for _ in range(5)]; mu = sum(x5) / 5; opts = [mu, mu + 5, mu - 5, mu + 10]; rng.shuffle(opts)
    L.append(mcq('Số tiền thanh toán (nghìn đồng) của 5 khách hàng: ' + ', '.join(map(str, x5)) + '. Ước lượng điểm của số tiền chi tiêu trung bình μ là', [f'{o:g}' for o in opts], opts.index(mu), f'x̄ = {sum(x5)}/5 = {mu:g}.'))
    y5 = rng.sample(range(8, 30), 5); v = float(np.var(y5, ddof=1)); cand = [v, float(np.var(y5)), math.sqrt(v), v + 2]; seen = []
    for x in cand:
        s = f'{x:g}' if abs(x * 100 - round(x * 100)) < 1e-9 else f'{x:.3f}'
        if s not in seen: seen.append(s)
    corr = seen[0]; opts = seen[:4]; rng.shuffle(opts)
    L.append(mcq('Thời gian xử lý (phút) của 5 đơn hàng: ' + ', '.join(map(str, y5)) + '. Ước lượng điểm của phương sai σ² là', opts, opts.index(corr), f'x̄ = {np.mean(y5):g}; Σ(x − x̄)² = {np.var(y5)*5:g}; s² = {np.var(y5)*5:g}/4 = {corr} (chia n − 1).'))
    mu0 = rng.choice([24, 36, 48, 60]); side = rng.choice(['<', '>', '≠']); word = {'<': 'nhỏ hơn', '>': 'lớn hơn', '≠': 'khác'}[side]
    forms = [f'H₀: μ = {mu0}, H₁: μ ≠ {mu0}', f'H₀: μ = {mu0}, H₁: μ > {mu0}', f'H₀: μ = {mu0}, H₁: μ < {mu0}', f'H₀: μ < {mu0}, H₁: μ ≥ {mu0}']
    good = forms[{'≠': 0, '>': 1, '<': 2}[side]]; rng.shuffle(forms)
    L.append(mcq(f'Một công ty cho rằng giá trị trung bình là {mu0}. Muốn kiểm định xem giá trị thực tế có {word} {mu0} hay không, cặp giả thiết và đối thiết phù hợp là', forms, forms.index(good), 'Điều cần chứng minh là đối thiết H₁; H₀ luôn có dấu bằng.'))
    side = rng.choice(['<', '>']); al = rng.choice([1, 2, 3, 5, 10]); sg = rng.choice([4, 5, 6, 9]); n = rng.choice([16, 25, 36, 49]); z = z_tab(100 - al); z2 = z_tab(100 - al / 2) if (100 - al / 2) in (95, 97.5, 99, 99.5) or float(100 - al / 2).is_integer() else None
    if z2 is None: z2 = round(float(st.norm.ppf(1 - al / 200)), 3)
    ok = f'{{Z > {z}}}' if side == '>' else f'{{Z < −{z}}}'
    bad = [f'{{Z < −{z}}}' if side == '>' else f'{{Z > {z}}}', f'{{|Z| > {z2}}}', f'{{Z > {z2}}}' if side == '>' else f'{{Z < −{z2}}}']
    opts = [ok] + bad; rng.shuffle(opts); mu6 = rng.choice([50, 80, 100])
    L.append(mcq(f'X chuẩn với σ² = {sg*sg}, mẫu n = {n}, kiểm định H₀: μ = {mu6} với H₁: μ {side} {mu6} ở mức α = {al}%. Miền bác bỏ của Z = (X̄ − μ₀)/(σ/√n) là', opts, opts.index(ok), f'Một phía: Φ(U) = {100-al}% ⇒ bảng A8 hàng {100-al}: {z}. ' + ('Bác bỏ khi Z lớn.' if side == '>' else 'Bác bỏ khi Z nhỏ (dấu âm).') + f' ({z2} dành cho α/2.)'))
    st0 = rng.choice([5, 10]); xs = [st0 * (j + 1) for j in range(4)]; sl = rng.choice([0.05, 0.07, 0.12, 0.15, 0.2]); b0 = rng.choice([0.5, 1.0, 1.5]); ys = [round(b0 + sl * x + rng.choice([-0.1, 0, 0.1]), 1) for x in xs]
    k1 = float(np.polyfit(xs, ys, 1)[0]); cands = [k1, k1 * 1.12, k1 * 0.88, k1 + 0.04, float(np.polyfit(ys, xs, 1)[0])]; seen = []
    for x in cands:
        s = f'{x:.3f}'
        if s not in seen: seen.append(s)
    corr = seen[0]; opts = seen[:4]; rng.shuffle(opts)
    L.append(mcq('Đo thời gian gia nhiệt x (phút) và độ nở dài y (mm): x = ' + ', '.join(map(str, xs)) + '; y = ' + ', '.join(map(str, ys)) + '. Hệ số hồi quy k₁ của y theo x là', opts, opts.index(corr), f'S<sub>xy</sub>/S<sub>xx</sub> = {corr}.'))
    a0, b1, x0 = rng.choice([4, 6, 9.5]), rng.choice([2.2, 2.7, 3.9]), rng.choice([8, 10, 12]); yh = a0 + b1 * x0; cands = [yh, b1 * x0 + a0 * 0 + a0 / 10, a0 * x0 + b1, yh + 3, yh - 2.5]; seen = []
    for x in cands:
        s = f'{x:.1f}'
        if s not in seen: seen.append(s)
    opts = seen[:4]; rng.shuffle(opts)
    L.append(mcq(f'Đường hồi quy mẫu của lượng điện tiêu thụ y theo thời gian vận hành x là y = {a0:g} + {b1:g}x. Khi x = {x0} giờ, dự đoán y là', opts, opts.index(seen[0]), f'ŷ = {a0:g} + {b1:g}·{x0} = {yh:.1f}.'))
    unit, who = SCEN[i % len(SCEN)]; n_opts = [20, 21, 23, 25, 27, 29, 31, 41, 51, 101]; n = n_opts[(i * 3 + 1) % len(n_opts)]
    w = rng.choice([2, 4, 5]); a0c = rng.choice([10, 20, 30, 40]); cls = [(a0c + w * j, a0c + w * (j + 1)) for j in range(5)]
    base = np.array([0.1, 0.22, 0.34, 0.22, 0.12]); fr = np.floor(base * n).astype(int); fr[2] += n - fr.sum(); f2 = [int(x) for x in fr]
    L2 = [ess_ci('Câu 2 (2 điểm)', f'Khảo sát {unit} của {who}, biết phân phối chuẩn.', cls, None, f2, 0.95, topic=f'giá trị trung bình của {unit}')]
    n3 = n_opts[(i * 5 + 4) % len(n_opts)]; w3 = rng.choice([2, 3, 4]); a3 = rng.choice([30, 40, 60]); cls3 = [(a3 + w3 * j, a3 + w3 * (j + 1)) for j in range(5)]
    b3 = np.array([0.08, 0.2, 0.34, 0.24, 0.14]); f3 = np.floor(b3 * n3).astype(int); f3[2] += n3 - f3.sum(); f3 = [int(x) for x in f3]
    side3 = rng.choice(['>', '<', '≠']); mid3 = a3 + w3 * 2.5; mu03 = round(mid3 + rng.choice([-1, 0, 0.5, 1]) * w3 * 0.5, 1); al3 = rng.choice([0.05, 0.01, 0.05])
    L2.append(ess_test('Câu 3 (2 điểm)', f'Công bố cho rằng giá trị trung bình của {unit} là {mu03:g}. Giả sử phân phối chuẩn.', mu03, side3, al3, cls3, None, f3))
    xs4 = sorted(rng.sample(range(2, 30), 5)); ys4 = [round(1.6 * x + 5 + rng.uniform(-3, 3), 1) for x in xs4]
    L2.append(ess_corr('Câu 4 (2 điểm)', 'Khảo sát mối quan hệ giữa hai đại lượng X và Y.', xs4, ys4, 'X', 'Y'))
    return L, L2

def build_all(rich=True):
    ex = []
    for i in range(1, 5): ex.append(dict(code=f'HK1.2-Đề {i}', group='real_hk12', src=H(i), form='hk12', mcq=hk12_mcq(i), ess=hk12_ess(i)))
    for i in range(1, 5): ex.append(dict(code=f'V2-Đề {i}', group='real_v2', src=V(i), form='v2', mcq=v2_mcq(i), ess=v2_ess(i)))
    for i in range(24):
        m, e = gen_new(i); ex.append(dict(code=f'C{i+1:02d}', group='new', src='mã đề mới cùng khung HK1.2', form='hk12', mcq=m, ess=e))
    if rich:                      # trang đề và file đáp án dùng lời giải đầy đủ; ngân hàng câu hỏi giữ lời giải ngắn (chữ thuần)
        for e in ex: e['mcq'] = [enrich(q) for q in e['mcq']]
    return ex

def payload():
    out = []
    for e in build_all():
        for q in e['mcq']:
            assert len(q['opts']) == 4 and len(set(q['opts'])) == 4 and 0 <= q['ans'] < 4, (e['code'], q['stem'][:50], q['opts'])
        out.append(dict(code=e['code'], group=e['group'], src=e['src'], form=e['form'], mcq=e['mcq'], ess=[ess_payload(x) for x in e['ess']]))
    return out

if __name__ == '__main__':
    P = payload(); print(len(P), 'mã đề'); import json; print(len(json.dumps(P, ensure_ascii=False)) // 1024, 'KB')
    for p in P[:8]:
        print(p['code'], [(q['opts'][q['ans']]) for q in p['mcq']])
        for e in p['ess']: print('   ', e['title'], [(f['k'], f['a']) for f in e['fields']], e['total'])

def build_page():
    import json
    from sitelib import page, write
    from hx import callout, ul, table
    from sitelib import exam_links
    P = payload()
    data = json.dumps(P, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    fmts = table(['', 'Đề mẫu cuối kỳ V2 (4 mã đề)', 'Đề cuối kỳ HK1.2 2026–2027 (4 mã đề)'], [
        ['Số câu', '4 câu (đầu đề ghi 5 câu nhưng chỉ có Câu 1–4; Câu 1 gồm 8 ý a–h)', '4 câu (Câu 1 gồm 8 ý 1–8)'], ['Câu 1', 'Trắc nghiệm 4đ, mỗi ý 0,5đ', 'Trắc nghiệm 4đ, mỗi ý 0,5đ'],
        ['Câu 2', 'Khoảng tin cậy cho trung bình (σ biết hoặc chưa biết), 2đ', 'Khoảng tin cậy 95% (σ chưa biết), 2đ'], ['Câu 3', 'Kiểm định trung bình (một hoặc hai phía), 2đ', 'Kiểm định trung bình một phía “lớn hơn”, 2đ'],
        ['Câu 4', 'Hồi quy hoặc hệ số tương quan, 2đ', 'Hệ số tương quan mẫu, 2đ'], ['Bảng kèm theo', 'A7, A8, A9, A10', '<b>Chỉ A8, A9</b>'], ['Thời gian', '90 phút, không dùng tài liệu', '90 phút, không dùng tài liệu']], 'left')
    types = table(['Ý', 'Dạng', 'Module', 'Công thức / cách làm', 'Bẫy hay gặp'], [
        ['1–2', 'Xác suất có điều kiện, xác suất đơn giản', '<a href="../m03-xac-suat-dieu-kien-doc-lap/index.html">M3</a>', 'P(A | B) = số phần tử A∩B / số phần tử B', 'Chia cho tổng thể thay vì cho nhóm điều kiện'],
        ['3–4', 'Ước lượng điểm trung bình, phương sai', '<a href="../m07-mau-uoc-luong-diem/index.html">M7</a>', 'x̄; s² chia n − 1', 'Chia cho n (cho 8 thay vì 10)'],
        ['5', 'Chọn cặp H₀, H₁', '<a href="../m10-kiem-dinh-ky-vong/index.html">M10</a>', 'Điều muốn chứng minh là H₁; H₀ có dấu “=”', 'Đặt H₀: μ < … hoặc H₁ có dấu “=”'],
        ['6', 'Miền bác bỏ (σ biết)', '<a href="../m10-kiem-dinh-ky-vong/index.html">M10</a>', 'Một phía: U<sub>α</sub> (hàng 100 − α của A8); hai phía: U<sub>α/2</sub>', 'Lấy 2.326 thay 2.054; quên dấu âm khi H₁: μ <'],
        ['7–8', 'Hồi quy: hệ số góc và dự báo', '<a href="../m13-tuong-quan-hoi-quy/index.html">M13</a>', 'k₁ = S<sub>xy</sub>/S<sub>xx</sub>; ŷ = k₀ + k₁x', 'Hoán đổi vai x và y; nhầm k₀ và k₁'],
        ['V2 (e), (f)', 'Miền bác bỏ cho μ và cho σ² (χ²)', '<a href="../m11-chi-binh-phuong-hai-mau/index.html">M11</a>', 'χ²<sub>α</sub>(n−1) cho H₁: σ² >; χ²<sub>1−α</sub>(n−1) cho H₁: σ² <', 'Dùng đuôi sai của bảng A10'],
        ['V2 (a), (b)', 'Kỳ vọng mật độ, nhị thức', '<a href="../m05-bien-ngau-nhien/index.html">M5</a>, <a href="../m06-nhi-thuc-poisson-chuan/index.html">M6</a>', 'E(X) = ∫x·f(x)dx; C(n,k)pᵏ(1−p)ⁿ⁻ᵏ', 'Quên hệ số tổ hợp']], 'left')
    ess = table(['Câu', 'Nội dung', 'Cách làm', 'Điểm cần chú ý'], [
        ['2', 'Khoảng tin cậy từ bảng tần số lớp (hoặc giá trị rời)', 'Trung điểm lớp → x̄, s² (n − 1) → U (σ biết) hoặc t (σ chưa biết) → x̄ ± e', 'σ biết ⇒ U; σ chưa biết ⇒ t với n − 1 bậc tự do'],
        ['3', 'Kiểm định μ, σ chưa biết', 'H₀, H₁ → T = (x̄ − μ₀)/(s/√n) → t tới hạn (A9) → kết luận bằng lời', 'Mẫu có thể nằm NGƯỢC chiều H₁ (x̄ < μ₀ mà H₁: μ >) ⇒ không bác bỏ'],
        ['4', 'Hệ số tương quan r hoặc đường hồi quy', 'Bảng S<sub>xx</sub>, S<sub>yy</sub>, S<sub>xy</sub> → r = S<sub>xy</sub>/√(S<sub>xx</sub>S<sub>yy</sub>) hoặc k₁, k₀', 'Giữ ít nhất 4 chữ số khi tính, làm tròn cuối']], 'left')
    ans = ''.join(f'<tr><td>{p["code"]}</td><td>' + '</td><td>'.join(q['opts'][q['ans']] for q in p['mcq']) + '</td></tr>' for p in P if p['group'] != 'new')
    ansT = '<div style="overflow:auto"><table class="t"><tr><th>Mã đề</th>' + ''.join(f'<th>({i})</th>' for i in range(1, 9)) + '</tr>' + ans + '</table></div>'
    body = f'''<div class="crumbs"><a href="../index.html">Trang chủ</a> › <a href="../kho-de/index.html">Kho đề</a> › Đề cuối kỳ thật</div>
<h1>Đề cuối kỳ thật: HK1.2 2026–2027 và đề mẫu V2</h1>
<p class="lead">Tám mã đề cuối kỳ (hai tài liệu, mỗi tài liệu 4 mã đề) và 24 mã đề mới cùng khung. Làm đề, chấm ngay có giải thích, tự luận có lời giải từng bước. Đáp số tính bằng chương trình và đối chiếu độc lập; giá trị tới hạn tra theo đúng quy ước bảng A8, A9, A10 của giáo trình.</p>
{callout('good', 'Điều quan trọng nhất của đề cuối kỳ', ul(['<b>Không cần nội suy bảng.</b> Mọi giá trị tới hạn đều có sẵn ô: α = 1%, 2%, 3%, 5% là các hàng 99, 98, 97, 95 của A8; bậc tự do 19, 24, 40, 50, 100 đều là cột của A9. Đề giữa kỳ thì ngược lại, phải nội suy.', '<b>Đề HK1.2 chỉ kèm bảng A8, A9</b> (không có A7, A10): không có xác suất chuẩn từ A7 hay χ² ở phần tự luận.', '<b>Câu 3 có bẫy mẫu trái chiều</b> (V2 đề 2: x̄ = 494,6 &lt; 500 mà H₁: μ &gt; 500 ⇒ T âm, không bác bỏ).', 'Mã đề lặp nhiều: HK1.2 đề 3 và 4 dùng lại phần lớn trắc nghiệm của đề 2. Học một mã là phủ phần lớn.']))}
{exam_links('../')}<h2>Cấu trúc hai bộ đề</h2><div style="overflow:auto">{fmts}</div>
<h2>Câu 1: tám dạng trắc nghiệm</h2><div style="overflow:auto">{types}</div>
<h2>Câu 2–4: ba bài tự luận</h2><div style="overflow:auto">{ess}</div>
<h2>Luyện tập (chọn đáp án, điền đáp số, chấm ngay)</h2>
<p>Chọn mã đề, làm, bấm <b>Chấm bài</b>. Đáp số nhập dấu chấm hoặc dấu phẩy đều được; sai số cho phép nhỏ để chấp nhận giá trị tra bảng làm tròn. Điểm cao nhất mỗi mã đề được nhớ trong trình duyệt. <b>Lưu ý:</b> đáp số nằm trong mã nguồn của trang nên đây là trang tự học, không dùng để thi lấy điểm.</p>
<div id="finalexam" class="rx"></div><script type="application/json" id="finalexam-data">{data}</script>
<h2>Đáp án trắc nghiệm 8 mã đề thật</h2><details><summary>Mở bảng (nên làm trước rồi mới đối chiếu)</summary>{ansT}</details>
<h2>Học tiếp</h2>{callout('info', 'Ba hướng học đi kèm', ul(['<a href="../bai-mau-cuoi-ky/index.html">Deck walkthrough ba bài tự luận cuối kỳ</a>: chép đề, từ khóa, lời giải từng bước, bẫy, tập chữa.', '<a href="../../../bang-tra-xstk/de-cuoi-ky/index.html">Tra bảng cho đề cuối kỳ</a> (site Học tra bảng): từng giá trị tới hạn nằm ở ô nào của A8, A9.', '<a href="../m10-kiem-dinh-ky-vong/index.html">Module 10</a>, <a href="../m08-khoang-tin-cay/index.html">Module 8</a>, <a href="../m13-tuong-quan-hoi-quy/index.html">Module 13</a>: ngân hàng 300 câu mỗi module, có thêm câu gốc từ các đề này.']))}
<p style="font-size:.85rem;color:var(--muted)">Nguồn: “LTXSTK_HK1.2_2026_2027.pdf” (4 mã đề) và “Dethimau-LTXSTK-V2.pdf” (4 mã đề, 12 trang), đều nằm trong thư mục “03 - Cuối kỳ”. Mã đề mới do người biên soạn tạo, không phải đề chính thức.</p>'''
    write('vi/de-cuoi-ky-that/index.html', page('Đề cuối kỳ thật', body, 2, '8 mã đề cuối kỳ thật (HK1.2 2026–2027 và đề mẫu V2) và 24 mã đề mới, chấm tự động', scripts=['finalexam.js']))
    print('de-cuoi-ky-that ok', len(P), 'mã đề')
