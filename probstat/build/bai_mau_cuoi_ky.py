"""Deck walkthrough ĐỀ CUỐI KỲ: chiến lược 90 phút, 8 dạng trắc nghiệm, 3 bài tự luận (khoảng tin cậy, kiểm định, tương quan/hồi quy) từng bước.
Số liệu lấy từ final_exam.py (đề thật); mọi số trong lời giải là số tính được từ cùng dữ liệu."""
import math
import numpy as np
from scipy import stats as st
from hx import *
from sitelib import page, write
import final_exam as FE
import dapan_ck as DA

def fl(x, d=3): return f'{x:.{d}f}'.replace('-', '−')
def fk(x, d=3): return f'{x:.{d}f}'.replace('.', '{,}').replace('-', '−') if False else f'{x:.{d}f}'.replace('-', '-')
K0, K1, K2, K3 = 'CUỐI KỲ · Chiến lược', 'BÀI 1 · Khoảng tin cậy (Câu 2)', 'BÀI 2 · Kiểm định trung bình (Câu 3)', 'BÀI 3 · Tương quan và hồi quy (Câu 4)'
def mistakes(items): return callout('warn', 'Lỗi hay gặp', ul(items))
def selfcheck(items): return callout('good', 'Tập chữa: tự chấm bằng bút khác màu', ul(items))
def blank(): return '<p class="lead">✍️ Chép đề vào vở, tự làm 10–15 phút, che lời giải rồi mới lật sang slide sau.</p>'

def stats_table(e):
    labs = FE.cls_labels(e['cls']) if e['cls'] else [str(int(v)) for v in e['vals']]
    rows = [[l, str(c), f'{mm:g}', f'{c*mm:g}', f'{c*mm*mm:g}'] for l, c, mm in zip(labs, e['f'], e['m'])]
    sxm = sum(c * mm for c, mm in zip(e['f'], e['m'])); sxm2 = sum(c * mm * mm for c, mm in zip(e['f'], e['m']))
    rows.append(['Tổng', str(e['n']), '', f'{sxm:g}', f'{sxm2:g}'])
    return table(['Lớp' if e['cls'] else 'Giá trị', 'Tần số f', 'Trung điểm m', 'f·m', 'f·m²'], rows), sxm, sxm2

def slides():
    S = []
    ci1, t1, r1 = FE.hk12_ess(1); ci4 = FE.hk12_ess(4)[0]; t3 = FE.hk12_ess(3)[1]; r4 = FE.hk12_ess(4)[2]
    v1 = FE.v2_ess(1); v2 = FE.v2_ess(2); v3 = FE.v2_ess(3)
    civ1, reg1 = v1[0], v1[2]; tpin = v2[1]; tsua = v3[1]
    # ───── mở đầu
    S.append((sl(callout('info', 'Cách học với bộ walkthrough này', ul(['<b>Chép đề</b> vào vở (viết tay, đủ số liệu).', '<b>Che lời giải</b>, tự làm 10–15 phút; chưa ra thì viết công thức đã biết để lấy điểm từng phần.', '<b>Lật từng bước</b> để đối chiếu; sửa bằng bút khác màu.', '<b>Làm lại bản sạch</b> sau 1 ngày rồi làm “bài tương tự”.'], True))
                + callout('good', 'Khung trình bày mọi câu tự luận', ul(['Đặt tên: <i>X: …, H₀: …</i>', 'Viết công thức, thay số, rồi mới ra kết quả', 'Giữ ít nhất 4 chữ số thập phân, làm tròn cuối (đề yêu cầu ≥ 3 chữ số)', 'Dòng <b>Kết luận</b> bằng lời (đặc biệt Câu 3)'], True)), K0, 'Ba bài tự luận cuối kỳ, học từng bước'), False))
    S.append((sl(table(['Phần', 'Điểm', 'Thời gian gợi ý', 'Làm gì'], [['Câu 1 · trắc nghiệm', '4đ (8 ý × 0,5)', '25 phút', 'Làm nhanh, ý nào mất quá 3 phút thì bỏ qua rồi quay lại'], ['Câu 2 · khoảng tin cậy', '2đ', '20 phút', 'Bảng f, m, f·m, f·m² → x̄, s² → t hoặc U → x̄ ± e'], ['Câu 3 · kiểm định', '2đ', '25 phút', 'H₀, H₁ → T → tới hạn → kết luận bằng lời'], ['Câu 4 · tương quan / hồi quy', '2đ', '15 phút', 'Bảng (x−x̄), (y−ȳ) → r hoặc k₁, k₀'], ['Soát lại', '', '5 phút', 'Dấu, đơn vị, làm tròn, dòng kết luận']])
                + callout('info', 'Hai điều làm nên khác biệt', ul(['<b>Không cần nội suy bảng</b>: mọi giá trị tới hạn đều có ô sẵn trong A8, A9 (đề HK1.2 chỉ kèm hai bảng này).', 'Phần tự luận <b>chia đều 2 điểm mỗi câu</b>: làm chắc từng câu, đừng sa vào một câu.'])), K0, 'Phân bổ 90 phút'), False))
    # ───── Câu 1
    S.append((divider(1, 4, 'Câu 1: tám dạng trắc nghiệm', ['Bảng tám dạng', 'Miền bác bỏ tra nhanh', 'Xác suất có điều kiện', 'Hồi quy trắc nghiệm']), True))
    S.append((sl(table(['Ý', 'Dạng', 'Cách làm nhanh'], [['1', 'Xác suất có điều kiện', 'Thu hẹp: số phần tử A∩B chia số phần tử B (ví dụ 6/(6+4) = 3/5)'], ['2', 'Xác suất đơn giản', 'Số thuận lợi / số có thể'], ['3', 'Trung bình mẫu', 'Cộng chia n'], ['4', 'Phương sai mẫu', 'Σ(x − x̄)² chia <b>n − 1</b>'], ['5', 'Chọn H₀, H₁', 'Điều cần chứng minh là H₁; H₀ có dấu “=”'], ['6', 'Miền bác bỏ', 'Một phía: U<sub>α</sub>; hai phía: U<sub>α/2</sub>; dấu theo chiều H₁'], ['7', 'Hệ số hồi quy k₁', 'S<sub>xy</sub>/S<sub>xx</sub>'], ['8', 'Dự báo', 'Thay x vào y = k₀ + k₁x']]), K1.replace('BÀI 1 · Khoảng tin cậy (Câu 2)', 'CÂU 1 · Tám dạng'), 'Mỗi ý có một cách làm cố định'), False))
    rz = [(al, FE.z_tab(100 - al), FE.z_tab(100 - al / 2) if float(100 - al / 2).is_integer() or (100 - al / 2) in (97.5, 99.5) else round(float(st.norm.ppf(1 - al / 200)), 3)) for al in (1, 2, 3, 5, 10)]
    assert [r[1] for r in rz] == [2.326, 2.054, 1.881, 1.645, 1.282]
    S.append((sl(table(['α', 'Hàng A8 (một phía)', 'Một phía: U<sub>α</sub>', 'Hai phía: U<sub>α/2</sub>'], [[f'{a}%', f'{100-a}%', f'{z1:.3f}', f'{z2:.3f}'] for a, z1, z2 in rz])
                 + steps(['H₁: μ > μ₀ ⇒ miền bác bỏ <b>Z > U<sub>α</sub></b>.', 'H₁: μ < μ₀ ⇒ miền bác bỏ <b>Z < −U<sub>α</sub></b> (có dấu âm).', 'H₁: μ ≠ μ₀ ⇒ miền bác bỏ <b>|Z| > U<sub>α/2</sub></b>.'])
                 + callout('warn', 'Bẫy ý (6)', '<p>α = 2%, H₁: μ > 80 ⇒ U = 2.054 (hàng 98). Phương án 2.326 là bẫy (đó là hàng 99, ứng với α = 1% hoặc α/2).</p>'), K1.replace('BÀI 1 · Khoảng tin cậy (Câu 2)', 'CÂU 1 · Ý (6)'), 'Tra nhanh giá trị tới hạn σ đã biết'), False))
    S.append((sl(steps(['Lô 50 sản phẩm: 30 loại A, 20 loại B; lỗi: 6 loại A, 4 loại B. Tìm P(A | lỗi).', 'Thu hẹp không gian mẫu về các sản phẩm LỖI: 6 + 4 = 10.', 'Trong 10 sản phẩm lỗi có 6 loại A ⇒ <b>P = 6/10 = 3/5</b>.', 'Sai thường gặp: 30/50 (xác suất A không điều kiện) hoặc 6/30 (P(lỗi | A), đảo chiều điều kiện).'])
                 + callout('good', 'Quy tắc', '<p>“Biết rằng B” ⇒ mẫu số là số phần tử của B. Đọc “A biết B” khác “B biết A”.</p>'), 'CÂU 1 · Ý (1)', 'Xác suất có điều kiện bằng thu hẹp'), False))
    k1v = float(np.polyfit([5, 10, 15, 20], [1.1, 1.5, 2.2, 2.6], 1)[0]); assert abs(k1v - 0.104) < 1e-9
    S.append((sl(steps(['x = 5, 10, 15, 20; y = 1.1, 1.5, 2.2, 2.6. x̄ = 12.5, ȳ = 1.85.', 'S<sub>xx</sub> = 56.25 + 6.25 + 6.25 + 56.25 = 125; S<sub>xy</sub> = (−7.5)(−0.75) + (−2.5)(−0.35) + (2.5)(0.35) + (7.5)(0.75) = 13.', 'k₁ = 13/125 = <b>0.104</b>; k₀ = 1.85 − 0.104·12.5 = 0.55.', 'Dự báo: đường y = 9.5 + 2.7x tại x = 10 cho ŷ = <b>36.5</b> (chỉ thay số, không cần tính lại hồi quy).'])
                 + callout('warn', 'Bẫy', '<p>Đừng hoán đổi vai x, y: hồi quy x theo y cho hệ số khác (không phải 0.104).</p>'), 'CÂU 1 · Ý (7), (8)', 'Hồi quy trong trắc nghiệm'), False))
    # ───── các dạng Câu 1 riêng của đề mẫu V2
    chi = lambda F: round(float(st.chi2.ppf(F, 14)), 2)
    assert (chi(.95), chi(.01)) == (23.68, 4.66) and chi(.05) == 6.57
    S.append((sl(table(['Đối thiết H₁', 'Miền bác bỏ của T = (n−1)S²/σ₀²', 'Ô A10 cần tra (n = 15, cột 14)', 'Ví dụ V2'], [
        ['σ² &gt; σ₀²', 'T &gt; χ²<sub>α</sub>(n−1)', 'F = 1 − α', f'α = 5%: F = 0.95 ⇒ T &gt; <b>{chi(.95):.2f}</b>'],
        ['σ² &lt; σ₀²', 'T &lt; χ²<sub>1−α</sub>(n−1)', 'F = α', f'α = 1%: F = 0.01 ⇒ T &lt; <b>{chi(.01):.2f}</b>'],
        ['σ² ≠ σ₀²', 'T &lt; χ²<sub>1−α/2</sub> hoặc T &gt; χ²<sub>α/2</sub>', 'F = α/2 và 1 − α/2', f'α = 5%: T &lt; {chi(.025):.2f} hoặc T &gt; {chi(.975):.2f}']], 'left')
        + steps(['Kiểm định <b>phương sai</b> dùng bảng <b>χ² (A10)</b>, không dùng A8 hay A9. Bậc tự do n − 1 = 14.', 'A10 cho F(z) = xác suất bên trái: đuôi phải α thì tra F = 1 − α, đuôi trái α thì tra F = α.', f'Bẫy của đề: chọn {chi(.05):.2f} (F = 0.05) khi H₁: σ² &gt; 10, hoặc đảo dấu &lt; và &gt;.']), 'CÂU 1 · V2 ý (6)', 'Miền bác bỏ phương sai: bảng A10'), False))
    cdf = lambda x: (6 / 343) * (7 * x * x / 2 - x ** 3 / 3)
    b63 = math.comb(6, 3) * 0.6 ** 3 * 0.4 ** 3
    assert abs(cdf(7) - 1) < 1e-12 and abs(b63 - 0.27648) < 1e-9
    S.append((sl(steps(['Mật độ f(x) = (6/343)·x(7 − x) trên (0; 7). Hỏi E(X).', 'f đối xứng quanh x = 3.5 (vì x(7 − x) đổi x ↔ 7 − x không đổi) ⇒ <b>E(X) = 3.5</b>, không cần tích phân.', 'Kiểm bằng tích phân: E(X) = (6/343)∫₀⁷(7x² − x³)dx = (6/343)(7⁴/3 − 7⁴/4) = 3.5.', f'Bắn 6 viên, p = 0.6, đúng 3 viên trúng: C(6,3)·0.6³·0.4³ = 20·0.216·0.064 = <b>{b63:.4f}</b>.'])
        + callout('warn', 'Bẫy', '<p>Nhị thức: quên hệ số C(6,3) = 20 thì còn 0.0138; đối xứng chỉ dùng được cho E(X) khi mật độ thật sự đối xứng.</p>'), 'CÂU 1 · V2 ý (1), (2)', 'Hàm mật độ và phân bố nhị thức'), False))
    e95 = 1.96 * 3 / 10
    S.append((sl(steps(['σ² = 9 ⇒ <b>σ = 3</b> (phải khai căn), n = 100, x̄ = 5, độ tin cậy 95%.', f'e = 1.960·3/√100 = <b>{e95:.3f}</b> (A8 hàng 97.5).', f'Cận dưới = 5 − {e95:.3f} = <b>{5-e95:.3f}</b>; cận trên = 5 + {e95:.3f} = <b>{5+e95:.3f}</b>.', 'Phương sai mẫu của 2.1, 1.9, 2.3, 2.0, 2.2: x̄ = 2.1, Σ(x − x̄)² = 0.10 ⇒ s² = 0.10/4 = <b>0.025</b>.', 'Kiểm định μ với σ đã biết, H₁: μ ≠ 24, α = 5%: miền bác bỏ |T| &gt; <b>1.960</b>.'])
        + callout('warn', 'Bẫy', '<p>Dùng σ² = 9 thay cho σ = 3 cho e = 1.764; dùng 1.645 (một phía) thay cho 1.960 cho e = 0.494; chia n = 5 cho s² ra 0.02.</p>'), 'CÂU 1 · V2 ý (3), (4), (5)', 'Cận khoảng tin cậy và phương sai mẫu'), False))
    # ───── Bài 1
    S.append((divider(2, 4, 'Bài 1: khoảng tin cậy từ bảng lớp', ['Chép đề', 'Từ khóa → công thức', 'x̄ và s²', 'Tra t bảng A9', 'Khoảng và kết luận', 'Phiên bản σ đã biết', 'Tập chữa']), True))
    de = 'Khảo sát thời gian đọc sách hằng tuần (giờ) của sinh viên, phân phối chuẩn. Lớp 2–4: 11; 4–6: 22; 6–8: 37; 8–10: 23; 10–12: 8. Hãy ước lượng thời gian đọc sách trung bình hằng tuần với độ tin cậy 95%.'
    S.append((sl('<pre>' + de + '</pre>' + blank(), K1, 'Chép đề (HK1.2, đề 1)'), False))
    S.append((sl(table(['Từ khóa trong đề', 'Nghĩa là', 'Công thức'], [['“bảng lớp”', 'Dùng trung điểm lớp thay giá trị', 'x̄ = Σf·m/n'], ['σ không cho', 'Phương sai chưa biết: thay σ bằng s, dùng <b>t</b>', 's² = (Σf·m² − n·x̄²)/(n − 1)'], ['“độ tin cậy 95%”', 'α = 5%, hai phía: α/2 = 2.5%', 'F = 0.975 trong A9'], ['“ước lượng trung bình”', 'Khoảng tin cậy hai phía', 'x̄ ± t·s/√n']]), K1, 'Đọc đề: từ khóa → công thức'), False))
    tb, sxm, sxm2 = stats_table(ci1)
    S.append((sl(tb + steps([m(f'\\bar x=\\tfrac{{{sxm:g}}}{{{ci1["n"]}}}={fl(ci1["xb"],4)}'), m(f's^2=\\tfrac{{{sxm2:g}-{ci1["n"]}\\cdot{fl(ci1["xb"],4)}^2}}{{{ci1["n"]-1}}}={fl(ci1["s2"],4)}'), '<b>Chia cho n − 1 = ' + str(ci1['n'] - 1) + '</b>, không chia cho n.']), K1, 'Bước 1: bảng và thống kê mẫu'), False))
    S.append((sl(steps([f'n = {ci1["n"]} ⇒ bậc tự do = {ci1["n"]-1}.', f'F = 1 − α/2 = 0.975.', f'Bảng A9: <b>cột {ci1["n"]-1}</b> (có sẵn), hàng 0.975: <b>t = {ci1["crit"]}</b> (máy tính {st.t.ppf(.975, ci1["n"]-1):.3f}).'])
                 + callout('good', 'Không cần nội suy', '<p>Bậc tự do 100 là một cột của A9. Đề cuối kỳ luôn chọn n sao cho n − 1 có sẵn trong bảng (19, 24, 40, 50, 100…).</p>'), K1, 'Bước 2: giá trị tới hạn từ A9'), False))
    S.append((sl(steps([m(f'e=t\\cdot\\tfrac{{s}}{{\\sqrt n}}={ci1["crit"]}\\cdot\\tfrac{{{fl(math.sqrt(ci1["s2"]),4)}}}{{\\sqrt{{{ci1["n"]}}}}}={fl(ci1["e"],4)}'), m(f'({fl(ci1["lo"],3)};\\ {fl(ci1["hi"],3)})'), '<b>Kết luận:</b> với độ tin cậy 95%, thời gian đọc sách trung bình hằng tuần nằm trong khoảng (' + fl(ci1['lo'], 3) + '; ' + fl(ci1['hi'], 3) + ') giờ.']), K1, 'Bước 3: khoảng tin cậy'), False))
    assert abs(ci1['lo'] - 6.468) < 1e-3 and abs(ci1['hi'] - 7.334) < 1e-3
    S.append((sl(callout('info', 'Phiên bản σ đã biết (đề mẫu V2, đề 1)', '<p>Tuổi thọ bóng đèn (giờ) phân phối chuẩn, <b>σ = 120</b>; lớp 800–900: 5; 900–1000: 7; 1000–1100: 9; 1100–1200: 6; 1200–1300: 3. Độ tin cậy 95%.</p>')
                 + steps([f'n = {civ1["n"]}, x̄ = {fl(civ1["xb"],3)} (chỉ cần x̄, <b>không cần s²</b>).', 'σ biết ⇒ dùng <b>U</b>: Φ(U) = 97.5% ⇒ A8 hàng 97.5: <b>U = 1.960</b>.', f'e = 1.960·120/√{civ1["n"]} = {fl(civ1["e"],3)}; khoảng <b>({fl(civ1["lo"],3)}; {fl(civ1["hi"],3)})</b>.']), K1, 'σ biết ⇒ U (A8), σ chưa biết ⇒ t (A9)'), False))
    S.append((sl(mistakes(['Dùng U khi σ chưa biết (hoặc t khi σ biết).', 'Chia s² cho n thay vì n − 1.', 'Dùng F = 0.95 thay vì 0.975 cho độ tin cậy 95%.', 'Dùng bậc tự do n thay vì n − 1.', 'Quên trung điểm lớp: dùng cận lớp.']) + selfcheck(['Có bảng f, m, f·m, f·m² không?', 'Có ghi bậc tự do và hàng F trước khi tra không?', 'Có dòng kết luận có đơn vị không?'])
                 + f'<details><summary><b>Bài tương tự</b> (HK1.2 đề 4)</summary><p>Mức lương (triệu đồng): 10–14: 2; 14–18: 6; 18–22: 10; 22–26: 5; 26–30: 2. Khoảng tin cậy 95%.</p><p><b>Đáp số:</b> n = 25, x̄ = {fl(ci4["xb"],2)}, s² = {fl(ci4["s2"],4)}, t(24) = {ci4["crit"]}; khoảng ({fl(ci4["lo"],3)}; {fl(ci4["hi"],3)}).</p></details>', K1, 'Tập chữa và bài tương tự'), False))
    # ───── Bài 2
    S.append((divider(3, 4, 'Bài 2: kiểm định trung bình', ['Chép đề', 'H₀, H₁ và T', 'Tra tới hạn', 'Kết luận bằng lời', 'Bẫy mẫu trái chiều', 'Hai phía', 'Tập chữa']), True))
    de2 = 'Công ty vận chuyển công bố thời gian giao hàng trung bình là 40 phút. Nghi ngờ thời gian thực tế dài hơn, ghi nhận: 35–37: 3; 37–39: 5; 39–41: 10; 41–43: 14; 43–45: 9 đơn hàng. Phân phối chuẩn. Với α = 5%, có đủ căn cứ để kết luận thời gian trung bình thực tế lớn hơn 40 phút không?'
    S.append((sl('<pre>' + de2 + '</pre>' + blank(), K2, 'Chép đề (HK1.2, đề 1)'), False))
    tb2, sxm, sxm2 = stats_table(t1)
    S.append((sl(table(['Bước', 'Việc cần làm'], [['1', 'H₀: μ = 40; H₁: μ &gt; 40 (điều nghi ngờ “dài hơn” là H₁)'], ['2', 'σ chưa biết ⇒ T = (x̄ − μ₀)/(s/√n) ~ t(n − 1)'], ['3', 'Tìm miền bác bỏ T &gt; t<sub>α</sub>(n − 1), F = 1 − α = 0.95'], ['4', 'So T với giá trị tới hạn và kết luận bằng lời']]) + tb2, K2, 'Khung bốn bước và số liệu'), False))
    S.append((sl(steps([m(f'\\bar x={fl(t1["xb"],4)},\\ s^2={fl(t1["s2"],4)},\\ s={fl(math.sqrt(t1["s2"]),4)}'), m(f'T=\\tfrac{{{fl(t1["xb"],4)}-40}}{{{fl(math.sqrt(t1["s2"]),4)}/\\sqrt{{{t1["n"]}}}}}={fl(t1["T"],3)}'), f'n = {t1["n"]} ⇒ bậc tự do {t1["df"]} ⇒ bảng A9 <b>cột {t1["df"]}</b>, hàng 0.95: <b>t = {t1["crit"]}</b>.', f'T = {fl(t1["T"],3)} &gt; {t1["crit"]} ⇒ <b>bác bỏ H₀</b>.', '<b>Kết luận:</b> có đủ căn cứ (mức 5%) để kết luận thời gian giao hàng trung bình thực tế lớn hơn 40 phút.']), K2, 'Bước 2–4: T, tới hạn, kết luận'), False))
    assert t1['rej'] and abs(t1['T'] - 2.766) < 1e-3
    S.append((sl(callout('warn', 'Bẫy mẫu trái chiều (V2, đề 2)', '<p>Pin công bố 500 giờ. Kiểm định xem trung bình thực tế <b>lớn hơn</b> 500 giờ, α = 1%, n = 51: 470–480: 6; 480–490: 10; 490–500: 20; 500–510: 10; 510–520: 5.</p>')
                 + steps([f'x̄ = {fl(tpin["xb"],3)} &lt; 500, s² = {fl(tpin["s2"],3)}.', f'T = ({fl(tpin["xb"],3)} − 500)/(s/√51) = <b>{fl(tpin["T"],3)}</b> (âm).', f'Tới hạn A9 cột 50, hàng 0.99: <b>{tpin["crit"]}</b>.', f'T = {fl(tpin["T"],3)} không lớn hơn {tpin["crit"]} ⇒ <b>chưa đủ cơ sở bác bỏ H₀</b>.', 'Mẫu nằm ngược chiều H₁ thì không thể ủng hộ H₁, bất kể độ lớn của |T|.']), K2, 'Khi x̄ nằm ngược chiều đối thiết'), False))
    assert not tpin['rej'] and abs(tpin['T'] + 3.406) < 1e-3
    S.append((sl(callout('info', 'Hai phía (V2, đề 3): sữa bột 400 g, α = 5%, n = 25', '<p>Lớp 390–395: 4; 395–400: 6; 400–405: 9; 405–410: 6; H₁: μ ≠ 400.</p>')
                 + steps([f'x̄ = {fl(tsua["xb"],3)}, s² = {fl(tsua["s2"],3)}, T = <b>{fl(tsua["T"],3)}</b>.', f'Hai phía: F = 1 − α/2 = 0.975; A9 cột 24: <b>t = {tsua["crit"]}</b>; miền bác bỏ |T| &gt; {tsua["crit"]}.', f'|T| = {fl(abs(tsua["T"]),3)} &lt; {tsua["crit"]} ⇒ <b>chưa đủ cơ sở bác bỏ H₀</b>: chưa đủ căn cứ để nói khối lượng khác 400 g.']), K2, 'Kiểm định hai phía'), False))
    tg = v1[1]; assert tg['rej'] and tg['side'] == '<' and tg['n'] == 41
    S.append((sl(callout('info', 'Một phía trái (V2, đề 1): gạo đóng bao 50 kg, α = 5%, n = 41', '<p>Lớp 47–48: 5; 48–49: 9; 49–50: 14; 50–51: 8; 51–52: 5. Nghi ngờ thiếu cân ⇒ H₀: μ = 50, H₁: μ &lt; 50.</p>')
                 + steps([f'x̄ = {fl(tg["xb"],4)}, s² = {fl(tg["s2"],4)}, s = {fl(math.sqrt(tg["s2"]),4)}.', f'T = ({fl(tg["xb"],4)} − 50)/({fl(math.sqrt(tg["s2"]),4)}/√41) = <b>{fl(tg["T"],3)}</b>.', f'A9 cột 40, hàng 0.95: 1.68 ⇒ miền bác bỏ T &lt; <b>−1.68</b> (nhớ dấu âm).', f'{fl(tg["T"],3)} &lt; −1.68 ⇒ <b>bác bỏ H₀</b>: có đủ căn cứ để kết luận trọng lượng trung bình thực tế nhỏ hơn 50 kg.']), K2, 'Kiểm định một phía trái'), False))
    S.append((sl(mistakes(['Dùng F = 0.95 cho hai phía (phải 0.975, vì α/2).', 'Quên dấu âm của miền bác bỏ khi H₁: μ &lt; μ₀.', 'Viết “chấp nhận H₀” thay vì “chưa đủ cơ sở bác bỏ H₀”.', 'Không kết luận bằng lời, hoặc kết luận ngược chiều với H₁.', 'Dùng σ² = s² làm mẫu số của T thay vì s.']) + selfcheck(['Có ghi H₀, H₁ trước khi tính không?', 'Có so T với tới hạn bằng dấu &gt; hoặc &lt; rõ ràng không?', 'Có nhận ra mẫu nằm ngược chiều H₁ chưa?'])
                 + f'<details><summary><b>Bài tương tự</b> (HK1.2 đề 3)</summary><p>Gói thực phẩm công bố 50 g, nghi ngờ lớn hơn; 45–47: 1; 47–49: 3; 49–51: 10; 51–53: 8; 53–55: 3; α = 5%.</p><p><b>Đáp số:</b> n = 25, x̄ = {fl(t3["xb"],2)}, s² = {fl(t3["s2"],2)}, T = {fl(t3["T"],3)}, t(24) = {t3["crit"]}: bác bỏ H₀.</p></details>', K2, 'Tập chữa và bài tương tự'), False))
    # ───── Bài 3
    S.append((divider(4, 4, 'Bài 3: tương quan và hồi quy', ['Chép đề', 'Bảng tổng', 'Hệ số tương quan r', 'Đường hồi quy', 'Dự báo', 'Tập chữa']), True))
    de3 = 'Mối quan hệ giữa quãng đường X (km) từ nhà đến nơi làm việc và thời gian di chuyển Y (phút). X: 2, 4, 6, 8, 10; Y: 12, 19, 18, 29, 34. Tính hệ số tương quan mẫu giữa X và Y.'
    S.append((sl('<pre>' + de3 + '</pre>' + blank(), K3, 'Chép đề (HK1.2, đề 1)'), False))
    xs, ys = r1['x'], r1['y']; mx, my = np.mean(xs), np.mean(ys)
    rows = [[str(a), str(b), f'{a-mx:g}', f'{b-my:g}', f'{(a-mx)*(b-my):g}', f'{(a-mx)**2:g}', f'{(b-my)**2:g}'] for a, b in zip(xs, ys)]
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys)); sxx = sum((a - mx) ** 2 for a in xs); syy = sum((b - my) ** 2 for b in ys)
    rows.append(['Tổng', '', '', '', f'{sxy:g}', f'{sxx:g}', f'{syy:g}'])
    S.append((sl(table(['x', 'y', 'x − x̄', 'y − ȳ', '(x−x̄)(y−ȳ)', '(x−x̄)²', '(y−ȳ)²'], rows) + p_(f'x̄ = {mx:g}, ȳ = {my:g}.'), K3, 'Bước 1: bảng tổng'), False))
    assert abs(sxy / math.sqrt(sxx * syy) - r1['r']) < 1e-12 and abs(r1['r'] - 0.9588) < 1e-4
    S.append((sl(steps([m(f'r=\\tfrac{{S_{{xy}}}}{{\\sqrt{{S_{{xx}}S_{{yy}}}}}}=\\tfrac{{{sxy:g}}}{{\\sqrt{{{sxx:g}\\cdot{syy:g}}}}}={fl(r1["r"],4)}'), '<b>Kết luận:</b> r ≈ ' + fl(r1['r'], 4) + ' gần 1 ⇒ tương quan tuyến tính dương rất mạnh: quãng đường dài hơn thì thời gian di chuyển dài hơn.', 'Kiểm tra: |r| ≤ 1; dấu của r cùng dấu S<sub>xy</sub>.'])
                 + callout('warn', 'Bẫy', '<p>r không phải hệ số góc. Hệ số góc k₁ = S<sub>xy</sub>/S<sub>xx</sub> = ' + fl(sxy / sxx, 2) + '.</p>'), K3, 'Bước 2: hệ số tương quan'), False))
    rg = reg1
    S.append((sl(callout('info', 'Phiên bản hồi quy (V2, đề 1)', '<p>Chi phí quảng cáo x: 2, 5, 8, 11 (triệu); doanh thu y: 16, 27, 42, 60. (a) Tìm đường hồi quy y theo x. (b) Ước lượng doanh thu khi x = 15.</p>')
                 + table(['x', 'y', 'x − x̄', 'y − ȳ', '(x−x̄)(y−ȳ)', '(x−x̄)²'], [[f'{x:g}', f'{y:g}', FE.fd(x - np.mean(rg['x']), 2), FE.fd(y - np.mean(rg['y']), 2), FE.fd((x - np.mean(rg['x'])) * (y - np.mean(rg['y'])), 2), FE.fd((x - np.mean(rg['x'])) ** 2, 2)] for x, y in zip(rg['x'], rg['y'])] + [['Tổng', '', '', '', '220.5', '45']])
                 + steps([f'x̄ = {np.mean(rg["x"]):g}, ȳ = {np.mean(rg["y"]):g}; từ bảng: S<sub>xx</sub> = 45, S<sub>xy</sub> = 220.5.', f'k₁ = 220.5/45 = <b>{fl(rg["k1"],3)}</b>; k₀ = ȳ − k₁x̄ = <b>{fl(rg["k0"],3)}</b>.', f'(a) y = {fl(rg["k0"],3)} + {fl(rg["k1"],3)}x. (b) ŷ(15) = {fl(rg["k0"],3)} + {fl(rg["k1"],3)}·15 = <b>{fl(rg["y0"],2)}</b>.']), K3, 'Đường hồi quy và dự báo'), False))
    assert abs(sum((x - np.mean(rg['x'])) * (y - np.mean(rg['y'])) for x, y in zip(rg['x'], rg['y'])) - 220.5) < 1e-9
    assert abs(rg['k1'] - 4.9) < 1e-9 and abs(rg['y0'] - 77.9) < 1e-9
    S.append((sl(mistakes(['Hoán đổi vai x và y.', 'Làm tròn quá sớm (giữ ít nhất 4 chữ số).', 'Nhầm k₀ (hệ số chặn) với k₁ (hệ số góc).', 'Dự báo bằng cách thay y vào đường hồi quy.']) + selfcheck(['Có bảng Sxx, Syy, Sxy không?', 'r có nằm trong [−1; 1] và cùng dấu Sxy không?'])
                 + f'<details><summary><b>Bài tương tự</b> (HK1.2 đề 4)</summary><p>Kinh nghiệm X (năm): 2, 4, 6, 8, 10; năng suất Y: 15, 20, 25, 30, 38. Tính r.</p><p><b>Đáp số:</b> r = {fl(r4["r"],4)}.</p></details>', K3, 'Tập chữa và bài tương tự'), False))
    S.append((sl(callout('good', 'Chuẩn bị cho kỳ thi', ul(['Làm lại ba bài trên giấy sạch, bấm giờ: 20, 25, 15 phút.', 'Làm các mã đề trong <a href="../de-cuoi-ky-that/index.html">Đề cuối kỳ thật</a> (8 mã thật + 24 mã mới).', 'Luyện tra bảng ở <a href="../../../bang-tra-xstk/de-cuoi-ky/index.html">Học tra bảng: đề cuối kỳ</a>.', 'Ôn lý thuyết: <a href="../m08-khoang-tin-cay/index.html">M8</a>, <a href="../m10-kiem-dinh-ky-vong/index.html">M10</a>, <a href="../m13-tuong-quan-hoi-quy/index.html">M13</a>.'])), 'KẾT THÚC', 'Việc tiếp theo'), False))
    return S

def p_(t): return f'<p>{t}</p>'

def build():
    body = ('<div class="crumbs"><a href="../index.html">Trang chủ</a> › <a href="../kho-de/index.html">Kho đề</a> › Walkthrough cuối kỳ</div><h1>Walkthrough đề cuối kỳ: ba bài tự luận khó, từng bước</h1>'
            '<p class="lead">Deck để chép vào vở, tự làm, đối chiếu từng bước và tập chữa. Bám đúng đề cuối kỳ thật HK1.2 2026–2027 và đề mẫu V2: khoảng tin cậy (Câu 2), kiểm định (Câu 3), tương quan và hồi quy (Câu 4), kèm các dạng trắc nghiệm Câu 1 của cả hai bộ đề và đáp án đầy đủ 8 mã đề.</p>'
            + '<p><a href="#dap-an"><b>↓ Đáp án đầy đủ 8 mã đề</b></a> · tải <a href="dap-an-cuoi-ky.pdf">PDF</a> / <a href="dap-an-cuoi-ky.docx">Word</a></p>'
            + deck([(autotex(h), d) for h, d in slides()], 'd-baimaucuoiky')
            + '<div id="dap-an">' + DA.fragment() + '</div>')
    write('vi/bai-mau-cuoi-ky/index.html', page('Walkthrough đề cuối kỳ', body, 2, 'Deck walkthrough ba bài tự luận cuối kỳ có lời giải từng bước, bẫy và bài tương tự', scripts=['deck.js']))
    print('bai mau cuoi ky ok', len(slides()), 'slide')
