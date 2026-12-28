# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cfa.itqan-ifrs.com'
def AR(n):
    return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

SRC = 'https://www.cfainstitute.org/sites/default/files/2027levelitopicoutline_online.pdf'
AREAS = ['Ethical and Professional Standards','Quantitative Methods','Economics','Corporate Issuers','Financial Statement Analysis','Equity Investments','Fixed Income','Derivatives','Alternative Investments','Portfolio Management']
AREA_AR = {'Ethical and Professional Standards':'الأخلاقيات والمعايير المهنية','Quantitative Methods':'الأدوات الكمية','Economics':'الاقتصاد','Corporate Issuers':'جهات الإصدار المؤسسية','Financial Statement Analysis':'تحليل القوائم المالية','Equity Investments':'الأسهم','Fixed Income':'الدخل الثابت','Derivatives':'المشتقات','Alternative Investments':'البدائل','Portfolio Management':'إدارة المحافظ'}
MAP = ['cf1-21','cf1-21','cf1-22','cf1-23','cf1-03','cf1-03','cf1-24','cf1-25','cf1-26','cf1-27','cf1-28',
 'cf1-29','cf1-30','cf1-31','cf1-05','cf1-32','cf1-04','cf1-05','cf1-05',
 'cf1-08','cf1-40','cf1-41','cf1-42','cf1-43','cf1-44','cf1-45',
 'cf1-33','cf1-34','cf1-35','cf1-36','cf1-36','cf1-07','cf1-07','cf1-37','cf1-07','cf1-06','cf1-38','cf1-39',
 'cf1-09','cf1-09','cf1-09','cf1-46','cf1-46','cf1-47','cf1-48','cf1-68','cf1-49','cf1-49','cf1-69','cf1-50',
 'cf1-51','cf1-51','cf1-51','cf1-51','cf1-51','cf1-52','cf1-52','cf1-70','cf1-55','cf1-53','cf1-53','cf1-53','cf1-71',
 'cf1-54','cf1-54','cf1-54','cf1-72','cf1-72','cf1-72',
 'cf1-56','cf1-57','cf1-58','cf1-57','cf1-57','cf1-57','cf1-11','cf1-59','cf1-59','cf1-59',
 'cf1-60','cf1-61','cf1-62','cf1-61','cf1-61','cf1-60','cf1-62',
 'cf1-66','cf1-66','cf1-65','cf1-65','cf1-73','cf1-74',
 'cf1-01','cf1-01','cf1-14','cf1-02','cf1-15','cf1-16','cf1-17','cf1-18','cf1-19','cf1-20']

def readings():
    lines=[l.rstrip() for l in open(os.path.join(ROOT,'ref','level1-outline-2027.txt'),encoding='utf-8')]
    out=[]; area=None
    for i,l in enumerate(lines):
        s=l.strip()
        if s in AREAS: area=s; continue
        if not s: continue
        j=i+1
        while j<len(lines) and not lines[j].strip(): j+=1
        nxt=lines[j].strip() if j<len(lines) else ''
        if nxt.startswith('The candidate should be able to'):
            t=s
            if (t[0].islower() or t.startswith('and ')) and i>0:
                k=i-1
                while k>=0 and not lines[k].strip(): k-=1
                t=lines[k].strip()+' '+t
            out.append((area,t))
    return out

# ===== المستوى الثاني =====
SRC2 = 'https://www.cfainstitute.org/sites/default/files/docs/programs/cfa-program/2027-cfa_l2_topic_outline.pdf'
AREAS2 = ['Quantitative Methods','Economics','Financial Statement Analysis','Corporate Issuers','Equity Valuation','Fixed Income','Derivatives','Alternative Investments','Portfolio Management','Ethics']
AREA2_AR = {'Quantitative Methods':'الأدوات الكمية','Economics':'الاقتصاد','Financial Statement Analysis':'تحليل القوائم المالية','Corporate Issuers':'جهات الإصدار المؤسسية','Equity Valuation':'تقييم الأسهم','Fixed Income':'الدخل الثابت','Derivatives':'المشتقات','Alternative Investments':'البدائل','Portfolio Management':'إدارة المحافظ','Ethics':'الأخلاقيات والمعايير المهنية'}
COUNT2 = [7,2,6,4,6,5,2,4,6,9]
MAP2 = ['cf2-01','cf2-02','cf2-03','cf2-04','cf2-05','cf2-06','cf2-07','cf2-08','cf2-09','cf2-10','cf2-11','cf2-12','cf2-13','cf2-14','cf2-15','cf2-16','cf2-17','cf2-18','cf2-19','cf2-20','cf2-21','cf2-22','cf2-23','cf2-24','cf2-25','cf2-26','cf2-27','cf2-28','cf2-29','cf2-30','cf2-31','cf2-32','cf2-33','cf2-34','cf2-35','cf2-36','cf2-37','cf2-38','cf2-39','cf2-40','cf2-41','cf2-42','cf2-43','cf2-44','cf2-45','cf2-46','cf2-47','cf2-48','cf2-49','cf2-50','cf2-51'] + [None]*0

def readings2():
    lines=[l.rstrip() for l in open(os.path.join(ROOT,'ref','level2-outline-2027.txt'),encoding='utf-8')]
    out=[]; prev=None
    for l in lines:
        s=l.strip()
        if not s or s.startswith('©') or s=='LEARNING OUTCOMES': continue
        if s=='The candidate should be able to:':
            if prev: out.append(prev)
            prev=None; continue
        prev=s
    assert len(out)==51, len(out)
    areas=[]
    for a,n in zip(AREAS2,COUNT2): areas += [a]*n
    return list(zip(areas,out))

T={}
for p in topics.PARTS:
    for s in p['sections']:
        for tp in s['topics']: T[tp[0]]=(tp[1],tp[2])
R=readings()
print('readings parsed',len(R),'map',len(MAP))
assert len(R)==len(MAP)
missing=[m for m in set(MAP) if not os.path.exists(os.path.join(ROOT,m+'.html'))]
body=['<h1><span class="ar">تغطية المنهج الرسمي — المستويات الأول والثاني والثالث ومسار FMVA</span><span class="en">Official syllabus coverage - Levels I, II and III and the FMVA path</span></h1>',
 '<p class="sub"><span class="ar">مخطط المستوى الأول الرسمي لمعهد CFA (نسخة ٢٠٢٧) فيه ١٠٢ قراءة موزعة على عشرة مجالات. هذا الجدول يعرض كل قراءة رسمية باسمها الرسمي، ومقابلها الموضوع المنشور الذي يغطيها. كل قراءة لها موضوع مكتوب، وبعض الموضوعات تجمع قراءتين أو ثلاثًا من مجال واحد.</span>'
 '<span class="en">The official CFA Institute Level I topic outline (2027) has 102 readings across ten areas. The table lists every official reading by its official name and the published topic that covers it. Every reading has a written topic; some topics group two or three readings from the same area.</span></p>']
cur=None; total=0
for (area,title),slug in zip(R,MAP):
    if area!=cur:
        if cur is not None: body.append('</tbody></table></div></section>')
        cur=area
        body.append('<section class="sec"><h2><span class="ar">%s</span><span class="en">%s</span></h2><div class="tw"><table class="covtable"><thead><tr><th><span class="ar">القراءة الرسمية</span><span class="en">Official reading</span></th><th><span class="ar">موضوعنا</span><span class="en">Our topic</span></th></tr></thead><tbody>'%(AREA_AR[area],area))
    tar,ten=T[slug]; total+=1
    body.append('<tr><td>%s</td><td><a href="%s.html">%s<br><span class="en">%s</span></a></td></tr>'%(title,slug,tar,ten))
body.append('</tbody></table></div></section>')
_gaps=[t for (a,t),sl in zip(R,MAP) if not os.path.exists(os.path.join(ROOT,sl+'.html'))]
body.append('<p class="fine"><span class="ar">عدد القراءات الرسمية المغطاة: %s من ١٠٢. قراءات رسمية بدون موضوع: %s%s.</span><span class="en">Official readings covered: %s of 102. Official readings without a topic: %s%s.</span></p>'%(AR(total),AR(len(_gaps)),(' (' + '، '.join(_gaps) + ')') if _gaps else '',AR(total),AR(len(_gaps)),(' (' + '; '.join(_gaps) + ')') if _gaps else ''))
R2 = readings2()
body.append('<section class="sec"><h2><span class="ar">المستوى الثاني — ٥١ قراءة رسمية</span><span class="en">Level II - 51 official readings</span></h2>'
 '<p class="sub"><span class="ar">مخطط المستوى الثاني الرسمي (نسخة ٢٠٢٧) فيه ٥١ قراءة في عشرة مجالات. كل قراءة معروضة باسمها الرسمي، وأمامها الموضوع المنشور الذي يغطيها، أو علامة صريحة «بلا موضوع بعد» إن لم يُكتب — فلا تختفي قراءة من الصفحة.</span>'
 '<span class="en">The official Level II outline (2027) has 51 readings across ten areas. Each reading is listed by its official name with the published topic covering it, or an explicit no-topic marker where nothing is written yet, so no reading disappears from the page.</span></p>' + '</section>')
cur2=None; total2=0
for (area,title),slug in zip(R2,MAP2):
    if area!=cur2:
        if cur2 is not None: body.append('</tbody></table></div></section>')
        cur2=area
        body.append('<section class="sec"><h3><span class="ar">%s</span><span class="en">%s</span></h3><div class="tw"><table class="covtable"><thead><tr><th><span class="ar">القراءة الرسمية</span><span class="en">Official reading</span></th><th><span class="ar">موضوعنا</span><span class="en">Our topic</span></th></tr></thead><tbody>'%(AREA2_AR[area],area))
    if slug and os.path.exists(os.path.join(ROOT,slug+'.html')):
        tar,ten=T.get(slug,('',''))
        cell='<a href="%s.html">%s<br><span class="en">%s</span></a>'%(slug,tar,ten); total2+=1
    else:
        cell='<b class="gapn"><span class="ar">بلا موضوع بعد</span><span class="en">No topic yet</span></b>'
    body.append('<tr><td>%s</td><td>%s</td></tr>'%(title,cell))
body.append('</tbody></table></div></section>')
body.append('<p class="fine"><span class="ar">قراءات المستوى الثاني الرسمية المغطاة: %s من ٥١، وبلا موضوع: %s من ٥١.</span><span class="en">Level II official readings covered: %s of 51; with no topic: %s of 51.</span></p>'%(AR(total2),AR(51-total2),AR(total2),AR(51-total2)))

import cov_extra
body += cov_extra.extra(T, AR, ROOT, topics)
body.append('<section class="sec"><h2><span class="ar">المصدر</span><span class="en">Source</span></h2><p class="fine"><span class="ar">معهد CFA — مخطط المستوى الأول ٢٠٢٧: <a href="%s" target="_blank" rel="noopener">Level I topic outline 2027 (PDF)</a>، ومخطط المستوى الثاني ٢٠٢٧: <a href="%s" target="_blank" rel="noopener">Level II topic outline 2027 (PDF)</a>. الأسماء الرسمية للقراءات منقولة كما هي، والشرح والأسئلة من تأليفنا.</span><span class="en">CFA Institute, 2027 Level I and Level II topic outlines: <a href="%s" target="_blank" rel="noopener">official Level I PDF</a> and <a href="%s" target="_blank" rel="noopener">official Level II PDF</a>. Reading names are verbatim from the outlines; explanations and questions are ours.</span></p></section>'%(SRC,SRC2,SRC,SRC2))
open(os.path.join(ROOT,'coverage.html'),'w',encoding='utf-8').write(B.page('تغطية المنهج الرسمي — CFA المستويان الأول والثاني','Official coverage of the 2027 CFA Level I, II and III outlines and the FMVA path: every official reading and the published topic covering it.',SITE+'/coverage.html',''.join(body)))
print('coverage.html rows',total,'missing',missing)
