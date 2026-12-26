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
    body.append('<h1><span class="ar">إتقان CFA · FMVA — المحلل المالي المعتمد والنمذجة المالية بالعربي</span><span class="en">Itqan CFA · FMVA — the CFA charter and financial modeling, explained properly</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لكل موضوع في مستويات CFA الثلاثة وفي قسم FMVA: حالات عملية بالأرقام، أسئلة بإجابات مشروحة، قواعد وملخصات وملف PDF لكل موضوع. المحتوى من تأليفنا ومبني على المهارات التي يغطيها المنهجان، وليس منقولًا من مواد محمية الحقوق.</span>'
                '<span class="en">Detailed coverage of every topic across the three CFA levels and the FMVA section: numeric practice cases, questions with explained answers, rules, summaries and a PDF per topic. Original content built on the skills both syllabi cover; no copyrighted materials reproduced.</span></p>')
    body.append('<div class="chips"><a class="chip" href="part1.html"><span class="ar">ابدأ الجزء الأول</span><span class="en">Start Part 1</span></a>'
                '<a class="chip" href="part2.html"><span class="ar">ابدأ الجزء الثاني</span><span class="en">Start Part 2</span></a>'
                '<a class="chip" href="part3.html"><span class="ar">ابدأ الجزء الثالث</span><span class="en">Start Part 3</span></a>'
                '<a class="chip" href="part4.html"><span class="ar">قسم FMVA — النمذجة المالية والتقييم</span><span class="en">FMVA section — financial modeling and valuation</span></a>'
                '<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">10-week study plan</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الأجزاء الثلاثة</span><span class="en">The three parts</span></h2><div class="grid">')
    for p in PARTS:
        body.append(card('الجزء %d' % p['n'], 'Part %d' % p['n'], 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    body.append('</div><p class="fine"><span class="ar">%s موضوعًا في المنهج · %s منشور حتى الآن، والباقي بيتنزّل على دفعات.</span><span class="en">%d topics in the outline · %d published so far, the rest arriving in batches.</span></p></section>' % (ad(total), ad(pub), total, pub))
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
    body.append('<p class="sub"><span class="ar">أقسام الجزء بنسبها الرسمية، وكل موضوع بصفحة كاملة فيها شجرة الفهم والأقسام السبعة وأسئلة وPDF.</span><span class="en">The part’s sections with their official weights, each topic on its own page with the understanding tree, the seven sections, questions and a PDF.</span></p>')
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
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان CFA · FMVA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

def gen_plan():
    weeks = [
        ('١', 'الجزء ١ · أ', 'طبيعة المراجعة الداخلية والميثاق وخدمات التأكيد', 'c1-01'),
        ('٢', 'الجزء ١ · أ', 'الاستقلالية والموضوعية والخطوط الثلاثة', 'c1-03'),
        ('٣', 'الجزء ١ · ب', 'النزاهة والموضوعية والعناية المهنية والسرية', 'c1-04'),
        ('٤', 'الجزء ١ · ج', 'الحوكمة والثقافة والمخاطر', 'c1-06'),
        ('٥', 'الجزء ١ · ج د', 'الضوابط الداخلية ومخاطر الغش', 'c1-08'),
        ('٦', 'الجزء ٢ · أ', 'أهداف المهمة وتقييم المخاطر وبرنامج العمل', 'c2-01'),
        ('٧', 'الجزء ٢ · ب', 'الأدلة والتحليلات والنتائج وأوراق العمل', 'c2-04'),
        ('٨', 'الجزء ٢ · ج', 'الإشراف والتواصل', 'c2-08'),
        ('٩', 'الجزء ٣ · أ ب ج', 'العمليات والخطة والجودة', 'c3-01'),
        ('١٠', 'الجزء ٣ · د', 'توصيل النتائج والمتابعة + مراجعة نهائية', 'c3-06'),
    ]
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], esc(w[2]), ('<a href="%s.html">صفحة الموضوع</a>' % w[3]) if published(w[3]) else '—') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">A 10-week study plan</span></h1>',
            '<p class="sub"><span class="ar">الجزء الأول يأخذ خمسة أسابيع لأنه الأكبر وزنًا في الأساسيات، والجزءان الثاني والثالث يقرب من أسبوعين لكل منهما. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">Part 1 takes five weeks because it carries the foundations, and Parts 2 and 3 take about two weeks each. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">النطاق</span><span class="en">Scope</span></th><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th><span class="ar">الرابط</span><span class="en">Link</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % rows,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>الامتحان كله اختيار من متعدد: تدرّب على السرعة، ٧٢ ثانية للسؤال في الجزء الأول و٧٢ في الثاني والثالث.</li>'
            '<li>في الأسبوع العاشر حل امتحانًا كاملًا بالوقت لكل جزء تقدم له.</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answers.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>The exam is all multiple choice: practise speed, about 72 seconds per question.</li>'
            '<li>In week 10 sit a full timed mock for each part you are sitting.</li></ul></div></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة CFA — ١٠ أسابيع', 'A 10-week CFA study plan covering the three parts, week by week.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

def gen_exams():
    body = ['<h1><span class="ar">بنية امتحان CFA والاستعداد له</span><span class="en">The CFA exam: structure and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">ما يقيسه الامتحان، وكيف توزّع وقتك، وكيف تتعامل مع الأسئلة السيناريوية.</span><span class="en">What the exam measures, how to budget time, and how to handle scenario questions.</span></p>',
            '''<div class="note"><span class="ar"><b>تنبيه لمن يختبر بالعربية:</b> الاختبار بالعربية ما زال على مخطط ٢٠١٩ حتى ٢٧ ديسمبر ٢٠٢٦ (الجزء الأول Internal Audit Basics، والثاني Internal Audit Practice، والثالث Internal Audit Knowledge Elements)، وينتقل إلى مخطط ٢٠٢٥ المستخدم في هذا الموقع في ٢٨ ديسمبر ٢٠٢٦. راجع <a href="register.html">صفحة الرسوم والتسجيل</a> للتفصيل.</span><span class="en"><b>If you sit in Arabic:</b> the Arabic exam stays on the 2019 syllabus through 27 December 2026 (Part 1 Internal Audit Basics, Part 2 Internal Audit Practice, Part 3 Internal Audit Knowledge Elements) and moves to the 2025 syllabus used on this site on 28 December 2026. See the <a href="register.html">fees and registration page</a> for the detail.</span></div>''',
            '<section class="sec"><h2><span class="ar">الشكل الرسمي</span><span class="en">The official format</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الجزء</span><span class="en">Part</span></th><th><span class="ar">الأسئلة</span><span class="en">Questions</span></th><th><span class="ar">الوقت</span><span class="en">Time</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">الأول: أساسيات المراجعة الداخلية</span><span class="en">Part 1: Internal Audit Fundamentals</span></td><td>١٢٥ / 125</td><td><span class="ar">١٥٠ دقيقة</span><span class="en">150 minutes</span></td></tr>'
            '<tr><td><span class="ar">الثاني: تنفيذ مهمة المراجعة</span><span class="en">Part 2: Internal Audit Engagement</span></td><td>١٠٠ / 100</td><td><span class="ar">١٢٠ دقيقة</span><span class="en">120 minutes</span></td></tr>'
            '<tr><td><span class="ar">الثالث: وظيفة المراجعة الداخلية</span><span class="en">Part 3: Internal Audit Function</span></td><td>١٠٠ / 100</td><td><span class="ar">١٢٠ دقيقة</span><span class="en">120 minutes</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">الشكل الرسمي لكل مستوى: المستوى الأول ١٨٠ سؤال اختيار من متعدد في جلستين مدة كل منهما ١٣٥ دقيقة؛ المستوى الثاني ٢٢ مجموعة أسئلة (Item Sets) تحمل ٨٨ سؤال اختيار من متعدد، مدة الامتحان ٤ ساعات و٢٤ دقيقة؛ المستوى الثالث مجموعات أسئلة وأسئلة مقالية (Constructed Response) بنفس المدة. ولا توجد درجة نجاح ثابتة معلنة: معهد CFA يحدد حد النجاح لكل دورة، وتُعلن النتيجة ولا تُحسب من عدد الإجابات الصحيحة فقط. راجع صفحات المعهد الرسمية للأرقام والمواعيد السارية.</span>'
            '<span class="en">Official format by level: Level I is 180 multiple-choice questions in two 135-minute sessions; Level II is 22 item sets carrying 88 multiple-choice questions over 4 hours 24 minutes; Level III combines item sets with constructed-response (essay) sets over the same duration. No fixed pass mark is published: CFA Institute sets the minimum passing score for each exam, and results are not derived from a raw correct-answer count. Check the Institute pages for current figures and dates.</span>'
            '<span class="en"><a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-i-exam" target="_blank" rel="noopener">Level I</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-ii-exam" target="_blank" rel="noopener">Level II</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-iii-exam" target="_blank" rel="noopener">Level III</a> · <a href="https://www.cfainstitute.org/programs/cfa-program/candidate-resources/cbok" target="_blank" rel="noopener">topic weights</a></span></p></section>',
            '<section class="sec"><h2><span class="ar">توزيع الوقت داخل الامتحان</span><span class="en">Budgeting time in the exam</span></h2><div class="ar"><ul>'
            '<li>الجزء الأول: ١٢٥ سؤالًا في ١٥٠ دقيقة = ٧٢ ثانية للسؤال.</li>'
            '<li>الجزء الثاني والثالث: ١٠٠ سؤال في ١٢٠ دقيقة = ٧٢ ثانية للسؤال.</li>'
            '<li>أي سؤال ياخد أكثر من دقيقتين يُعلَّم ويُرجع له في الآخر، ولا تترك سؤالًا فارغًا.</li>'
            '<li>الأسئلة السيناريوية تُقرأ من الآخر: المطلوب أولًا، ثم الشرط الاستثنائي (أي عبارة فيها «الأفضل» أو «الأولى» أو «ما عدا»).</li>'
            '<li>في أسئلة «أفضل إجراء» لا تختر الإجراء الصحيح فقط، بل الإجراء الذي يقع داخل دور المحلل المالي وحدود معاييره.</li></ul></div>'
            '<div class="en"><ul><li>Part 1: 125 questions in 150 minutes is 72 seconds each.</li>'
            '<li>Parts 2 and 3: 100 questions in 120 minutes is also 72 seconds each.</li>'
            '<li>Flag anything over two minutes and return to it; never leave a blank.</li>'
            '<li>For scenario questions read the requirement first, then the qualifier (“best”, “first”, “except”).</li>'
            '<li>In “best action” questions, choose the action that sits inside the internal auditor’s role and standards, not merely the correct business fix.</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">الامتحانات الكاملة</span><span class="en">Full mock exams</span></h2>'
            '<p><span class="ar">بنك الأسئلة الكامل والامتحانات المحاكية للأجزاء الثلاثة بيتنزّلوا على دفعات بعد ما تخلص صفحات المواضيع، لأن كل امتحان يُبنى من المواضيع المنشورة فعلًا حتى لا يُسأل الدارس في موضوع لم يقرأه.</span>'
            '<span class="en">The full question bank and mock exams for the three parts follow in batches once the topic pages are complete, because each mock is built only from topics already published.</span></p></section>']
    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحان CFA: البنية والاستعداد — إتقان CFA · FMVA', 'CFA exam format, timing strategy and how to handle scenario questions.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M32 12l14 6v12c0 10-6 18-14 22-8-4-14-12-14-22V18z" fill="#14b8a6"/>'
            '<path d="M25 33l5 5 10-11" fill="none" stroke="#f6b73c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('cfa.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/part3.html', '/part4.html', '/plan.html', '/exams.html']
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
    for p in PARTS: gen_part(p)
    gen_plan(); gen_exams(); gen_misc()
