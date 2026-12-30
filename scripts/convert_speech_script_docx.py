#!/usr/bin/env python3
from pathlib import Path
import re
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'reports/huaxia-core-system-汇报演讲脚本.md'
OUT=ROOT/'exports/华夏金融租赁核心系统承接方案-汇报演讲脚本.docx'

def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),color); tcPr.append(shd)

def set_cell_margins(cell,top=120,start=160,bottom=120,end=160):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); tcMar=tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar=OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node=OxmlElement('w:'+m); node.set(qn('w:w'),str(v)); node.set(qn('w:type'),'dxa'); tcMar.append(node)

def set_font(run,name='微软雅黑',size=10.5,bold=False,color=None):
    run.font.name=name; run._element.rPr.rFonts.set(qn('w:eastAsia'),name); run.font.size=Pt(size); run.bold=bold
    if color: run.font.color.rgb=RGBColor(*color)

def add_page_field(p):
    run=p.add_run(); fldChar=OxmlElement('w:fldChar'); fldChar.set(qn('w:fldCharType'),'begin'); instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=' PAGE '; fldEnd=OxmlElement('w:fldChar'); fldEnd.set(qn('w:fldCharType'),'end'); run._r.extend([fldChar,instr,fldEnd])

raw=SRC.read_text(encoding='utf-8')
secs=re.split(r'^## ',raw,flags=re.M)[1:]
doc=Document(); sec=doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7); sec.top_margin=Cm(1.8); sec.bottom_margin=Cm(1.8); sec.left_margin=Cm(2.0); sec.right_margin=Cm(2.0)
styles=doc.styles
for sname in ['Normal','Title','Heading 1']:
    st=styles[sname]; st.font.name='微软雅黑'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'微软雅黑')
styles['Normal'].font.size=Pt(10.5); styles['Normal'].paragraph_format.line_spacing=1.45; styles['Normal'].paragraph_format.space_after=Pt(5)

header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=header.add_run('华夏金融租赁 × 亿信华辰 ｜ 汇报演讲脚本'); set_font(r,size=8.5,color=(112,125,142))
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=footer.add_run('第 '); set_font(r,size=8.5,color=(112,125,142)); add_page_field(footer); r=footer.add_run(' 页'); set_font(r,size=8.5,color=(112,125,142))

p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(5)
r=p.add_run('华夏金融租赁核心系统承接方案'); set_font(r,size=20,bold=True,color=(20,45,78))
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(12)
r=p.add_run('汇报演讲脚本'); set_font(r,size=17,bold=True,color=(0,102,255))

# Intro box
tbl=doc.add_table(rows=1,cols=1); tbl.alignment=1; cell=tbl.cell(0,0); shade(cell,'EAF3FF'); set_cell_margins(cell)
p=cell.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('对应 HTML：huaxia-core-system.html  ·  共 26 页  ·  建议时长 20—25 分钟'); set_font(r,size=10,bold=True,color=(30,92,150))
p=cell.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('每页先讲结论，再展开重点；正文可转为自己的语言，不需要逐字背诵。'); set_font(r,size=9,color=(81,101,125))

for idx,block in enumerate(secs):
    lines=[x.strip() for x in block.splitlines() if x.strip()]
    heading=lines[0]
    h=doc.add_paragraph(); h.style=styles['Heading 1']; h.paragraph_format.page_break_before=(idx>0); h.paragraph_format.space_before=Pt(2); h.paragraph_format.space_after=Pt(10); h.paragraph_format.keep_with_next=True
    r=h.add_run(heading); set_font(r,size=15,bold=True,color=(0,102,255))
    # top rule
    pPr=h._p.get_or_add_pPr(); pbdr=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom'); bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'14'); bottom.set(qn('w:space'),'5'); bottom.set(qn('w:color'),'8DBBFF'); pbdr.append(bottom); pPr.append(pbdr)
    for line in lines[1:]:
        m=re.match(r'\*\*(.+?)：\*\*\s*(.*)',line)
        if not m: continue
        label,text=m.group(1),m.group(2)
        if label=='本页结论':
            t=doc.add_table(rows=1,cols=1); cell=t.cell(0,0); shade(cell,'EAF3FF'); set_cell_margins(cell)
            p=cell.paragraphs[0]; p.paragraph_format.line_spacing=1.35
            r=p.add_run('本页结论  '); set_font(r,size=10,bold=True,color=(0,102,255)); r=p.add_run(text); set_font(r,size=11,bold=True,color=(32,58,90))
        else:
            p=doc.add_paragraph(); p.paragraph_format.left_indent=Cm(.3); p.paragraph_format.line_spacing=1.55 if label=='演讲正文' else 1.35; p.paragraph_format.space_after=Pt(10 if label=='演讲正文' else 4)
            r=p.add_run(label+'  '); set_font(r,size=10 if label=='衔接下一页' else 10.5,bold=True,color=(11,119,167) if label=='衔接下一页' else (0,102,255))
            r=p.add_run(text); set_font(r,size=10 if label=='衔接下一页' else 10.5,bold=False,color=(101,116,138) if label=='衔接下一页' else (42,52,68))
            if label=='衔接下一页': r.italic=True

doc.core_properties.title='华夏金融租赁核心系统承接方案汇报演讲脚本'; doc.core_properties.author='北京亿信华辰软件有限责任公司'; doc.core_properties.subject='2027 年度融资租赁核心业务系统开发与运维承接方案'
doc.save(OUT); print(OUT)
