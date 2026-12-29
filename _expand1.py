# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-70'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "المحلل يستخدم السند متغير السعر في محفظة يريد فيها حماية من تغير الفائدة مع قبول مخاطرة ائتمان المصدر. القرار العملي ثلاثة أسئلة: ما السعر المرجعي وفترته، وما الهامش المعلن مقابل الهامش المطلوب في السوق، وهل السند محمي بحد أدنى أو سقف للكوبون."},
        {"type": "table", "title": "أين تظهر المخاطرة", "head": ["المخاطرة", "كيف تظهر في سند متغير السعر"], "rows": [["الفائدة", "محدودة: الكوبون يُعاد تسعيره كل فترة مرجعية"], ["الائتمان", "كاملة: اتساع الفرق المطلوب يخفض السعر حتى مع ثبات السعر المرجعي"], ["الأساس", "فرق بين السعر المرجعي المستخدم في الكوبون والسعر الذي تُموّل به المحفظة"], ["السقف والحد الأدنى", "سقف الكوبون يمنع الاستفادة الكاملة من صعود الفائدة"]]},
        {"type": "note", "t": "قاعدة: لا تُقارن سندين متغيري السعر بالكوبون وحده؛ قارن بالفارق بين الهامش المعلن والفرق المطلوب، واقرأ شروط السقف والحد الأدنى."}],
  "en": [{"type": "p", "t": "An analyst uses a floating-rate note when the portfolio wants protection from rate changes while accepting the issuer's credit risk. The practical decision is three questions: which reference rate and reset period, how the quoted margin compares with the market's required margin, and whether a cap or floor applies."},
        {"type": "table", "title": "Where the risk sits", "head": ["Risk", "How it shows in a floater"], "rows": [["Interest rate", "Limited: the coupon resets each reference period"], ["Credit", "Full: a wider required margin cuts the price even with the reference rate unchanged"], ["Basis", "The gap between the reference rate in the coupon and the rate funding the portfolio"], ["Cap and floor", "A coupon cap blocks the full benefit of rising rates"]]},
        {"type": "note", "t": "Rule: never compare two floaters on the coupon alone; compare the quoted margin against the required margin, and read the cap and floor terms."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "سند قيمته الاسمية ١٬٠٠٠٬٠٠٠ جنيه، السعر المرجعي ٤٫٠٠٪، والهامش المعلن ١٫٥٠٪، فالكوبون السنوي ٥٫٥٠٪ أي ٥٥٬٠٠٠ جنيه. بعد سنة صار السعر المرجعي ٥٫٠٠٪، فالكوبون الجديد ٦٫٥٠٪ أي ٦٥٬٠٠٠ جنيه."},
        {"type": "calc", "title": "الأرقام", "lines": [["الكوبون الأول = ٤٫٠٠٪ + ١٫٥٠٪", "٥٫٥٠٪ = ٥٥٬٠٠٠"], ["الكوبون بعد إعادة التسعير = ٥٫٠٠٪ + ١٫٥٠٪", "٦٫٥٠٪ = ٦٥٬٠٠٠"], ["الفرق في التدفق", "١٠٬٠٠٠ جنيه"]]},
        {"type": "p", "t": "ولو طلب السوق هامشًا ١٫٧٥٪ بدل ١٫٥٠٪، فالكوبون المعلن أقل من المطلوب بـ٠٫٢٥٪، فيُسعَّر السند تحت القيمة الاسمية ويقترب منها مع كل إعادة تسعير. ولو كان السند محميًا بسقف ٦٫٠٠٪، لكان الكوبون ٦٫٠٠٪ لا ٦٫٥٠٪، والفارق ٥٬٠٠٠ جنيه يتحمله حامل السند."},
        {"type": "note", "t": "الخلاصة: ارتفاع السعر المرجعي رفع التدفق ١٠٬٠٠٠ جنيه، لكن السقف أو اتساع الفرق المطلوب قد يأكل جزءًا منه أو كله. السند المتغير يحمي من الفائدة لا من الائتمان."}],
  "en": [{"type": "p", "t": "A note with a par value of 1,000,000, a 4.00% reference rate and a 1.50% quoted margin pays a 5.50% coupon, or 55,000 a year. A year later the reference rate is 5.00%, so the new coupon is 6.50%, or 65,000."},
        {"type": "calc", "title": "The numbers", "lines": [["First coupon = 4.00% + 1.50%", "5.50% = 55,000"], ["Coupon after the reset = 5.00% + 1.50%", "6.50% = 65,000"], ["The change in cash flow", "10,000"]]},
        {"type": "p", "t": "If the market demands a 1.75% margin instead of 1.50%, the quoted coupon is 0.25% short, so the note prices below par and moves back toward par at each reset. With a 6.00% cap the coupon would be 6.00% rather than 6.50%, and the holder absorbs the 5,000 difference."},
        {"type": "note", "t": "The takeaway: the higher reference rate lifted the cash flow by 10,000, but a cap or a wider required margin can take part or all of it back. A floater hedges rate risk, not credit risk."}]}]

S['cf1-71'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "المقاييس القائمة على المنحنى (المدة والتحدب ومدة السعر الأساسي) تُقاس من منحنى العائد وتفترض أن العلاقة بين السعر والعائد مستقرة. والمقاييس التجريبية (التاريخية وشبه المعلمية والمحاكاة) تُقاس من توزيع الخسائر الفعلي ولا تفترض شكلًا معينًا، لكنها رهينة بالفترة المستخدمة."},
        {"type": "table", "title": "أي مقياس ومتى", "head": ["المقياس", "يفيد في", "حدّه"], "rows": [["المدة والتحدب", "صدمة صغيرة موازية على المنحنى", "يتجاهل تغير شكل المنحنى"], ["مدة السعر الأساسي", "صدمة نقطة واحدة على المنحنى", "يحتاج نقاطًا سائلة"], ["VaR تاريخي", "قراءة سريعة من بيانات فعلية", "لا يرى ما لم يحدث في العينة"], ["CVaR", "حجم الخسارة بعد تجاوز الحد", "أثقل حسابًا وأقل شيوعًا"]]},
        {"type": "note", "t": "قاعدة: كل مقياس يقيس ما بُني له. مقياس المنحنى لا يجيب عن سؤال «ماذا لو تغيّر شكل المنحنى»، والمقياس التاريخي لا يجيب عن سؤال «ماذا لو تكرر سيناريو لم يحدث بعد»."}],
  "en": [{"type": "p", "t": "Curve-based measures (duration, convexity, key rate duration) are computed from the yield curve and assume a stable price-yield relation. Empirical measures (historical, semi-parametric, simulation) come from the actual loss distribution, assume no shape, and depend on the window used."},
        {"type": "table", "title": "Which measure, when", "head": ["Measure", "Useful for", "Its limit"], "rows": [["Duration and convexity", "A small parallel curve shock", "Ignores changes in curve shape"], ["Key rate duration", "A one-point shock along the curve", "Needs liquid points"], ["Historical VaR", "A quick read from real data", "Cannot see what the sample never contained"], ["CVaR", "Loss size beyond the threshold", "Heavier to compute, less common"]]},
        {"type": "note", "t": "Rule: every measure answers the question it was built for. A curve measure does not answer “what if the shape changes”, and a historical measure does not answer “what if an unseen scenario repeats”."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة قيمتها ١٠٬٠٠٠٬٠٠٠ جنيه، والانحراف المعياري اليومي للعائد ١٫٢٪. على مستوى ثقة ٩٥٪ (معامل ١٫٦٥) يكون VaR المعلمي ١٩٨٬٠٠٠ جنيه في اليوم."},
        {"type": "calc", "title": "الحساب والاختبار", "lines": [["VaR = ١٠٬٠٠٠٬٠٠٠ × ١٫٦٥ × ١٫٢٪", "١٩٨٬٠٠٠ جنيه"], ["عدد أيام التداول في السنة", "٢٥٢"], ["عدد الاختراقات المتوقع (٥٪ × ٢٥٢)", "١٢٫٦ ≈ ١٣ يومًا"], ["CVaR التقديري بعد الحد", "أعلى من ١٩٨٬٠٠٠ ويُقاس من ذيل التوزيع"]]},
        {"type": "p", "t": "لو ظهر في سنة كاملة ٣٠ اختراقًا بدل ١٣، فالنموذج يقلّل المخاطرة: إما أن التقلب ارتفع، أو أن التوزيع ليس طبيعيًا (ذيول سميكة)، أو أن الارتباطات زادت في أيام الضغط. والعلاج ليس تعديل الرقم يدويًا، بل إعادة تقدير النموذج واختباره على فترة تشمل يوم ضغط."},
        {"type": "note", "t": "الخلاصة: الرقم وحده لا يكفي؛ الاختبار الخلفي هو ما يكشف أن النموذج انفصل عن الواقع. الاختراقات المتتالية إشارة أقوى من اختراق واحد."}],
  "en": [{"type": "p", "t": "A portfolio of 10,000,000 with a 1.2% daily return standard deviation has a parametric 95% VaR (1.65 multiplier) of 198,000 a day."},
        {"type": "calc", "title": "The calculation and the test", "lines": [["VaR = 10,000,000 x 1.65 x 1.2%", "198,000"], ["Trading days in a year", "252"], ["Expected breaches (5% x 252)", "12.6, about 13 days"], ["Estimated CVaR beyond the threshold", "Above 198,000, measured from the tail"]]},
        {"type": "p", "t": "If a full year shows 30 breaches rather than 13, the model understates risk: volatility rose, the distribution is not normal (fat tails), or correlations jumped in stress days. The fix is not a manual adjustment but re-estimating and testing the model on a window that includes a stress day."},
        {"type": "note", "t": "The takeaway: the number alone is not enough; backtesting shows when the model has drifted from reality. Clustered breaches are a stronger signal than a single one."}]}]

S['cf1-72'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "في التوريق تُجمَّع أصول مُدرّة للتدفق (قروض أو رهون) في محفظة، وتُصدر ضدها سندات بشرائح متفاوتة في الأولوية. المستثمر يقيس ثلاثة أشياء: جودة الأصول الأصلية، وترتيب شريحته في الخسارة، وسلوك السداد المسبق."},
        {"type": "table", "title": "ترتيب الخسارة", "head": ["الشريحة", "تتحمل الخسارة", "عائدها"], "rows": [["الsenior", "بعد الأخير", "الأقل"], ["المتوسطة", "بعد شريحة الملكية", "أعلى"], ["شريحة الملكية", "أولًا", "المتبقي بعد الجميع"]]},
        {"type": "note", "t": "قاعدة: العائد الأعلى في الشريحة الأدنى ثمن تحمّل الخسارة أولًا، لا مكافأة مجانية. وقراءة هيكل التوريق تبدأ من تعزيز الائتمان وليس من العائد المعلن."}],
  "en": [{"type": "p", "t": "In a securitisation, cash-flow assets (loans or mortgages) are pooled and bonds are issued against the pool in tranches with different seniority. The investor measures three things: the quality of the underlying assets, the tranche's place in the loss order, and prepayment behaviour."},
        {"type": "table", "title": "The loss order", "head": ["Tranche", "Absorbs losses", "Its yield"], "rows": [["Senior", "Last", "Lowest"], ["Mezzanine", "After the equity tranche", "Higher"], ["Equity", "First", "The residual after everyone else"]]},
        {"type": "note", "t": "Rule: the higher yield on a junior tranche is the price of absorbing losses first, not a free reward. Reading a securitisation starts from the credit enhancement, not the quoted yield."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة قروض ١٠٠٬٠٠٠٬٠٠٠ جنيه تُدرّ ٩٪ سنويًا أي ٩٬٠٠٠٬٠٠٠. أُصدرت ضدها ثلاث شرائح: senior ٨٠٪ بعائد ٨٪، ومتوسطة ١٥٪ بعائد ١١٪، وملكية ٥٪ تأخذ المتبقي."},
        {"type": "calc", "title": "توزيع التدفق", "lines": [["عائد الأصول", "٩٬٠٠٠٬٠٠٠"], ["senior: ٨٠٬٠٠٠٬٠٠٠ × ٨٪", "٦٬٤٠٠٬٠٠٠"], ["المتوسطة: ١٥٬٠٠٠٬٠٠٠ × ١١٪", "١٬٦٥٠٬٠٠٠"], ["المتبقي لشريحة الملكية", "٩٥٠٬٠٠٠ أي ١٩٪ على ٥٬٠٠٠٬٠٠٠"], ["المجموع", "٩٬٠٠٠٬٠٠٠ ✓"]]},
        {"type": "p", "t": "لو بلغت الخسائر ٢٬٠٠٠٬٠٠٠ جنيه، تُحمَّل أولًا على شريحة الملكية فتنزل من ٥٬٠٠٠٬٠٠٠ إلى ٣٬٠٠٠٬٠٠٠، ولا يمس الخسارةَ شيءٌ من الشرائح الأعلى. ولو تجاوزت الخسائر ٥٬٠٠٠٬٠٠٠ يبدأ الضرر في المتوسطة."},
        {"type": "note", "t": "الخلاصة: ١٩٪ عائدًا على شريحة الملكية يقابله أنها أول من يتحمل الخسارة. في MBS يُضاف عامل السداد المسبق: انخفاض الفائدة يسرّع السداد فيقصر عمر السند، وارتفاعها يبطئه فيطول."}],
  "en": [{"type": "p", "t": "A 100,000,000 loan pool yields 9%, or 9,000,000 a year. Three tranches are issued against it: 80% senior at 8%, 15% mezzanine at 11%, and 5% equity taking the residual."},
        {"type": "calc", "title": "Distributing the cash flow", "lines": [["Asset yield", "9,000,000"], ["Senior: 80,000,000 x 8%", "6,400,000"], ["Mezzanine: 15,000,000 x 11%", "1,650,000"], ["Residual to equity", "950,000, or 19% on 5,000,000"], ["Total", "9,000,000, balances"]]},
        {"type": "p", "t": "If losses reach 2,000,000 they hit the equity tranche first, cutting it from 5,000,000 to 3,000,000, and nothing reaches the tranches above. Losses beyond 5,000,000 start to reach the mezzanine."},
        {"type": "note", "t": "The takeaway: 19% on equity is the price of absorbing losses first. In MBS there is a further factor: prepayment. Falling rates speed repayment and shorten the bond; rising rates slow it and lengthen it."}]}]

S['cf1-73'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "المستشار لا يعالج التحيز بالوعظ بل بالتصميم: بيان سياسة استثمار مكتوب يحدد الحدود مسبقًا، وقواعد إعادة توازن آلية، ومراجعة دورية للمحفظة مقابل السياسة لا مقابل السوق، وتسجيل سبب كل قرار وقت اتخاذه."},
        {"type": "table", "title": "تحيز مقابل إجراء", "head": ["التحيز", "الإجراء المضاد"], "rows": [["كره الخسارة", "قاعدة بيع مكتوبة مسبقًا بحد خسارة محدد"], ["التثبيت", "مراجعة دورية بمعيار خارجي لا بسعر الشراء"], ["الثقة الزائدة", "حد أقصى لوزن أي مركز فردي"], ["القطيع", "قرار مكتوب بسبب مستقل قبل قراءة أخبار السوق"]]},
        {"type": "note", "t": "قاعدة: الإجراء المكتوب قبل القرار هو ما يحمي منه، لا معرفة اسم التحيز. من يعرف التحيز يقع فيه كما يقع غيره."}],
  "en": [{"type": "p", "t": "An adviser treats bias by design rather than by lecture: a written investment policy statement that fixes limits in advance, automatic rebalancing rules, periodic review of the portfolio against the policy rather than against the market, and a note of the reason for each decision at the time it is made."},
        {"type": "table", "title": "Bias against procedure", "head": ["Bias", "The countermeasure"], "rows": [["Loss aversion", "A pre-written sell rule with a set loss limit"], ["Anchoring", "Periodic review against an external benchmark, not the purchase price"], ["Overconfidence", "A cap on any single position"], ["Herding", "A written reason for the decision before reading market news"]]},
        {"type": "note", "t": "Rule: the procedure written before the decision is what protects the investor, not knowing the bias's name. Someone who knows the bias falls for it just the same."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة ١٬٠٠٠٬٠٠٠ جنيه، فيها سهم كلف ١٠٠٬٠٠٠ جنيه وهبط ٤٠٪ فصار ٦٠٬٠٠٠. المستثمر يرفض البيع «حتى يعود لسعر الشراء»."},
        {"type": "calc", "title": "تكلفة الانتظار", "lines": [["سعر الشراء", "١٠٠٬٠٠٠"], ["القيمة الحالية", "٦٠٬٠٠٠"], ["الخسارة غير المحققة", "٤٠٬٠٠٠ أي ٤٠٪"], ["العائد البديل ٨٪ على ٦٠٬٠٠٠", "٤٬٨٠٠ سنويًا فرصة مفقودة"], ["الوزن في المحفظة", "٦٪ في مركز واحد"]]},
        {"type": "p", "t": "التثبيت بسعر الشراء يجعل القرار معلقًا برقم لا علاقة له بالقيمة الحالية. السؤال الصحيح: لو لم أملك السهم اليوم، هل أشتريه بهذا السعر؟ ولو كانت الإجابة لا، فالاحتفاظ قرار شراء بالتكلفة الحالية. ولو بقيت الخسارة ٤٠٪ مفتوحة، فكل شهر انتظار يضيف تكلفة فرصة ٤٠٠ جنيه على هذا المركز."},
        {"type": "note", "t": "الخلاصة: القاعدة المكتوبة مسبقًا (حد خسارة، أو مراجعة فصلية بأسباب مكتوبة) تمنع القرار من التحول إلى دفاع عن الذات. والأرقام تُقرأ من محفظة المستثمر الفعلية لا من شعوره."}],
  "en": [{"type": "p", "t": "A 1,000,000 portfolio holds a stock bought at 100,000 that fell 40% to 60,000. The investor refuses to sell “until it gets back to the purchase price”."},
        {"type": "calc", "title": "The cost of waiting", "lines": [["Purchase price", "100,000"], ["Current value", "60,000"], ["Unrealised loss", "40,000, or 40%"], ["Alternative return of 8% on 60,000", "4,800 a year of forgone opportunity"], ["Weight in the portfolio", "6% in a single position"]]},
        {"type": "p", "t": "Anchoring to the purchase price ties the decision to a number unrelated to present value. The right question is: if I did not own it today, would I buy at this price? If the answer is no, holding is a purchase decision at today's cost. With a 40% loss left open, each month of waiting adds about 400 of opportunity cost on this position."},
        {"type": "note", "t": "The takeaway: a rule written in advance (a loss limit, or a quarterly review with written reasons) keeps the decision from turning into self-defence. And the figures come from the actual portfolio, not from how the investor feels."}]}]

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
