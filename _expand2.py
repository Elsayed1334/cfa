# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-74'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "إدارة المخاطر في المحفظة تمر بأربع خطوات مكتوبة: حصر المخاطر، وقياس كل واحدة بمقياس يناسبها، وتحديد الشهية كرقم لا كوصف، ثم اختيار الأداة. والأداة تُختار بعد القياس: التنويع لما هو قابل للتشتيت، والتحوط لما هو سوقي ويمكن تسعيره، والتأمين لما هو نادر وكبير، والتجنب لما لا يُقاس."},
        {"type": "table", "title": "مقياس لكل مخاطرة", "head": ["المخاطرة", "مقياسها", "الأداة"], "rows": [["سوقية", "تقلب، مدة، بيتا، VaR", "تنويع أو تحوط"], ["ائتمانية", "احتمال التعثر والخسارة عند التعثر", "تنويع مصدرين وضمانات"], ["سيولة", "أيام التسييل وحجم السوق", "هامش سيولة نقدي"], ["تشغيلية", "عدد الحوادث والفقد المحتمل", "ضوابط وفصل مهام وتأمين"]]},
        {"type": "note", "t": "قاعدة: الشهية تُكتب رقمًا (أقصى خسارة مقبولة في فترة) قبل القياس. الشهية المكتوبة بعد معرفة النتيجة ليست شهية بل تبرير."}],
  "en": [{"type": "p", "t": "Risk management in a portfolio runs four written steps: list the risks, measure each with a measure that fits it, set the appetite as a number rather than a description, then choose the tool. The tool follows the measurement: diversification for what can be spread, hedging for what is market-priced, insurance for what is rare and large, and avoidance for what cannot be measured."},
        {"type": "table", "title": "A measure for each risk", "head": ["Risk", "Its measure", "The tool"], "rows": [["Market", "Volatility, duration, beta, VaR", "Diversification or hedging"], ["Credit", "Probability of default and loss given default", "Diversify issuers and take collateral"], ["Liquidity", "Days to liquidate and market depth", "A cash liquidity buffer"], ["Operational", "Incident count and potential loss", "Controls, segregation of duties, insurance"]]},
        {"type": "note", "t": "Rule: appetite is written as a number (the most loss acceptable in a period) before the measurement. An appetite written after the result is known is not an appetite but a justification."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة ٢٬٠٠٠٬٠٠٠ جنيه، تقلبها اليومي ١٫٥٪، وشهيتها المكتوبة ألا تتجاوز الخسارة اليومية المتوقعة ٤٠٬٠٠٠ جنيه على مستوى ٩٥٪."},
        {"type": "calc", "title": "القياس ثم القرار", "lines": [["VaR = ٢٬٠٠٠٬٠٠٠ × ١٫٦٥ × ١٫٥٪", "٤٩٬٥٠٠ جنيه"], ["الشهية", "٤٠٬٠٠٠ جنيه"], ["التجاوز", "٩٬٥٠٠ جنيه أي ٢٤٪ فوق الشهية"], ["التقلب المسموح = ٤٠٬٠٠٠ ÷ (١٫٦٥ × ٢٬٠٠٠٬٠٠٠)", "١٫٢١٢٪"], ["نسبة التخفيض المطلوبة", "١٩٪ من حجم المركز"]]},
        {"type": "p", "t": "الخيارات ثلاثة: تقليل المركز ١٩٪ (من ٢٬٠٠٠٬٠٠٠ إلى ١٬٦٢٠٬٠٠٠)، أو تحوط بمؤشر يخفض التقلب الفعلي إلى ١٫٢١٪، أو قبول التجاوز بتوثيق قرار مكتوب. الأهم أن القرار يُوثَّق قبل التنفيذ وبسببه، لا بعد ظهور النتيجة."},
        {"type": "note", "t": "الخلاصة: VaR أعطى رقمًا (٤٩٬٥٠٠)، والشهية أعطت حدًا (٤٠٬٠٠٠)، والفارق ٩٬٥٠٠ هو ما يستدعي قرارًا. وVaR لا يقول شيئًا عن حجم الخسارة بعد تجاوز الحد، ولهذا يُقرأ مع اختبار الضغط."}],
  "en": [{"type": "p", "t": "A portfolio of 2,000,000 with 1.5% daily volatility has a written appetite that expected daily loss should not exceed 40,000 at 95% confidence."},
        {"type": "calc", "title": "Measure, then decide", "lines": [["VaR = 2,000,000 x 1.65 x 1.5%", "49,500"], ["The appetite", "40,000"], ["The excess", "9,500, or 24% above appetite"], ["Permitted volatility = 40,000 / (1.65 x 2,000,000)", "1.212%"], ["Reduction required", "19% of the position"]]},
        {"type": "p", "t": "There are three options: cut the position 19% (from 2,000,000 to 1,620,000), hedge with an index to bring actual volatility to 1.212%, or accept the excess with a documented written decision. What matters is that the decision is recorded before execution and with its reason, not after the result appears."},
        {"type": "note", "t": "The takeaway: VaR gave a number (49,500), the appetite gave a limit (40,000), and the 9,500 gap is what calls for a decision. VaR says nothing about the size of loss beyond the limit, which is why it is read with stress testing."}]}]

S['cf1-62'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قبل أي تخصيص للأصول الرقمية يجيب المحلل عن ثلاثة أسئلة: ما نوع الأصل قانونًا (وسيلة تبادل أم ورقة مالية أم رمز منفعة)، ومن يحفظ المفاتيح وكيف، وما وزنه في المحفظة مقارنة بمساهمته في المخاطرة لا بحجمه فقط."},
        {"type": "table", "title": "ثلاث طبقات للحفظ", "head": ["الطبقة", "الوصف", "الخطر المقابل"], "rows": [["محفظة باردة", "مفاتيح غير متصلة بالشبكة", "فقد المفاتيح وسوء إدارة النسخ"], ["محفظة ساخنة", "متصلة للاستخدام اليومي", "اختراق وسرقة"], ["تعدد التوقيع", "موافقة عدة أطراف للتحويل", "تعقيد تشغيلي وبطء"]]},
        {"type": "note", "t": "قاعدة: الأصل الرقمي لا يُحفظ كالورقة المالية؛ لا جهة مركزية تعيد المفتاح المفقود أو تعكس تحويلًا. ولهذا تُقاس مخاطرته التشغيلية قبل مخاطرته السعرية."}],
  "en": [{"type": "p", "t": "Before any allocation to digital assets the analyst answers three questions: what the asset is legally (a medium of exchange, a security, or a utility token), who holds the keys and how, and what its weight is compared with its contribution to risk rather than its size alone."},
        {"type": "table", "title": "Three layers of custody", "head": ["Layer", "What it is", "The matching risk"], "rows": [["Cold wallet", "Keys held offline", "Lost keys and poor backup management"], ["Hot wallet", "Connected for daily use", "Breach and theft"], ["Multisignature", "Several parties must approve a transfer", "Operational complexity and delay"]]},
        {"type": "note", "t": "Rule: a digital asset is not held like a security; no central party restores a lost key or reverses a transfer. Its operational risk is therefore measured before its price risk."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "محفظة ١٬٠٠٠٬٠٠٠ جنيه، وتخصيص مقترح ٥٪ لأصل رقمي أي ٥٠٬٠٠٠ جنيه. تقلب الأصل اليومي ٦٪ وتقلب المحفظة ١٫٢٪."},
        {"type": "calc", "title": "الوزن مقابل المساهمة في المخاطرة", "lines": [["وزن الأصل", "٥٪ من القيمة"], ["مساهمة الأصل في التقلب اليومي: ٥٠٬٠٠٠ × ٦٪", "٣٬٠٠٠ جنيه"], ["تقلب المحفظة اليومي: ١٬٠٠٠٬٠٠٠ × ١٫٢٪", "١٢٬٠٠٠ جنيه"], ["نصيب الأصل من مخاطرة المحفظة", "٢٥٪"]]},
        {"type": "p", "t": "خمسة بالمئة من القيمة تساوي ربع المخاطرة. ولو أراد المستثمر أن يبقى نصيب الأصل في المخاطرة عند ١٠٪ فقط، فالوزن الأقصى = ١٠٪ × ١٢٬٠٠٠ ÷ ٦٪ = ٢٠٬٠٠٠ جنيه أي ٢٪ من المحفظة. ويُضاف إلى ذلك خطر الحفظ: فقد المفتاح الخاص يعني خسارة كاملة ٥٠٬٠٠٠ جنيه لا خسارة جزئية."},
        {"type": "note", "t": "الخلاصة: القرار يُبنى على مساهمة المخاطرة لا على الوزن، ويُبنى معه خطة حفظ (باردة وتعدد توقيع ونسخة احتياطية للمفاتيح) قبل الشراء لا بعده."}],
  "en": [{"type": "p", "t": "A portfolio of 1,000,000 with a proposed 5% allocation to a digital asset, or 50,000. The asset's daily volatility is 6% and the portfolio's is 1.2%."},
        {"type": "calc", "title": "Weight against risk contribution", "lines": [["The asset's weight", "5% of value"], ["Its daily risk contribution: 50,000 x 6%", "3,000"], ["Portfolio daily volatility: 1,000,000 x 1.2%", "12,000"], ["The asset's share of portfolio risk", "25%"]]},
        {"type": "p", "t": "Five percent of value is a quarter of the risk. If the investor wants the asset's share of risk capped at 10%, the maximum weight is 10% x 12,000 / 6% = 20,000, or 2% of the portfolio. Custody risk is added on top: a lost private key is a total loss of 50,000, not a partial one."},
        {"type": "note", "t": "The takeaway: the decision is built on risk contribution rather than weight, and it is paired with a custody plan (cold storage, multisignature, key backup) before the purchase, not after."}]}]

S['cf1-64'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "تقييم شركة غير مدرجة يبدأ باختيار الطريقة المناسبة لا بأول طريقة تُذكر: خصم التدفقات لشركة بتدفق يمكن تقديره، والمضاعفات لشركة في قطاع فيه مقارنات، وقيمة الأصول لشركة قيمتها في أصولها لا في تدفقها. ثم تُطبَّق الخصوم بحسب الحصة: سيولة لكل حصة غير مدرجة، وانعدام سيطرة للحصة الأقلية."},
        {"type": "table", "title": "ترتيب التطبيق", "head": ["الخطوة", "ما يُفعل"], "rows": [["١", "بناء التدفق الحر ومعدل الخصم من مكوناته"], ["٢", "حساب القيمة التشغيلية"], ["٣", "خصم السيولة للحصة غير المدرجة"], ["٤", "خصم انعدام السيطرة للأقلية"], ["٥", "فحص المعقولية بمضاعف السوق"]]},
        {"type": "note", "t": "قاعدة: الخصوم تُطبَّق بالترتيب وتُوثَّق أسبابها؛ خصم السيولة وخصم انعدام السيطرة ليسا رقمًا واحدًا يُحفظ بل حكمًا يُبرَّر بحجم الشركة وسوقها وحقوق الحصة."}],
  "en": [{"type": "p", "t": "Valuing a private company starts with choosing the fitting method rather than the first one that comes to mind: discounted cash flow where the cash flow can be estimated, multiples where the sector has comparables, and asset value where value sits in the assets rather than the flow. Discounts then follow the stake: illiquidity for any private stake, and lack of control for a minority one."},
        {"type": "table", "title": "The order of application", "head": ["Step", "What is done"], "rows": [["1", "Build free cash flow and the discount rate from their components"], ["2", "Compute the operating value"], ["3", "Apply an illiquidity discount for the private stake"], ["4", "Apply a lack-of-control discount for a minority stake"], ["5", "Sanity-check against a market multiple"]]},
        {"type": "note", "t": "Rule: discounts are applied in order and their reasons documented; illiquidity and lack of control are judgements justified by the company's size, its market and the stake's rights, not single numbers to memorise."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "شركة غير مدرجة، تدفقها الحر ٨٠٠٬٠٠٠ جنيه، والنمو المتوقع ٣٪ سنويًا. العائد المطلوب بُني من مكوناته: ٤٪ بلا مخاطرة + ٥٪ سيولة + ٣٪ حجم + ٦٪ تنفيذ = ١٨٪."},
        {"type": "calc", "title": "القيمة قبل الخصوم وبعدها", "lines": [["التدفق الحر المعدّل = ٨٠٠٬٠٠٠ × ١٫٠٣", "٨٢٤٬٠٠٠"], ["القيمة = ٨٢٤٬٠٠٠ ÷ (٠٫١٨ − ٠٫٠٣)", "٥٬٤٩٣٬٣٣٣ جنيه"], ["خصم انعدام السيطرة ١٠٪ لحصة أقلية", "٤٬٩٤٤٬٠٠٠ جنيه"], ["خصم سيولة إضافي ١٥٪", "٤٬٢٠٢٬٤٠٠ جنيه"]]},
        {"type": "p", "t": "لو كانت حصة الأقلية ٢٥٪، فقيمتها = ٤٬٢٠٢٬٤٠٠ × ٢٥٪ = ١٬٠٥٠٬٦٠٠ جنيه. وللتحقق: مضاعف السوق لشركات مشابهة ٦ أضعاف الأرباح، فإذا كان ربح الشركة ٩٠٠٬٠٠٠ فالقيمة السوقية التقديرية ٥٬٤٠٠٬٠٠٠، وهي قريبة من القيمة قبل الخصوم ٥٬٤٩٣٬٣٣٣ — فرق ١٫٧٪ فقط، وهذا يعطي ثقة في البناء."},
        {"type": "note", "t": "الخلاصة: التقييم تقدير مبني على افتراضات مكتوبة، وأقوى اختبار له أن تصل من طريقتين إلى رقم قريب. الخصوم تنزل بالقيمة ولا تُستخدم لتبرير رقم جاهز."}],
  "en": [{"type": "p", "t": "A private company has free cash flow of 800,000 and expected growth of 3% a year. The required return is built from its parts: 4% risk-free + 5% illiquidity + 3% size + 6% execution = 18%."},
        {"type": "calc", "title": "Value before and after discounts", "lines": [["Adjusted free cash flow = 800,000 x 1.03", "824,000"], ["Value = 824,000 / (0.18 - 0.03)", "5,493,333"], ["10% lack-of-control discount for a minority stake", "4,944,000"], ["A further 15% illiquidity discount", "4,202,400"]]},
        {"type": "p", "t": "A 25% minority stake is worth 4,202,400 x 25% = 1,050,600. As a check, comparable companies trade at 6 times earnings; with earnings of 900,000 that implies 5,400,000, within 1.7% of the pre-discount value of 5,493,333, which gives confidence in the build."},
        {"type": "note", "t": "The takeaway: a valuation is an estimate built on written assumptions, and its strongest test is reaching a similar number two ways. Discounts reduce value; they are not used to justify a figure decided in advance."}]}]

S['cf1-60'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قبل الدخول في صندوق بديل يقرأ المحلل الرسوم وشروط السيولة قبل العائد: رسم إدارة على رأس المال، ورسم أداء على الزائد فوق عتبة، وبوابة سيولة تحدد متى يمكن الخروج، وفترة قفل. العائد المعلن قبل الرسوم لا يعني شيئًا للمستثمر."},
        {"type": "table", "title": "ما يُقرأ قبل التوقيع", "head": ["البند", "السؤال"], "rows": [["الرسوم", "إدارة وأداء وعتبة وأعلى قيمة تاريخية"], ["السيولة", "بوابة؟ إشعار كم يوم؟ سقف خروج؟"], ["الأفق", "فترة القفل وتمديدها"], ["التقييم", "من يقيّم الأصول وبأي دورية"]]},
        {"type": "note", "t": "قاعدة: صافي العائد بعد الرسوم والسيولة هو ما يُقارن، لا العائد الإجمالي. وصندوق بعائد ١٢٪ ورسوم ٢/٢٠ قد ينزل صافيه إلى ما يقارب ٩٪."}],
  "en": [{"type": "p", "t": "Before entering an alternative fund the analyst reads fees and liquidity terms before the return: a management fee on capital, a performance fee on the excess over a hurdle, a liquidity gate setting when exit is possible, and a lock-up. A return quoted before fees means nothing to the investor."},
        {"type": "table", "title": "What to read before signing", "head": ["Term", "The question"], "rows": [["Fees", "Management, performance, hurdle, high-water mark"], ["Liquidity", "A gate? How much notice? A cap on redemptions?"], ["Horizon", "The lock-up and its extension"], ["Valuation", "Who values the assets, and how often"]]},
        {"type": "note", "t": "Rule: the net return after fees and liquidity is what gets compared, not the gross. A fund returning 12% on 2/20 fees may net closer to 9%."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "استثمار ١٠٬٠٠٠٬٠٠٠ جنيه في صندوق تحوط برسوم ٢٪ إدارة و٢٠٪ أداء، وعتبة ٨٪. العائد الإجمالي للسنة ١٢٪."},
        {"type": "calc", "title": "من الإجمالي إلى الصافي", "lines": [["العائد الإجمالي ١٢٪", "١٬٢٠٠٬٠٠٠"], ["رسم الإدارة ٢٪", "٢٠٠٬٠٠٠"], ["الزائد فوق العتبة = ١٢٪ − ٨٪", "٤٪ أي ٤٠٠٬٠٠٠"], ["رسم الأداء ٢٠٪ من الزائد", "٨٠٬٠٠٠"], ["الصافي للمستثمر", "٩٢٠٬٠٠٠ أي ٩٫٢٪"]]},
        {"type": "p", "t": "ولو كان الصندوق بلا عتبة، لكان رسم الأداء ٢٤٠٬٠٠٠ والصافي ٧٦٠٬٠٠٠ أي ٧٫٦٪. ولو كان هناك شرط «أعلى قيمة تاريخية» بعد سنة خاسرة، فلا رسم أداء حتى يعود الصندوق فوق قمته السابقة. الفارق بين ٩٫٢٪ و٧٫٦٪ كله من بند واحد في العقد."},
        {"type": "note", "t": "الخلاصة: الرسوم ليست تفصيلًا؛ بند العتبة وحده يفرق ١٫٦ نقطة في هذا المثال. والسيولة تُقاس بأيام الخروج الفعلية لا بما يقوله الملخص التسويقي."}],
  "en": [{"type": "p", "t": "A 10,000,000 investment in a hedge fund with a 2% management fee and a 20% performance fee over an 8% hurdle. The gross return for the year is 12%."},
        {"type": "calc", "title": "From gross to net", "lines": [["Gross return 12%", "1,200,000"], ["Management fee 2%", "200,000"], ["Excess over the hurdle = 12% - 8%", "4%, or 400,000"], ["Performance fee, 20% of the excess", "80,000"], ["Net to the investor", "920,000, or 9.2%"]]},
        {"type": "p", "t": "Without a hurdle the performance fee would be 240,000 and the net 760,000, or 7.6%. With a high-water mark after a losing year, no performance fee is charged until the fund regains its previous peak. The gap between 9.2% and 7.6% comes from one clause."},
        {"type": "note", "t": "The takeaway: fees are not a detail; the hurdle clause alone is worth 1.6 points here. And liquidity is measured in actual exit days, not in what the marketing summary says."}]}]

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
