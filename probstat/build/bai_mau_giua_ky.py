"""Deck walkthrough ĐỀ GIỮA KỲ HK2.2: chín dạng câu, mỗi dạng một slide có số tính được + bảng cần tra + bẫy; câu 9 từng ý; tập chữa.
Chặt chẽ: mọi số trong slide lấy từ real_exam.solve() trên mã đề Ak1 (và Ak6), có assert; không có slide đệm chữ."""
import math
import numpy as np
from scipy import stats as st
from hx import *
from sitelib import page, write
import real_exam as R
import final_exam as FE
import dapan_gk as DA
from dapan_gk import interp_t

def fl(x, d=3): return f'{x:.{d}f}'.replace('-', '−')
K0 = 'GIỮA KỲ · Chiến lược'; K1 = 'GIỮA KỲ · Câu 1–8'; K2 = 'GIỮA KỲ · Câu 9'
def mistakes(items): return callout('warn', 'Lỗi hay gặp', ul(items))
def selfcheck(items): return callout('good', 'Tập chữa: tự chấm bằng bút khác màu', ul(items))

def slides():
    S = []
    v = R.variants()[0]; r = R.solve(v); q = r['q']; Phi = st.norm.cdf
    v6 = R.variants()[5]; r6 = R.solve(v6)
    # ───── mở đầu
    S.append((sl(callout('info', 'Đề giữa kỳ thật gồm chín câu, chia thành chín dạng', ul(['Câu 1–8: điền đáp số, mỗi câu 0,5đ (4đ). Câu 9: tự luận 6đ (a, b, c).', 'Mười mã đề cùng một khung, chỉ đổi số liệu: học một mã là học cả mười.', 'Phạm vi: Chương 1 và ước lượng khoảng (Module 1–8).']))
                + table(['Phần', 'Thời gian gợi ý (60 phút)'], [['Câu 1–8', '20 phút (2,5 phút mỗi câu)'], ['Câu 9', '35 phút'], ['Soát lại', '5 phút']])
                + callout('good', 'Cách học', ul(['Chép đề mã Ak1 vào vở, tự làm, rồi lật slide đối chiếu.', 'Sau đó làm mã Ak6 (số khác, bẫy giống nhau) để biết mình đã hiểu hay chỉ chép.'])), K0, 'Walkthrough đề giữa kỳ thật HK2.2'), False))
    S.append((sl(table(['Câu', 'Dạng', 'Module', 'Công thức', 'Bảng cần tra'], [
        ['1', 'Giá trị tới hạn U<sub>α</sub>', 'M8', 'Φ(U<sub>α</sub>) = 1 − α', 'A8 hàng 100 − α'], ['2', 'Chọn 2 nam 3 nữ', 'M2', 'C(m,2)·C(n,3)', '—'], ['3', 'Biến cố đối', 'M3', '1 − P(A)', '—'], ['4', 'Bắn trúng 3/3 lần', 'M3', 'p³', '—'],
        ['5', 'Xác suất toàn phần', 'M4', '0.55p<sub>nam</sub> + 0.45p<sub>nữ</sub>', '—'], ['6', 'Tìm k', 'M5', 'Σp = 1', '—'], ['7', 'Xác suất chuẩn', 'M6', 'Φ(z₁) − Φ(z₀)', 'A7 hai lần'], ['8', 'Giá trị tới hạn t<sub>α</sub>', 'M8', 'F(t) = 1 − α', 'A9, thường phải nội suy'],
        ['9', 'x̄, s²; khoảng tin cậy σ biết và chưa biết', 'M1, M7, M8', 'x̄ ± U·σ/√n; x̄ ± t·s/√n', 'A8 hàng 95; A9 hàng 0.95']], 'left'), K0, 'Bản đồ chín dạng câu'), False))
    # ───── Câu 1–8
    S.append((divider(1, 2, 'Câu 1–8: tám dạng điền đáp số', ['U_α từ A8', 'Đếm và xác suất cơ bản', 'Toàn phần và tìm k', 'Xác suất chuẩn bằng A7', 't_α và nội suy']), True))
    assert abs(q[0] - 1.4758) < 1e-4 and FE.z_tab(93) == 1.476
    S.append((sl(steps(['Mã Ak1: “Tính giá trị tới hạn U<sub>α</sub> với α = 7%”.', 'U<sub>α</sub> thoả Φ(U<sub>α</sub>) = 1 − α = 93% (đuôi phải α, <b>không chia đôi</b>).', 'Bảng A8, hàng <b>93%</b>, cột z(Φ): <b>1.476</b>.', 'Mã Ak6–Ak10 (α = 22%…26%): hàng 78%…74% ⇒ ' + ', '.join(f'{FE.z_tab(100 - a):.3f}' for a in (22, 23, 24, 25, 26)) + '.'])
                 + bell_note(), K1, 'Câu 1 · U<sub>α</sub> từ bảng A8'), False))
    assert q[1] == 62700 and q[2] == 0.75 and abs(q[3] - 0.015625) < 1e-12
    S.append((sl(steps([f'Câu 2: C(11,2)·C(20,3) = {math.comb(11,2)}·{math.comb(20,3)} = <b>{q[1]}</b>. Nam và nữ chọn riêng, <b>nhân</b> với nhau; tổ hợp vì nhóm không có thứ tự.', 'Câu 3: P(Ā) = 1 − 0.25 = <b>0.75</b>.', 'Câu 4: các lần bắn độc lập ⇒ p³ = 0.25³ = <b>0.015625</b> (≈ 0.0156).'])
                 + mistakes(['Dùng chỉnh hợp A(11,2)A(20,3) (tính thứ tự), hoặc C(31,5) (bỏ điều kiện 2 nam 3 nữ).', 'Câu 4: tính 3p = 0.75 hoặc 1 − (1 − p)³.']), K1, 'Câu 2–4 · đếm, biến cố đối, nhị thức đơn giản'), False))
    assert abs(q[4] - 0.076) < 1e-12 and abs(q[5] - 0.66) < 1e-12
    S.append((sl(steps(['Câu 5: Nam 55%, nữ 45%; tỉ lệ mắc bệnh nam 0.04, nữ 0.12. Hệ đầy đủ {nam, nữ}.', 'P(bệnh) = 0.55·0.04 + 0.45·0.12 = 0.022 + 0.054 = <b>0.076</b>.', 'Câu 6: bảng P = 0.04, 0.12, 0.18, k ⇒ k = 1 − (0.04 + 0.12 + 0.18) = <b>0.66</b>.'])
                 + mistakes(['Câu 5: đảo trọng số (0.45·0.04 + 0.55·0.12 = 0.084).', 'Câu 6: quên một xác suất khi cộng.']), K1, 'Câu 5–6 · xác suất toàn phần và tìm k'), False))
    z1, z0 = r['z1'], r['z0']; a1, a0 = round(float(Phi(round(z1, 2))), 4), round(1 - float(Phi(round(-z0, 2))), 4); tab = round(a1 - a0, 4)
    assert round(z1, 2) == 1.23 and abs(z0 + 1) < 1e-9 and tab == 0.7320 and abs(q[6] - 0.73214) < 1e-5
    S.append((sl(steps(['Câu 7: X ~ N(4.13; 0.13²). Tính P(4.0 ≤ X ≤ 4.29).', 'Chuẩn hoá (chia cho σ, không phải σ²): z₁ = (4.29 − 4.13)/0.13 = 1.23; z₀ = (4.0 − 4.13)/0.13 = −1.00.', f'A7: Φ(1.23) = <b>{a1:.4f}</b> (hàng 1.23, ô 8907). Φ(−1.00) = 1 − Φ(1.00) = 1 − 0.8413 = <b>{a0:.4f}</b>.', f'P = {a1:.4f} − {a0:.4f} = <b>{tab:.4f}</b> (máy tính {q[6]:.4f}).'])
                 + callout('info', 'Vì sao chênh 0.0001', '<p>z₁ = 1.2308 làm tròn xuống 1.23 để tra A7; máy tính dùng z không làm tròn.</p>'), K1, 'Câu 7 · xác suất chuẩn bằng A7'), False))
    t18 = interp_t(0.93, 18); assert abs(t18 - 1.57) < 0.005 and abs(q[7] - 1.5439) < 1e-3
    S.append((sl(steps([f'Câu 8: t<sub>α</sub> với α = 7%, 18 bậc tự do ⇒ F = 1 − α = <b>0.93</b>.', f'Bảng A9 cột 18 không có hàng 0.93; hai hàng kề: 0.90 (t = {FE.t_tab(0.9,18):.2f}) và 0.95 (t = {FE.t_tab(0.95,18):.2f}).', f'Nội suy: {FE.t_tab(0.9,18):.2f} + (0.93 − 0.90)/(0.95 − 0.90)·({FE.t_tab(0.95,18):.2f} − {FE.t_tab(0.9,18):.2f}) = <b>{t18:.3f}</b>.', f'Giá trị chính xác {q[7]:.3f}; lệch {abs(t18-q[7]):.3f} vì t tăng nhanh ở vùng đuôi.'])
                 + callout('warn', 'Điểm khác với cuối kỳ', '<p>Đề giữa kỳ luôn có F = 1 − α không nằm trong hàng của A9 (trừ Ak4 với F = 0.9) nên <b>phải nội suy</b>; df 21 và 43–47 còn không có cột trong bảng. Nếu đề cho dùng máy tính thì lấy giá trị chính xác.</p>'), K1, 'Câu 8 · t<sub>α</sub> từ A9, nội suy'), False))
    # ───── Câu 9
    S.append((divider(2, 2, 'Câu 9: khoảng tin cậy từ bảng lớp', ['Chép đề', 'x̄ và s²', 'σ đã biết: U', 'σ chưa biết: t', 'Tập chữa']), True))
    fr = v['fr']; n = r['n']
    d1 = DA.compute()[0]
    S.append((sl(table(['', '(b) đề CHO σ', '(c) đề KHÔNG cho σ'], [['Độ lệch chuẩn', 'σ = 0.5 (của đề)', f's = {d1["s"]:.4f} (từ ý a)'], ['Bảng', 'A8 (chuẩn)', 'A9 (Student)'], ['Tới hạn', 'U = 1.645', f't({n-1}) = {d1["t9"]:.3f}'], ['Sai số e', f'1.645·0.5/√{n} = {d1["eb"]:.4f}', f'{d1["t9"]:.3f}·{d1["s"]:.4f}/√{n} = {d1["ec"]:.4f}']], 'left')
                 + steps([f'Cả hai ý tìm khoảng chứa trung bình thật μ: <b>x̄ − e đến x̄ + e</b>, x̄ = {d1["xb"]:.4f}. Chỉ e khác nhau.', 'Độ tin cậy 90% để 10% ngoài khoảng, mỗi đầu 5% ⇒ tra mức <b>95%</b> (không phải 90%).', 'Câu 1 và 8 hỏi một phía nên không chia đôi α; câu 9 hỏi khoảng hai phía nên chia đôi.']), K2, 'Hiểu ý (b) và (c) trước khi tính'), False))
    S.append((sl('<pre>Thời gian điều trị X (ngày): 6–8: ' + str(fr[0]) + '; 8–10: ' + str(fr[1]) + '; 10–12: ' + str(fr[2]) + '; 12–14: ' + str(fr[3]) + ' bệnh nhân. Phân phối chuẩn.\n(a) Tính x̄ và s².\n(b) Độ tin cậy 90%, tìm khoảng ước lượng cho thời gian điều trị trung bình, biết σ = 0.5.\n(c) Độ tin cậy 90%, tìm khoảng ước lượng (σ chưa biết).</pre><p class="lead">✍️ Chép đề vào vở, tự làm, che lời giải rồi mới lật sang.</p>', K2, 'Chép đề (mã Ak1)'), False))
    rows = [[l, str(k), str(mm), str(k * mm), str(k * mm * mm)] for l, k, mm in zip(['6–8', '8–10', '10–12', '12–14'], fr, R.MIDS)]; rows.append(['Tổng', str(n), '', str(r['sxm']), str(r['sxm2'])])
    assert n == 32 and abs(r['xb'] - 10.375) < 1e-12
    S.append((sl(table(['Lớp', 'f', 'm', 'f·m', 'f·m²'], rows) + steps([m(f'\\bar x=\\tfrac{{{r["sxm"]}}}{{{n}}}={fl(r["xb"],4)}'), m(f's^2=\\tfrac{{{r["sxm2"]}-{n}\\cdot{fl(r["xb"],4)}^2}}{{{n-1}}}={fl(r["s2"],4)}'), 'Trung điểm lớp 7, 9, 11, 13; <b>chia n − 1 = ' + str(n - 1) + '</b>.']), K2, '(a) Bảng và thống kê mẫu'), False))
    assert abs(r['b'][0] - 10.2296) < 1e-3
    S.append((sl(steps(['σ = 0.5 đã biết ⇒ dùng <b>U</b> (A8). Độ tin cậy 90% ⇒ α/2 = 5% ⇒ Φ(U) = 95% ⇒ hàng 95%: <b>U = 1.645</b>.', f'e = U·σ/√n = 1.645·0.5/√{n} = {fl(1.645*0.5/math.sqrt(n),4)}.', f'Khoảng: <b>({fl(r["xb"]-1.645*0.5/math.sqrt(n),3)}; {fl(r["xb"]+1.645*0.5/math.sqrt(n),3)})</b>.', 'Chỉ cần x̄, <b>không cần s²</b> ở ý này.']), K2, '(b) σ đã biết ⇒ U'), False))
    tt = interp_t(0.95, n - 1); e_c = tt * math.sqrt(r['s2'] / n); assert abs(tt - 1.698) < 5e-4 and abs(r['t'] - 1.6955) < 5e-4
    S.append((sl(steps([f'σ chưa biết ⇒ dùng <b>t</b> với n − 1 = {n-1} bậc tự do; F = 1 − α/2 = 0.95.', f'A9 hàng 0.95: cột 30 có {FE.t_tab(0.95,30):.2f}, cột 40 có {FE.t_tab(0.95,40):.2f}; cột 31 không có ⇒ nội suy: <b>{tt:.3f}</b> (chính xác {r["t"]:.3f}).', f'e = t·s/√n = {tt:.3f}·{fl(math.sqrt(r["s2"]),4)}/√{n} = {fl(e_c,4)}.', f'Khoảng: <b>({fl(r["xb"]-e_c,3)}; {fl(r["xb"]+e_c,3)})</b>.'])
                 + callout('warn', 'Bẫy', '<p>Không dùng σ = 0.5 của ý (b); không dùng U cho ý (c). Khoảng (c) rộng hơn (b) vì s = ' + fl(math.sqrt(r['s2']), 3) + ' lớn hơn 0.5.</p>'), K2, '(c) σ chưa biết ⇒ t'), False))
    d6 = DA.compute()[5]
    assert abs(r6['xb'] - sum(k * m_ for k, m_ in zip(v6['fr'], R.MIDS)) / r6['n']) < 1e-12
    S.append((sl(mistakes(['Chia s² cho n thay vì n − 1.', 'Dùng F = 0.9 thay vì 0.95 cho độ tin cậy 90%.', 'Dùng bậc tự do n thay vì n − 1.', 'Tra A8 hàng 5% (được −1.645) thay vì hàng 95%.']) + selfcheck(['Có bảng f, m, f·m, f·m² không?', 'Có ghi hàng và cột đã tra không?'])
                 + f'<details><summary><b>Bài tương tự</b> (mã Ak6, bảng 4–22–36–5)</summary><p>n = {r6["n"]}, x̄ = {fl(r6["xb"],4)}, s² = {fl(r6["s2"],4)}; (b) U = 1.645: ({fl(r6["b"][0],3)}; {fl(r6["b"][1],3)}); (c) t(66) ≈ {fl(d6["t9"],3)} (nội suy A9): ({fl(d6["c"][0],3)}; {fl(d6["c"][1],3)}).</p></details>', K2, 'Tập chữa và bài tương tự'), False))
    S.append((sl(callout('good', 'Việc tiếp theo', ul(['Làm 10 mã đề: <a href="../de-thi-that-hk22/index.html">Đề giữa kỳ thật HK2.2</a> (bấm giờ 60 phút).', 'Trước kỳ cuối kỳ: <a href="../de-cuoi-ky-that/index.html">Đề cuối kỳ thật</a> và <a href="../bai-mau-cuoi-ky/index.html">walkthrough cuối kỳ</a>.', 'Tra bảng: <a href="../../../bang-tra-xstk/de-that/index.html">Học tra bảng, đề giữa kỳ</a>.'])), 'KẾT THÚC', 'Việc tiếp theo'), False))
    return S

def bell_note(): return callout('warn', 'Bẫy', '<p>Tra hàng 7% sẽ ra −1.476 (dấu âm, sai chiều); chia đôi α (tra hàng 96.5%) chỉ đúng cho khoảng tin cậy hai phía.</p>')

def build():
    body = ('<div class="crumbs"><a href="../index.html">Trang chủ</a> › <a href="../kho-de/index.html">Kho đề</a> › Walkthrough giữa kỳ</div><h1>Walkthrough đề giữa kỳ thật HK2.2: chín dạng, từng bước</h1>'
            '<p class="lead">Mỗi dạng câu một slide có số tính được, bảng cần tra và bẫy; câu 9 từng ý. Số trong slide lấy từ cùng chương trình tính của trang Đề giữa kỳ thật.</p>'
            + '<p><a href="#dap-an"><b>↓ Đáp án đầy đủ 10 mã đề</b></a> · tải <a href="dap-an-giua-ky-hk22.pdf">PDF</a> / <a href="dap-an-giua-ky-hk22.docx">Word</a></p>'
            + deck([(autotex(h), d) for h, d in slides()], 'd-baimaugiuaky')
            + '<div id="dap-an">' + DA.to_html(DA.blocks(DA.compute())) + '</div>')
    write('vi/bai-mau-giua-ky/index.html', page('Walkthrough đề giữa kỳ', body, 2, 'Deck walkthrough chín dạng câu của đề giữa kỳ thật HK2.2', scripts=['deck.js']))
    print('bai mau giua ky ok', len(slides()), 'slide')
