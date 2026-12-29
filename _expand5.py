# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-67'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "اختيار مقياس الأداء يتبع سؤال العميل: هل يُقاس مدير محفظة كاملة أم مدير قسم داخل محفظة؟ المحفظة الكاملة تُقاس بالمخاطرة الكلية (شارب)، والقسم داخل محفظة مُنوَّعة يُقاس بالمخاطرة المنتظمة (تريسنور وألفا). ومقارنة مدير بمعيار غير مناسب ظلم أو مجاملة."},
        {"type": "table", "title": "المقياس والسؤال", "head": ["المقياس", "يقسم على", "يجيب عن"], "rows": [["شارب", "الانحراف المعياري", "عائد لكل وحدة مخاطرة كلية"], ["تريسنور", "بيتا", "عائد لكل وحدة مخاطرة منتظمة"], ["ألفا (جنسن)", "لا يقسم", "الفارق عن العائد المتوقع من CAPM"], ["نسبة المعلومات", "تقلب الفارق عن المعيار", "جودة الانحراف عن المعيار"]]},
        {"type": "note", "t": "قاعدة: ألفا موجبة تعني تفوقًا بعد استبعاد أثر المخاطرة المنتظمة، لا مجرد عائد مرتفع. العائد المرتفع مع بيتا مرتفعة قد يكون ألفا سالبة."}],
  "en": [{"type": "p", "t": "Choosing a performance measure follows the client's question: is a whole-portfolio manager being measured, or a sleeve manager inside a portfolio? A whole portfolio is measured on total risk (Sharpe), a sleeve inside a diversified portfolio on systematic risk (Treynor and alpha). Judging a manager against the wrong benchmark is either unfair or flattering."},
        {"type": "table", "title": "The measure and the question", "head": ["Measure", "Divides by", "It answers"], "rows": [["Sharpe", "Standard deviation", "Return per unit of total risk"], ["Treynor", "Beta", "Return per unit of systematic risk"], ["Alpha (Jensen)", "Nothing", "The gap from the CAPM expected return"], ["Information ratio", "Tracking error", "The quality of deviation from the benchmark"]]},
        {"type": "note", "t": "Rule: positive alpha means outperformance after removing systematic risk, not merely a high return. A high return with high beta may carry negative alpha."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة حققت ١٢٪، والعائد بلا مخاطرة ٤٪، وانحرافها المعياري ١٨٪، وبيتا ١٫٢، وعائد السوق ١١٪."},
        {"type": "calc", "title": "ثلاثة مقاييس على نفس الأرقام", "lines": [["شارب = (١٢ − ٤) ÷ ١٨", "٠٫٤٤٤"], ["تريسنور = (١٢ − ٤) ÷ ١٫٢", "٦٫٦٧٪"], ["العائد المتوقع من CAPM = ٤٪ + ١٫٢ × (١١٪ − ٤٪)", "١٢٫٤٪"], ["ألفا = ١٢٪ − ١٢٫٤٪", "−٠٫٤٪"]]},
        {"type": "p", "t": "المدير حقق ١٢٪ وهو رقم يبدو جيدًا أمام السوق ١١٪، لكن ألفا سالبة: كان المتوقع منه ١٢٫٤٪ بمخاطرته المنتظمة. أي أن «التفوق» جاء من بيتا المرتفعة لا من اختيار أفضل. ولو كان بيتا ٠٫٩ لكان المتوقع ١٠٫٣٪ وألفا +١٫٧٪."},
        {"type": "note", "t": "الخلاصة: نفس الأرقام تعطي حكمًا مختلفًا بحسب المقياس. وألفا هي المقياس الذي يجيب عن سؤال «هل أضاف المدير قيمة بعد المخاطرة؟»."}],
  "en": [{"type": "p", "t": "A portfolio returned 12%, the risk-free rate is 4%, its standard deviation 18%, beta 1.2, and the market returned 11%."},
        {"type": "calc", "title": "Three measures on the same numbers", "lines": [["Sharpe = (12 - 4) / 18", "0.444"], ["Treynor = (12 - 4) / 1.2", "6.67%"], ["CAPM expected = 4% + 1.2 x (11% - 4%)", "12.4%"], ["Alpha = 12% - 12.4%", "-0.4%"]]},
        {"type": "p", "t": "The manager made 12%, which looks good against an 11% market, but alpha is negative: 12.4% was expected given the systematic risk taken. The “outperformance” came from high beta, not from better selection. With a beta of 0.9 the expected return would be 10.3% and alpha +1.7%."},
        {"type": "note", "t": "The takeaway: the same numbers give a different verdict by measure. Alpha is the one that answers whether the manager added value after risk."}]}]

S['cf1-68'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "بناء التوقعات يبدأ من محركات النشاط لا من نسبة نمو: عدد العملاء أو الوحدات × السعر، ثم الهامش، ثم رأس المال العامل والاستثمار المطلوب لدعم هذا النمو. وكل بند يُربط بمحركه حتى يصبح التوقع قابلًا للفحص."},
        {"type": "table", "title": "ربط البند بمحركه", "head": ["البند", "محركه", "فحص الاتساق"], "rows": [["الإيراد", "حجم × سعر", "هل الحصة السوقية معقولة"], ["الهامش", "مزيج وتكلفة", "هل هو داخل مدى تاريخ الشركة"], ["رأس المال العامل", "أيام التحصيل والمخزون", "هل يتحسن بلا سبب"], ["الاستثمار", "نمو الطاقة", "هل يكفي لدعم النمو"]]},
        {"type": "note", "t": "قاعدة: النمو لا يُموَّل بالكلام. إن كان النمو المتوقع أعلى من النمو المستدام، فإما تمويل خارجي أو تخفيض النمو. أي توقع يتجاهل ذلك غير متسق."}],
  "en": [{"type": "p", "t": "Forecast building starts from business drivers rather than a growth percentage: customers or units times price, then margin, then the working capital and investment needed to support that growth. Each line is tied to its driver so the forecast becomes testable."},
        {"type": "table", "title": "Tying a line to its driver", "head": ["Line", "Its driver", "Consistency check"], "rows": [["Revenue", "Volume x price", "Is the market share plausible"], ["Margin", "Mix and cost", "Is it inside the company's history"], ["Working capital", "Collection and inventory days", "Does it improve for no reason"], ["Investment", "Capacity growth", "Is it enough to support growth"]]},
        {"type": "note", "t": "Rule: growth is not funded by words. If expected growth exceeds sustainable growth, there is either external financing or lower growth. A forecast that ignores this is inconsistent."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "شركة إيرادها ١٬٠٠٠٬٠٠٠، والمتوقع نمو ١٠٪، وهامش EBITDA ٢٠٪، وضريبة ٢٥٪، ورأس مال عامل ١٥٪ من الإيراد، واستثمار ٣٠٬٠٠٠، وROE ١٥٪ ونسبة توزيع ٤٠٪."},
        {"type": "calc", "title": "من الإيراد إلى التدفق الحر", "lines": [["الإيراد = ١٬٠٠٠٬٠٠٠ × ١٫١٠", "١٬١٠٠٬٠٠٠"], ["EBITDA = ٢٠٪", "٢٢٠٬٠٠٠"], ["الضريبة ٢٥٪", "٥٥٬٠٠٠"], ["الزيادة في رأس المال العامل = ١٥٪ × ١٠٠٬٠٠٠", "١٥٬٠٠٠"], ["التدفق الحر = ٢٢٠٬٠٠٠ − ٥٥٬٠٠٠ − ١٥٬٠٠٠ − ٣٠٬٠٠٠", "١٢٠٬٠٠٠"]]},
        {"type": "p", "t": "فحص الاتساق: النمو المستدام = ١٥٪ × (١ − ٠٫٤٠) = ٩٪. النمو المفترض ١٠٪ أعلى من المستدام بنقطة واحدة، فإما أن الشركة تحتاج تمويلًا خارجيًا بنحو ١٪ من رأس المال المستثمر، أو أن التوقع متفائل. هذا هو الفحص الذي يسقط أكثر التوقعات."},
        {"type": "note", "t": "الخلاصة: التدفق الحر ١٢٠٬٠٠٠ مبني على ثلاثة افتراضات (نمو، هامش، رأس مال عامل) وكل واحد قابل للفحص وحده. لا تُقبل نتيجة بلا فحص للنمو المستدام."}],
  "en": [{"type": "p", "t": "A company with revenue of 1,000,000, expected growth of 10%, EBITDA margin of 20%, tax at 25%, working capital at 15% of revenue, capital expenditure of 30,000, ROE of 15% and a 40% payout."},
        {"type": "calc", "title": "From revenue to free cash flow", "lines": [["Revenue = 1,000,000 x 1.10", "1,100,000"], ["EBITDA at 20%", "220,000"], ["Tax at 25%", "55,000"], ["Working capital increase = 15% x 100,000", "15,000"], ["Free cash flow = 220,000 - 55,000 - 15,000 - 30,000", "120,000"]]},
        {"type": "p", "t": "The consistency check: sustainable growth = 15% x (1 - 0.40) = 9%. Assumed growth of 10% is one point above it, so either the company needs external financing of about 1% of invested capital or the forecast is optimistic. This is the check that breaks most forecasts."},
        {"type": "note", "t": "The takeaway: free cash flow of 120,000 rests on three assumptions (growth, margin, working capital), each testable on its own. A result is not accepted without the sustainable-growth check."}]}]

S['cf1-69'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قراءة التقرير تبدأ من أربعة أسئلة: ما الفرضية التي تخالف السوق، وما الدليل عليها، وما أكثر افتراض يحرك القيمة، وما الذي يُبطل الفرضية. تقرير لا يجيب عن الأربعة تقرير لا يُستخدم في قرار."},
        {"type": "table", "title": "ما يُفحص في كل مكوّن", "head": ["المكوّن", "سؤال الفحص"], "rows": [["الفرضية", "هل تخالف السوق بسبب محدد"], ["التوقعات", "هل تتفق مع تاريخ الشركة ووحداتها"], ["التقييم", "أي مضاعف أو نمو، ولماذا"], ["المخاطر", "ما الذي يبطل الفكرة وكم الخسارة"], ["التوصية", "هل هي قابلة للفحص بسعر ومدة"]]},
        {"type": "note", "t": "قاعدة: افتراض واحد غير معلن يفسد التقييم كله. اسأل دائمًا: كم تتغير القيمة المستهدفة إذا تغير هذا الافتراض وحده؟"}],
  "en": [{"type": "p", "t": "Reading a report starts from four questions: which thesis differs from the market, what evidence supports it, which assumption drives the value most, and what would break the thesis. A report that answers none of the four is not usable in a decision."},
        {"type": "table", "title": "What to check in each part", "head": ["Part", "The check"], "rows": [["The thesis", "Does it differ from the market for a specific reason"], ["Forecasts", "Do they agree with the company's history and units"], ["Valuation", "Which multiple or growth rate, and why"], ["Risks", "What breaks the idea, and how large the loss"], ["Recommendation", "Is it testable with a price and a horizon"]]},
        {"type": "note", "t": "Rule: one undisclosed assumption spoils the whole valuation. Always ask how much the target price moves if that assumption alone changes."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "تقرير عن شركة إيرادها ٢٬٠٠٠٬٠٠٠ وسعرها ٣٨ جنيهًا، والسعر المستهدف ٤٥ (صعود ١٨٪). الفرضية: الهامش يرتفع من ١٢٪ إلى ١٥٪ خلال عامين بسبب «تحسين المزيج» دون تفصيل."},
        {"type": "calc", "title": "حساسية القيمة لافتراض واحد", "lines": [["كل نقطة هامش = ١٪ × ٢٬٠٠٠٬٠٠٠", "٢٠٬٠٠٠ ربح تشغيلي إضافي"], ["٣ نقاط هامش (١٢٪ إلى ١٥٪)", "٦٠٬٠٠٠"], ["بمضاعف ٨ أضعاف", "٤٨٠٬٠٠٠ قيمة إضافية"], ["على عدد الأسهم المفترض", "تفسر معظم الصعود البالغ ١٨٪"]]},
        {"type": "p", "t": "أي أن ٣ نقاط هامش وحدها تفسر معظم السعر المستهدف، وهي بالضبط الافتراض غير المعلن. الفحص العملي: هل تحسن المزيج في تاريخ الشركة بمثل هذه السرعة؟ وكم كان الهامش قبل ثلاث سنوات؟ ولو بقي الهامش ١٢٪، فالسعر المستهدف يقترب من السعر الحالي ولا يبقى صعود."},
        {"type": "note", "t": "الخلاصة: التوصية بلا تفكيك للافتراض الحاكم ليست تحليلًا بل رأيًا مُرقَّمًا. القارئ يطلب الحساسية، والكاتب يذكرها قبل أن تُطلب."}],
  "en": [{"type": "p", "t": "A report on a company with revenue of 2,000,000 and a share price of 38, target 45 (18% upside). The thesis: margin rises from 12% to 15% over two years through “mix improvement”, with no detail."},
        {"type": "calc", "title": "Value sensitivity to one assumption", "lines": [["Each margin point = 1% x 2,000,000", "20,000 of extra operating profit"], ["Three points (12% to 15%)", "60,000"], ["At 8 times", "480,000 of added value"], ["Over the assumed share count", "Explains most of the 18% upside"]]},
        {"type": "p", "t": "Three margin points alone explain most of the target, and that is exactly the undisclosed assumption. The practical check: has mix improvement moved this fast before? What was the margin three years ago? If the margin stays at 12%, the target approaches the current price and the upside disappears."},
        {"type": "note", "t": "The takeaway: a recommendation without breaking down the governing assumption is not analysis but a numbered opinion. The reader asks for the sensitivity; the writer states it before being asked."}]}]

for slug, secs in S.items():
    p = 'data/%s.json' % slug
    d = json.load(open(p, encoding='utf-8'))
    if any(s['h_ar'] == 'التطبيق المهني' for s in d['sections']):
        print('skip', slug)
        continue
    idx = next((i for i, s in enumerate(d['sections']) if 'نقاط للحفظ' in s['h_ar'] or 'المعادلات' in s['h_ar']), len(d['sections']))
    for k, sec in enumerate(secs):
        d['sections'].insert(idx + k, sec)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('expanded', slug, len(d['sections']))
