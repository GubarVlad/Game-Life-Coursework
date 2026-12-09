# -*- coding: utf-8 -*-
import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from section_front import add_front_matter
from section_chap1 import add_chapter1
from section_chap2 import add_chapter2
from section_chap3 import add_chapter3
from section_chap4 import add_chapter4
from section_chap5_concl_sources_app import add_chapter5_and_end

base_dir = "/Users/vladgubar/Documents/01 Projects/GameOfLife/Game Life"
fig_dir = os.path.join(base_dir, "docs/figures")
out_docx = os.path.join(base_dir, "docs/Курсовая_работа_Игра_Жизнь.docx")

print("Initializing DOCX document...")
doc = Document()

# Настройка полей по ГОСТ (верхнее – 2,0 см, нижнее – 2,0 см, левое – 3,0 см, правое – 1,0 см)
for section in doc.sections:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(1.0)
    section.different_first_page_header_footer = True
    
    footer = section.footer
    f_p = footer.paragraphs[0]
    f_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f_run = f_p.add_run()
    f_run.font.name = 'Times New Roman'
    f_run.font.size = Pt(12)
    fld1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instr = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fld2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fld3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    f_run._r.append(fld1)
    f_run._r.append(instr)
    f_run._r.append(fld2)
    f_run._r.append(fld3)

style_normal = doc.styles['Normal']
style_normal.font.name = 'Times New Roman'
style_normal.font.size = Pt(14)
style_normal.font.color.rgb = RGBColor(0, 0, 0)
style_normal.paragraph_format.line_spacing = 1.0
style_normal.paragraph_format.space_after = Pt(0)
style_normal.paragraph_format.space_before = Pt(0)
style_normal.paragraph_format.first_line_indent = Cm(1.25)
style_normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def p(text="", indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, italic=False, size=14, space_after=0, space_before=0):
    para = doc.add_paragraph()
    para.alignment = align
    para.paragraph_format.line_spacing = 1.0
    para.paragraph_format.space_before = Pt(space_before)
    para.paragraph_format.space_after = Pt(space_after)
    para.paragraph_format.first_line_indent = Cm(1.25) if indent else Cm(0)
    if text:
        run = para.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        run.bold = bold
        run.italic = italic
        run.font.color.rgb = RGBColor(0, 0, 0)
    return para

def h1(text):
    para = doc.add_paragraph()
    para.paragraph_format.page_break_before = True
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(12)
    para.paragraph_format.first_line_indent = Cm(0)
    run = para.add_run(text.upper())
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return para

def h2(text):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    para.paragraph_format.space_before = Pt(6)
    para.paragraph_format.space_after = Pt(6)
    para.paragraph_format.first_line_indent = Cm(1.25)
    run = para.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return para

def fig(img_name, caption_text, width=Cm(15.5)):
    img_path = os.path.join(fig_dir, img_name)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.first_line_indent = Cm(0)
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=width)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.first_line_indent = Cm(0)
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(6)
        run_cap = p_cap.add_run(caption_text)
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(14)
        run_cap.font.color.rgb = RGBColor(0, 0, 0)

def code(code_str):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    para.paragraph_format.first_line_indent = Cm(1.25)
    para.paragraph_format.space_before = Pt(3)
    para.paragraph_format.space_after = Pt(3)
    para.paragraph_format.line_spacing = 1.0
    run = para.add_run(code_str)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 30, 30)

def style_table(table, col_widths=None):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        r'<w:tblBorders %s>'
        r'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'</w:tblBorders>' % nsdecls('w')
    )
    tblPr.append(borders)
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))
        for idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            tcMar = parse_xml(r'<w:tcMar %s><w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar>' % nsdecls('w'))
            tcPr.append(tcMar)
            if col_widths and idx < len(col_widths):
                cell.width = col_widths[idx]
            for para in cell.paragraphs:
                para.paragraph_format.line_spacing = 1.0
                para.paragraph_format.space_before = Pt(2)
                para.paragraph_format.space_after = Pt(2)
                para.paragraph_format.first_line_indent = Cm(0)
                for r in para.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(11)

print("Adding Front Matter (Title, Assignment, Abstract, TOC, Intro)...")
add_front_matter(doc, p, h1, h2, style_table)

print("Adding Chapter 1 (Analysis)...")
add_chapter1(doc, p, h1, h2, fig, code, style_table)

print("Adding Chapter 2 (Design & Architecture)...")
add_chapter2(doc, p, h1, h2, fig, code, style_table)

print("Adding Chapter 3 (Algorithms)...")
add_chapter3(doc, p, h1, h2, fig, code, style_table)

print("Adding Chapter 4 (User Manual)...")
add_chapter4(doc, p, h1, h2, fig, code, style_table)

print("Adding Chapter 5, Conclusion, Bibliography, Appendix A...")
add_chapter5_and_end(doc, p, h1, h2, fig, code, style_table)

print(f"Saving document to {out_docx}...")
doc.save(out_docx)
print("SUCCESS: Coursework document fully generated!")
