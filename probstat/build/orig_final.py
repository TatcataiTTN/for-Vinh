"""Câu GỐC từ đề CUỐI KỲ thật (HK1.2 2026–2027 và đề mẫu V2) đưa vào ngân hàng từng module: Câu 1 theo dạng; Câu 2→M8, Câu 3→M10, Câu 4→M13 (MCQ + tự luận).
Dữ liệu lấy từ final_exam.py (nhập từ PDF, đáp số tính bằng code)."""
import re, math, random, importlib
import numpy as np
from scipy import stats as st
from qb import f
import final_exam as FE

def plain(s):
    s = re.sub(r'<sub>(.*?)</sub>', lambda m: '_' + (m.group(1) if len(m.group(1)) == 1 else '{' + m.group(1) + '}'), s)
    return re.sub(r'<[^>]+>', '', s)
def topic(mid):
    return importlib.import_module('orig_' + mid).TOP

def route(stem):
    if 'Xác suất' in stem and ('biết' in stem or 'chọn ngẫu nhiên' in stem.lower() or 'Tung' in stem or 'rút' in stem.lower() or 'Gọi ngẫu nhiên' in stem or 'Lớp có' in stem): return 'm03', 'cond'
    if 'E(X)' in stem: return 'm05', 'mean'
    if 'Bắn 6 viên' in stem: return 'm06', 'binom'
    if 'Ước lượng điểm' in stem or 'phương sai mẫu s²' in stem: return 'm07', 'point'
    if 'cặp giả thiết' in stem: return 'm10', 'hyp'
    if '(n − 1)S²' in stem: return 'm11', 'var'
    if 'Miền bác bỏ' in stem: return 'm10', 'dec'
    if 'hồi quy' in stem or 'Hồi quy' in stem: return 'm13', 'reg'
    return None, None

def fmt_iv(lo, hi): return f'({f(lo,3)}; {f(hi,3)})'

def build(mid, B):
    if mid not in ('m03', 'm05', 'm06', 'm07', 'm08', 'm10', 'm11', 'm13'): return
    rng = random.Random(4000 + int(mid[1:])); TOP = topic(mid); exams = [e for e in FE.build_all(rich=False) if e['group'] != 'new']
    def add(stem, ok, bad, expl, lvl, tkey, src):
        bad = [b for b in bad if b != ok]
        uniq = []
        for b in bad:
            if b not in uniq: uniq.append(b)
        if len(uniq) >= 3: B.mcq(stem, ok, uniq[:3], expl, lvl, TOP[tkey], src, 'goc')
    for e in exams:
        form = 'Đề cuối kỳ thật ' + e['src'] if e['group'] == 'real_hk12' else 'Đề mẫu cuối kỳ V2: ' + e['src'].split(', ')[-1]
        # Câu 1
        for k, q in enumerate(e['mcq']):
            m, t = route(q['stem'])
            if m != mid: continue
            ok = plain(q['opts'][q['ans']]); bad = [plain(o) for j, o in enumerate(q['opts']) if j != q['ans']]
            add(plain(q['stem']), ok, bad, plain(q['expl']), 2 if m in ('m10', 'm11') else 1, t, f'{form}, câu 1 ý {k+1}')
        c2, c3, c4 = e['ess']
        # Câu 2 → M8
        if mid == 'm08':
            x = c2; src = f'{form}, câu 2'
            labs = FE.cls_labels(x['cls']) if x['cls'] else [str(int(v)) for v in x['vals']]
            data = '; '.join(f'{l}: {c}' for l, c in zip(labs, x['f']))
            a = 1 - x['conf']; pc = int(round(x['conf'] * 100)); n = x['n']
            who = f'σ = {x["sigma"]:g} đã biết' if x['sigma'] is not None else 'σ chưa biết'
            stem = f'{x["intro"]} Số liệu (giá trị: số lượng) {data}. Khoảng tin cậy {pc}% cho trung bình ({who}; dùng trung điểm lớp nếu số liệu theo lớp) là'
            s = math.sqrt(x['s2'])
            if x['sigma'] is not None:
                wrong = [fmt_iv(x['xb'] - st.t.ppf(1 - a / 2, n - 1) * x['sigma'] / math.sqrt(n), x['xb'] + st.t.ppf(1 - a / 2, n - 1) * x['sigma'] / math.sqrt(n)),
                         fmt_iv(x['xb'] - x['crit'] * s / math.sqrt(n), x['xb'] + x['crit'] * s / math.sqrt(n)), fmt_iv(x['xb'] - x['crit'] * x['sigma'], x['xb'] + x['crit'] * x['sigma'])]
                ex = f'σ biết ⇒ U = {x["crit"]:.3f} (A8); e = U·σ/√n = {x["e"]:.4f}; khoảng ({f(x["lo"],3)}; {f(x["hi"],3)}).'
            else:
                wrong = [fmt_iv(x['xb'] - st.norm.ppf(1 - a / 2) * s / math.sqrt(n), x['xb'] + st.norm.ppf(1 - a / 2) * s / math.sqrt(n)),
                         fmt_iv(x['xb'] - st.t.ppf(1 - a / 2, n) * s / math.sqrt(n), x['xb'] + st.t.ppf(1 - a / 2, n) * s / math.sqrt(n)), fmt_iv(x['xb'] - x['crit'] * s, x['xb'] + x['crit'] * s)]
                ex = f'σ chưa biết ⇒ t({n-1}) = {x["crit"]} (A9); s² = {x["s2"]:.4f}; e = t·s/√n = {x["e"]:.4f}; khoảng ({f(x["lo"],3)}; {f(x["hi"],3)}).'
            add(stem, fmt_iv(x['lo'], x['hi']), wrong, ex, 3, 't' if x['sigma'] is None else 'z', src)
            B.essay(f'{form}, câu 2. {x["intro"]} Số liệu {data}. Độ tin cậy {pc}%, {who}: (a) tính x̄{"" if x["sigma"] is not None else ", s²"}; (b) tìm khoảng ước lượng cho trung bình.',
                    f'x̄ = {x["xb"]:.4f}' + ('' if x['sigma'] is not None else f'; s² = {x["s2"]:.4f}') + f'; giá trị tới hạn {x["crit"]}; e = {x["e"]:.4f}; khoảng ({f(x["lo"],3)}; {f(x["hi"],3)}).', 3, TOP['t' if x['sigma'] is None else 'z'], src, 'goc')
        # Câu 3 → M10
        if mid == 'm10':
            x = c3; src = f'{form}, câu 3'
            labs = FE.cls_labels(x['cls']); data = '; '.join(f'{l}: {c}' for l, c in zip(labs, x['f']))
            word = {'>': 'lớn hơn', '<': 'nhỏ hơn', '≠': 'khác'}[x['side']]; pc = int(round(x['alpha'] * 100)); s = math.sqrt(x['s2']); n = x['n']
            base = f'{x["intro"]} Số liệu (lớp: số lượng) {data}. Với α = {pc}%, kiểm định trung bình thực tế có {word} {x["mu0"]:g} hay không (σ chưa biết, dùng trung điểm lớp).'
            T = x['T']; add(base + ' Giá trị thống kê kiểm định T bằng', f(T, 3), [f(-T, 3), f((x['xb'] - x['mu0']) / (s / math.sqrt(n)) * math.sqrt(n / (n - 1)), 3), f((x['xb'] - x['mu0']) / (x['s2'] / math.sqrt(n)), 3)],
                            f'x̄ = {x["xb"]:.4f}, s² = {x["s2"]:.4f}; T = (x̄ − μ₀)/(s/√n) = {f(T,3)}.', 3, 't', src)
            ok = 'Bác bỏ H₀' if x['rej'] else 'Chưa đủ cơ sở bác bỏ H₀'; oth = 'Chưa đủ cơ sở bác bỏ H₀' if x['rej'] else 'Bác bỏ H₀'
            add(base + ' Kết luận (giá trị tới hạn ' + (f'±{x["crit"]}' if x['side'] == '≠' else f'{x["crit"]}') + ') là', ok, [oth, 'Chấp nhận H₀ vì T lớn hơn giá trị tới hạn', 'Chấp nhận H₁ chắc chắn'],
                f'T = {f(T,3)}; tới hạn {x["crit"]} (A9, {x["df"]} bậc tự do) ⇒ ' + ('bác bỏ H₀.' if x['rej'] else 'chưa bác bỏ H₀.') + (' (Mẫu nằm ngược chiều H₁ nên không thể bác bỏ.)' if (x['side'] == '>' and x['xb'] < x['mu0']) or (x['side'] == '<' and x['xb'] > x['mu0']) else ''), 3, 'dec', src)
            B.essay(f'{form}, câu 3. {base}', f'H₀: μ = {x["mu0"]:g}; H₁: μ {x["side"]} {x["mu0"]:g}. x̄ = {x["xb"]:.4f}, s² = {x["s2"]:.4f}, T = {f(T,3)}, tới hạn {x["crit"]} ({x["df"]} bậc tự do) ⇒ ' + ('bác bỏ H₀.' if x['rej'] else 'chưa đủ cơ sở bác bỏ H₀.'), 3, TOP['dec'], src, 'goc')
        # Câu 4 → M13
        if mid == 'm13':
            x = c4; src = f'{form}, câu 4'; pts = '; '.join(f'({a}; {b})' for a, b in zip(x['x'], x['y']))
            if x['kind'] == 'corr':
                r = x['r']; add(f'{x["intro"]} Số liệu {pts}. Hệ số tương quan mẫu giữa {x["xn"]} và {x["yn"]} là', f(r, 4), [f(r * r, 4), f(-r, 4), f(float(np.polyfit(x['y'], x['x'], 1)[0]), 4)], f'r = S_xy/√(S_xx·S_yy) = {f(r,4)}.', 2, 'corr', src)
                B.essay(f'{form}, câu 4. {x["intro"]} Số liệu {pts}. Tính hệ số tương quan mẫu giữa {x["xn"]} và {x["yn"]}.', f'r = {f(r,4)} (tương quan tuyến tính dương rất mạnh).', 2, TOP['corr'], src, 'goc')
            else:
                add(f'{x["intro"]} Số liệu {pts}. Hệ số góc k₁ của đường hồi quy y theo x là', f(x['k1'], 4), [f(x['k0'], 4), f(float(np.polyfit(x['y'], x['x'], 1)[0]), 4), f(x['k1'] * 0.9, 4)], f'k₁ = S_xy/S_xx = {f(x["k1"],4)}; k₀ = {f(x["k0"],4)}.', 2, 'reg', src)
                add(f'{x["intro"]} Số liệu {pts}. Doanh thu ước lượng khi x = {x["x0"]:g} là', f(x['y0'], 3), [f(x['k0'] * x['x0'] + x['k1'], 3), f(x['k0'] + x['k1'], 3), f(x['y0'] + 4, 3)], f'ŷ = {f(x["k0"],4)} + {f(x["k1"],4)}·{x["x0"]:g} = {f(x["y0"],3)}.', 2, 'pred', src)
                B.essay(f'{form}, câu 4. {x["intro"]} Số liệu {pts}. (a) Tìm đường hồi quy y theo x. (b) Ước lượng y khi x = {x["x0"]:g}.', f'k₁ = {f(x["k1"],4)}; k₀ = {f(x["k0"],4)}; y = {f(x["k0"],4)} + {f(x["k1"],4)}x; ŷ({x["x0"]:g}) = {f(x["y0"],3)}.', 2, TOP['pred'], src, 'goc')
