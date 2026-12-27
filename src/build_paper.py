from pathlib import Path
from PIL import Image as PILImage
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image, Flowable, KeepTogether
import re
root=Path(__file__).resolve().parents[1]
# Use available fonts; fall back to standard PDF fonts on other machines.
fontdir=Path('/usr/share/fonts/truetype/lato')
if (fontdir/'Lato-Regular.ttf').exists():
 for key,name in [('Body','Lato-Regular.ttf'),('Bold','Lato-Bold.ttf'),('Italic','Lato-Italic.ttf')]: pdfmetrics.registerFont(TTFont(key,str(fontdir/name)))
 pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Italic',boldItalic='Bold')
else:
 pdfmetrics.registerFontFamily('Body',normal='Helvetica',bold='Helvetica-Bold',italic='Helvetica-Oblique',boldItalic='Helvetica-BoldOblique')
 # use base font names instead of unregistered aliases
NAVY=colors.HexColor('#18324a'); TEAL=colors.HexColor('#176b78'); GRAY=colors.HexColor('#52616c'); PALE=colors.HexColor('#edf3f4'); INK=colors.HexColor('#202b33')
bodyfont='Body' if (fontdir/'Lato-Regular.ttf').exists() else 'Helvetica'; boldfont='Bold' if bodyfont=='Body' else 'Helvetica-Bold'
styles={}
def style(name,size,leading,**kw):
 styles[name]=ParagraphStyle(name,fontName=bodyfont,fontSize=size,leading=leading,textColor=INK,**kw)
style('body',11,15,spaceAfter=8)
style('h1',22,26,spaceAfter=13,fontName_=None) if False else None
styles['h1']=ParagraphStyle('h1',fontName=boldfont,fontSize=22,leading=26,textColor=NAVY,spaceAfter=14)
styles['h2']=ParagraphStyle('h2',fontName=boldfont,fontSize=13,leading=16,textColor=TEAL,spaceBefore=5,spaceAfter=7)
style('cell',9.2,11.5)
styles['thead']=ParagraphStyle('thead',fontName=boldfont,fontSize=9.2,leading=11.5,textColor=colors.white)
style('caption',9,12,spaceAfter=8,textColor_=None) if False else None
styles['caption']=ParagraphStyle('caption',fontName=bodyfont,fontSize=9,leading=12,textColor=GRAY,spaceAfter=8)
style('ref',9.5,13,spaceAfter=7)
styles['title']=ParagraphStyle('title',fontName=boldfont,fontSize=39,leading=44,textColor=NAVY,spaceAfter=14)
styles['subtitle']=ParagraphStyle('subtitle',fontName=bodyfont,fontSize=18,leading=24,textColor=TEAL,spaceAfter=15)
styles['meta']=ParagraphStyle('meta',fontName=boldfont,fontSize=10,leading=14,textColor=TEAL,spaceAfter=8)
styles['eq']=ParagraphStyle('eq',fontName=boldfont,fontSize=12,leading=16,textColor=NAVY,alignment=TA_CENTER,spaceAfter=10,spaceBefore=4)
W,H=A4; M=48; CW=W-2*M
story=[]
def para(txt,kind='body'):
 txt=escape(txt); txt=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',txt)
 return Paragraph(txt,styles[kind])
def table(rows):
 n=len(rows[0]); weights={2:[.31,.69],3:[.26,.37,.37],4:[.22,.26,.26,.26],5:[.22,.195,.195,.195,.195]}.get(n,[1/n]*n)
 t=Table([[para(x,'thead' if i==0 else 'cell') for x in r] for i,r in enumerate(rows)],colWidths=[CW*w for w in weights],repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[PALE,colors.white]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,-1),(-1,-1),.5,colors.HexColor('#c6d4da'))]))
 return t
class Diagram(Flowable):
 def __init__(self,items): Flowable.__init__(self); self.items=items; self.width=CW; self.height=64
 def draw(self):
  c=self.canv; n=len(self.items); gap=13; w=(CW-gap*(n-1))/n
  for i,x in enumerate(self.items):
   left=i*(w+gap); c.setFillColor(PALE); c.setStrokeColor(TEAL); c.roundRect(left,6,w,52,5,fill=1,stroke=1)
   p=Paragraph(escape(x),ParagraphStyle('diagram',fontName=boldfont,fontSize=9,leading=11,textColor=NAVY,alignment=TA_CENTER)); _,h=p.wrap(w-10,50); p.drawOn(c,left+5,32-h/2)
   if i<n-1:
    c.setStrokeColor(TEAL); c.setLineWidth(1); c.line(left+w+2,32,left+w+gap-2,32); c.line(left+w+gap-5,35,left+w+gap-2,32); c.line(left+w+gap-5,29,left+w+gap-2,32)
def page(canvas,doc):
 canvas.setTitle('Endpoint Security: EDR, XDR, and the Future of Threat Detection'); canvas.setAuthor('Independent research manuscript')
 if doc.page==1: return
 canvas.setStrokeColor(colors.HexColor('#cad6da')); canvas.line(M,H-34,W-M,H-34); canvas.line(M,35,W-M,35)
 canvas.setFillColor(GRAY); canvas.setFont(bodyfont,8); canvas.drawString(M,H-26,'ENDPOINT SECURITY  /  RESEARCH PAPER'); canvas.drawRightString(W-M,H-26,'DECEMBER 2026')
 canvas.drawString(M,23,'Independent research • Literature review and analytical modeling'); canvas.drawRightString(W-M,23,str(doc.page))
sections=re.split(r'(?m)^# ',(root/'paper/manuscript.md').read_text())[1:]
# Cover and abstract
story.extend([Spacer(1,65),para('INDEPENDENT CYBERSECURITY RESEARCH  /  DECEMBER 2026','meta'),para('Endpoint Security: EDR, XDR, and the Future of Threat Detection','title'),para('A Comparative Study of Detection Capabilities, Behavioral Analysis, Threat Visibility, and Enterprise Security Operations','subtitle'),Spacer(1,16),para('Abstract','h2'),para('Endpoint Detection and Response (EDR) and Extended Detection and Response (XDR) extend conventional endpoint protection by providing queryable telemetry, contextual investigation and coordinated response. This study examines the conditions under which those capabilities translate into enterprise security value. A structured narrative review synthesizes academic provenance research, official risk-management guidance, vendor documentation and independent evaluation methodologies. Deterministic sensitivity analysis evaluates 53 parameter combinations covering threat prevalence, false-positive rates, cross-signal dependence, telemetry volume and analyst workload. Results show that even high sensitivity can produce low alert precision under rare-threat conditions, while correlation is most useful when signals add independent evidence. ESET and Kaspersky illustrate the transition from prevention to investigative platforms without implying comparative product superiority. The paper concludes that EDR and XDR offer defensible architectural advantages, but universal detection-rate improvements are not established by the available evidence. Operational maturity, coverage, privacy, recovery and validated response authority remain decisive. No commercial product was tested.'),para('Keywords','h2'),para('Endpoint protection; EDR; XDR; MDR; behavioral detection; provenance; alert precision; security operations; MITRE ATT&CK; telemetry.','caption'),Spacer(1,8),para('Research status: independent manuscript; not peer reviewed.','meta'),PageBreak()])
# TOC fixed section pages; verify after building
story.append(para('Contents','h1'))
for i,s in enumerate(sections):
 title=s.splitlines()[0]; row=Table([[para(title,'body'),para(str(i+3),'body')]],colWidths=[CW-35,35]); row.setStyle(TableStyle([('BOTTOMPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),1),('VALIGN',(0,0),(-1,-1),'TOP')])); story.append(row)
story.extend([para('References  ·  '+str(len(sections)+3),'h2'),para('Evidence notes: numeric data from published studies are attributed; all original numerical scenarios are theoretical calculations. Figures 1–3 have reproducible CSV inputs.','caption'),PageBreak()])
for s in sections:
 lines=s.splitlines(); story.append(para(lines[0],'h1')); i=1
 while i<len(lines):
  l=lines[i].strip(); i+=1
  if not l: continue
  if l.startswith('## '): story.append(para(l[3:],'h2'))
  elif l.startswith('@table '):
   rows=[l[7:].split('|')]
   while i<len(lines) and lines[i].strip()!='@end': rows.append(lines[i].strip().split('|')); i+=1
   i+=1; story.extend([table(rows),Spacer(1,8)])
  elif l.startswith('@diagram '):
   a=l[9:].split('|'); story.extend([Diagram(a[1:]),para(a[0]+' (conceptual, author analysis).','caption')])
  elif l.startswith('@image '):
   name,caption=l[7:].split('|',1); path=root/'figures'/name; iw,ih=PILImage.open(path).size; img=Image(str(path),width=CW,height=CW*ih/iw); story.extend([img,para(caption,'caption')])
  elif l.startswith('@equation '): story.append(para(l[10:],'eq'))
  else: story.append(para(l))
 story.append(PageBreak())
refs=[line.split('|') for line in (root/'documentation/references.txt').read_text().splitlines() if line]
for start in range(0,len(refs),11):
 if start: story.append(PageBreak())
 story.append(para('References'+(' (continued)' if start else ''),'h1'))
 for num,title,url,note in refs[start:start+11]:
  link=f'<link href="{escape(url)}" color="#176b78">{escape(url)}</link>'
  story.append(Paragraph(f'<b>[{num}]</b> {escape(title)}<br/>{link}<br/><font color="#52616c">{escape(note)}</font>',styles['ref']))
 if start==22: story.append(para('Verification scope: publication landing pages, abstracts and official documentation inspected through web research. Full-text review, licensing clearance for third-party figures and independent replication were not completed.','caption'))
doc=SimpleDocTemplate(str(root/'paper/research_paper.pdf'),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=48,bottomMargin=49,title='Endpoint Security: EDR, XDR, and the Future of Threat Detection')
doc.build(story,onFirstPage=page,onLaterPages=page)
