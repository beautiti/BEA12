import re
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f￾￿]")
def cl(s): return CTRL.sub("", s or "").replace("\t", " ").strip()

def rtl(p):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement('w:bidi'); pPr.append(b)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Arial'; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn('w:cs'), 'Arial')

sec = doc.sections[0]
sec.left_margin = sec.right_margin = Pt(50)

lines = open('00_MAPPING.md', encoding='utf-8').read().split('\n')
i = 0
def inline(par, txt):
    # split on `code` and **bold**
    for part in re.split(r'(`[^`]*`|\*\*[^*]*\*\*)', txt):
        if not part: continue
        if part.startswith('`') and part.endswith('`') and len(part) > 1:
            r = par.add_run(part[1:-1]); r.font.name = 'Consolas'
            r.font.size = Pt(9.5); r.font.color.rgb = RGBColor(0x8B, 0x1A, 0x1A)
            r._element.rPr.rFonts.set(qn('w:cs'), 'Consolas')
        elif part.startswith('**') and part.endswith('**') and len(part) > 3:
            r = par.add_run(part[2:-2]); r.bold = True
        else:
            par.add_run(part)

while i < len(lines):
    ln = lines[i].rstrip()
    s = cl(ln)
    if not s:
        i += 1; continue
    if s.startswith('---'):
        i += 1; continue
    m = re.match(r'^(#{1,4})\s+(.*)$', s)
    if m:
        lvl = len(m.group(1))
        p = doc.add_heading('', level=min(lvl, 4)); rtl(p)
        inline(p, m.group(2))
        for r in p.runs: r.font.color.rgb = RGBColor(0x11, 0x11, 0x11)
        i += 1; continue
    if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s\-:|]+\|$', cl(lines[i+1])):
        hdr = [cl(c) for c in s.strip('|').split('|')]
        rows = []
        j = i + 2
        while j < len(lines) and cl(lines[j]).startswith('|'):
            rows.append([cl(c) for c in cl(lines[j]).strip('|').split('|')]); j += 1
        n = len(hdr)
        t = doc.add_table(rows=1, cols=n); t.style = 'Light Grid Accent 1'
        t.alignment = WD_TABLE_ALIGNMENT.RIGHT
        bidiV = OxmlElement('w:bidiVisual'); t._tbl.tblPr.append(bidiV)
        for k, h in enumerate(hdr):
            c = t.rows[0].cells[k]; c.text = ''
            p = c.paragraphs[0]; rtl(p); inline(p, h)
            for r in p.runs: r.bold = True
        for row in rows:
            cells = t.add_row().cells
            for k in range(n):
                v = row[k] if k < len(row) else ''
                cells[k].text = ''
                p = cells[k].paragraphs[0]; rtl(p); inline(p, v)
        doc.add_paragraph()
        i = j; continue
    if s.startswith('> '):
        p = doc.add_paragraph(); rtl(p)
        p.paragraph_format.right_indent = Pt(18)
        inline(p, s[2:])
        for r in p.runs:
            r.italic = True
            if r.font.color.rgb is None: r.font.color.rgb = RGBColor(0x33, 0x44, 0x66)
        i += 1; continue
    m = re.match(r'^(\s*)[-*]\s+(.*)$', ln)
    if m:
        p = doc.add_paragraph(style='List Bullet'); rtl(p)
        p.paragraph_format.left_indent = Pt(18 + 14 * (len(m.group(1)) // 2))
        inline(p, cl(m.group(2))); i += 1; continue
    if s.startswith('```'):
        j = i + 1; buf = []
        while j < len(lines) and not cl(lines[j]).startswith('```'):
            buf.append(lines[j].rstrip()); j += 1
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run('\n'.join(cl(x) for x in buf))
        r.font.name = 'Consolas'; r.font.size = Pt(9)
        r._element.rPr.rFonts.set(qn('w:cs'), 'Consolas')
        i = j + 1; continue
    p = doc.add_paragraph(); rtl(p); inline(p, s); i += 1

doc.save('מיפוי_פורמלי_המערכת_הדטרמיניסטית.docx')
print('saved')
