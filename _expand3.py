# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-59'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "اليونانيون أدوات إدارة لا أرقامًا للحفظ: دلتا تحوّل مركز الخيار إلى مكافئ في الأصل، وجاما تخبرك بأن الدلتا نفسها ستتغير، وفيجا تقيس التعرض للتقلب، وثيتا تقيس تكلفة الوقت، ورو تقيس التعرض لسعر الفائدة. مدير المحفظة يستخدمها لبناء تحوط متوازن لا ليتنبأ بالاتجاه."},
        {"type": "table", "title": "من يتحمل ماذا", "head": ["اليوناني", "المشتري", "البائع (الكاتب)"], "rows": [["دلتا", "موجب في الشراء وسالب في البيع", "معاكس"], ["جاما", "موجب", "سالب"], ["ثيتا", "سالب: يدفع الوقت", "موجب: يقبض الوقت"], ["فيجا", "موجب", "سالب"]]},
        {"type": "note", "t": "قاعدة: التحوط بالدلتا وحده يفقد توازنه كلما تحرك الأصل، لأن الجاما تغيّر الدلتا. التحوط يحتاج إعادة موازنة لا ضبطًا واحدًا."}],
  "en": [{"type": "p", "t": "The Greeks are management tools rather than numbers to memorise: delta turns an option position into an equivalent position in the underlying, gamma says the delta itself will move, vega measures exposure to volatility, theta the cost of time, and rho exposure to the interest rate. A portfolio manager uses them to build a balanced hedge, not to forecast direction."},
        {"type": "table", "title": "Who carries what", "head": ["Greek", "Buyer", "Writer"], "rows": [["Delta", "Positive on a call, negative on a put", "The opposite"], ["Gamma", "Positive", "Negative"], ["Theta", "Negative: pays for time", "Positive: collects time"], ["Vega", "Positive", "Negative"]]},
        {"type": "note", "t": "Rule: a delta hedge loses balance as soon as the underlying moves, because gamma changes the delta. Hedging needs rebalancing, not one setting."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "سهم بسعر ١٠٠ جنيه، وخيار شراء بسعر تنفيذ ١٠٠ وعلاوة ٥ جنيهات، ودلتا ٠٫٥٥ وجاما ٠٫٠٤ وفيجا ٠٫١٢ وثيتا −٠٫٠٣ يوميًا."},
        {"type": "calc", "title": "ما يحدث في يوم", "lines": [["السهم يرتفع ٢ جنيه", "١٠٢"], ["أثر دلتا: ٠٫٥٥ × ٢", "+١٫١٠ جنيه للخيار"], ["الدلتا الجديدة = ٠٫٥٥ + ٠٫٠٤ × ٢", "٠٫٦٣"], ["تقلب يرتفع ١٪: ٠٫١٢ × ١", "+٠٫١٢"], ["عشرة أيام ثيتا: −٠٫٠٣ × ١٠", "−٠٫٣٠"]]},
        {"type": "p", "t": "لحماية مركز بيع ١٠٠ خيار، يحتاج البائع شراء ٥٥ سهمًا (١٠٠ × ٠٫٥٥) ليكون محايدًا بالدلتا. وبعد ارتفاع السهم إلى ١٠٢ صارت الدلتا ٠٫٦٣، فيلزمه ٦٣ سهمًا أي شراء ٨ أسهم إضافية. هذا هو معنى إعادة الموازنة: تكلفة متكررة تُدفع مقابل بقاء المركز محايدًا."},
        {"type": "note", "t": "الخلاصة: الدلتا وحدها لا تكفي، والجاما تفسر تكلفة إعادة الموازنة، وثيتا تشرح لماذا يخسر مشتري الخيار إذا لم يتحرك السهم."}],
  "en": [{"type": "p", "t": "A stock at 100, a call struck at 100 priced at 5, with delta 0.55, gamma 0.04, vega 0.12 and theta -0.03 a day."},
        {"type": "calc", "title": "What one day does", "lines": [["The stock rises 2", "102"], ["Delta effect: 0.55 x 2", "+1.10 on the call"], ["New delta = 0.55 + 0.04 x 2", "0.63"], ["Volatility up 1%: 0.12 x 1", "+0.12"], ["Ten days of theta: -0.03 x 10", "-0.30"]]},
        {"type": "p", "t": "To hedge a short position in 100 calls the writer buys 55 shares (100 x 0.55) to be delta neutral. After the stock moves to 102 the delta is 0.63, so 63 shares are needed, an extra 8. That is what rebalancing means: a recurring cost paid to keep the position neutral."},
        {"type": "note", "t": "The takeaway: delta alone is not enough; gamma explains the cost of rebalancing, and theta explains why a call buyer loses when the stock does not move."}]}]

S['cf1-58'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قبل شراء خيار يُحسب ثلاثة أرقام: أقصى خسارة (العلاوة)، ونقطة التعادل، والتكلفة اليومية للوقت. ومن يبيع الخيار يحسب العكس: أقصى ما يقبضه هو العلاوة، وأقصى ما يخسره مفتوح في خيار الشراء العاري."},
        {"type": "table", "title": "حساب سريع عند الاستحقاق", "head": ["المركز", "الربح", "نقطة التعادل"], "rows": [["شراء call", "max(0، السعر − التنفيذ) − العلاوة", "التنفيذ + العلاوة"], ["بيع call", "العلاوة − max(0، السعر − التنفيذ)", "التنفيذ + العلاوة"], ["شراء put", "max(0، التنفيذ − السعر) − العلاوة", "التنفيذ − العلاوة"], ["بيع put", "العلاوة − max(0، التنفيذ − السعر)", "التنفيذ − العلاوة"]]},
        {"type": "note", "t": "قاعدة: العلاوة تُدفع مرة وتُستهلك بالوقت. خيار صحيح الاتجاه لكنه انتهى قبل الحركة خسارة كاملة، وليس «صفقة على وشك»."}],
  "en": [{"type": "p", "t": "Before buying an option, three numbers are computed: the maximum loss (the premium), the break-even, and the daily cost of time. A writer computes the reverse: the most to be collected is the premium, and the loss is open-ended on a naked call."},
        {"type": "table", "title": "Quick maths at expiry", "head": ["Position", "Profit", "Break-even"], "rows": [["Long call", "max(0, price - strike) - premium", "Strike + premium"], ["Short call", "Premium - max(0, price - strike)", "Strike + premium"], ["Long put", "max(0, strike - price) - premium", "Strike - premium"], ["Short put", "Premium - max(0, strike - price)", "Strike - premium"]]},
        {"type": "note", "t": "Rule: the premium is paid once and consumed by time. An option that was right on direction but expired before the move is a total loss, not a near miss."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "خيار شراء بسعر تنفيذ ٥٠ وعلاوة ٤ جنيهات، وخيار بيع بسعر تنفيذ ٥٠ وعلاوة ٣ جنيهات، والسهم عند ٥٥ جنيهًا."},
        {"type": "calc", "title": "الربح والقيمة", "lines": [["call: قيمة جوهرية = ٥٥ − ٥٠", "٥ جنيهات"], ["call: ربح لو نُفذ الآن = ٥ − ٤", "١ جنيه"], ["call: نقطة التعادل", "٥٤ جنيهًا"], ["put عند ٥٥: جوهرية", "صفر (خارج النقود)"], ["قيمة الخيار ٧ = جوهرية ٥ + زمنية ٢", "٧ جنيهات"]]},
        {"type": "p", "t": "لو انتهى الخيار والسهم عند ٦٠، ربح حامل call = ٦ جنيهات (١٠ − ٤)، وربح كاتب الخيار = ٤ جنيهات كحد أقصى. ولو هبط السهم إلى ٤٠، خسر حامل call العلاوة ٤ كاملة، وربح حامل put = (٥٠ − ٤٠) − ٣ = ٧ جنيهات، ونقطة تعادله ٤٧."},
        {"type": "note", "t": "الخلاصة: ٢ جنيه قيمة زمنية في هذا المثال تُدفع مقابل احتمال حركة قبل الاستحقاق؛ فإن لم تحدث، تُستهلك بالكامل."}],
  "en": [{"type": "p", "t": "A call struck at 50 priced at 4, a put struck at 50 priced at 3, with the stock at 55."},
        {"type": "calc", "title": "Profit and value", "lines": [["Call intrinsic value = 55 - 50", "5"], ["Call profit if exercised now = 5 - 4", "1"], ["Call break-even", "54"], ["Put at 55: intrinsic", "Zero, out of the money"], ["An option at 7 = 5 intrinsic + 2 time value", "7"]]},
        {"type": "p", "t": "If the option expires with the stock at 60, the call holder makes 6 (10 - 4) and the writer keeps 4 at most. If the stock falls to 40, the call holder loses the whole 4 premium, and the put holder makes (50 - 40) - 3 = 7, with a break-even of 47."},
        {"type": "note", "t": "The takeaway: the 2 of time value here is paid for the chance of a move before expiry; if it does not happen, it is consumed in full."}]}]

S['cf1-56'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "اختيار الأداة يتبع الحاجة: من يريد تثبيت سعر يعرف اليوم يستخدم عقدًا آجلًا أو مستقبليًا، ومن يريد حماية من حركة سيئة مع الاحتفاظ بفائدة الحركة الجيدة يشتري خيارًا، ومن يريد تحويل فائدة متغيرة إلى ثابتة يستخدم مبادلة. والأداة الأرخص ليست دائمًا المناسبة."},
        {"type": "table", "title": "أي أداة لحاجة", "head": ["الحاجة", "الأداة", "الثمن"], "rows": [["تثبيت سعر صرف أو سلعة", "عقد آجل أو مستقبلي", "لا علاوة، لكن تُلزم بالسعر"], ["حماية من الهبوط مع الاحتفاظ بالصعود", "خيار بيع", "علاوة"], ["تحويل فائدة متغيرة إلى ثابتة", "مبادلة فائدة", "فرق يُدفع أو يُقبض"], ["مقايضة تدفقات عملتين", "مبادلة عملات", "فرق سعري"]]},
        {"type": "note", "t": "قاعدة: العقد الآجل يلغي التقلب في الاتجاهين، والخيار يقطعه من جهة واحدة بعلاوة. من يشتكي أن التحوط «خسّره» عند تحسن السعر اختار الأداة الخطأ لحاجته."}],
  "en": [{"type": "p", "t": "The tool follows the need: fixing a price known today calls for a forward or future, protection against an adverse move while keeping the favourable one calls for an option, and converting a floating rate to a fixed one calls for a swap. The cheapest instrument is not always the fitting one."},
        {"type": "table", "title": "Which tool for which need", "head": ["The need", "The tool", "Its price"], "rows": [["Fix a currency or commodity price", "Forward or future", "No premium, but the price binds"], ["Protect against a fall, keep the rise", "Put option", "A premium"], ["Turn a floating rate into fixed", "Interest rate swap", "A difference paid or received"], ["Exchange cash flows in two currencies", "Currency swap", "The rate differential"]]},
        {"type": "note", "t": "Rule: a forward removes volatility both ways, an option cuts it on one side for a premium. Someone who complains the hedge “cost them” when the price improved chose the wrong tool for their need."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "شركة ستسدد ١٬٠٠٠٬٠٠٠ دولار بعد ثلاثة أشهر. السعر اليوم ٥٫٠٠ جنيهات للدولار، وتخشى ارتفاعه إلى ٥٫٢٠."},
        {"type": "calc", "title": "ثلاثة سيناريوهات", "lines": [["بدون تحوط والسعر ٥٫٢٠", "٥٬٢٠٠٬٠٠٠ جنيه"], ["عقد آجل بسعر ٥٫٠٥", "٥٬٠٥٠٬٠٠٠ جنيه ثابتة"], ["الوفر مقابل السيناريو الأول", "١٥٠٬٠٠٠ جنيه"], ["لو هبط السعر إلى ٤٫٩٠", "٥٬٠٥٠٬٠٠٠ مقابل ٤٬٩٠٠٬٠٠٠ أي تكلفة ١٥٠٬٠٠٠"]]},
        {"type": "p", "t": "العقد الآجل ثبّت التكلفة عند ٥٬٠٥٠٬٠٠٠ جنيه في الحالتين، فصار السعر معروفًا للميزانية. ولو أرادت الشركة الاحتفاظ بفائدة الهبوط، لاشترت خيار شراء بسعر تنفيذ ٥٫٠٥ بعلاوة (مثلًا ٠٫٠٦ جنيه للدولار أي ٦٠٬٠٠٠ جنيه): تدفع ٦٠٬٠٠٠ مقدمًا، وتحتفظ بفائدة أي هبوط تحت ٥٫٠٥."},
        {"type": "note", "t": "الخلاصة: التحوط لا يضمن أفضل سعر، بل يضمن سعرًا معروفًا. والاختيار بين الآجل والخيار قرار سياسة مالية مكتوبة قبل الحدث لا بعده."}],
  "en": [{"type": "p", "t": "A company will pay 1,000,000 dollars in three months. The rate today is 5.00 to the dollar, and it fears a rise to 5.20."},
        {"type": "calc", "title": "Three scenarios", "lines": [["No hedge at 5.20", "5,200,000"], ["A forward at 5.05", "5,050,000, fixed"], ["The saving against the first scenario", "150,000"], ["If the rate falls to 4.90", "5,050,000 against 4,900,000, a cost of 150,000"]]},
        {"type": "p", "t": "The forward fixes the cost at 5,050,000 either way, so the budget knows the number. Had the company wanted to keep the benefit of a fall, it would buy a call struck at 5.05 for a premium (say 0.06 a dollar, or 60,000): pay 60,000 now and keep the benefit of any move below 5.05."},
        {"type": "note", "t": "The takeaway: hedging does not guarantee the best rate, it guarantees a known one. Choosing between a forward and an option is a written treasury policy decision taken before the event."}]}]

S['cf1-54'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "تحليل الائتمان يُبنى من أعلى لأسفل: بيئة القطاع، ثم موقع المُصدر فيه، ثم الأرقام، ثم الشروط القانونية للسند (الضمانات، التبعية، قيود الإصدار الإضافي). والتصنيف يجمع كل ذلك في رمز، لكنه رأي بتاريخ، وليس ضمانًا للمستقبل."},
        {"type": "table", "title": "ما يحرك التصنيف", "head": ["العامل", "أثره"], "rows": [["الرفع", "ارتفاعه يخفض التصنيف"], ["تغطية الفائدة", "انخفاضها يخفض التصنيف"], ["استقرار التدفق", "التذبذب يخفض التصنيف"], ["الضمانات والتبعية", "الضمان يرفع، والتبعية تخفض"], ["حوكمة وإفصاح", "الضعف يخفض"]]},
        {"type": "note", "t": "قاعدة: التصنيف ليس بديلًا عن التحليل. وكالة التصنيف قد تتأخر عن السوق، والمستثمر يقرأ الأرقام والتغطية بنفسه."}],
  "en": [{"type": "p", "t": "Credit analysis runs top-down: the sector's environment, the issuer's place in it, the numbers, then the bond's legal terms (security, subordination, limits on further issuance). A rating gathers all of that into a symbol, but it is an opinion dated to a moment, not a guarantee."},
        {"type": "table", "title": "What moves a rating", "head": ["Factor", "Its effect"], "rows": [["Leverage", "Higher lowers the rating"], ["Interest coverage", "Lower lowers the rating"], ["Cash flow stability", "Volatility lowers it"], ["Security and subordination", "Security raises it, subordination lowers it"], ["Governance and disclosure", "Weakness lowers it"]]},
        {"type": "note", "t": "Rule: a rating is not a substitute for analysis. Agencies can lag the market, and the investor reads the numbers and coverage directly."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "شركة: EBITDA ٣٠٠٬٠٠٠ جنيه، فائدة سنوية ١٠٠٬٠٠٠، دين ١٬٠٠٠٬٠٠٠، وتدفق حر ١٢٠٬٠٠٠."},
        {"type": "calc", "title": "المقاييس", "lines": [["الرفع = ١٬٠٠٠٬٠٠٠ ÷ ٣٠٠٬٠٠٠", "٣٫٣٣ مرة"], ["التغطية = ٣٠٠٬٠٠٠ ÷ ١٠٠٬٠٠٠", "٣٫٠ مرة"], ["التدفق الحر ÷ الدين = ١٢٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠", "١٢٪"], ["لو هبط EBITDA ٢٠٪ إلى ٢٤٠٬٠٠٠", "التغطية ٢٫٤ والرفع ٤٫١٧"]]},
        {"type": "p", "t": "الأرقام الحالية تقع في نطاق الفئة الاستثمارية المتوسطة. لكن اختبار الضغط يكشف الهشاشة: هبوط ٢٠٪ في EBITDA يرفع الرفع إلى ٤٫١٧ ويخفض التغطية إلى ٢٫٤، وهو ما يضع المُصدر عند حدّ الفئتين. ولهذا يُقاس الائتمان بسيناريو هبوط لا بالرقم الحالي وحده."},
        {"type": "note", "t": "الخلاصة: الرفع والتغطية يُقرآن معًا ومع سيناريو ضغط. رقم واحد في سنة جيدة لا يصف قدرة السداد في سنة سيئة."}],
  "en": [{"type": "p", "t": "A company with EBITDA of 300,000, annual interest of 100,000, debt of 1,000,000 and free cash flow of 120,000."},
        {"type": "calc", "title": "The measures", "lines": [["Leverage = 1,000,000 / 300,000", "3.33 times"], ["Coverage = 300,000 / 100,000", "3.0 times"], ["Free cash flow / debt = 120,000 / 1,000,000", "12%"], ["If EBITDA falls 20% to 240,000", "Coverage 2.4 and leverage 4.17"]]},
        {"type": "p", "t": "Today's figures sit in the middle investment-grade range. A stress test exposes the fragility: a 20% fall in EBITDA lifts leverage to 4.17 and cuts coverage to 2.4, putting the issuer at the boundary between the two categories. Credit is therefore measured under a downside scenario, not on the current number alone."},
        {"note": "", "t": "The takeaway: leverage and coverage are read together and alongside a stress scenario. One number in a good year does not describe repayment capacity in a bad one."}]}]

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
