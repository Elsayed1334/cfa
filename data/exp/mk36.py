# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"صندوق التحوط وعاء استثماري خاص يدار بنشاط، وهدفه عائد مطلق لا عائد نسبي إلى مؤشر. ويتميز بثلاثة أشياء: مرونة في الأدوات والمراكز، ورفع مالي، وهيكل أتعاب غير تقليدي. ولهذا تُقاس مخاطرته بالمركز الفعلي لا بالتصنيف المعلن."},
  {"type":"table","title":"ما يميزه","head":["الخاصة","الأثر"],"rows":[
   ["عائد مطلق","لا يتبع مؤشرًا، فالمقارنة تكون بمعدل خالٍ من المخاطر + علاوة"],
   ["رفع مالي","يضخم العائد والمخاطرة معًا"],
   ["بيع مكشوف","يمكنه الربح من الهبوط"],
   ["أتعاب إدارة وحوافز","تخلق دافعًا للأداء وقد تخلق مخاطرة زائدة"],
   ["قيود سحب","فترة إغلاق وإشعار، لأن الأصول قد تكون غير سائلة"],
   ["إفصاح محدود","يُعوَّض بالعناية الواجبة لا بالبيانات العامة"]]},
  {"type":"note","t":"القاعدة: تصنيف الصندوق لا يصف مخاطرته. صندوقان في التصنيف نفسه قد يختلفان في الرفع والتركيز والسيولة اختلافًا يجعلهما أصلين مختلفين."}],
 "en":[
  {"type":"p","t":"A hedge fund is a private, actively managed pool whose aim is an absolute return rather than a return relative to an index. Three things set it apart: flexibility in instruments and positions, leverage, and an unconventional fee structure. Its risk is therefore read from the actual position rather than from the label it reports."},
  {"type":"table","title":"What distinguishes it","head":["Feature","Effect"],"rows":[
   ["An absolute return","It does not track an index, so the comparison is the risk-free rate plus a premium"],
   ["Leverage","Magnifies return and risk"],
   ["Short selling","It can profit from a fall"],
   ["Management and incentive fees","Create a performance incentive and can create excessive risk"],
   ["Redemption limits","A lockup and notice, because assets may be illiquid"],
   ["Limited disclosure","Replaced by due diligence rather than public data"]]},
  {"note_marker":1,"type":"note","t":"The rule: a fund's label does not describe its risk. Two funds in the same category can differ in leverage, concentration and liquidity enough to be two different assets."}]})

S.append({
 "h_ar":"التصنيفات الستة","h_en":"The six categories",
 "ar":[
  {"type":"table","title":"التصنيف","head":["التصنيف","الأمثلة","مصدر العائد"],"rows":[
   ["مرتبط بالأسهم","شراء وبيع مكشوف، محايد سوقيًا، انحياز للبيع","اختيار الأسهم والفرق بين الطويل والقصير"],
   ["الأحداث","تحكيم الاندماج، المتعثر، النشِط","إعادة تسعير بعد حدث مؤسسي"],
   ["القيمة النسبية","تحكيم السندات، تحكيم التحويلية، المدعومة بالأصول","فرق سعري بين أدوات مترابطة"],
   ["الانتهازية","الاقتصاد الكلي، العقود الآجلة المُدارة","اتجاه الأسواق والفائدة والعملات"],
   ["المتخصصة","التقلب، إعادة التأمين، السلع","مخاطرة متخصصة يصعب الحصول عليها مباشرة"],
   ["متعددة المديرين","صندوق صناديق، استراتيجيات متعددة","توزيع على مديرين ومهارات"]]},
  {"type":"p","t":"وكل تصنيف يعطي تعرضًا مختلفًا: المحايد سوقيًا يعتمد على الفرق بين مركزين لا على اتجاه السوق، وتحكيم الاندماج يعتمد على إتمام الصفقة لا على الأسعار عمومًا، والاقتصاد الكلي يعتمد على الاتجاه، والتقلب يعتمد على تسعير التقلب نفسه."},
  {"type":"calc","title":"مثال على الحياد السوقي","lines":[
   ["شراء ١٠٠ مليون وبيع مكشوف ١٠٠ مليون","إجمالي ٢٠٠ مليون"],
   ["صافي التعرض للسوق","صفر"],
   ["الرفع الإجمالي","٢ مرة"],
   ["مصدر العائد","الفرق بين السلة الطويلة والقصيرة"]]},
  {"type":"note","t":"تنبيه: الحياد السوقي ليس حيادًا عن المخاطرة. صندوق محايد سوقيًا يمكن أن يخسر كثيرًا إذا انهارت أسهمه الطويلة وارتفعت القصيرة، أو إذا ضاقت السيولة في وقت واحد على الطرفين."}],
 "en":[
  {"type":"table","title":"The categories","head":["Category","Examples","Return source"],"rows":[
   ["Equity-related","Long/short, market neutral, short bias","Stock selection and the long-short spread"],
   ["Event-driven","Merger arbitrage, distressed, activist","Repricing after a corporate event"],
   ["Relative value","Fixed income arbitrage, convertible arbitrage, asset-backed","A price gap between related instruments"],
   ["Opportunistic","Global macro, managed futures","Direction in markets, rates and currencies"],
   ["Specialist","Volatility, reinsurance, commodities","Specialist risk that is hard to access directly"],
   ["Multi-manager","Fund of funds, multi-strategy","Allocation across managers and skills"]]},
  {"type":"p","t":"Each category gives a different exposure: a market-neutral fund depends on the gap between two positions rather than the market's direction, merger arbitrage on a deal completing rather than prices in general, macro on direction, and volatility on the pricing of volatility itself."},
  {"type":"calc","title":"A market-neutral example","lines":[
   ["100 million long and 100 million short","200 million gross"],
   ["Net exposure to the market","zero"],
   ["Gross leverage","2 times"],
   ["The return source","the gap between the long and the short book"]]},
  {"type":"note","t":"A caution: market neutral is not neutral to risk. A market-neutral fund can lose heavily if its longs collapse and its shorts rise, or if liquidity tightens on both sides at once."}]})

S.append({
 "h_ar":"الأتعاب والقيود","h_en":"Fees and constraints",
 "ar":[
  {"type":"calc","title":"هيكل الأتعاب","lines":[
   ["أتعاب إدارة على الأصول","نسبة سنوية مهما كان الأداء"],
   ["حافز الأداء","نسبة من الربح فوق حد أدنى"],
   ["حد أدنى صلب","الحافز على ما يزيد عن الحد فقط"],
   ["حد أدنى لين","الحافز على كل الربح بعد تجاوز الحد"],
   ["علامة مائية عالية","لا حافز حتى يتجاوز الصندوق أعلى قيمة سابقة"]]},
  {"type":"p","t":"والعلامة المائية تحمي المستثمر من دفع حوافز مرتين على الربح نفسه: إن خسر الصندوق سنة ثم عاد إلى قيمته السابقة، فلا حافز حتى يتجاوزها. وغيابها يجعل الأتعاب ثقيلة في الأسواق المتقلبة."},
  {"type":"calc","title":"أثر القيود على المخاطرة","lines":[
   ["فترة إغلاق","تمنع الخروج في بداية الاستثمار"],
   ["إشعار سحب","مهلة قبل التنفيذ"],
   ["بوابة سحب","تقييد نسبة الخروج في وقت واحد"],
   ["النتيجة","السيولة أقل مما يظهر في التقرير الشهري"]]},
  {"type":"note","t":"قاعدة المقارنة: لا تقارن صندوقين بالعائد الصافي قبل التأكد من الحد الأدنى والعلامة المائية وفترة الإغلاق. العائد الصافي وحده يخفي اختلافًا في المخاطرة وفي السيولة."}],
 "en":[
  {"type":"calc","title":"The fee structure","lines":[
   ["A management fee on assets","an annual percentage whatever the performance"],
   ["A performance fee","a share of profit above a hurdle"],
   ["A hard hurdle","the fee applies only to what exceeds the hurdle"],
   ["A soft hurdle","the fee applies to all profit once the hurdle is passed"],
   ["A high-water mark","no fee until the fund exceeds its previous peak"]]},
  {"type":"p","t":"The high-water mark protects the investor from paying twice on the same profit: after a losing year the fund must regain its old value before any fee is due. Without it fees are heavy in volatile markets."},
  {"type":"calc","title":"How the constraints affect risk","lines":[
   ["A lockup","prevents exit at the start of the investment"],
   ["A notice period","a delay before redemption is executed"],
   ["A redemption gate","limits the share that can leave at once"],
   ["The result","liquidity lower than the monthly report suggests"]]},
  {"type":"note","t":"A comparison rule: do not compare two funds on net return before confirming the hurdle, the high-water mark and the lockup. Net return alone hides a difference in risk and in liquidity."}]})

S.append({
 "h_ar":"عوامل المخاطرة","h_en":"Factor exposures",
 "ar":[
  {"type":"p","t":"التصنيف لا يكفي لإدارة المخاطرة، فالصندوق قد يحمل تعرضات خفية لعوامل معروفة. ولهذا تُحلَّل العوائد بعوامل: السوق، والحجم، والقيمة، والزخم، والائتمان، والسيولة. والنتيجة غالبًا أن جزءًا كبيرًا من العائد الذي يبدو «مهارة» هو تعرض لعامل."},
  {"type":"calc","title":"ما يُختبر","lines":[
   ["عامل السوق","بيتا صريح أو خفي عبر مراكز مشتقة"],
   ["الحجم والقيمة والزخم","تعرضات أسهم معروفة"],
   ["الائتمان","فرق السبريد والترتيب"],
   ["السيولة","حساسية الصفقات الكبيرة للخروج"],
   ["الرفع","إجمالي مقابل صافي"]]},
  {"type":"p","t":"ومعرفة العوامل تغيّر قرار التوزيع: صندوق تحوط مرتبط بالأسهم قد لا يضيف تنويعًا إذا كان تعرضه للسوق مرتفعًا في أوقات الضغط، لأن ارتباطه يرتفع تحديدًا عندما تحتاج التنويع أكثر."},
  {"type":"note","t":"تحذير منهجي: بيانات صناديق التحوط تعاني تحيز البقاء (الصناديق الفاشلة تختفي) وتحيز الإبلاغ الاختياري. ومن يبني استنتاجاته على قاعدة بيانات بلا تعديل يبالغ في العائد ويقلل المخاطرة."}],
 "en":[
  {"type":"p","t":"A category is not enough to manage risk, since a fund may carry hidden exposures to known factors. Returns are therefore analysed by factor: the market, size, value, momentum, credit and liquidity. The result is often that a large part of what looks like skill is a factor exposure."},
  {"type":"calc","title":"What gets tested","lines":[
   ["The market factor","explicit beta or hidden through derivatives"],
   ["Size, value and momentum","known equity exposures"],
   ["Credit","spread and seniority"],
   ["Liquidity","how sensitive a large position is to exiting"],
   ["Leverage","gross against net"]]},
  {"type":"p","t":"Knowing the factors changes the allocation decision: an equity-related hedge fund may add no diversification if its market exposure rises in stress, because its correlation rises exactly when diversification is needed most."},
  {"type":"note","t":"A methodological warning: hedge fund data suffers survivorship bias, since failed funds disappear, and self-selection in reporting. Building conclusions on an unadjusted database overstates return and understates risk."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"صندوق برأس مال ١٠٠ مليون، أتعاب إدارة ١٫٥٪، وحافز ٢٠٪ فوق حد أدنى صلب ٥٪، وعلامة مائية عالية. والعائد الإجمالي للسنة ١٢٪."},
  {"type":"calc","title":"السنة الأولى","lines":[
   ["الربح الإجمالي = ١٢٪ × ١٠٠ مليون","١٢ مليونًا"],
   ["أتعاب الإدارة = ١٫٥٪ × ١٠٠ مليون","١٫٥ مليون"],
   ["الربح فوق الحد = ١٢ − ٥","٧ ملايين"],
   ["الحافز = ٢٠٪ × ٧","١٫٤ مليون"],
   ["الصافي للمستثمر = ١٢ − ١٫٥ − ١٫٤","٩٫١ ملايين أي ٩٫١٪"]]},
  {"type":"calc","title":"أثر العلامة المائية","lines":[
   ["السنة الثانية: خسارة ١٠٪ ← القيمة ٩٠ مليونًا","لا حافز"],
   ["السنة الثالثة: ربح ١٢٪ ← القيمة ١٠٠٫٨ مليون","—"],
   ["الربح فوق العلامة = ١٠٠٫٨ − ١٠٠","٠٫٨ مليون"],
   ["الحافز = ٢٠٪ × ٠٫٨","٠٫١٦ مليون"]]},
  {"type":"calc","title":"أثر التوزيع على محفظة","lines":[
   ["محفظة ٦٠/٤٠: عائد ٦٪ وتقلب ١٠٪","شارب ٠٫٦٠"],
   ["إضافة ٢٠٪ صندوق تحوط بعائد ٧٪ وتقلب ٦٪ وارتباط ٠٫٣","—"],
   ["العائد الجديد = ٠٫٨×٦ + ٠٫٢×٧","٦٫٢٪"],
   ["التقلب الجديد = جذر(٠٫٠٠٦٤ + ٠٫٠٠٠١٤٤ + ٠٫٠٠٠٥٧٦)","٨٫٤٤٪"],
   ["الشارب الجديد = ٦٫٢ ÷ ٨٫٤٤","٠٫٧٣٥"]]},
  {"type":"note","t":"لاحظ أن الإضافة رفعت العائد قليلًا وخفضت التقلب كثيرًا، فارتفع الشارب من ٠٫٦٠ إلى ٠٫٧٣٥. لكن هذا مشروط بارتباط ٠٫٣: لو ارتفع الارتباط إلى ٠٫٨ عند الضغط لاختفت معظم الفائدة، وهذا سبب وجوب قياس الارتباط في أوقات الهبوط لا في المتوسط."}],
 "en":[
  {"type":"p","t":"A fund with 100 million of capital, a 1.5% management fee, a 20% incentive above a hard 5% hurdle, and a high-water mark. The gross return for the year is 12%."},
  {"type":"calc","title":"The first year","lines":[
   ["Gross profit, 12% x 100 million","12 million"],
   ["The management fee, 1.5% x 100 million","1.5 million"],
   ["Profit above the hurdle, 12 - 5","7 million"],
   ["The incentive, 20% x 7","1.4 million"],
   ["Net to the investor, 12 - 1.5 - 1.4","9.1 million, or 9.1%"]]},
  {"type":"calc","title":"The high-water mark at work","lines":[
   ["Year two: a 10% loss, so the value is 90 million","no incentive"],
   ["Year three: a 12% gain, so the value is 100.8 million","-"],
   ["Profit above the mark, 100.8 - 100","0.8 million"],
   ["The incentive, 20% x 0.8","0.16 million"]]},
  {"type":"calc","title":"The allocation effect","lines":[
   ["A 60/40 portfolio: a 6% return and 10% volatility","a Sharpe of 0.60"],
   ["Adding 20% of a hedge fund at 7% return, 6% volatility and 0.3 correlation","-"],
   ["The new return, 0.8 x 6 + 0.2 x 7","6.2%"],
   ["The new volatility, the root of (0.0064 + 0.000144 + 0.000576)","8.44%"],
   ["The new Sharpe, 6.2 / 8.44","0.735"]]},
  {"type":"note","t":"Note that the addition raised the return a little and lowered volatility a lot, so the Sharpe rose from 0.60 to 0.735. That rests on a 0.3 correlation: at 0.8 in stress most of the benefit disappears, which is why correlation is measured in drawdowns rather than on average."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["هدف صندوق التحوط عائد مطلق لا نسبي.","ثلاث خصائص: مرونة، رفع مالي، أتعاب حوافز.","التصنيفات: أسهم، أحداث، قيمة نسبية، انتهازية، متخصصة، متعددة المديرين.","المحايد سوقيًا يعتمد على الفرق لا على الاتجاه، وليس محايدًا عن المخاطرة.","العلامة المائية تمنع الحافز حتى تجاوز أعلى قيمة سابقة.","الحد الصلب يحسب الحافز على ما يزيد عن الحد فقط.","القيود: إغلاق، إشعار، بوابات سحب — سيولة أقل من الظاهر.","تحليل العوامل: سوق، حجم، قيمة، زخم، ائتمان، سيولة.","كثير من «المهارة» تعرض لعامل.","بيانات الصناديق تعاني تحيز البقاء والإبلاغ الاختياري.","الارتباط يرتفع في أوقات الضغط فتختفي فائدة التنويع.","الرفع الإجمالي مقابل الصافي مقياسان مختلفان للمخاطرة."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["الربح الإجمالي","١٢ مليونًا"],
   ["أتعاب الإدارة","١٫٥ مليون"],
   ["الحافز","١٫٤ مليون"],
   ["الصافي","٩٫١٪"],
   ["الحافز بعد العلامة المائية","٠٫١٦ مليون"],
   ["الشارب بعد الإضافة","٠٫٧٣٥"]]}],
 "en":[
  {"type":"ul","items":["A hedge fund aims at an absolute, not a relative, return.","Three features: flexibility, leverage, an incentive fee.","Categories: equity, event-driven, relative value, opportunistic, specialist, multi-manager.","Market neutral rests on the spread rather than direction, and is not neutral to risk.","A high-water mark bars the fee until the old peak is exceeded.","A hard hurdle charges the fee only on what exceeds the hurdle.","Constraints: lockup, notice, gates, so liquidity is lower than it looks.","Factor analysis: market, size, value, momentum, credit, liquidity.","Much of what looks like skill is a factor exposure.","Fund data suffers survivorship and self-selection bias.","Correlation rises in stress, and the diversification benefit disappears.","Gross and net leverage are two different risk measures."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Gross profit","12 million"],
   ["The management fee","1.5 million"],
   ["The incentive","1.4 million"],
   ["Net","9.1%"],
   ["The incentive after the high-water mark","0.16 million"],
   ["The Sharpe after the allocation","0.735"]]}]})

AR = {
 "title":"استراتيجيات صناديق التحوط",
 "sub":"المستوى الثاني · البدائل — التصنيفات الستة ومصادر عائدها، وهيكل الأتعاب والقيود، وتحليل العوامل، وأثر التوزيع على المحفظة، بمثال رقمي كامل.",
 "tree":[
  {"t":"الخصائص","kids":["عائد مطلق","رفع مالي","بيع مكشوف","قيود سحب"]},
  {"t":"التصنيفات","kids":["أسهم","أحداث","قيمة نسبية","انتهازية","متخصصة","متعددة المديرين"]},
  {"t":"الأتعاب","kids":["إدارة","حافز","حد أدنى","علامة مائية"]},
  {"t":"المخاطرة","kids":["عوامل","تحيز البقاء","الارتباط","الرفع الإجمالي"]}],
 "mcq":[
  {"q":"هدف صندوق التحوط:","opts":["عائد مطلق","عائد نسبي للمؤشر","تتبع المؤشر","دخل ثابت"],"a":0,"why":"لا يتبع مؤشرًا."},
  {"q":"الحياد السوقي يعني:","opts":["صافي تعرض صفر للسوق","لا مخاطرة","لا رفع مالي","لا بيع مكشوف"],"a":0,"why":"الفرق بين الطويل والقصير."},
  {"q":"تحكيم الاندماج مصدر عائده:","opts":["اتجاه السوق","إتمام الصفقة","التقلب","الفائدة"],"a":1,"why":"إعادة تسعير بعد حدث."},
  {"q":"العلامة المائية:","opts":["تمنع الحافز حتى تجاوز أعلى قيمة","ترفع الأتعاب","تلغي الحد الأدنى","تحدد الإغلاق"],"a":0,"why":"حماية من الدفع مرتين."},
  {"q":"الحد الأدنى الصلب يحسب الحافز على:","opts":["كل الربح","ما يزيد عن الحد","الأصول","الخسارة"],"a":1,"why":"تعريفه."},
  {"q":"ربح ١٢ وأتعاب إدارة ١٫٥ وحافز ٢٠٪ فوق حد ٥٪:","opts":["٩٫١٪","١٠٫٥٪","١٢٪","٨٪"],"a":0,"why":"١٢ − ١٫٥ − ١٫٤."},
  {"q":"الحافز فوق علامة مائية عند ربح ٠٫٨ و٢٠٪:","opts":["٠٫١٦","٠٫٨","٠٫٠٨","١٫٦"],"a":0,"why":"٢٠٪ من الزيادة فقط."},
  {"q":"أي تصنيف يعتمد على التقلب نفسه؟","opts":["المتخصصة","الأحداث","القيمة النسبية","مرتبط بالأسهم"],"a":0,"why":"صندوق التقلب."},
  {"q":"بيانات صناديق التحوط تعاني:","opts":["تحيز البقاء والإبلاغ الاختياري","لا تحيز","دقة كاملة","شفافية زائدة"],"a":0,"why":"الفاشلة تختفي."},
  {"q":"الارتباط في أوقات الضغط:","opts":["ينخفض","يرتفع فتقل فائدة التنويع","يثبت","يصبح سالبًا"],"a":1,"why":"التنويع يخذل عند الحاجة."},
  {"q":"الرفع الإجمالي يقيس:","opts":["مجموع المراكز ÷ رأس المال","صافي التعرض ÷ رأس المال","العائد ÷ المخاطرة","الأتعاب ÷ الأصول"],"a":0,"why":"يشمل الطويل والقصير."},
  {"q":"بوابات السحب تعني:","opts":["سيولة أقل من الظاهر","سيولة أعلى","لا قيود","ضمان خروج"],"a":0,"why":"تقييد نسبة الخروج."}]}

EN = {
 "title":"Hedge fund strategies",
 "sub":"Level II · Alternatives — the six categories and their return sources, fee structure and constraints, factor analysis, and the effect of an allocation on a portfolio, with a full worked example.",
 "tree":[
  {"t":"Features","kids":["Absolute return","Leverage","Short selling","Redemption limits"]},
  {"t":"Categories","kids":["Equity","Event-driven","Relative value","Opportunistic","Specialist","Multi-manager"]},
  {"t":"Fees","kids":["Management","Incentive","Hurdle","High-water mark"]},
  {"t":"Risk","kids":["Factors","Survivorship bias","Correlation","Gross leverage"]}],
 "mcq":[
  {"q":"A hedge fund's aim is:","opts":["An absolute return","A return relative to an index","To track an index","Fixed income"],"a":0,"why":"It does not track an index."},
  {"q":"Market neutral means:","opts":["Zero net market exposure","No risk","No leverage","No short selling"],"a":0,"why":"The gap between long and short."},
  {"q":"Merger arbitrage earns from:","opts":["Market direction","A deal completing","Volatility","Interest rates"],"a":1,"why":"Repricing after an event."},
  {"q":"A high-water mark:","opts":["Bars the fee until the old peak is exceeded","Raises fees","Cancels the hurdle","Sets the lockup"],"a":0,"why":"Protection from paying twice."},
  {"q":"A hard hurdle charges the fee on:","opts":["All profit","Only what exceeds the hurdle","Assets","Losses"],"a":1,"why":"Its definition."},
  {"q":"A 12% profit, a 1.5% management fee and a 20% incentive over a 5% hurdle:","opts":["9.1%","10.5%","12%","8%"],"a":0,"why":"12 - 1.5 - 1.4."},
  {"q":"The incentive above a high-water mark on a 0.8 gain at 20%:","opts":["0.16","0.8","0.08","1.6"],"a":0,"why":"20% of the increase only."},
  {"q":"Which category depends on volatility itself?","opts":["Specialist","Event-driven","Relative value","Equity-related"],"a":0,"why":"A volatility fund."},
  {"q":"Hedge fund data suffers:","opts":["Survivorship and self-selection bias","No bias","Full accuracy","Excess transparency"],"a":0,"why":"Failed funds disappear."},
  {"q":"Correlation in stress:","opts":["Falls","Rises, cutting the diversification benefit","Stays fixed","Turns negative"],"a":1,"why":"Diversification fails when needed."},
  {"q":"Gross leverage measures:","opts":["Total positions / capital","Net exposure / capital","Return / risk","Fees / assets"],"a":0,"why":"It counts longs and shorts."},
  {"q":"Redemption gates mean:","opts":["Liquidity lower than it appears","Higher liquidity","No constraints","A guaranteed exit"],"a":0,"why":"They cap the share leaving at once."}]}

out = {
 "slug":"cf2-36",
 "crumb_ar":"المستوى الثاني · البدائل",
 "crumb_en":"Level II · Alternatives",
 "chips":[["الفكرة ببساطة","The idea"],["التصنيفات","The categories"],["الأتعاب والقيود","Fees"],["عوامل المخاطرة","Factors"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-36.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
