# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cfa.itqan-ifrs.com'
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

T={}
for p in topics.PARTS:
    for s in p['sections']:
        for tp in s['topics']: T[tp[0]]=(tp[1],tp[2])
R=readings()
print('readings parsed',len(R),'map',len(MAP))
assert len(R)==len(MAP)
missing=[m for m in set(MAP) if not os.path.exists(os.path.join(ROOT,m+'.html'))]
body=['<h1><span class="ar">تغطية المنهج الرسمي — المستوى الأول</span><span class="en">Official Level I syllabus coverage</span></h1>',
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
body.append('<p class="fine"><span class="ar">عدد القراءات الرسمية المغطاة: %d من ١٠٢. قراءات رسمية بدون موضوع: %d%s.</span><span class="en">Official readings covered: %d of 102. Official readings without a topic: %d%s.</span></p>'%(total,len(_gaps),(' (' + '، '.join(_gaps) + ')') if _gaps else '',total,len(_gaps),(' (' + '; '.join(_gaps) + ')') if _gaps else ''))
body.append('<section class="sec"><h2><span class="ar">المصدر</span><span class="en">Source</span></h2><p class="fine"><span class="ar">معهد CFA — مخطط المستوى الأول ٢٠٢٧: <a href="%s" target="_blank" rel="noopener">CFA Institute Level I topic outline 2027 (PDF)</a>. الأسماء الرسمية للقراءات منقولة كما هي، والشرح والأسئلة من تأليفنا.</span><span class="en">CFA Institute, 2027 Level I topic outline: <a href="%s" target="_blank" rel="noopener">official PDF</a>. Reading names are verbatim from the outline; explanations and questions are ours.</span></p></section>'%(SRC,SRC))
open(os.path.join(ROOT,'coverage.html'),'w',encoding='utf-8').write(B.page('تغطية المنهج الرسمي — CFA المستوى الأول','Official coverage of the 2027 CFA Level I topic outline: every official reading and the published topic covering it.',SITE+'/coverage.html',''.join(body)))
print('coverage.html rows',total,'missing',missing)
