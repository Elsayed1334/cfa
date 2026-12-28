# -*- coding: utf-8 -*-
"""أقسام التغطية للمستوى الثالث ومسار FMVA (منفصلة لتسهيل الصيانة)."""
import os

SRC3 = 'https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-iii-exam/specialized-pathways'
SRCF = 'https://corporatefinanceinstitute.com/certifications/financial-modeling-valuation-analyst-fmva-program/'

L3 = [
 ('cf3-01', 'النواة المشتركة — الأخلاقيات والمعايير المهنية', 'Common core - ethics and professional standards'),
 ('cf3-02', 'النواة المشتركة — بناء المحفظة', 'Common core - portfolio construction'),
 ('cf3-03', 'النواة المشتركة — بناء المحفظة والتنفيذ', 'Common core - portfolio construction and implementation'),
 ('cf3-04', 'النواة المشتركة — إدارة المخاطر', 'Common core - risk management'),
 ('cf3-05', 'النواة المشتركة — قياس الأداء', 'Common core - performance measurement'),
 ('cf3-06', 'مسار الثروة الخاصة', 'The Private Wealth pathway'),
 ('cf3-07', 'النواة المشتركة — المستثمرون المؤسسيون', 'Common core - institutional investors'),
 ('cf3-08', 'المهارات العملية والحالات المتكاملة', 'The practical skills module and integrated cases'),
]

GAP = '<b class="gapn"><span class="ar">بلا موضوع بعد</span><span class="en">No topic yet</span></b>'

def extra(T, AR, ROOT, topics):
    out = []
    # ===== المستوى الثالث =====
    out.append('<section class="sec"><h2><span class="ar">المستوى الثالث — البنية الرسمية ومواضيعنا</span>'
      '<span class="en">Level III - the official structure and our topics</span></h2>'
      '<p class="sub"><span class="ar">المستوى الثالث في معهد CFA مبني على نواة مشتركة تمثل ٦٥–٧٠٪ من وزن الامتحان، '
      'ومسار متخصص يختاره المرشح (إدارة المحافظ، أو الثروة الخاصة، أو الأسواق الخاصة) يمثل ٣٠–٣٥٪، مع وحدة مهارات عملية إلزامية من ١٠ إلى ١٥ ساعة. '
      'الجدول يربط كل موضوع منشور بالعنصر الرسمي الذي يخدمه، لا بعنوان قراءة رسمية، لأن مخطط المستوى الثالث يُبنى بحسب المسار المختار.</span>'
      '<span class="en">CFA Level III is built on a common core carrying 65-70% of the exam weight, a chosen specialized pathway '
      '(Portfolio Management, Private Wealth or Private Markets) carrying 30-35%, and a mandatory 10-15 hour practical skills module. '
      'The table maps each published topic to the official element it serves rather than to a named official reading, '
      'because the Level III outline is built per chosen pathway.</span></p>'
      '<div class="tw"><table class="covtable"><thead><tr><th><span class="ar">العنصر الرسمي</span><span class="en">Official element</span></th>'
      '<th><span class="ar">موضوعنا</span><span class="en">Our topic</span></th></tr></thead><tbody>')
    ok = 0
    for slug, ear, een in L3:
        tar, ten = T.get(slug, ('', ''))
        if os.path.exists(os.path.join(ROOT, slug + '.html')):
            cell = '<a href="%s.html">%s<br><span class="en">%s</span></a>' % (slug, tar, ten)
            ok += 1
        else:
            cell = GAP
        out.append('<tr><td>%s<br><span class="en">%s</span></td><td>%s</td></tr>' % (ear, een, cell))
    out.append('</tbody></table></div>')
    out.append('<p class="fine"><span class="ar">عناصر البنية الرسمية التي لها موضوع منشور: %s من ٨. ومسارا الثروة الخاصة والأسواق الخاصة '
      'يُغطيان في موضوع الثروة الخاصة وفي مواضيع التقييم، ولا ندّعي تغطية كل قراءة فيهما.</span>'
      '<span class="en">Official structure elements with a published topic: %s of 8. The Private Wealth and Private Markets pathways are covered '
      'through the private wealth topic and the valuation topics; we make no claim of covering every reading in them.</span></p></section>'
      % (AR(ok), AR(ok)))

    # ===== مسار FMVA =====
    out.append('<section class="sec"><h2><span class="ar">مسار FMVA — وحداتنا ومواضيعنا</span>'
      '<span class="en">The FMVA path - our modules and topics</span></h2>'
      '<p class="sub"><span class="ar">برنامج FMVA من CFI مكوَّن من ٤٦ دورة، منها ١٨ دورة إلزامية، كما هو معلن على صفحته الرسمية. '
      'قسم FMVA في موقعنا ليس نسخة من دورات CFI ولا يعيد نشر موادها: هو مواضيع من تأليفنا تغطي المهارات التي يقوم عليها المسار، '
      'موزعة على ست وحدات، ولكل موضوع صفحة كاملة وأسئلة وPDF.</span>'
      '<span class="en">CFI\'s FMVA program is 46 courses, 18 of them required, as its official page states. '
      'Our FMVA section is not a copy of CFI\'s courses and republishes none of their material: it is original topics covering '
      'the skills the path is built on, in six modules, each topic with a full page, questions and a PDF.</span></p>'
      '<div class="tw"><table class="covtable"><thead><tr><th><span class="ar">الوحدة</span><span class="en">Module</span></th>'
      '<th><span class="ar">المواضيع المنشورة</span><span class="en">Published topics</span></th>'
      '<th><span class="ar">العدد</span><span class="en">Count</span></th></tr></thead><tbody>')
    fm = 0
    fmt = 0
    for p in topics.PARTS:
        if p['n'] != 4:
            continue
        for sec in p['sections']:
            links = []
            n_ok = 0
            for t in sec['topics']:
                slug = t[0]
                if os.path.exists(os.path.join(ROOT, slug + '.html')):
                    links.append('<a href="%s.html">%s</a>' % (slug, t[1]))
                    n_ok += 1
                    fm += 1
                else:
                    links.append('<b class="gapn">%s</b>' % t[1])
                fmt += 1
            out.append('<tr><td>%s<br><span class="en">%s</span></td><td>%s</td><td>%s / %s</td></tr>'
                       % (sec['ar'], sec['en'], ' · '.join(links), AR(n_ok), AR(len(sec['topics']))))
    out.append('</tbody></table></div>')
    out.append('<p class="fine"><span class="ar">مواضيع مسار FMVA المنشورة: %s من %s في ست وحدات. والمسار في CFI يتطلب اجتياز دوراته '
      'واختباراته، ولا ندّعي أن مواضيعنا بديل عنها ولا أننا نمنح شهادة FMVA.</span>'
      '<span class="en">Published FMVA topics: %s of %s across six modules. CFI\'s path requires passing its own courses and assessments; '
      'our topics are not a substitute and we do not award the FMVA certificate.</span></p>'
      '<p class="fine"><span class="ar">المصادر: بنية المستوى الثالث ومساراته من <a href="%s" target="_blank" rel="noopener">صفحة المسارات المتخصصة</a>، '
      'ومعلومات برنامج FMVA من <a href="%s" target="_blank" rel="noopener">صفحة البرنامج الرسمية</a>. الأرقام تُقرأ من الصفحتين الرسميتين.</span>'
      '<span class="en">Sources: the Level III structure and pathways from CFA Institute\'s <a href="%s" target="_blank" rel="noopener">specialized pathways page</a>, '
      'and the FMVA program facts from CFI\'s <a href="%s" target="_blank" rel="noopener">official program page</a>. Figures are read from those two official pages.</span></p></section>'
      % (AR(fm), AR(fmt), AR(fm), AR(fmt), SRC3, SRCF, SRC3, SRCF))
    return out
