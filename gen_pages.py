# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cfa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)
AR_D='٠١٢٣٤٥٦٧٨٩'
def ad(n): return ''.join(AR_D[int(c)] for c in str(n))
def published(slug): return os.path.exists(os.path.join(ROOT, slug + '.html'))

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>') % (
            href, esc(ar), esc(en), esc(note_ar), esc(note_en))

def gen_index():
    total = sum(len(s['topics']) for p in PARTS for s in p['sections'])
    pub = sum(1 for p in PARTS for s in p['sections'] for t in s['topics'] if published(t[0]))
    body = []
    body.append('<div class="hero-banner"><img src="assets/logo-banner.jpg" alt="إتقان CFA · FMVA — LEARN · PREPARE · EXCEL" width="1672" height="941" style="display:block;width:100%;height:auto"></div>')
    body.append('<h1><span class="ar">إتقان CFA · FMVA — المحلل المالي المعتمد والنمذجة المالية بالعربي</span><span class="en">Itqan CFA · FMVA — the CFA charter and financial modeling, explained properly</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لمواضيع CFA: حالات عملية بالأرقام، أسئلة بإجابات مشروحة، قواعد وملخصات وملف PDF لكل موضوع. المحتوى من تأليفنا ومبني على المهارات التي يغطيها المنهج الرسمي، وليس منقولًا من مواد محمية الحقوق.</span>'
                '<span class="en">Detailed CFA topic coverage: numeric practice cases, questions with explained answers, rules, summaries and a PDF per topic. Original content built on the skills the official curriculum covers; no copyrighted materials reproduced.</span></p>')
    _chips = []
    for _p in PARTS:
        if any(published(t0[0]) for s0 in _p['sections'] for t0 in s0['topics']):
            _ar = 'ابدأ الجزء الأول' if _p['n'] == 1 else ('قسم FMVA — النمذجة المالية والتقييم' if _p['n'] == 4 else 'ابدأ الجزء %s' % ('الثاني' if _p['n'] == 2 else 'الثالث'))
            _en = 'Start Part %d' % _p['n'] if _p['n'] != 4 else 'FMVA section — financial modeling and valuation'
            _chips.append('<a class="chip" href="part%d.html"><span class="ar">%s</span><span class="en">%s</span></a>' % (_p['n'], _ar, _en))
    _chips.append('<a class="chip" href="coverage.html"><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official coverage</span></a>')
    _chips.append('<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٢ أسبوعًا</span><span class="en">12-week study plan</span></a>')
    _chips.append('<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a>')
    body.append('<div class="chips">%s</div>' % ''.join(_chips))
    body.append('<section class="sec"><h2><span class="ar">الأجزاء</span><span class="en">The parts</span></h2><div class="grid">')
    for p in PARTS:
        if not any(published(t0[0]) for s0 in p['sections'] for t0 in s0['topics']):
            continue
        _lbl_ar = 'قسم FMVA' if p['n'] == 4 else 'الجزء %d' % p['n']
        _lbl_en = 'FMVA section' if p['n'] == 4 else 'Part %d' % p['n']
        body.append(card(_lbl_ar, _lbl_en, 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    body.append('</div><p class="fine"><span class="ar">%s موضوعًا مشروحًا حتى الآن، كل موضوع بصفحة كاملة وملف PDF.</span><span class="en">%d topics explained so far, each with a full page and a PDF.</span></p></section>' % (ad(pub), pub))
    _fmva = [t for p in PARTS if p['n'] == 4 for s in p['sections'] for t in s['topics'] if published(t[0])]
    if _fmva:
        body.append('<section class="sec"><h2><span class="ar">مسار FMVA — %s موضوعًا بروابط مباشرة</span><span class="en">The FMVA path — %d topics, linked directly</span></h2><div class="grid">' % (ad(len(_fmva)), len(_fmva)))
        for _t in _fmva:
            body.append(card(_t[1], _t[2], _t[0] + '.html'))
        body.append('</div><p class="fine"><span class="ar">مسار النمذجة المالية والتقييم (FMVA) مسار مهني من CFI، وليس جزءًا من امتحان CFA ولا يمثل امتحانًا رسميًا من أي جهة. الشرح والأمثلة من تأليفنا.</span><span class="en">The FMVA path is a CFI professional credential, not part of the CFA exam and not an official exam of any body. Explanations and examples are ours.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the answer starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المنهج مشروح ومربوط بالمعيار', 'Every syllabus item explained against the standards'),
        ('التطبيق المهني', 'Professional application', 'كيف تُطبَّق فعليًا داخل المهمة أو الوظيفة', 'How it is applied inside a real engagement'),
        ('حالة عملية موسّعة', 'Practice case', 'سيناريو كامل بالأرقام والقرارات', 'A full scenario with numbers and decisions'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الدارسون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد بإجابات مشروحة', 'Multiple choice with explained answers'),
        ('ملخص وقواعد وPDF', 'Summary, rules, PDF', 'ملخص الفصل وقواعده وملف تحميل', 'Chapter summary, rules and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>ثلاثة مستويات متتابعة: الأول والثاني أسئلة اختيار من متعدد، والثالث يجمع أسئلة مقالية ومجموعات أسئلة.</li>'
                '<li>الاختبارات على الحاسب في مراكز معتمدة، وتُحجز من خلال معهد CFA.</li>'
                '<li>لكل مستوى رسوم تسجيل تختلف بحسب نافذة التسجيل، وتُعتمد من صفحة الرسوم الرسمية للمعهد.</li>'
                '<li>قسم FMVA في هذا الموقع يقيس مهارات النمذجة والتقييم العملية، ولا يمثل امتحانًا رسميًا من أي جهة.</li></ul></div>'
                '<div class="en"><ul><li>Three sequential levels: Levels I and II are multiple choice, Level III combines constructed response and item sets.</li>'
                '<li>Exams are computer-based at test centres and booked through CFA Institute.</li>'
                '<li>Registration fees differ by registration window; always confirm them on CFA Institute official fees page.</li>'
                '<li>The FMVA section covers practical modeling and valuation skills and is not an official exam of any body.</li></ul></div>'
                '<p class="fine"><span class="ar">المصدر: صفحات معهد CFA الرسمية لبنية الامتحان والتسجيل. راجع المعهد للأرقام والمواعيد السارية.</span>'
                '<span class="en">Source: CFA Institute official exam-structure and registration pages. Check the Institute for current numbers and dates.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">منهجية المحتوى</span><span class="en">How the content is written</span></h2>'
                '<div class="ar"><p>كل موضوع مكتوب من الصفر: الشرح والحالات والأسئلة من تأليفنا، مبنية على المهارات التي يغطيها منهج CFA ومهارات النمذجة والتقييم، وعلى المعرفة المهنية المتعارف عليها. لا ننسخ نصوصًا من مواد CFA Institute أو CFI أو أي كتاب محمي، ولا نعيد نشر أسئلة امتحانات سابقة.</p></div>'
                '<div class="en"><p>Every topic is written from scratch: explanations, cases and questions are ours, built on the skills the CFA curriculum and the modeling and valuation syllabus cover, plus standard professional knowledge. We do not reproduce text from CFA Institute, CFI or any copyrighted book, and we do not republish past exam questions.</p></div></section>')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(
        B.page('إتقان CFA · FMVA — المحلل المالي المعتمد والنمذجة المالية بالعربي', 'شرح مفصّل لكل مواضيع CFA في الأجزاء الثلاثة: حالات عملية، أسئلة مشروحة، قواعد وملخصات وPDF. Free CFA study site.', SITE + '/', ''.join(body)))
    print('index.html')

def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">الجزء %d</span><span class="en">Part %d</span></div>' % (p['n'], p['n']))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[1]), esc(p['en'].split(': ',1)[1])))
    body.append('<p class="sub"><span class="ar">أقسام الجزء بنسبها الرسمية، وكل موضوع بصفحة كاملة فيها شجرة الفهم وأقسام الشرح وأسئلة وPDF.</span><span class="en">The part’s sections with their official weights, each topic on its own page with the understanding tree, the seven sections, questions and a PDF.</span></p>')
    if os.path.exists(os.path.join(ROOT, 'pdfs', 'cia-part%d.pdf' % p['n'])):
        body.append('<p><a class="chip" href="pdfs/cia-part%d.pdf" target="_blank" rel="noopener"><span class="ar">تحميل الجزء كاملًا PDF</span><span class="en">Download the whole part as one PDF</span></a></p>' % p['n'])
    for s in p['sections']:
        _pct = s.get('pct') or ''
        _suffix_ar = (' — ' + _pct + '%') if _pct and _pct != '—' else ''
        body.append('<section class="sec"><h2><span class="ar">%s. %s%s</span><span class="en">%s. %s%s</span></h2>' % (s['k'], esc(s['ar']), _suffix_ar, s['k'], esc(s['en']), _suffix_ar))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                continue
        if rows:
            body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
        else:
            body.append('<p class="fine"><span class="ar">شرح مواضيع هذا القسم قيد التأليف وسيُضاف إلى هذه الصفحة عند اكتماله.</span><span class="en">The explanations for this section are being written and will be added to this page when complete.</span></p></section>')
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان CFA · FMVA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

def gen_plan():
    weeks = [('١', 'الأخلاقيات والمعايير (١٥–٢٠٪)', 'Ethics (15-20%)', 'المدونة والمعايير السبعة: المهنية، نزاهة أسواق المال، الواجبات تجاه العملاء، الواجبات تجاه أصحاب العمل، التحليل والتوصيات، تعارض المصالح، مسؤوليات العضو'), ('٢', 'الأخلاقيات + الأدوات الكمية (١١–١٤٪)', 'Ethics + Quant (11-14%)', 'تطبيق المعايير على حالات عملية، ثم العوائد وأنواعها وقياس أداء المؤشرات'), ('٣', 'الأدوات الكمية', 'Quantitative methods', 'القيمة الزمنية للنقود، الخصائص الإحصائية للعوائد، التقدير واختبار الفروض'), ('٤', 'الأدوات الكمية', 'Quantitative methods', 'عائد ومخاطر المحفظة، المحاكاة، الانحدار الخطي البسيط، مقدمة في علم بيانات التمويل'), ('٥', 'الاقتصاد (٦–٩٪)', 'Economics (6-9%)', 'المنشأة وهياكل السوق، الدورات الاقتصادية، السياسة المالية'), ('٦', 'الاقتصاد', 'Economics', 'السياسة النقدية، أسعار الصرف وتدفقات رأس المال، التجارة الدولية، الجيوسياسة'), ('٧', 'تحليل القوائم المالية (١١–١٤٪)', 'FSA (11-14%)', 'مقدمة التحليل، قائمة الدخل، الميزانية'), ('٨', 'تحليل القوائم المالية', 'FSA', 'قائمة التدفقات النقدية، المخزون، الأصول طويلة الأجل'), ('٩', 'تحليل القوائم المالية', 'FSA', 'الالتزامات، الضرائب، معاشات الموظفين، جودة الأرباح والتقارير المالية'), ('١٠', 'الشركات (٦–٩٪) والأسهم (١١–١٤٪)', 'Corporate issuers and Equity (6-9%, 11-14%)', 'حوكمة الشركات، ميزانية رأس المال، تكلفة رأس المال، رأس المال العامل، ثم الأسهم وأدواتها وتقييمها'), ('١١', 'الدخل الثابت (١١–١٤٪) والمشتقات (٥–٨٪)', 'Fixed income and Derivatives (11-14%, 5-8%)', 'تسعير السندات، العائد، مخاطر أسعار الفائدة، ثم المشتقات وأسواقها وتسعيرها'), ('١٢', 'البدائل (٧–١٠٪) والمحافظ (٨–١٢٪) + مراجعة', 'Alternatives and Portfolio (7-10%, 8-12%) + review', 'البدائل، إدارة المحافظ والتخطيط، ثم امتحان كامل بالوقت')]
    tr = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], w[3], '<a href="part1.html">الجزء الأول</a>') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٢ أسبوعًا للمستوى الأول</span><span class="en">A 12-week Level I study plan</span></h1>',
            '<p class="sub"><span class="ar">الخطة مبنية على أوزان الأقسام الرسمية للمستوى الأول، وبتبدأ بالأخلاقيات لأنها أكبر وزنًا وتُسأل في كل جلسة، وتنتهي بامتحان كامل بالوقت. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">The plan follows the official Level I section weights: it starts with ethics, the heaviest section and the one tested in every session, and ends with a full timed mock. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">القسم والوزن</span><span class="en">Section and weight</span></th><th><span class="ar">ما تدرسه</span><span class="en">What you cover</span></th><th><span class="ar">الصفحة</span><span class="en">Page</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % tr,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>المستوى الأول كله اختيار من متعدد: ١٨٠ سؤالًا في ٢٧٠ دقيقة، أي ٩٠ ثانية للسؤال. تدرّب على هذا الإيقاع من الأسبوع الثالث.</li>'
            '<li>الأوزان أعلاه نسب رسمية معلنة، والدرجة النهائية تُحسب على أساسها، فلا تترك قسمًا كاملًا.</li>'
            '<li>في الأسبوع الثاني عشر حل امتحانًا كاملًا بالوقت، ثم راجع الأخطاء قبل أي شيء آخر.</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answers.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>Level I is all multiple choice: 180 questions in 270 minutes, about 90 seconds each. Practise that pace from week three.</li>'
            '<li>The weights above are the published official ranges and the score follows them, so leave no section out.</li>'
            '<li>In week twelve sit a full timed mock, then review the mistakes before anything else.</li></ul></div>'
            '<p class="fine"><span class="ar">الأوزان من صفحة المعهد الرسمية: <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/cbok" target="_blank" rel="noopener">CFA Institute — candidate resources</a>.</span>'
            '<span class="en">Weights from the Institute\'s official page: <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/cbok" target="_blank" rel="noopener">CFA Institute candidate resources</a>.</span></p></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة CFA — ١٢ أسبوعًا', 'A 12-week CFA Level I study plan, week by week, following the official section weights.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

def gen_exams():
    body = ['<h1><span class="ar">بنية امتحان CFA والاستعداد له</span><span class="en">The CFA exam: structure and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">ما يقيسه الامتحان في كل مستوى، وكيف توزّع وقتك، وكيف تتعامل مع الأسئلة السيناريوية.</span><span class="en">What each level measures, how to budget time, and how to handle scenario questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الشكل الرسمي لكل مستوى</span><span class="en">The official format by level</span></h2><div class="tw"><table><thead><tr><th><span class="ar">المستوى</span><span class="en">Level</span></th><th><span class="ar">الشكل</span><span class="en">Format</span></th><th><span class="ar">الوقت</span><span class="en">Time</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">الأول</span><span class="en">Level I</span></td><td><span class="ar">١٨٠ سؤال اختيار من متعدد في جلستين</span><span class="en">180 multiple-choice questions in two sessions</span></td><td><span class="ar">٢٧٠ دقيقة (١٣٥ + ١٣٥)</span><span class="en">270 minutes (135 + 135)</span></td></tr>'
            '<tr><td><span class="ar">الثاني</span><span class="en">Level II</span></td><td><span class="ar">٢٢ مجموعة بنود (Item Sets) تحمل ٨٨ سؤال اختيار من متعدد</span><span class="en">22 item sets carrying 88 multiple-choice questions</span></td><td><span class="ar">٤ ساعات و٢٤ دقيقة</span><span class="en">4 hours 24 minutes</span></td></tr>'
            '<tr><td><span class="ar">الثالث</span><span class="en">Level III</span></td><td><span class="ar">مجموعات بنود وأسئلة مقالية (Constructed Response)</span><span class="en">Item sets combined with constructed-response questions</span></td><td><span class="ar">٤ ساعات و٢٤ دقيقة</span><span class="en">4 hours 24 minutes</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">الشكل الرسمي من صفحات المعهد، ولا توجد درجة نجاح ثابتة معلنة: المعهد يحدد حد النجاح لكل دورة، والنتيجة لا تُحسب من عدد الإجابات الصحيحة فقط. راجع صفحات المعهد للأرقام والمواعيد السارية.</span>'
            '<span class="en">Format from the Institute pages. No fixed pass mark is published: CFA Institute sets the minimum passing score for each exam, and results are not a raw correct-answer count. Check the Institute pages for current figures and dates.</span>'
            '<span class="en"><a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-i-exam" target="_blank" rel="noopener">Level I</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-ii-exam" target="_blank" rel="noopener">Level II</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-iii-exam" target="_blank" rel="noopener">Level III</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/dates-fees" target="_blank" rel="noopener">dates and fees</a></span></p></section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>المستوى الأول: ١٨٠ سؤالًا في ٢٧٠ دقيقة = ٩٠ ثانية للسؤال.</li>'
            '<li>المستوى الثاني: ٨٨ سؤالًا في ٢٦٤ دقيقة = ٣ دقائق للسؤال، والسؤال يأتي داخل مجموعة بنود تُقرأ كاملة.</li>'
            '<li>المستوى الثالث: وزّع ٢٦٤ دقيقة على مجموعات البنود والأسئلة المقالية، وابدأ بالمقالية لأنها تحتاج كتابة.</li>'
            '<li>أي سؤال ياخد أكثر من ضعف وقته المعتاد يُعلَّم ويُرجع له في الآخر، ولا تترك سؤالًا فارغًا.</li>'
            '<li>الأسئلة السيناريوية تُقرأ من الآخر: المطلوب أولًا، ثم الشرط الاستثنائي (أي عبارة فيها «الأفضل» أو «الأولى» أو «ما عدا»).</li></ul></div>'
            '<div class="en"><ul><li>Level I: 180 questions in 270 minutes is 90 seconds each.</li>'
            '<li>Level II: 88 questions in 264 minutes is three minutes each, and the question sits inside an item set you read as a whole.</li>'
            '<li>Level III: split 264 minutes across the item sets and the constructed-response questions, and start with the written ones because they need writing time.</li>'
            '<li>Flag anything that runs past twice its budget and return to it; never leave a blank.</li>'
            '<li>For scenario questions read the requirement first, then the qualifier (“best”, “first”, “except”).</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">الامتحانات الكاملة</span><span class="en">Full mock exams</span></h2><p><span class="ar">بنك الأسئلة الكامل والامتحانات المحاكية تُبنى من المواضيع المنشورة فعلًا وتنزل على دفعات، حتى لا يُسأل الدارس في موضوع لم يُكتب بعد.</span><span class="en">The full question bank and the mock exams are built only from topics already published and arrive in batches, so nobody is tested on a topic that is not written yet.</span></p></section>']
    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('بنية امتحان CFA — إتقان CFA · FMVA', 'CFA exam structure by level, with time budgeting and question strategy.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')
def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M32 12l14 6v12c0 10-6 18-14 22-8-4-14-12-14-22V18z" fill="#14b8a6"/>'
            '<path d="M25 33l5 5 10-11" fill="none" stroke="#f6b73c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cfa.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/'] + ['/part%d.html' % p['n'] for p in PARTS if any(published(t0[0]) for s0 in p['sections'] for t0 in s0['topics'])] + ['/coverage.html', '/plan.html', '/exams.html']
    for p in PARTS:
        for s in p['sections']:
            for t in s['topics']:
                if published(t[0]): urls.append('/%s.html' % t[0])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' % (SITE, u, '1.0' if u == '/' else '0.8'))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    b404 = ['<h1><span class="ar">الصفحة غير موجودة</span><span class="en">Page not found</span></h1>',
            '<p><a href="index.html"><span class="ar">ارجع للصفحة الرئيسية</span><span class="en">Back to the home page</span></a></p>']
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        B.page('404 — إتقان CFA · FMVA', 'Page not found', SITE + '/', ''.join(b404)))
    print('misc ok')

if __name__ == '__main__':
    gen_index()
    for p in PARTS:
        if any(published(t0[0]) for s0 in p['sections'] for t0 in s0['topics']):
            gen_part(p)
        else:
            f = os.path.join(ROOT, 'part%d.html' % p['n'])
            if os.path.exists(f): os.remove(f); print('part%d.html hidden (no published topics)' % p['n'])
    gen_plan(); gen_exams(); gen_misc()
