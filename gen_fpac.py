#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني قسم FPAC داخل موقع إتقان CFA: صفحة القسم + صفحات المجالات الستة.
FPAC = Certified Corporate Financial Planning & Analysis Professional من AFP."""
import os
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cfa.itqan-ifrs.com'
AFP = 'https://fpacert.financialprofessionals.org/'
SPEC = ('https://www.financialprofessionals.org/docs/librariesprovider6/default-document-library/'
        'fpac-test-specifications.pdf')
QUICK = 'https://fpacert.financialprofessionals.org/exam/fp-a-exam-quick-look'


def sec(title_ar, title_en, blocks_ar, blocks_en, sid=None):
    body_ar = ''.join(B.block(b, 'ar') for b in blocks_ar)
    body_en = ''.join(B.block(b, 'en') for b in blocks_en)
    anchor = ' id="%s"' % sid if sid else ''
    return ('<section class="sec"%s><h2><span class="ar">%s</span><span class="en">%s</span></h2>'
            '<div class="ar">%s</div><div class="en">%s</div></section>') % (anchor, title_ar, title_en, body_ar, body_en)


def write(name, title, desc, body):
    html = B.page(title, desc, '%s/%s' % (SITE, name), body)
    open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(html)
    print('written', name, len(html))


DOMAINS = [
    ('fpac-p1a.html', 'الجزء الأول · المجال A: مفاهيم الأعمال والتمويل', 'Part I · Domain A: Concepts of Business and Finance',
     '٥٢-٥٥٪ من الجزء الأول', '52–55% of Part I',
     'أنواع الموازنات وأدوات التقييم وإقفال الحسابات وأطر الاستراتيجية ومصادر المعلومات الضريبية والقطاعية، ومخاطر التمويل والمحاسبة الإدارية ومبادئ المحاسبة والرياضة المالية والتكاليف والاقتصاد الجزئي والكلي.'),
    ('fpac-p1b.html', 'الجزء الأول · المجال B: الأنظمة والتقنية', 'Part I · Domain B: Systems and Technology',
     '١٥-٢٠٪ من الجزء الأول', '15–20% of Part I',
     'اختبار قبول المستخدم عند تطبيق الأنظمة، وبنية الجداول وقواعد البيانات ووظائفها، وضبط إصدارات الملفات والبيانات، وأدوات إعداد التقارير والتحقق من البيانات.'),
    ('fpac-p1c.html', 'الجزء الأول · المجال C: الشراكة مع الأعمال', 'Part I · Domain C: Business Partnering',
     '٢٨-٣٤٪ من الجزء الأول', '28–34% of Part I',
     'فهم نموذج العمل وأصحاب المصلحة، وبناء الثقة مع قادة التشغيل، وترجمة الأرقام إلى قرار، وإدارة التوقعات والتفاوض على الافتراضات.'),
    ('fpac-p2a.html', 'الجزء الثاني · المجال A: التحليل والتوقعات', 'Part II · Domain A: Analysis and Projections',
     '٤٠-٥٠٪ من الجزء الثاني', '40–50% of Part II',
     'بناء التوقعات والموازنات والتنبؤات، وتحليل الانحراف والاتجاه، وسيناريوهات ماذا لو، وربط الثلاث قوائم ببعضها.'),
    ('fpac-p2b.html', 'الجزء الثاني · المجال B: النماذج والتحليلات', 'Part II · Domain B: Models and Analytics',
     '٣٥-٤٠٪ من الجزء الثاني', '35–40% of Part II',
     'تصميم النموذج المالي وضوابطه، وتحليل الحساسية، ومقاييس الأداء، وتحليلات البيانات، وجودة النموذج وتوثيقه.'),
    ('fpac-p2c.html', 'الجزء الثاني · المجال C: التواصل', 'Part II · Domain C: Business Communication',
     '١٣-١٧٪ من الجزء الثاني', '13–17% of Part II',
     'صياغة الرسالة المالية، وتكييف العرض لكل مستوى إداري، واستخدام الافتراضات والأدلة، وإعداد عرض فعّال وتعديله بحسب رد الفعل.'),
]

HUB_INTRO_AR = [
    {'type': 'p', 't': 'شهادة FPAC (Certified Corporate Financial Planning & Analysis Professional) هي شهادة جمعية محترفي التمويل AFP في التخطيط والتحليل المالي للشركات. موقعها مختلف عن CFA وFMVA: CFA تغطي تحليل الاستثمار وإدارة المحافظ، وFMVA تغطي بناء النموذج المالي وتقييم الشركات، وFPAC تغطي وظيفة FP&A داخل الشركة: الموازنة والتوقع والتحليل ودعم القرار.'},
    {'type': 'p', 't': 'الامتحان من جزأين: الجزء الأول «البراعة المالية» ١٤٠ سؤالًا اختيار من متعدد في ثلاث ساعات، والجزء الثاني «التحليل ودعم الأعمال» ٥٥ سؤالًا من نوع المحاكاة وتحليل السيناريوهات في أربع ساعات ونصف. وكل جزء ثلاثة مجالات بأوزان رسمية. الأرقام من مواصفات الاختبار الرسمية لدى AFP، والشرح هنا من تأليفنا.'},
]
HUB_INTRO_EN = [
    {'type': 'p', 't': 'FPAC (Certified Corporate Financial Planning & Analysis Professional) is the Association for Financial Professionals’ credential in corporate financial planning and analysis. It sits differently from CFA and FMVA: CFA covers investment analysis and portfolio management, FMVA covers financial modelling and valuation, and FPAC covers the FP&A function inside a company: budgeting, forecasting, analysis and decision support.'},
    {'type': 'p', 't': 'The exam has two parts: Part I, Financial Acumen, 140 multiple-choice questions in three hours; Part II, Financial Analysis and Business Support, 55 task-based simulation and scenario analysis questions in four and a half hours. Each part has three domains with official weights. The figures come from AFP’s official test specifications; the explanations here are ours.'},
]


def hub():
    body = []
    body.append('<div class="crumb"><span class="ar">إتقان CFA › FPAC</span><span class="en">Itqan CFA › FPAC</span></div>')
    body.append('<h1><span class="ar">FPAC — التخطيط والتحليل المالي للشركات</span><span class="en">FPAC — Certified Corporate FP&A Professional</span></h1>')
    body.append('<p class="sub"><span class="ar">قسم كامل داخل موقع إتقان CFA: الجزآن والمجالات الستة بشرح عربي، أشجار فهم، حالات عملية، مصطلحات، ملخصات، بنك أسئلة وامتحان محاكي.</span>'
                '<span class="en">A full section inside Itqan CFA: both parts and their six domains explained, concept trees, practice cases, key terms, summaries, a question bank and a mock exam.</span></p>')
    body.append('<div class="chips">' +
                ''.join('<a class="chip" href="#p%d"><span class="ar">الجزء %s</span><span class="en">Part %s</span></a>' % (i, n, i)
                        for i, n in ((1, 'الأول'), (2, 'الثاني'))) +
                '<a class="chip" href="fpac-mock.html"><span class="ar">امتحان محاكي</span><span class="en">Mock exam</span></a>'
                '<a class="chip" href="' + SPEC + '" target="_blank" rel="noopener"><span class="ar">المواصفات الرسمية</span><span class="en">Official specifications</span></a></div>')

    body.append(sec('ما هي FPAC ولمن تصلح', 'What FPAC is and who it suits', HUB_INTRO_AR, HUB_INTRO_EN))

    body.append(sec('الجزء الأول: البراعة المالية', 'Part I: Financial Acumen', [
        {'type': 'p', 't': 'الجزء الأول ١٤٠ سؤالًا اختيار من متعدد في ثلاث ساعات، ويقيس المعرفة التي يحتاجها محلل التخطيط والتحليل قبل أن يبدأ البناء: كيف تُقرأ الشركة، وكيف تُقرأ أرقامها، وكيف تُدار علاقاتها.'},
        {'type': 'table', 'title': 'مجالات الجزء الأول وأوزانها', 'head': ['المجال', 'الوزن من الجزء الأول', 'ما يغطيه'],
         'rows': [[d[1], d[3], d[5]] for d in DOMAINS[:3]]},
        {'type': 'note', 't': 'الأوزان من مواصفات الاختبار الرسمية (نوافذ 2025B-2031A): %s — الشرح هنا من تأليفنا.' % SPEC},
    ], [
        {'type': 'p', 't': 'Part I is 140 multiple-choice questions in three hours, testing the knowledge an FP&A analyst needs before building anything: how to read a company, how to read its numbers, and how to work with the people who run it.'},
        {'type': 'table', 'title': 'Part I domains and weights', 'head': ['Domain', 'Weight of Part I', 'What it covers'],
         'rows': [[d[2], d[4], d[5]] for d in DOMAINS[:3]]},
        {'type': 'note', 't': 'Weights from the official test specifications (2025B-2031A windows): %s — the explanations here are ours.' % SPEC},
    ]))

    body.append(sec('الجزء الثاني: التحليل ودعم الأعمال', 'Part II: Financial Analysis and Business Support', [
        {'type': 'p', 't': 'الجزء الثاني ٥٥ سؤالًا من نوع المحاكاة وتحليل السيناريوهات في أربع ساعات ونصف، ويقيس التطبيق: تبني التوقع، وتحلّل الانحراف، وتبني النموذج، وتوصل النتيجة لمن يقرر.'},
        {'type': 'table', 'title': 'مجالات الجزء الثاني وأوزانها', 'head': ['المجال', 'الوزن من الجزء الثاني', 'ما يغطيه'],
         'rows': [[d[1], d[3], d[5]] for d in DOMAINS[3:]]},
        {'type': 'note', 't': 'الأوزان من المواصفات الرسمية: %s — وأسماء المجالات من صفحة شكل الاختبار الرسمية: %s' % (SPEC, QUICK)},
    ], [
        {'type': 'p', 't': 'Part II is 55 task-based simulation and scenario analysis questions in four and a half hours, testing application: you build the forecast, analyse the variance, build the model and deliver the result to whoever decides.'},
        {'type': 'table', 'title': 'Part II domains and weights', 'head': ['Domain', 'Weight of Part II', 'What it covers'],
         'rows': [[d[2], d[4], d[5]] for d in DOMAINS[3:]]},
        {'type': 'note', 't': 'Weights from the official specifications: %s — domain names from the official exam quick-look page: %s' % (SPEC, QUICK)},
    ]))

    for i, part in ((1, DOMAINS[:3]), (2, DOMAINS[3:])):
        cards = ''.join('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
                        '<span><span class="ar">الوزن %s</span><span class="en">Weight %s</span></span></a>'
                        % (d[0], d[1], d[2], d[3], d[4]) for d in part)
        body.append('<section class="sec" id="p%d"><h2><span class="ar">ادخل على مجالات الجزء %s</span><span class="en">Open Part %d domains</span></h2><div class="grid">%s</div></section>'
                    % (i, 'الأول' if i == 1 else 'الثاني', i, cards))

    body.append(sec('الامتحان والتسجيل', 'The exam and registration', [
        {'type': 'table', 'title': 'شكل الامتحان', 'head': ['البند', 'الجزء الأول', 'الجزء الثاني'],
         'rows': [['عدد الأسئلة', '١٤٠', '٥٥'],
                  ['نوع الأسئلة', 'اختيار من متعدد', 'محاكاة وتحليل سيناريوهات'],
                  ['الوقت', '٣ ساعات (تشمل التعليمات)', '٤.٥ ساعة (تشمل التعليمات)']]},
        {'type': 'ul', 'items': [
            'التسجيل ومواعيد النوافذ والرسوم تُقرأ من موقع AFP الرسمي: ' + AFP,
            'مواصفات المحتوى الرسمية: ' + SPEC,
            'شكل الاختبار الرسمي: ' + QUICK]},
        {'type': 'note', 't': 'قاعدة: أي رقم عن رسوم أو موعد يُقرأ من AFP نفسها، لا من مصدر ثانٍ.'},
    ], [
        {'type': 'table', 'title': 'Exam shape', 'head': ['Item', 'Part I', 'Part II'],
         'rows': [['Questions', '140', '55'],
                  ['Question type', 'Multiple choice', 'Task-based simulations and scenario analysis'],
                  ['Time', '3 hours (includes tutorial)', '4.5 hours (includes tutorial)']]},
        {'type': 'ul', 'items': [
            'Registration, testing windows and fees are read from AFP’s official site: ' + AFP,
            'Official content specifications: ' + SPEC,
            'Official exam shape: ' + QUICK]},
        {'type': 'note', 't': 'Rule: any fee or date is read from AFP itself, never a second-hand source.'},
    ]))

    body.append(sec('مكان FPAC بين CFA وFMVA', 'Where FPAC sits next to CFA and FMVA', [
        {'type': 'table', 'title': 'أي شهادة لأي وظيفة', 'head': ['الشهادة', 'الجهة', 'الوظيفة التي تخدمها'],
         'rows': [['CFA', 'CFA Institute', 'تحليل الاستثمار وإدارة المحافظ والأسواق'],
                  ['FMVA', 'CFI', 'بناء النموذج المالي وتقييم الشركات'],
                  ['FPAC', 'AFP', 'التخطيط والموازنة والتوقع والتحليل داخل الشركة']]},
        {'type': 'p', 't': 'الثلاثة لا تتنافس: من يعمل في FP&A يحتاج مهارات FMVA في النموذج، ومفاهيم CFA في القيمة والتكلفة الرأسمالية، وإطار FPAC في دورة التخطيط والتوقع والتواصل مع الإدارة. والفرق العملي أن FPAC يسأل: هل التوقع الذي بنيته يمكن الدفاع عنه أمام الإدارة، وهل الانحراف مشروح، وهل القرار مبني على رقم سليم.'},
        {'type': 'note', 't': 'أقسام CFA وFMVA لها صفحاتها داخل الموقع؛ هذا القسم يغطي FPAC فقط ولا يغيّر محتواها.'},
    ], [
        {'type': 'table', 'title': 'Which credential for which job', 'head': ['Credential', 'Body', 'The job it serves'],
         'rows': [['CFA', 'CFA Institute', 'Investment analysis, portfolio management and markets'],
                  ['FMVA', 'CFI', 'Financial modelling and company valuation'],
                  ['FPAC', 'AFP', 'Planning, budgeting, forecasting and analysis inside a company']]},
        {'type': 'p', 't': 'The three do not compete: someone in FP&A needs FMVA skills for the model, CFA concepts for value and cost of capital, and the FPAC frame for the planning cycle, the forecast and communication with management. The practical difference is that FPAC asks: can you defend the forecast in front of management, is the variance explained, and does the decision rest on a sound number.'},
        {'type': 'note', 't': 'CFA and FMVA sections have their own pages on this site; this section covers FPAC only and changes nothing else.'},
    ]))

    write('fpac.html', 'FPAC — التخطيط والتحليل المالي للشركات | إتقان CFA',
          'قسم FPAC داخل إتقان CFA: الجزآن والمجالات الستة بشرح عربي كامل، أشجار فهم، حالات عملية، مصطلحات، بنك أسئلة وامتحان محاكي، وشكل الامتحان من AFP.',
          ''.join(body))


def qblock(q, lang):
    opts = ''.join('<div style="margin:4px 0">%s) %s</div>' % ('ABCD'[k], B.esc(o)) for k, o in enumerate(q['opts']))
    if lang == 'ar':
        return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
                '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">الإجابة: %s</div><div>%s</div></div></details>'
                % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))
    return ('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
            '<summary style="cursor:pointer;font-weight:700">Q%d: %s</summary><div style="margin-top:8px;line-height:1.85">%s'
            '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">Answer: %s</div><div>%s</div></div></details>'
            % (q['_n'], B.esc(q['q']), opts, 'ABCD'[q['a']], B.esc(q['w'])))


def domain_page(slug, crumb_ar, crumb_en, t_ar, t_en, sub_ar, sub_en, tree_ar, tree_en,
                sections, summary_ar, summary_en, mcqs, weight_ar, weight_en, prev=None, nxt=None):
    body = []
    body.append('<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (crumb_ar, crumb_en))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (t_ar, t_en))
    body.append('<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (sub_ar, sub_en))
    chips = ''.join('<a class="chip" href="#s%d"><span class="ar">%s</span><span class="en">%s</span></a>' % (i, s[0], s[1])
                    for i, s in enumerate(sections, 1))
    chips += ('<a class="chip" href="#q"><span class="ar">أسئلة</span><span class="en">Questions</span></a>'
              '<a class="chip" href="fpac.html"><span class="ar">قسم FPAC</span><span class="en">FPAC section</span></a>')
    body.append('<div class="chips">%s</div>' % chips)
    body.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    B.block({'type': 'tree', 'items': tree_ar}, 'ar'),
                    B.block({'type': 'tree', 'items': tree_en}, 'en')))
    for i, s in enumerate(sections, 1):
        body.append(sec(s[0], s[1], s[2], s[3], sid='s%d' % i))
    body.append(sec('ملخص المجال', 'Domain summary',
                    [{'type': 'ul', 'items': summary_ar}], [{'type': 'ul', 'items': summary_en}]))
    qa = []
    for j, q in enumerate(mcqs, 1):
        q['ar']['_n'] = j
        q['en']['_n'] = j
        qa.append((qblock(q['ar'], 'ar'), qblock(q['en'], 'en')))
    body.append('<section class="sec" id="q"><h2><span class="ar">أسئلة المجال (%s)</span><span class="en">Domain questions (%s)</span></h2>'
                '<div class="ar">%s</div><div class="en">%s</div></section>' % (
                    weight_ar, weight_en, ''.join(a for a, _ in qa), ''.join(b for _, b in qa)))
    nav = []
    if prev:
        nav.append('<a class="chip" href="%s"><span class="ar">المجال السابق</span><span class="en">Previous domain</span></a>' % prev)
    if nxt:
        nav.append('<a class="chip" href="%s"><span class="ar">المجال التالي</span><span class="en">Next domain</span></a>' % nxt)
    nav.append('<a class="chip" href="fpac.html"><span class="ar">كل المجالات</span><span class="en">All domains</span></a>')
    body.append('<div class="chips" style="margin-top:18px">%s</div>' % ''.join(nav))
    write(slug, '%s | إتقان CFA' % t_ar, sub_ar, ''.join(body))


ORDER = [d[0] for d in DOMAINS]


def build_domain(idx):
    """idx = 0..5 يطابق fpac_p1a … fpac_p2c"""
    mod = __import__('fpac_%s' % ('p1a', 'p1b', 'p1c', 'p2a', 'p2b', 'p2c')[idx])
    d = DOMAINS[idx]
    prev = ORDER[idx - 1] if idx > 0 else None
    nxt = ORDER[idx + 1] if idx < len(ORDER) - 1 else None
    domain_page(d[0], 'إتقان CFA › FPAC › %s' % d[1], 'Itqan CFA › FPAC › %s' % d[2],
                d[1], d[2], mod.SUB_AR, mod.SUB_EN, mod.TREE_AR, mod.TREE_EN, mod.SECTIONS,
                mod.SUMMARY_AR, mod.SUMMARY_EN, mod.MCQS, d[3], d[4], prev=prev, nxt=nxt)


if __name__ == '__main__':
    import sys
    what = sys.argv[1] if len(sys.argv) > 1 else 'hub'
    if what == 'hub':
        hub()
    elif what in ('p1a', 'p1b', 'p1c', 'p2a', 'p2b', 'p2c'):
        build_domain(['p1a', 'p1b', 'p1c', 'p2a', 'p2b', 'p2c'].index(what))
    else:
        hub()
        for i in range(6):
            build_domain(i)
