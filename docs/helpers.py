# -*- coding: utf-8 -*-
"""Word 排版辅助函数：字体、三线表、题注、页码。"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SONG = '宋体'
HEI = '黑体'
KAI = '楷体'
FANGSONG = '仿宋'
LATIN = 'Times New Roman'


def set_font(run, cn=SONG, size=10.5, bold=False, latin=LATIN):
    run.font.name = latin
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    rfonts.set(qn('w:ascii'), latin)
    rfonts.set(qn('w:hAnsi'), latin)
    rfonts.set(qn('w:eastAsia'), cn)


def _style_font(style, cn, size, bold=False):
    style.font.name = LATIN
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    rfonts.set(qn('w:ascii'), LATIN)
    rfonts.set(qn('w:hAnsi'), LATIN)
    rfonts.set(qn('w:eastAsia'), cn)


def new_document():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    for attr in ('top_margin', 'bottom_margin', 'left_margin', 'right_margin'):
        setattr(sec, attr, Cm(2.5))

    normal = doc.styles['Normal']
    _style_font(normal, SONG, 10.5)
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.first_line_indent = Pt(21)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    h1 = doc.styles['Heading 1']
    _style_font(h1, HEI, 12, True)
    h1.paragraph_format.space_before = Pt(12)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.first_line_indent = Pt(0)
    h1.paragraph_format.line_spacing = 1.5
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles['Heading 2']
    _style_font(h2, HEI, 10.5, True)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(3)
    h2.paragraph_format.first_line_indent = Pt(0)
    h2.paragraph_format.line_spacing = 1.5
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles['Heading 3']
    _style_font(h3, HEI, 10.5, True)
    h3.paragraph_format.space_before = Pt(6)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.first_line_indent = Pt(0)
    h3.paragraph_format.line_spacing = 1.5
    h3.paragraph_format.keep_with_next = True
    return doc


def title(doc, text, size=18, cn=HEI, space_before=0, space_after=18):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    set_font(r, cn, size, True)
    return p


def center_text(doc, text, size=12, cn=KAI, after=12, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    r = p.add_run(text)
    set_font(r, cn, size, bold)
    return p


def h1(doc, text):
    return doc.add_heading(text, level=1)


def h2(doc, text):
    return doc.add_heading(text, level=2)


def h3(doc, text):
    return doc.add_heading(text, level=3)


def p(doc, text, indent=True, size=10.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    par = doc.add_paragraph()
    par.alignment = align
    par.paragraph_format.first_line_indent = Pt(21) if indent else Pt(0)
    r = par.add_run(text)
    set_font(r, SONG, size)
    return par


def abstract_block(doc, label, text):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    par.paragraph_format.first_line_indent = Pt(0)
    par.paragraph_format.line_spacing = 1.5
    r1 = par.add_run(label)
    set_font(r1, HEI, 9, True)
    r2 = par.add_run(text)
    set_font(r2, FANGSONG, 9)
    return par


def caption(doc, text, before=4, after=4):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.first_line_indent = Pt(0)
    par.paragraph_format.space_before = Pt(before)
    par.paragraph_format.space_after = Pt(after)
    par.paragraph_format.line_spacing = 1.0
    r = par.add_run(text)
    set_font(r, HEI, 9, False)
    return par


def _set_border(el, edge, sz):
    tcPr = el
    borders = tcPr.find(qn('w:tcBorders'))
    if borders is None:
        borders = OxmlElement('w:tcBorders')
        tcPr.append(borders)
    tag = 'w:' + edge
    node = borders.find(qn(tag))
    if node is None:
        node = OxmlElement(tag)
        borders.append(node)
    node.set(qn('w:val'), 'single')
    node.set(qn('w:sz'), str(sz))
    node.set(qn('w:space'), '0')
    node.set(qn('w:color'), '000000')


def _clear_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn('w:tcBorders'))
    if borders is None:
        borders = OxmlElement('w:tcBorders')
        tcPr.append(borders)
    for edge in ('top', 'left', 'bottom', 'right'):
        node = OxmlElement('w:' + edge)
        node.set(qn('w:val'), 'nil')
        borders.append(node)


def table(doc, headers, rows, cap=None, widths=None, note=None, align=None):
    if cap:
        caption(doc, cap, before=6, after=4)
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    tblPr = t._tbl.tblPr
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tblPr.append(layout)

    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader')
    trPr.append(th)
    cant = OxmlElement('w:cantSplit')
    trPr.append(cant)

    for i, text in enumerate(headers):
        cell = hdr.cells[i]
        _clear_borders(cell)
        _set_border(cell._tc.get_or_add_tcPr(), 'top', 12)
        _set_border(cell._tc.get_or_add_tcPr(), 'bottom', 6)
        par = cell.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.first_line_indent = Pt(0)
        par.paragraph_format.line_spacing = 1.0
        par.paragraph_format.space_before = Pt(2)
        par.paragraph_format.space_after = Pt(2)
        r = par.add_run(str(text))
        set_font(r, SONG, 9, True)

    for row in rows:
        tr = t.add_row()
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        for i, text in enumerate(row):
            cell = tr.cells[i]
            _clear_borders(cell)
            par = cell.paragraphs[0]
            if align and i < len(align):
                par.alignment = {'l': WD_ALIGN_PARAGRAPH.LEFT,
                                 'c': WD_ALIGN_PARAGRAPH.CENTER,
                                 'r': WD_ALIGN_PARAGRAPH.RIGHT}[align[i]]
            else:
                par.alignment = WD_ALIGN_PARAGRAPH.LEFT if i > 0 else WD_ALIGN_PARAGRAPH.CENTER
            par.paragraph_format.first_line_indent = Pt(0)
            par.paragraph_format.line_spacing = 1.0
            par.paragraph_format.space_before = Pt(2)
            par.paragraph_format.space_after = Pt(2)
            r = par.add_run(str(text))
            set_font(r, SONG, 9)

    last = t.rows[-1]
    for cell in last.cells:
        _set_border(cell._tc.get_or_add_tcPr(), 'bottom', 12)

    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)

    if note:
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.LEFT
        par.paragraph_format.first_line_indent = Pt(0)
        par.paragraph_format.line_spacing = 1.0
        par.paragraph_format.space_before = Pt(2)
        r = par.add_run(note)
        set_font(r, SONG, 9)
    return t


def add_toc(doc):
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Pt(0)
    run = par.add_run()
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = 'TOC \\o "1-2" \\h \\z \\u'
    sep = OxmlElement('w:fldChar')
    sep.set(qn('w:fldCharType'), 'separate')
    txt = OxmlElement('w:t')
    txt.text = '右键此处选择“更新域”即可生成目录'
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar)
    run._r.append(instr)
    run._r.append(sep)
    run._r.append(txt)
    run._r.append(end)
    set_font(run, SONG, 10.5)


def page_number_footer(section, start=1):
    footer = section.footer
    footer.is_linked_to_previous = False
    par = footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.first_line_indent = Pt(0)
    run = par.add_run()
    fld1 = OxmlElement('w:fldChar')
    fld1.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = 'PAGE'
    fld2 = OxmlElement('w:fldChar')
    fld2.set(qn('w:fldCharType'), 'end')
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    set_font(run, SONG, 9)
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)
    pgNumType.set(qn('w:start'), str(start))


def new_section(doc):
    return doc.add_section(WD_SECTION.NEW_PAGE)
