"""Đáp án đầy đủ 8 mã đề cuối kỳ thật (HK1.2 2026–2027 và V2): một nguồn HTML (trên trang walkthrough) → docx/PDF.
Đề, đáp án, lời giải lấy từ final_exam.py (cùng dữ liệu với trang Đề cuối kỳ thật)."""
import os, re, subprocess, html as _h
import final_exam as FE

def _txt(s):
    """Chữ thường của đề: escape, giữ lại thẻ sub/sup."""
    s = _h.escape(str(s), quote=False)
    s = s.replace('&lt;br&gt;', '<br>')
    s = re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', s)
    for t in ('sub', 'sup', 'b', 'i'):
        s = s.replace(f'&lt;{t}&gt;', f'<{t}>').replace(f'&lt;/{t}&gt;', f'</{t}>')
    return s

def exams():
    names = [f'HK1.2 2026–2027, đề {i}' for i in range(1, 5)] + [f'Đề mẫu V2, đề {i}' for i in range(1, 5)]
    keys = [f'hk{i}' for i in range(1, 5)] + [f'v{i}' for i in range(1, 5)]
    return [(k, n, e['mcq'], e['ess']) for k, n, e in zip(keys, names, FE.build_all()[:8])]

def fragment(wrap=True):
    E = exams(); o = ['<h2>Đáp án đầy đủ 8 mã đề cuối kỳ thật</h2><p>Đáp án tự soạn để ôn tập, không phải đáp án chính thức của trường. Câu 1 mỗi ý 0,5 điểm; Câu 2–4 mỗi câu 2 điểm.</p>']
    o.append('<p><b>Bảng đáp án trắc nghiệm Câu 1</b></p><div style="overflow:auto"><table class="t"><tr><th>Mã đề</th>' + ''.join(f'<th>{k}</th>' for k in range(1, 9)) + '</tr>' +
             ''.join('<tr><td>' + name + '</td>' + ''.join(f'<td>{"ABCD"[q["ans"]]}</td>' for q in mcq) + '</tr>' for _, name, mcq, _e in E) + '</table></div>')
    for key, name, mcq, ess in E:
        body = ['<h3>Câu 1. Trắc nghiệm (4 điểm)</h3>']
        for k, q in enumerate(mcq, 1):
            body.append(f'<p><b>Ý {k}.</b> {_txt(q["stem"])}</p>')
            body.append('<p>' + ' &nbsp; '.join(f'{"ABCD"[j]}. {_txt(x)}' for j, x in enumerate(q['opts'])) + '</p>')
            body.append(f'<p><b>Đáp án {"ABCD"[q["ans"]]}.</b> {_txt(q["expl"])}</p>')
        for e in ess:
            p = FE.ess_payload(e)
            body.append(f'<h3>{p["title"]}</h3><p><i>{_txt(p["text"])}</i></p>{p["sol"]}')
        inner = ''.join(body)
        if wrap: inner = inner.replace('<table', '<div style="overflow:auto"><table').replace('</table>', '</table></div>')
        o.append(f'<details class="dapan" id="da-{key}"><summary><b>{name}</b></summary>{inner}</details>' if wrap else f'<h1>{name}</h1>{inner}')
    return ''.join(o)

def to_docx(path):
    src = '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Đáp án đầy đủ: đề cuối kỳ Lý thuyết XSTK</title></head><body>' + fragment(wrap=False) + '</body></html>'
    subprocess.run(['pandoc', '-f', 'html', '-t', 'docx', '-o', path], input=src.encode(), check=True)
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.oxml.ns import qn
    d = Document(path)
    for s in d.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21); s.left_margin = s.right_margin = Cm(1.8); s.top_margin = s.bottom_margin = Cm(1.5)
    for st_ in d.styles:
        if st_.type != 1: continue
        rf = st_.element.get_or_add_rPr().get_or_add_rFonts()
        for x in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'): rf.attrib.pop(qn(x), None)
        for x in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(x), 'Times New Roman')
        if st_.name in ('Normal', 'Body Text', 'First Paragraph', 'Compact'):
            st_.font.size = Pt(12); st_.paragraph_format.space_before = Pt(2); st_.paragraph_format.space_after = Pt(3)
    for name, sz in (('Title', 16), ('Heading 1', 15), ('Heading 2', 14), ('Heading 3', 13)):
        if name in [s.name for s in d.styles]:
            h = d.styles[name]; h.font.size = Pt(sz); h.font.color.rgb = RGBColor(0x0B, 0x3D, 0x6E)
    for p in d.paragraphs:
        if p.style.name == 'Heading 1': p.paragraph_format.page_break_before = True
    for t in d.tables:
        t.style = d.styles['Table Grid'] if 'Table Grid' in [s.name for s in d.styles] else t.style
        from docx.oxml import OxmlElement
        b = OxmlElement('w:tblBorders')
        for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            x = OxmlElement('w:' + edge); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '888888'); b.append(x)
        t._tbl.tblPr.append(b)
    top = d.tables[0]                       # bảng đáp án trắc nghiệm: cột tên rộng hơn
    top.autofit = False
    for row in top.rows:
        for j, c in enumerate(row.cells): c.width = Cm(5.0 if j == 0 else 1.4)
    for j, g in enumerate(top._tbl.tblGrid.findall(qn('w:gridCol'))): g.set(qn('w:w'), str(int((5.0 if j == 0 else 1.4) * 567)))
    d.core_properties.author = 'for-Vinh'
    d.save(path)

if __name__ == '__main__':
    site = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vi', 'bai-mau-cuoi-ky')
    f = os.path.abspath(os.path.join(site, 'dap-an-cuoi-ky.docx'))
    to_docx(f)
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', os.path.dirname(f), f], check=True, capture_output=True)
    print('ok', f)
