"""Đáp án đầy đủ 10 mã đề giữa kỳ HK2.2: một nguồn khối nội dung → HTML (trên trang walkthrough) và docx/PDF.
Số lấy từ real_exam.solve() + giá trị in của bảng A7/A8/A9 (cách làm tay), có assert đối chiếu với SciPy."""
import math, re, html
from scipy import stats as st
import real_exam as R, final_exam as FE

def interp_t(F, df):
    """Nội suy tuyến tính hai chiều trên các ô A9 (giá trị in), giống cách làm tay."""
    Fs = [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.975, 0.99, 0.995, 0.999]; dfs = FE.A9_DF
    def br(lst, x):
        lo = max(v for v in lst if v <= x); hi = min(v for v in lst if v >= x); return lo, hi
    f0, f1 = br(Fs, F); d0, d1 = br(dfs, df)
    def col(f):
        a, b = FE.t_tab(f, d0), FE.t_tab(f, d1); return a if d0 == d1 else a + (df - d0) / (d1 - d0) * (b - a)
    v0, v1 = col(f0), col(f1); return v0 if f0 == f1 else v0 + (F - f0) / (f1 - f0) * (v1 - v0)

Phi = st.norm.cdf
g = lambda x: f'{x:.10g}'
r4 = lambda x: f'{x:.4f}'
r3 = lambda x: f'{x:.3f}'

def phi_tab(z):
    """A7: z làm tròn 2 chữ số; z âm dùng Φ(−z) = 1 − Φ(z)."""
    za = math.floor(abs(z) * 100 + 0.5 + 1e-9) / 100
    p = round(float(Phi(za)), 4)
    return za, p, (p if z >= 0 else round(1 - p, 4))

def t_hand(F, df):
    return round(float(interp_t(round(F, 4), df)), 3)

def t_how(F, df):
    """Chuỗi mô tả cách tra A9 (ô in) và nội suy."""
    Fs = [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.975, 0.99, 0.995, 0.999]
    f0 = max(x for x in Fs if x <= F + 1e-9); f1 = min(x for x in Fs if x >= F - 1e-9)
    d0 = max(d for d in FE.A9_DF if d <= df); d1 = min(d for d in FE.A9_DF if d >= df)
    L, cols = [], []
    for c in ([f0] if f0 == f1 else [f0, f1]):
        a, b = FE.t_tab(c, d0), FE.t_tab(c, d1)
        if d0 == d1:
            v = a; L.append(f'Hàng F = {g(c)}, cột {df} bậc tự do: {g(v)}.')
        else:
            v = a + (df - d0) / (d1 - d0) * (b - a)
            L.append(f'Hàng F = {g(c)}: bảng không có cột {df}, nội suy giữa cột {d0} ({g(a)}) và cột {d1} ({g(b)}) được {r3(v)}.')
        cols.append(v)
    if f0 != f1:
        v = cols[0] + (F - f0) / (f1 - f0) * (cols[1] - cols[0])
        L.append(f'Nội suy tiếp theo F: {r3(cols[0])} + ({g(round(F,4))} − {g(f0)})/({g(f1)} − {g(f0)}) × ({r3(cols[1])} − {r3(cols[0])}) = {r3(v)}.')
    return L

# ───── dữ liệu ─────
def compute():
  DATA = []
  for v in R.variants()[:10]:
    r = R.solve(v); q = r['q']; a = v['a']; al = a / 100
    u1 = FE.z_tab(100 - a)
    z1a, p1a, p1 = phi_tab(r['z1']); z0a, p0a, p0 = phi_tab(r['z0'])
    p7 = round(p1 - p0, 4)
    F8 = 1 - al; t8 = t_hand(F8, v['df'])
    n = r['n']; xb = round(r['xb'], 4); s2 = round(r['s2'], 4); s = round(math.sqrt(r['s2']), 4)
    u9 = FE.z_tab(95); assert abs(u9 - 1.645) < 1e-9 and v['conf'] == 0.9 and v['sig'] == 0.5
    t9 = t_hand(0.95, n - 1)
    eb = round(u9 * v['sig'] / math.sqrt(n), 4); ec = round(t9 * s / math.sqrt(n), 4)
    b = (round(xb - eb, 3), round(xb + eb, 3)); c = (round(xb - ec, 3), round(xb + ec, 3))
    # đối chiếu tra bảng với tính chính xác
    assert abs(u1 - q[0]) < 0.002 and abs(p7 - q[6]) < 0.006 and abs(t8 - q[7]) < 0.035, (v['code'], u1, q[0], p7, q[6], t8, q[7])
    assert max(abs(b[i] - r['b'][i]) for i in (0, 1)) < 0.002 and max(abs(c[i] - r['c'][i]) for i in (0, 1)) < 0.004, (v['code'], b, r['b'], c, r['c'])
    DATA.append(dict(v=v, r=r, q=q, u1=u1, z1=(z1a, p1a, p1), z0=(z0a, p0a, p0), p7=p7, F8=F8, t8=t8, n=n, xb=xb, s2=s2, s=s, u9=u9, t9=t9, eb=eb, ec=ec, b=b, c=c))
  return DATA

def blocks(DATA):
    out = []
    def H(t, l=1): out.append(('h', l, t))
    def P(t, **k): out.append(('p', t, k))
    def B(t): out.append(('li', t))
    def table(rows, size=10, widths=None): out.append(('table', rows, size, widths))
    def BR(): out.append(('br',))
    H('Đáp án đầy đủ: đề giữa kỳ Lý thuyết XSTK, HK2.2 2025–2026', 1)
    P('10 mã đề Ak1–Ak10 · 60 phút · Câu 1–8 mỗi câu 0.5 điểm · Câu 9 tự luận 6 điểm.')
    P('Tài liệu tự soạn để ôn tập, không phải đáp án chính thức của trường. Đáp số ghi theo cách làm tay với bảng A7, A8, A9 (giáo trình Kreyszig); khi giá trị tính bằng máy lệch đáng kể thì có ghi kèm.')

    H('1. Bảng đáp số nhanh', 2)
    P('**Câu 1–8**')
    table([['Mã đề', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8']] +
          [[d['v']['code'].split('Bm')[0], r3(d['u1']), str(d['q'][1]), g(round(d['q'][2], 4)), r4(d['q'][3]), r4(d['q'][4]), g(round(d['q'][5], 4)), r4(d['p7']), r3(d['t8'])] for d in DATA], size=10)
    P('**Câu 9**')
    table([['Mã đề', 'n', 'x̄', 's²', '(b) σ = 0.5', '(c) σ chưa biết']] +
          [[d['v']['code'].split('Bm')[0], str(d['n']), r4(d['xb']), r4(d['s2']), f"({r3(d['b'][0])}; {r3(d['b'][1])})", f"({r3(d['c'][0])}; {r3(d['c'][1])})"] for d in DATA], size=10)
    P('Mã đề đầy đủ trên tờ đề: ' + ', '.join(d['v']['code'] for d in DATA) + '. Bảng trên chỉ ghi phần đầu (Ak1…Ak10).')

    # ── giải thích b, c
    d = DATA[0]; n = d['n']
    H('2. Hiểu Câu 9 ý (b) và (c)', 2)
    P('Cả hai ý cùng hỏi một việc: thời gian điều trị **trung bình thật** μ nằm trong khoảng nào, với độ tin cậy 90%. Khoảng cần tìm luôn có dạng **x̄ − e đến x̄ + e**, trong đó x̄ lấy từ ý (a) và e là sai số. Hai ý chỉ khác cách tính e.')
    table([['', '(b) đề CHO σ', '(c) đề KHÔNG cho σ'],
           ['Độ lệch chuẩn dùng', 'σ = 0.5 (của đề)', 's = √s² (tự tính ở ý a)'],
           ['Bảng tra', 'A8 (chuẩn)', 'A9 (Student)'],
           ['Giá trị tới hạn', 'U_{0.05} = 1.645', 't_{0.05}(n − 1)'],
           ['Sai số', 'e = U × σ / √n', 'e = t × s / √n']], size=11, widths=[4.2, 5.8, 5.8])
    P('**Vì sao tra 95% mà độ tin cậy là 90%?** Độ tin cậy 90% để lại 10% nằm ngoài khoảng, chia đều hai đầu, mỗi đầu 5%. Phần nằm bên trái giá trị tới hạn là 100% − 5% = 95%. Vì vậy:')
    B('A8: tìm hàng 95%, đọc cột z(Φ) được 1.645. Số này giống nhau ở cả 10 mã đề.')
    B('A9: tìm hàng F(t) = 0.95, cột n − 1 bậc tự do. Số này đổi theo n. Bảng thiếu cột đó thì nội suy giữa hai cột gần nhất.')
    P('**Khác với câu 1 và câu 8:** hai câu đó hỏi U_{α}, t_{α} một phía nên không chia đôi α. Câu 9 hỏi khoảng hai phía nên chia đôi.')
    P(f'**Ví dụ mã Ak1** (n = {n}, x̄ = {r4(d["xb"])}, s = {r4(d["s"])}):')
    B(f'(b): e = 1.645 × 0.5 / √{n} = {r4(d["eb"])}, khoảng ({r3(d["b"][0])}; {r3(d["b"][1])}).')
    B(f'(c): e = {r3(d["t9"])} × {r4(d["s"])} / √{n} = {r4(d["ec"])}, khoảng ({r3(d["c"][0])}; {r3(d["c"][1])}).')
    P('Khoảng ở (c) rộng hơn nhiều vì độ lệch chuẩn đo từ mẫu (s) lớn hơn hẳn 0.5.')

    # ── từng mã đề
    for k, d in enumerate(DATA):
        v, r, q = d['v'], d['r'], d['q']; a = v['a']; n = d['n']; fr = v['fr']
        BR()
        H(f'Mã đề {v["code"]}', 1)
        H('Trắc nghiệm điền đáp số (Câu 1–8)', 2)
        def cau(i, de, lines, ans):
            P(f'**Câu {i}.** {de}', keep=True, gap=True)
            for ln in lines:
                P(ln, ind=0.6, keep=True)
            P(f'**Đáp số: {ans}**', ind=0.6)
        cau(1, f'Giá trị tới hạn U_{{α}} với α = {a}%.', [f'Φ(U_{{α}}) = 1 − α = {100-a}%. Bảng A8, hàng {100-a}%, cột z(Φ).'], f'U_{{α}} = {r3(d["u1"])}')
        cau(2, f'Chọn 2 nam và 3 nữ từ lớp {v["nm"]} nam, {v["nu"]} nữ.', [f'C({v["nm"]},2) × C({v["nu"]},3) = {math.comb(v["nm"],2)} × {math.comb(v["nu"],3)}. Không kể thứ tự nên dùng tổ hợp; chọn cả nam lẫn nữ nên nhân.'], f'{q[1]}')
        cau(3, f'P(A) = {g(v["pA"])}. Tính P(Ā).', [f'P(Ā) = 1 − {g(v["pA"])}.'], g(round(q[2], 4)))
        cau(4, f'Xác suất bắn trúng mỗi lần là {g(v["pA"])}. Xác suất trúng cả 3 lần trong 3 lần.', [f'Ba lần độc lập nên P = {g(v["pA"])}³.'], r4(q[3]))
        cau(5, f'Tỷ lệ mắc bệnh: nam {g(v["pm"])}, nữ {g(v["pf"])}; dân cư 55% nam, 45% nữ. Xác suất một người mắc bệnh.', [f'Công thức xác suất toàn phần: 0.55 × {g(v["pm"])} + 0.45 × {g(v["pf"])} = {g(round(0.55*v["pm"],6))} + {g(round(0.45*v["pf"],6))}.'], r4(q[4]))
        cau(6, f'X = 2, 3, 5, 6 với P = {g(v["pm"])}, {g(v["pf"])}, {g(v["p3"])}, k. Tìm k.', [f'Tổng xác suất bằng 1: k = 1 − ({g(v["pm"])} + {g(v["pf"])} + {g(v["p3"])}).'], g(round(q[5], 4)))
        z1a, p1a, p1 = d['z1']; z0a, p0a, p0 = d['z0']
        def philine(z, za, pa, p):
            zs = f'{z:.4f}'
            if z >= 0: return f'z = {zs} ≈ {za:.2f}; A7: Φ({za:.2f}) = {r4(pa)}.'
            return f'z = {zs.replace("-", "−")} ≈ −{za:.2f}; Φ(−{za:.2f}) = 1 − Φ({za:.2f}) = 1 − {r4(pa)} = {r4(p)}.'
        note = f' (máy: {r4(q[6])})' if abs(d['p7'] - q[6]) >= 0.00015 else ''
        cau(7, f'X ~ N(μ = {g(v["mu"])}, σ = {g(v["sg"])}). Tính P(4.0 ≤ X ≤ {g(v["up"])}).',
            [f'Chuẩn hoá: z = (x − μ)/σ, rồi P = Φ(z₁) − Φ(z₀).', f'Cận trên {g(v["up"])}: ' + philine(r['z1'], z1a, p1a, p1), 'Cận dưới 4.0: ' + philine(r['z0'], z0a, p0a, p0), f'P = {r4(p1)} − {r4(p0)} = {r4(d["p7"])}.'],
            r4(d['p7']) + note)
        note = f' (máy: {r3(q[7])})' if abs(d['t8'] - q[7]) >= 0.0015 else ''
        cau(8, f'Giá trị tới hạn t_{{α}} với α = {a}%, {v["df"]} bậc tự do.', [f'F(t_{{α}}) = 1 − α = {g(round(d["F8"],4))} (một phía, không chia đôi α). Bảng A9:'] + t_how(d['F8'], v['df']), f't_{{α}} = {r3(d["t8"])}' + note)

        H('Tự luận (Câu 9, 6 điểm)', 2)
        P(f'Thời gian điều trị X (ngày) có phân bố chuẩn. Mẫu: 6–8: {fr[0]} bệnh nhân; 8–10: {fr[1]}; 10–12: {fr[2]}; 12–14: {fr[3]}.')
        P('**(a) Trung bình mẫu và phương sai mẫu.** Lấy trung điểm mỗi lớp làm đại diện.', keep=True)
        rows = [['Lớp', 'Trung điểm m', 'Số BN f', 'f × m', 'f × m²']]
        for lab, m, f_ in zip(['6–8', '8–10', '10–12', '12–14'], R.MIDS, fr): rows.append([lab, m, f_, f_ * m, f_ * m * m])
        rows.append(['**Tổng**', '', f'**{n}**', f'**{r["sxm"]}**', f'**{r["sxm2"]}**'])
        table(rows, size=11, widths=[3, 3.2, 2.6, 2.6, 2.6])
        num = r['sxm2'] - r['sxm'] ** 2 / n
        P(f'x̄ = Σ(f × m)/n = {r["sxm"]}/{n} = **{r4(d["xb"])}**.')
        P(f's² = [Σ(f × m²) − (Σ f × m)²/n] / (n − 1) = ({r["sxm2"]} − {r["sxm"]}²/{n}) / {n-1} = {r4(num)} / {n-1} = **{r4(d["s2"])}**;  s = √s² = **{r4(d["s"])}**.')
        P(f'**(b) Độ tin cậy 90%, biết σ = 0.5.**', keep=True)
        B(f'Đề cho σ nên dùng phân bố chuẩn. α = 10%, α/2 = 5%, tra A8 hàng 95%: U_{{0.05}} = 1.645.')
        B(f'e = U × σ/√n = 1.645 × 0.5/√{n} = {r4(d["eb"])}.')
        B(f'Khoảng: ({r4(d["xb"])} − {r4(d["eb"])}; {r4(d["xb"])} + {r4(d["eb"])}) = **({r3(d["b"][0])}; {r3(d["b"][1])})** ngày.')
        P(f'**(c) Độ tin cậy 90%, chưa biết σ.**', keep=True)
        B(f'Đề không cho σ nên thay bằng s = {r4(d["s"])} và dùng phân bố Student {n} − 1 = {n-1} bậc tự do, F = 0.95. Bảng A9:')
        for ln in t_how(0.95, n - 1): P(ln, ind=1.2)
        B(f'e = t × s/√n = {r3(d["t9"])} × {r4(d["s"])}/√{n} = {r4(d["ec"])}.')
        B(f'Khoảng: ({r4(d["xb"])} − {r4(d["ec"])}; {r4(d["xb"])} + {r4(d["ec"])}) = **({r3(d["c"][0])}; {r3(d["c"][1])})** ngày.')
        P(f'**Kết luận:** với độ tin cậy 90%, thời gian điều trị trung bình nằm trong ({r3(d["b"][0])}; {r3(d["b"][1])}) ngày nếu biết σ = 0.5, và trong ({r3(d["c"][0])}; {r3(d["c"][1])}) ngày nếu chưa biết σ.')
    return out

def _md(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', t)

def to_html(bl):
    """Bảng đáp số và giải thích b/c hiện sẵn; mỗi mã đề một khối <details>."""
    out = []; ul = False; open_ = False; started = False
    for k in bl:
        if ul and k[0] != 'li': out.append('</ul>'); ul = False
        if k[0] == 'br':
            if open_: out.append('</details>'); open_ = False
            started = True
        elif k[0] == 'h':
            if started and k[1] == 1:
                code = k[2].split()[-1]
                out.append(f'<details class="dapan" id="da-{code.split("Bm")[0]}"><summary><b>{_md(k[2])}</b></summary>'); open_ = True
            else:
                tag = 'h2' if k[1] == 1 else 'h3'; out.append(f'<{tag}>{_md(k[2])}</{tag}>')
        elif k[0] == 'p':
            ind = k[2].get('ind'); st_ = f' style="margin-left:{ind}cm"' if ind else ''
            out.append(f'<p{st_}>{_md(k[1])}</p>')
        elif k[0] == 'li':
            if not ul: out.append('<ul>'); ul = True
            out.append(f'<li>{_md(k[1])}</li>')
        elif k[0] == 'table':
            rows = k[1]
            out.append('<div style="overflow:auto"><table class="t"><tr>' + ''.join(f'<th>{_md(str(c))}</th>' for c in rows[0]) + '</tr>' +
                       ''.join('<tr>' + ''.join(f'<td>{_md(str(c))}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table></div>')
    if ul: out.append('</ul>')
    if open_: out.append('</details>')
    return ''.join(out)

def to_docx(bl, path):
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = sec.bottom_margin = Cm(1.5)
    for name in ('Normal', 'Heading 1', 'Heading 2'):
        s = doc.styles[name]; s.font.name = 'Times New Roman'
        rf = s.element.get_or_add_rPr().get_or_add_rFonts()
        for x in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(x), 'Times New Roman')
        for x in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'): rf.attrib.pop(qn(x), None)
    doc.styles['Normal'].font.size = Pt(12); doc.styles['Normal'].paragraph_format.space_after = Pt(3)
    for name, sz in (('Heading 1', 15), ('Heading 2', 13)):
        h = doc.styles[name]; h.font.size = Pt(sz); h.font.color.rgb = RGBColor(0x0B, 0x3D, 0x6E)
        h.paragraph_format.space_before = Pt(8); h.paragraph_format.space_after = Pt(4)
    def rich(par, text, bold=False, size=None):
        for i, chunk in enumerate(text.split('**')):
            for j, piece in enumerate(re.split(r'_\{([^}]*)\}', chunk)):
                if not piece: continue
                run = par.add_run(piece); run.bold = bold or i % 2 == 1
                if j % 2 == 1: run.font.subscript = True
                if size: run.font.size = Pt(size)
        return par
    for k in bl:
        if k[0] == 'br': doc.add_page_break()
        elif k[0] == 'h': doc.add_heading(k[2], k[1])
        elif k[0] == 'p':
            p = rich(doc.add_paragraph(), k[1]); o = k[2]
            if o.get('ind'): p.paragraph_format.left_indent = Cm(o['ind'])
            if o.get('keep'): p.paragraph_format.keep_with_next = True
            if o.get('gap'): p.paragraph_format.space_before = Pt(6)
        elif k[0] == 'li': rich(doc.add_paragraph(style='List Bullet'), k[1])
        elif k[0] == 'table':
            rows, size, widths = k[1], k[2], k[3]
            t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for i, row in enumerate(rows):
                for j, val in enumerate(row):
                    c = t.cell(i, j); c.text = ''; p = c.paragraphs[0]; p.paragraph_format.space_after = 0; p.alignment = 1
                    rich(p, str(val), bold=(i == 0), size=size)
                    if widths: c.width = Cm(widths[j])
                    if i == 0:
                        sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), 'DCE6F2'); c._tc.get_or_add_tcPr().append(sh)
            tr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); tr.append(h)
    fp = sec.footer.paragraphs[0]; fp.alignment = 1
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); fp._p.append(fld)
    doc.core_properties.author = 'for-Vinh'
    doc.save(path)

if __name__ == '__main__':
    import os, shutil, subprocess
    site = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vi', 'bai-mau-giua-ky')
    f = os.path.abspath(os.path.join(site, 'dap-an-giua-ky-hk22.docx'))
    to_docx(blocks(compute()), f)
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', os.path.dirname(f), f], check=True, capture_output=True)
    print('ok', f)
