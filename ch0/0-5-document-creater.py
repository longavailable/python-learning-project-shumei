from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
import os

# Create document
doc = Document()

# Set default font
style = doc.styles['Normal']
style.font.name = '宋体'
style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.font.size = Pt(12)

# Helper to set paragraph font
def set_paragraph_font(paragraph, font_name='宋体', font_size=12, bold=False):
    for run in paragraph.runs:
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
        run.font.size = Pt(font_size)
        run.font.bold = bold

# Title
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('Python基础')
run.font.name = '黑体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
run.font.size = Pt(18)
run.font.bold = True

# Author
author = doc.add_paragraph()
author.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = author.add_run('南京科技职业学院建筑与艺术设计学院  刘小龙')
run.font.name = '楷体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '楷体')
run.font.size = Pt(12)

# Section 1
sec1_title = doc.add_paragraph()
run = sec1_title.add_run('一、基本情况')
run.font.name = '黑体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
run.font.size = Pt(14)
run.font.bold = True

sec1_content = doc.add_paragraph()
sec1_content.paragraph_format.first_line_indent = Cm(0.74)
sec1_content.paragraph_format.line_spacing = 1.5
run = sec1_content.add_run(
    'Python....'
)
set_paragraph_font(sec1_content, '宋体', 12)

# Photo 1: venue/registration
photo1_note = doc.add_paragraph()
photo1_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = photo1_note.add_run('图1  报告图片测试01')
set_paragraph_font(photo1_note, '宋体', 10)
try:
    doc.add_picture('wechat_images_20260911_160955/011.png', width=Inches(4.5))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
except Exception as e:
    print(f'Error inserting photo 1: {e}')

# Section 2
sec2_title = doc.add_paragraph()
run = sec2_title.add_run('二、学习方式')
run.font.name = '黑体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
run.font.size = Pt(14)
run.font.bold = True

sec2_content1 = doc.add_paragraph()
sec2_content1.paragraph_format.first_line_indent = Cm(0.74)
sec2_content1.paragraph_format.line_spacing = 1.5
run = sec2_content1.add_run(
    '基础为要，练习为主'
)
set_paragraph_font(sec2_content1, '宋体', 12)

# Photo 2: academic report
photo2_note = doc.add_paragraph()
photo2_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = photo2_note.add_run('图2  报告图片测试2')
set_paragraph_font(photo2_note, '宋体', 10)
try:
    doc.add_picture('wechat_images_20260911_160955/012.png', width=Inches(5.0))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
except Exception as e:
    print(f'Error inserting photo 2: {e}')

# Save document
output_path = 'Python学习.docx'
doc.save(output_path)
print(f'Document saved to: {output_path}')
