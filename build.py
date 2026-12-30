#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات إتقان CFA · FMVA من ملفات JSON."""
import json, os, html, subprocess, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cfa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)

HEAD = '''<!doctype html>
<html lang="ar" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__URL__">
<meta property="og:title" content="__TITLE__"><meta property="og:description" content="__DESC__"><meta property="og:type" content="article">
<link rel="icon" href="assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/explain.css?v=2">
</head><body>
<header class="top"><div class="nav">
<a class="brand" href="index.html"><img src="assets/logo-square.jpg" alt="إتقان CFA · FMVA"><span class="ar">إتقان CFA · FMVA</span><span class="en">Itqan CFA · FMVA</span></a>
<span class="sp"></span>
__NAVLINKS__
<a class="l" href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>
<a class="l" href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a>
<button class="lang" id="lg" type="button">English</button>
</div></header>
<main>
'''

FOOT = '''</main>
<footer><div class="in">
<p><b><span class="ar">إتقان CFA · FMVA</span><span class="en">Itqan CFA · FMVA</span></b> — <span class="ar">موقع مجاني لدراسة شهادة المحلل المالي المعتمد CFA: شرح، حالات عملية، أسئلة مشروحة، وامتحانات.</span><span class="en">A free CFA study site: explanations, practice cases, explained questions and mock exams.</span></p>
__FOOTLINKS__
<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap"><a href="https://sites.itqan-ifrs.com">كل المواقع</a><a href="https://itqan-ifrs.com">IFRS</a><a href="https://zomala.itqan-ifrs.com">SOCPA</a><a href="https://cia.itqan-ifrs.com">CIA</a><a href="https://cma.itqan-ifrs.com">CMA</a><a href="https://cpa.itqan-ifrs.com">CPA</a><a href="https://cfa.itqan-ifrs.com">CFA</a><a href="https://esaa.itqan-ifrs.com">ESAA</a><a href="https://quiz.itqan-ifrs.com">Quiz</a><a href="https://itqan-ifrs.com">IFRS</a></p>
<p class="fine"><span class="ar">من إعداد <a href="index.html" style="color:inherit;text-decoration:underline">إتقان CFA · FMVA</a> — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على منهج CFA الرسمي الصادر عن CFA Institute، وليس منقولًا من مواد محمية الحقوق.</span><span class="en">Prepared by <a href="index.html" style="color:inherit;text-decoration:underline">Itqan CFA · FMVA</a> — Accountant: Elsayed Ibrahim. Original content built on the official CFA Institute curriculum; no copyrighted materials reproduced.</span></p>
</div></footer>
<script>
(function(){
  var K='cfa-lang';
  function setLang(l){
    document.documentElement.lang=l;
    document.documentElement.dir = l==='ar' ? 'rtl' : 'ltr';
    var b=document.getElementById('lg');
    if(b) b.textContent = l==='ar' ? 'English' : 'العربية';
    try{localStorage.setItem(K,l)}catch(e){}
  }
  var saved='ar'; try{saved=localStorage.getItem(K)||'ar'}catch(e){}
  setLang(saved);
  document.addEventListener('click',function(e){
    if(e.target && e.target.id==='lg'){ setLang(document.documentElement.lang==='ar'?'en':'ar'); }
  });
})();
</script>
</body></html>
'''


PART_META = [(1, 'الجزء الأول', 'Part 1'), (2, 'الجزء الثاني', 'Part 2'),
             (3, 'الجزء الثالث', 'Part 3'), (4, 'FMVA — النمذجة والتقييم', 'FMVA — modeling and valuation')]

def live_parts():
    """الأجزاء التي عندها موضوع منشور واحد على الأقل — الباقي لا يُعرض للزائر."""
    return [n for n, _, _ in PART_META if os.path.exists(os.path.join(ROOT, 'part%d.html' % n))]

def nav_links():
    out = []
    for n, ar, en in PART_META:
        if n in live_parts():
            short_ar = 'FMVA' if n == 4 else ar
            short_en = 'FMVA' if n == 4 else en
            out.append('<a class="l" href="part%d.html"><span class="ar">%s</span><span class="en">%s</span></a>' % (n, short_ar, short_en))
    out.append('<a class="l" href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>')
    out.append('<a class="l" href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a>')
    out.append('<a class="l" href="fpac.html"><span class="ar">FPAC</span><span class="en">FPAC</span></a>')
    return '\n'.join(out)

def foot_links():
    out = ['<a href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a>']
    for n, ar, en in PART_META:
        if n in live_parts():
            out.append('<a href="part%d.html"><span class="ar">%s</span><span class="en">%s</span></a>' % (n, ar, en))
    out.append('<a href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a>')
    out.append('<a href="fpac.html"><span class="ar">FPAC</span><span class="en">FPAC</span></a>')
    out.append('<a href="exams.html"><span class="ar">الامتحان</span><span class="en">Exam</span></a>')
    return '<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap">%s</p>' % ''.join(out)

def page(title, desc, url, body):
    head = (HEAD.replace('__TITLE__', esc(title)).replace('__DESC__', esc(desc))
            .replace('__URL__', url).replace('__NAVLINKS__', nav_links()))
    foot = FOOT.replace('__FOOTLINKS__', foot_links())
    return head + body + foot

STY = ' style="overflow-wrap:anywhere;word-break:break-word"'


def block(b, lang):
    t = b.get('type')
    if t == 'p':
        return '<p%s>%s</p>' % (STY, esc(b['t']))
    if t == 'h':
        return '<h3>%s</h3>' % esc(b['t'])
    if t == 'ul':
        return '<ul%s>%s</ul>' % (STY, ''.join('<li>%s</li>' % esc(x) for x in b['items']))
    if t == 'ol':
        return '<ol%s>%s</ol>' % (STY, ''.join('<li>%s</li>' % esc(x) for x in b['items']))
    if t == 'note':
        return '<div class="note" style="overflow-wrap:anywhere;word-break:break-word">%s</div>' % esc(b['t'])
    if t == 'table':
        head = ''.join('<th>%s</th>' % esc(h) for h in b['head'])
        rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in b['rows'])
        cap = '<div class="muted" style="font-size:13.5px;margin:10px 0 2px;font-weight:700">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '%s<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cap, head, rows)
    if t == 'calc':
        lines = ''.join('<div class="cl"><span>%s</span><b>%s</b></div>' % (esc(a), esc(c)) for a, c in b['lines'])
        cap = '<div style="font-weight:800;margin:0 0 6px">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '<div class="calc">%s%s</div>' % (cap, lines)
    if t == 'tree':
        def node(n):
            if isinstance(n, str):
                return '<li>%s</li>' % esc(n)
            kids = ''.join(node(k) for k in n.get('kids', []))
            return '<li><span class="tn">%s</span>%s</li>' % (esc(n['t']), ('<ul>%s</ul>' % kids) if kids else '')
        return '<ul class="tree">%s</ul>' % ''.join(node(n) for n in b['items'])
    return ''

def read_mark(slug):
    return ('<div class="note" id="rdbar" data-slug="%s" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">'
            '<span id="rdtxt"><span class="ar">حالة الموضوع: غير مقروء</span><span class="en">Topic status: not marked read</span></span>'
            '<button class="chip" id="rdbtn" type="button"><span class="ar">علّم كمقروء</span><span class="en">Mark as read</span></button>'
            '</div>'
            '<script>(function(){var K="cfa-read",S=document.getElementById("rdbar").getAttribute("data-slug");'
            'function m(){try{return JSON.parse(localStorage.getItem(K)||"{}")}catch(e){return {}}}'
            'function st(){var o=m(),b=document.getElementById("rdbtn"),t=document.getElementById("rdtxt"),'
            'ar=t.querySelector(".ar"),en=t.querySelector(".en");'
            'if(o[S]){ar.textContent="حالة الموضوع: مقروء \u2713";en.textContent="Topic status: marked read \u2713";'
            'b.querySelector(".ar").textContent="إلغاء التعليم";b.querySelector(".en").textContent="Unmark";}'
            'else{ar.textContent="حالة الموضوع: غير مقروء";en.textContent="Topic status: not marked read";'
            'b.querySelector(".ar").textContent="علّم كمقروء";b.querySelector(".en").textContent="Mark as read";}}'
            'document.getElementById("rdbtn").onclick=function(){var o=m();if(o[S]){delete o[S]}else{o[S]=Date.now()}'
            'try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}st();};st();})();</script>' % slug)

def render_topic(d):
    out = []
    slug = d['slug']
    ar, en = d['ar'], d['en']
    out.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(d['crumb_ar']), esc(d['crumb_en'])))
    out.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(ar['title']), esc(en['title'])))
    out.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (esc(ar['sub']), esc(en['sub'])))
    nsec = len(d['sections'])
    out.append('<div class="chips">' + ''.join(
        '<a class="chip" href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % ('#s%d' % i if i <= nsec else '#q', esc(a), esc(e))
        for i, (a, e) in enumerate(d['chips'], 1)) +
        '<a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener"><span class="ar">تحميل PDF</span><span class="en">Download PDF</span></a></div>' % slug)
    out.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' %
               (block({'type': 'tree', 'items': ar['tree']}, 'ar'), block({'type': 'tree', 'items': en['tree']}, 'en')))
    for i, sec in enumerate(d['sections'], 1):
        body_ar = ''.join(block(b, 'ar') for b in sec['ar'])
        body_en = ''.join(block(b, 'en') for b in sec['en'])
        out.append('<section class="sec" id="s%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
                   '<div class="ar">%s</div><div class="en">%s</div></section>' %
                   (i, esc(sec['h_ar']), esc(sec['h_en']), body_ar, body_en))
    q_ar = []
    for j, q in enumerate(ar['mcq'], 1):
        opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], esc(o)) for k, o in enumerate(q['opts']))
        q_ar.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div></div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why'])))
    q_en = []
    for j, q in enumerate(en['mcq'], 1):
        opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], esc(o)) for k, o in enumerate(q['opts']))
        q_en.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                    '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                    '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div></div></details>'
                    % (j, esc(q['q']), opts, 'ABCD'[q['a']], esc(q['why'])))
    out.append('<section class="sec" id="q"><h2><span class="ar">أسئلة الفصل</span><span class="en">Chapter questions</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' % (''.join(q_ar), ''.join(q_en)))
    out.append(read_mark(slug))
    out.append('<div class="printfoot"><span class="ar">إتقان CFA · FMVA — من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
               '<span class="en">Itqan CFA · FMVA — prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    return page('%s — إتقان CFA · FMVA' % ar['title'], ar['sub'], '%s/%s.html' % (SITE, slug), ''.join(out))

def build_topic(path):
    d = json.load(open(path, encoding='utf-8'))
    htmlout = render_topic(d)
    out = os.path.join(ROOT, d['slug'] + '.html')
    open(out, 'w', encoding='utf-8').write(htmlout)
    pdf = os.path.join(ROOT, 'pdfs', d['slug'] + '.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--virtual-time-budget=6000', '--print-to-pdf=' + pdf, 'file://' + out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('built', out, os.path.getsize(out), 'pdf', os.path.getsize(pdf) if os.path.exists(pdf) else 0)

if __name__ == '__main__':
    import sys
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'data', '*.json')))
    for f in files:
        build_topic(f)
