from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import glob
d=Document('base.docx')
ST={s.style_id:s for s in d.styles if s.type==1}
for s in d.sections:
    s.page_width=Inches(8.5);s.page_height=Inches(11)
    s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Inches(0.75)
def font(st,size=None,bold=None,color=None):
    rpr=st.element.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts');rpr.insert(0,rf)
    for a in list(rf.attrib): del rf.attrib[a]
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),'Arial')
    if size: st.font.size=Pt(size)
    if bold is not None: st.font.bold=bold
    if color: st.font.color.rgb=RGBColor.from_string(color)
for s in ST.values(): font(s)
for n in ['Normal','BodyText','FirstParagraph','Compact']:
    font(ST[n],11); ST[n].paragraph_format.space_after=Pt(6)
ST['Compact'].paragraph_format.space_after=Pt(2)
font(ST['Title'],14,True,'111111');ST['Title'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
font(ST['Subtitle'],11,False,'5E5B55');ST['Subtitle'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
font(ST['Date'],10,False,'5E5B55');ST['Date'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
for k,sz,c,b,a in [('Heading1',14,'2E75B6',18,6),('Heading2',12,'1F4E78',12,4)]:
    font(ST[k],sz,True,c);pf=ST[k].paragraph_format;pf.space_before=Pt(b);pf.space_after=Pt(a);pf.keep_with_next=True
    # remove italic from pandoc defaults
    ST[k].font.italic=False
font(ST['SourceCode'],9.5)
for p in d.paragraphs:
    if p.style.style_id=='Title':
        for r in p.runs: r.text=r.text.upper()
first=d.paragraphs[0]
lp=first.insert_paragraph_before();lp.alignment=WD_ALIGN_PARAGRAPH.CENTER
logo=glob.glob('/root/.claude/skills/synced/*/estilo-land/assets/land-logo-pizarra.png')[0]
lp.add_run().add_picture(logo,width=Inches(1.1))
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr();sh=OxmlElement('w:shd');sh.set(qn('w:val'),'clear');sh.set(qn('w:color'),'auto');sh.set(qn('w:fill'),hexc);tcPr.append(sh)
for t in d.tables:
    tblPr=t._tbl.tblPr
    b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e);x.set(qn('w:val'),'single');x.set(qn('w:sz'),'4');x.set(qn('w:color'),'888888');b.append(x)
    for tag in ('w:tblBorders','w:tblW'):
        o=tblPr.find(qn(tag))
        if o is not None: tblPr.remove(o)
    w=OxmlElement('w:tblW');w.set(qn('w:w'),'5000');w.set(qn('w:type'),'pct');tblPr.append(w);tblPr.append(b)
    mar=OxmlElement('w:tblCellMar')
    for e,v in (('top','40'),('bottom','40'),('left','80'),('right','80')):
        x=OxmlElement('w:'+e);x.set(qn('w:w'),v);x.set(qn('w:type'),'dxa');mar.append(x)
    tblPr.append(mar)
    for i,row in enumerate(t.rows):
        for c in row.cells:
            if i==0: shade(c,'1F4E78')
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(0)
                for r in p.runs:
                    r.font.size=Pt(9.5)
                    if i==0: r.font.bold=True;r.font.color.rgb=RGBColor(255,255,255)

import math
TOT=10080
for t in d.tables:
    n=len(t.columns)
    L=[0]*n
    for row in t.rows:
        for j,c in enumerate(row.cells[:n]):
            L[j]=max(L[j],len(c.text))
    w=[max(3.0,math.sqrt(max(x,2))) for x in L]
    if t.rows[0].cells[0].text.strip()=='#': w[0]=1.6
    sw=sum(w);W=[int(TOT*x/sw) for x in w]
    tblPr=t._tbl.tblPr
    lay=OxmlElement('w:tblLayout');lay.set(qn('w:type'),'fixed');tblPr.append(lay)
    o=tblPr.find(qn('w:tblW'));o.set(qn('w:w'),str(TOT));o.set(qn('w:type'),'dxa')
    grid=t._tbl.tblGrid
    for j,gc in enumerate(grid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(W[j]))
    for row in t.rows:
        for j,c in enumerate(row.cells[:n]):
            tcPr=c._tc.get_or_add_tcPr();tw=tcPr.find(qn('w:tcW'))
            if tw is None: tw=OxmlElement('w:tcW');tcPr.insert(0,tw)
            tw.set(qn('w:w'),str(W[j]));tw.set(qn('w:type'),'dxa')

# footer page number
sec=d.sections[0];fp=sec.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=fp.add_run('LAND · Web — Documento de traspaso · ');r.font.size=Pt(8);r.font.name='Arial';r.font.color.rgb=RGBColor.from_string('5E5B55')
r2=fp.add_run();r2.font.size=Pt(8);r2.font.name='Arial'
for typ,txt in (('begin',None),(None,'PAGE'),('end',None)):
    if typ:
        e=OxmlElement('w:fldChar');e.set(qn('w:fldCharType'),typ);r2._r.append(e)
    else:
        e=OxmlElement('w:instrText');e.set(qn('xml:space'),'preserve');e.text=txt;r2._r.append(e)
d.save('LAND_Web_Documento_de_traspaso.docx')
