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
out_docx_docs = os.path.join(base_dir, "docs/Курсовая_работа_Игра_Жизнь.docx")
out_docx_root = os.path.join(base_dir, "Курсовая_работа_Игра_Жизнь.docx")

def build_document(toc_pages=None):
    doc = Document()
    
    # Поля по ГОСТ: верхнее – 2,0 см, нижнее – 2,0 см, левое – 3,0 см, правое – 1,0 см
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(1.0)
        section.different_first_page_header_footer = True
        
        # Нижний колонтитул: номер страницы по центру арабскими цифрами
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
        para.paragraph_format.widow_control = True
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
        para.paragraph_format.keep_with_next = True
        run = para.add_run(text.upper())
        run.font.name = 'Times New Roman'
        run.font.size = Pt(16)
        run.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return para

    def h2(text):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        para.paragraph_format.space_before = Pt(8)
        para.paragraph_format.space_after = Pt(6)
        para.paragraph_format.first_line_indent = Cm(1.25)
        para.paragraph_format.keep_with_next = True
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
            p_img.paragraph_format.space_after = Pt(3)
            p_img.paragraph_format.keep_with_next = True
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
        para.paragraph_format.first_line_indent = Cm(0)
        para.paragraph_format.space_before = Pt(2)
        para.paragraph_format.space_after = Pt(2)
        para.paragraph_format.line_spacing = 1.0
        run = para.add_run(code_str)
        run.font.name = 'Consolas'
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(20, 20, 20)

    def formula(formula_str, num_str, explication=None):
        table = doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = table._tbl.tblPr
        borders = parse_xml(r'<w:tblBorders %s><w:top w:val="none"/><w:bottom w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>' % nsdecls('w'))
        tblPr.append(borders)
        
        row = table.rows[0]
        row._tr.get_or_add_trPr().append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))
        
        c0 = row.cells[0]
        c0.width = Cm(15.2)
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.line_spacing = 1.0
        p0.paragraph_format.space_before = Pt(4)
        p0.paragraph_format.space_after = Pt(4)
        p0.paragraph_format.first_line_indent = Cm(0)
        r0 = p0.add_run(formula_str)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(13)
        r0.italic = True
        
        c1 = row.cells[1]
        c1.width = Cm(1.8)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.line_spacing = 1.0
        p1.paragraph_format.space_before = Pt(4)
        p1.paragraph_format.space_after = Pt(4)
        p1.paragraph_format.first_line_indent = Cm(0)
        r1 = p1.add_run(f"({num_str})")
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(13)
        
        if explication:
            p_exp = doc.add_paragraph()
            p_exp.paragraph_format.line_spacing = 1.0
            p_exp.paragraph_format.space_before = Pt(2)
            p_exp.paragraph_format.space_after = Pt(4)
            p_exp.paragraph_format.first_line_indent = Cm(1.25)
            r_where = p_exp.add_run("где ")
            r_where.font.name = 'Times New Roman'
            r_where.font.size = Pt(13)
            
            for idx, (sym, desc) in enumerate(explication):
                if idx > 0:
                    p_item = doc.add_paragraph()
                    p_item.paragraph_format.line_spacing = 1.0
                    p_item.paragraph_format.space_before = Pt(1)
                    p_item.paragraph_format.space_after = Pt(2)
                    p_item.paragraph_format.first_line_indent = Cm(2.1)
                else:
                    p_item = p_exp
                    
                r_sym = p_item.add_run(sym)
                r_sym.font.name = 'Times New Roman'
                r_sym.font.size = Pt(13)
                r_sym.italic = True
                
                punct = '.' if idx == len(explication) - 1 else ';'
                r_desc = p_item.add_run(f" – {desc}{punct}")
                r_desc.font.name = 'Times New Roman'
                r_desc.font.size = Pt(13)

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

    print("Building Front Matter...")
    add_front_matter(doc, p, h1, h2, style_table, toc_pages)

    print("Building Chapter 1...")
    add_chapter1(doc, p, h1, h2, fig, code, formula, style_table)

    print("Building Chapter 2...")
    add_chapter2(doc, p, h1, h2, fig, code, formula, style_table)

    print("Building Chapter 3...")
    add_chapter3(doc, p, h1, h2, fig, code, formula, style_table)

    print("Building Chapter 4...")
    add_chapter4(doc, p, h1, h2, fig, code, style_table)

    print("Building Chapter 5 & End...")
    add_chapter5_and_end(doc, p, h1, h2, fig, code, formula, style_table)

    print(f"Saving to {out_docx_docs}...")
    doc.save(out_docx_docs)
    import shutil
    shutil.copyfile(out_docx_docs, out_docx_root)
    print(f"Copied to {out_docx_root}!")
    return out_docx_docs

if __name__ == "__main__":
    build_document()
