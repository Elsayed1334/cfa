# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-53'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "المدة تُستخدم لتقدير الأثر قبل حدوثه: مدير المحفظة يعرف مدة محفظته، فيحسب كم تخسر إذا تحرك العائد نقطة، ويقرر هل يخفض المدة أم يتحوط. والمدة المعدلة هي الرقم العملي، ومدة ماكولي هي متوسط الوقت المرجّح قبلها."},
        {"type": "table", "title": "أي مدة لأي سؤال", "head": ["السؤال", "المقياس"], "rows": [["كم يتغير السعر لنقطة عائد", "المدة المعدلة"], ["ما متوسط وقت استلام التدفقات", "مدة ماكولي"], ["كم يخطئ التقدير الخطي في الحركات الكبيرة", "التحدب"], ["أثر تغير نقطة واحدة على المنحنى", "مدة السعر الأساسي"]]},
        {"type": "note", "t": "قاعدة: التقدير بالمدة خطي، والعلاقة الحقيقية منحنية. في الحركات الصغيرة يكفي، وفي الحركات الكبيرة يُضاف التحدب."}],
  "en": [{"type": "p", "t": "Duration is used to estimate the effect before it happens: a manager knows the portfolio's duration, computes the loss for a one-point move in yield, and decides whether to shorten duration or hedge. Modified duration is the working number; Macaulay duration is the weighted average time that precedes it."},
        {"type": "table", "title": "Which duration for which question", "head": ["The question", "The measure"], "rows": [["How much price moves per point of yield", "Modified duration"], ["The average time to receive cash flows", "Macaulay duration"], ["How far the linear estimate errs on large moves", "Convexity"], ["The effect of a one-point move on the curve", "Key rate duration"]]},
        {"type": "note", "t": "Rule: the duration estimate is linear while the true relation is curved. It suffices for small moves; on large ones convexity is added."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة سندات قيمتها ٥٬٠٠٠٬٠٠٠ جنيه، مدتها المعدلة ٦٫٥ وتحدبها ٦٠. العائد الحالي ٨٪ ويرتفع ٥٠ نقطة أساس إلى ٨٫٥٠٪."},
        {"type": "calc", "title": "التقدير بالخطي وبالتحدب", "lines": [["التغير ≈ −٦٫٥ × ٠٫٥٪", "−٣٫٢٥٪"], ["تعديل التحدب = ٠٫٥ × ٦٠ × (٠٫٠٠٥)²", "+٠٫٠٧٥٪"], ["التقدير المعدل", "−٣٫١٧٥٪"], ["الخسارة على ٥٬٠٠٠٬٠٠٠", "١٦٢٬٥٠٠ جنيه تقريبًا"]]},
        {"type": "p", "t": "لو تحرك العائد ٢٠٠ نقطة بدل ٥٠، لاتسع خطأ التقدير الخطي: الخطي يعطي −١٣٪، والتحدب يضيف نحو +١٫٢٪، فيكون التقدير المعدل −١١٫٨٪. الفرق ١٫٢٪ على ٥٬٠٠٠٬٠٠٠ يساوي ٦٠٬٠٠٠ جنيه — وهو سبب عدم الاعتماد على الخطي في الحركات الكبيرة."},
        {"type": "note", "t": "الخلاصة: المدة تعطي الحجم السريع، والتحدب يصحح الاتجاه. وكلاهما يفترض تغيرًا متوازيًا على المنحنى، وهو ما لا يحدث دائمًا."}],
  "en": [{"type": "p", "t": "A bond portfolio of 5,000,000 with modified duration 6.5 and convexity 60. The yield is 8% and rises 50 basis points to 8.50%."},
        {"type": "calc", "title": "Linear and convexity estimates", "lines": [["Change ≈ -6.5 x 0.5%", "-3.25%"], ["Convexity adjustment = 0.5 x 60 x (0.005)^2", "+0.075%"], ["The adjusted estimate", "-3.175%"], ["The loss on 5,000,000", "about 162,500"]]},
        {"type": "p", "t": "For a 200 basis point move the linear error widens: the linear estimate gives -13%, convexity adds about +1.2%, so the adjusted estimate is -11.8%. The 1.2% gap on 5,000,000 is 60,000, which is why the linear estimate is not relied on for large moves."},
        {"type": "note", "t": "The takeaway: duration gives the quick magnitude and convexity corrects direction. Both assume a parallel curve shift, which does not always happen."}]}]

S['cf1-61'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قبل شراء عقار أو أصل بنية تحتية يُقاس العائد من مصدره: عائد الإيجار على القيمة السوقية، ثم صافي الدخل بعد المصروفات والتمويل، ثم العائد على حقوق الملكية. والرفع لا يخلق عائدًا، بل يضخّمه في الاتجاهين."},
        {"type": "table", "title": "ثلاثة عوائد مختلفة", "head": ["المقياس", "المعادلة", "ما يقيسه"], "rows": [["عائد الإيجار", "الإيجار ÷ قيمة العقار", "دخل الأصل قبل التمويل"], ["صافي دخل التشغيل", "الإيجار − المصروفات", "جودة الأصل"], ["العائد على حقوق الملكية", "صافي الدخل ÷ حقوق الملكية", "أثر الرفع"]]},
        {"type": "note", "t": "قاعدة: العائد على حقوق الملكية المرتفع بسبب الرفع ليس عائدًا أفضل، بل مخاطرة أعلى. يُقرأ مع نسبة الدين إلى قيمة الأصل."}],
  "en": [{"type": "p", "t": "Before buying property or infrastructure, the return is measured at its source: the rent yield on market value, then net operating income after expenses and financing, then the return on equity. Leverage creates no return; it magnifies it both ways."},
        {"type": "table", "title": "Three different returns", "head": ["Measure", "The equation", "What it measures"], "rows": [["Rent yield", "Rent / property value", "Asset income before financing"], ["Net operating income", "Rent - expenses", "The asset's quality"], ["Return on equity", "Net income / equity", "The effect of leverage"]]},
        {"type": "note", "t": "Rule: a high return on equity produced by leverage is not a better return but a higher risk. It is read alongside the debt-to-value ratio."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "عقار قيمته ٨٠٠٬٠٠٠ جنيه يُدرّ إيجارًا سنويًا ٥٦٬٠٠٠ (٧٪). يُمول بـ٦٠٪ دينًا أي ٤٨٠٬٠٠٠ بتكلفة ٦٪ سنويًا."},
        {"type": "calc", "title": "قبل الرفع وبعده", "lines": [["عائد الإيجار = ٥٦٬٠٠٠ ÷ ٨٠٠٬٠٠٠", "٧٪"], ["فائدة الدين = ٤٨٠٬٠٠٠ × ٦٪", "٢٨٬٨٠٠"], ["صافي الدخل = ٥٦٬٠٠٠ − ٢٨٬٨٠٠", "٢٧٬٢٠٠"], ["حقوق الملكية = ٨٠٠٬٠٠٠ − ٤٨٠٬٠٠٠", "٣٢٠٬٠٠٠"], ["العائد على الحقوق = ٢٧٬٢٠٠ ÷ ٣٢٠٬٠٠٠", "٨٫٥٪"]]},
        {"type": "p", "t": "الرفع رفع العائد من ٧٪ إلى ٨٫٥٪. لكن لو هبطت قيمة العقار ١٠٪ إلى ٧٢٠٬٠٠٠، فحقوق الملكية تصبح ٢٤٠٬٠٠٠ أي خسارة ٨٠٬٠٠٠ = ٢٥٪ من حقوق الملكية مقابل هبوط ١٠٪ في الأصل. هذا هو معنى أن الرفع يضخّم في الاتجاهين."},
        {"type": "note", "t": "الخلاصة: ٨٫٥٪ عائدًا مقابل ٢٥٪ خسارة محتملة عند هبوط ١٠٪. والسلعة تختلف: لا إيجار ولا دخل، وتكلفة الحمل تُخصم من العائد."}],
  "en": [{"type": "p", "t": "A property worth 800,000 generating 56,000 of annual rent (7%), financed 60% with 480,000 of debt at 6%."},
        {"type": "calc", "title": "Before and after leverage", "lines": [["Rent yield = 56,000 / 800,000", "7%"], ["Interest = 480,000 x 6%", "28,800"], ["Net income = 56,000 - 28,800", "27,200"], ["Equity = 800,000 - 480,000", "320,000"], ["Return on equity = 27,200 / 320,000", "8.5%"]]},
        {"type": "p", "t": "Leverage lifted the return from 7% to 8.5%. But if the property falls 10% to 720,000, equity becomes 240,000, a loss of 80,000, or 25% of equity against a 10% fall in the asset. That is what leverage magnifying both ways means."},
        {"type": "note", "t": "The takeaway: 8.5% against a possible 25% loss on a 10% fall. A commodity differs: no rent and no income, with carrying cost deducted from the return."}]}]

S['cf1-65'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "بيان السياسة الاستثمارية يُكتب قبل بناء المحفظة ويُحدَّث سنويًا أو عند تغير جوهري في حياة المستثمر. وما لا يكون مكتوبًا لا يكون مُلزمًا: بند المخاطرة الشفهي يُنسى في أول هبوط."},
        {"type": "table", "title": "بنود لا يُستغنى عنها", "head": ["البند", "السؤال"], "rows": [["العائد المطلوب", "اسمي أم حقيقي؟ ولماذا هذا الرقم"], ["تحمل المخاطرة", "قدرة ورغبة، وأيهما أقل"], ["السيولة", "كم يلزم نقدًا وفي أي أفق"], ["الأفق", "متى يُحتاج المال"], ["القيود", "قانونية وضريبية وأخلاقية"]]},
        {"type": "note", "t": "قاعدة: عند تعارض القدرة على تحمل المخاطرة مع الرغبة، تُؤخذ الأقل ويُشرح الفرق للمستثمر مكتوبًا. الرغبة وحدها ليست أساسًا للمحفظة."}],
  "en": [{"type": "p", "t": "The investment policy statement is written before the portfolio is built and updated yearly or on a material change in the investor's life. What is not written is not binding: a verbal risk statement is forgotten at the first drawdown."},
        {"type": "table", "title": "Clauses that cannot be dropped", "head": ["Clause", "The question"], "rows": [["Required return", "Nominal or real, and why that number"], ["Risk tolerance", "Ability and willingness, and which is lower"], ["Liquidity", "How much cash is needed, and by when"], ["Horizon", "When the money is needed"], ["Constraints", "Legal, tax and ethical"]]},
        {"type": "note", "t": "Rule: where ability and willingness conflict, the lower is taken and the gap is explained to the investor in writing. Willingness alone is not a basis for a portfolio."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "مستثمر عمره ٤٥ سنة، محفظته ١٬٠٠٠٬٠٠٠ جنيه، أفق ٢٠ سنة، عائد مطلوب ٧٪ اسميًا، والتضخم المتوقع ٣٪، ويحتاج ٩٠٬٠٠٠ جنيه سائلة لأي طارئ."},
        {"type": "calc", "title": "من الهدف إلى التخصيص", "lines": [["العائد الحقيقي المطلوب = ٧٪ − ٣٪", "٤٪ تقريبًا"], ["السيولة المطلوبة = ٦ أشهر مصاريف", "٩٠٬٠٠٠ جنيه أي ٩٪ من المحفظة"], ["التخصيص المقترح بعد السيولة", "٧٠٪ أصول إنتاجية و٣٠٪ دخل ثابت"], ["أقصى هبوط مقبول مكتوب", "٢٥٪ من قيمة المحفظة"]]},
        {"type": "p", "t": "لو كان التقلب المتوقع للمحفظة ١٢٪ سنويًا، فالهبوط في سنة سيئة (نحو انحرافين) يقارب ٢٤٪، وهو داخل الحد المكتوب ٢٥٪. لو أراد المستثمر عائدًا ٩٪ حقيقيًا لكان عليه رفع المخاطرة فوق الحد، وهنا يُشرح التعارض ويُوثَّق قراره: إما خفض الهدف أو رفع الحد."},
        {"type": "note", "t": "الخلاصة: الـIPS يحوّل الرغبات إلى حدود قابلة للقياس، والاختبار هو: هل التخصيص المقترح يبقى داخل الحد في سنة سيئة؟ إن لا، يُعدَّل التخصيص لا الحد."}],
  "en": [{"type": "p", "t": "An investor aged 45 with 1,000,000, a 20-year horizon, a required nominal return of 7%, expected inflation of 3%, and a need for 90,000 in liquid cash for emergencies."},
        {"type": "calc", "title": "From objective to allocation", "lines": [["Required real return = 7% - 3%", "about 4%"], ["Liquidity needed = 6 months of expenses", "90,000, or 9% of the portfolio"], ["Proposed allocation after liquidity", "70% growth assets and 30% fixed income"], ["Written maximum acceptable drawdown", "25% of portfolio value"]]},
        {"type": "p", "t": "With expected portfolio volatility of 12% a year, a bad year (about two standard deviations) is close to 24%, inside the written 25% limit. If the investor wanted a 9% real return, risk would have to rise above the limit; the conflict is then explained and the decision documented: either lower the objective or raise the limit."},
        {"type": "note", "t": "The takeaway: the IPS turns wishes into measurable limits, and the test is whether the proposed allocation stays inside the limit in a bad year. If not, the allocation is adjusted, not the limit."}]}]

S['cf1-66'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "التنويع يعمل بالارتباط لا بعدد الأصول: عشرون سهمًا في قطاع واحد مخاطرتها قريبة من سهم واحد. والأثر الحقيقي يظهر عند إضافة أصول منخفضة الارتباط (سندات، أصول حقيقية) لا عند تكرار نفس التعرض."},
        {"type": "table", "title": "ماذا يفعل الارتباط", "head": ["الارتباط", "أثر التنويع"], "rows": [["+١", "لا فائدة: المخاطرة متوسط مرجح"], ["+٠٫٥", "خفض محدود"], ["صفر", "خفض واضح"], ["−١", "إلغاء المخاطرة نظريًا"]]},
        {"type": "note", "t": "قاعدة: عدد الأصول لا يقيس التنويع. اثنان بارتباط منخفض أفضل من عشرين بارتباط مرتفع. وفي الأزمات ترتفع الارتباطات فتنخفض فائدة التنويع وقت الحاجة إليها."}],
  "en": [{"type": "p", "t": "Diversification works through correlation rather than the number of assets: twenty stocks in one sector carry risk close to a single stock. The real effect appears when low-correlation assets are added (bonds, real assets), not when the same exposure is repeated."},
        {"type": "table", "title": "What correlation does", "head": ["Correlation", "The effect of diversification"], "rows": [["+1", "None: risk is the weighted average"], ["+0.5", "Limited reduction"], ["Zero", "A clear reduction"], ["-1", "Risk eliminated in theory"]]},
        {"type": "note", "t": "Rule: counting assets does not measure diversification. Two low-correlation assets beat twenty highly correlated ones. In a crisis correlations rise, so diversification weakens exactly when it is needed."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "أصلان: الأول عائده المتوقع ٨٪ وتقلبه ١٥٪، والثاني عائده ٥٪ وتقلبه ٨٪، والارتباط بينهما ٠٫٢. الأوزان ٦٠٪ و٤٠٪."},
        {"type": "calc", "title": "العائد والمخاطرة", "lines": [["العائد = ٠٫٦ × ٨٪ + ٠٫٤ × ٥٪", "٦٫٨٪"], ["التباين = ٠٫٣٦×٢٢٥ + ٠٫١٦×٦٤ + ٢×٠٫٦×٠٫٤×٠٫٢×١٥×٨ (بالنقاط المربعة)", "١٠٥٦٫٤"], ["الانحراف المعياري = √١٠٥٦٫٤", "١٠٫٢٨٪"], ["المتوسط المرجح للتقلب = ٠٫٦×١٥ + ٠٫٤×٨", "١٢٫٢٪"]]},
        {"type": "p", "t": "التنويع خفض التقلب من ١٢٫٢٪ إلى ١٠٫٢٨٪ أي ١٫٩ نقطة، مع بقاء العائد كما هو ٦٫٨٪. ولو كان الارتباط ٠٫٨ بدل ٠٫٢، لصار التقلب نحو ١٢٫٠٪ أي أن الفائدة تكاد تختفي: الارتباط هو ما يحدد قيمة التنويع لا عدد الأصول."},
        {"type": "note", "t": "الخلاصة: العائد متوسط مرجح، والمخاطرة ليست كذلك. والحدود الكفؤة تعرض أفضل تبادل ممكن بين الاثنين، وما تحتها اختيار غير كفؤ."}],
  "en": [{"type": "p", "t": "Two assets: the first with an expected return of 8% and volatility of 15%, the second 5% and 8%, correlation 0.2. Weights of 60% and 40%."},
        {"type": "calc", "title": "Return and risk", "lines": [["Return = 0.6 x 8% + 0.4 x 5%", "6.8%"], ["Variance = 0.36x225 + 0.16x64 + 2x0.6x0.4x0.2x15x8 (squared points)", "1,056.4"], ["Standard deviation = root 1,056.4", "10.28%"], ["Weighted average volatility = 0.6x15 + 0.4x8", "12.2%"]]},
        {"type": "p", "t": "Diversification cut volatility from 12.2% to 10.28%, about 1.9 points, with the return unchanged at 6.8%. Had correlation been 0.8 instead of 0.2, volatility would be near 12.0% and the benefit nearly gone: correlation, not the count of assets, sets the value of diversification."},
        {"type": "note", "t": "The takeaway: return is a weighted average and risk is not. The efficient frontier shows the best available trade between the two, and anything below it is an inefficient choice."}]}]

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
