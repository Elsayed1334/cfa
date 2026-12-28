# -*- coding: utf-8 -*-
import json, os
CH = [['الفكرة ببساطة','The idea'],['الأدوات','The tools'],['مثال تطبيقي','Applied example'],['أخطاء شائعة','Common mistakes'],['أسئلة','Questions']]
def dump(slug, crumb_ar, crumb_en, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, secs, mcq_ar, mcq_en, src_ar, src_en, chips=None):
    d = {"slug":slug,"crumb_ar":crumb_ar,"crumb_en":crumb_en,"chips":chips or CH,"sections":secs,
         "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
         "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
         "source_ar":src_ar,"source_en":src_en}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), len(mcq_ar), len(mcq_en), len(secs))
SRC_AR = "منهج CFA Institute الرسمي — المستوى الثالث، %s. الشرح والأمثلة والأسئلة من تأليفنا، ولا ننقل نصوص المعهد ولا أسئلة امتحاناته. وأي رقم رسمي يُقرأ من صفحة المعهد الرسمية: https://www.cfainstitute.org/programs/cfa-program"
SRC_EN = "Official CFA Institute curriculum, Level III, %s. Explanations, examples and questions are ours, with no Institute text or exam question reproduced. Any official figure is read from the Institute page: https://www.cfainstitute.org/programs/cfa-program"
CR_AR = "المستوى الثالث · إدارة المحافظ"; CR_EN = "Level III · Portfolio management"

# ---- cf3-04 ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"إدارة المخاطر في المحفظة ليست تجنب الخسارة، بل معرفة الخسارة المحتملة قبل حدوثها، وتحديد ما يُقبل منها وما يُغطى وما يُترك. والمشتقات أداة لتغيير شكل الخطر لا لإلغائه."},
 {"type":"table","title":"ثلاث خطوات","head":["الخطوة","الأداة"],"rows":[
  ["قياس الخطر","قيمة معرضة للخطر، تتبع أثر، تحليل سيناريو"],
  ["تحديد الحد","حد أقصى للخسارة أو للانحراف"],
  ["الاستجابة","تغطية بمشتقات، تنويع، تقليل حجم"]]},
 {"type":"note","t":"قاعدة: التغطية الكاملة تلغي الخطر الخاص بالسعر وتترك خطرًا آخر: أساسي أو سيولة أو طرف مقابل. لا توجد حالة بلا خطر، بل تبديل بين أنواعه."}],
 "en":[{"type":"p","t":"Risk management in a portfolio is not the avoidance of loss but knowing the likely loss before it happens, and deciding what is accepted, what is hedged and what is left. Derivatives change the shape of risk rather than remove it."},
 {"type":"table","title":"Three steps","head":["Step","Tool"],"rows":[
  ["Measure the risk","Value at risk, tracking error, scenario analysis"],
  ["Set the limit","A maximum loss or deviation"],
  ["Respond","Hedge with derivatives, diversify, reduce size"]]},
 {"type":"note","t":"The rule: a full hedge removes price risk and leaves another risk: basis, liquidity or counterparty. There is no risk-free state, only a swap between kinds of risk."}]})

S.append({"h_ar":"الأدوات","h_en":"The tools","ar":[
 {"type":"p","t":"قيمة معرضة للخطر تجيب على سؤال واحد: بأي خسارة قد أُفاجأ في يوم عادي عند مستوى ثقة محدد؟ وهي لا تقول شيئًا عن حجم الخسارة في يوم غير عادي، ولهذا تُستكمل بتحليل السيناريو والاختبارات الحادة."},
 {"type":"table","title":"أدوات وأدوارها","head":["الأداة","ما تقوله","حدها"],"rows":[
  ["قيمة معرضة للخطر","خسارة عند مستوى ثقة","تفترض توزيعًا وتُخفي الذيل"],
  ["تتبع أثر","انحراف عن المعيار","لا يقيس الخطر المطلق"],
  ["تحليل سيناريو","أثر صدمة محددة","يعتمد على اختيار السيناريو"],
  ["العقود الآجلة","تثبيت سعر أو تعديل بيتا","خطر أساسي وهامش"],
  ["المقايضة","تبديل نوع التدفق","خطر طرف مقابل"]]},
 {"type":"p","t":"وعدد العقود اللازم لتعديل حساسية المحفظة يُحسب من بيتا المحفظة وقيمتها وقيمة العقد. وإن كانت بيتا أعلى من المستهدف، يُباع عدد عقود، وإن كانت أقل، يُشترى."},
 {"type":"note","t":"وسؤال متكرر: هل التغطية تحسن العائد؟ لا بالضرورة. التغطية تُحسّن التوافق بين الخطر الذي تتحمله والخطر الذي وافق عليه العميل، وهذا هو المطلوب."}],
 "en":[{"type":"p","t":"Value at risk answers one question: what loss might surprise me on an ordinary day at a given confidence level? It says nothing about the size of a loss on an extraordinary day, so it is supplemented with scenario analysis and stress tests."},
 {"type":"table","title":"Tools and their roles","head":["Tool","What it says","Its limit"],"rows":[
  ["Value at risk","A loss at a confidence level","Assumes a distribution and hides the tail"],
  ["Tracking error","Deviation from the benchmark","Does not measure absolute risk"],
  ["Scenario analysis","The effect of a defined shock","Depends on the scenario chosen"],
  ["Futures","Fixing a price or adjusting beta","Basis and margin risk"],
  ["Swaps","Exchanging the type of cash flow","Counterparty risk"]]},
 {"type":"p","t":"The number of contracts needed to adjust a portfolio's sensitivity is derived from the portfolio's beta, its value and the contract value. Where beta is above target, contracts are sold; where it is below, bought."},
 {"type":"note","t":"A recurring question: does hedging improve return? Not necessarily. Hedging aligns the risk borne with the risk the client agreed to, and that is the objective."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"محفظة قيمتها ١٠٠٬٠٠٠٬٠٠٠، وتقلب يومي ١٫٢٪، ومستوى الثقة ٩٥٪ يعني معامل ١٫٦٥."},
 {"type":"calc","title":"قيمة معرضة للخطر","lines":[
  ["قيمة المحفظة","١٠٠٬٠٠٠٬٠٠٠"],
  ["التقلب اليومي","١٫٢٪"],
  ["المعامل عند ٩٥٪","١٫٦٥"],
  ["القيمة المعرضة = ١٠٠ × ١٫٢٪ × ١٫٦٥","١٬٩٨٠٬٠٠٠"],
  ["المعنى","خسارة يومية محتملة تُتجاوز في ٥٪ من الأيام"]]},
 {"type":"p","t":"ولتعديل حساسية المحفظة: بيتا الحالية ١٫٢ والمستهدفة ٠٫٨، وقيمة العقد الآجل ٢٥٠٬٠٠٠."},
 {"type":"calc","title":"عدد العقود","lines":[
  ["الفرق في بيتا = ١٫٢ − ٠٫٨","٠٫٤"],
  ["قيمة المحفظة × الفرق = ١٠٠٬٠٠٠٬٠٠٠ × ٠٫٤","٤٠٬٠٠٠٬٠٠٠"],
  ["قيمة العقد","٢٥٠٬٠٠٠"],
  ["عدد العقود = ٤٠٬٠٠٠٬٠٠٠ ÷ ٢٥٠٬٠٠٠","١٦٠ عقدًا تُباع"],
  ["الأثر","خفض الحساسية إلى ٠٫٨"]]},
 {"type":"note","t":"القراءة: ١٬٩٨٠٬٠٠٠ خسارة يومية محتملة و١٦٠ عقدًا لتعديل الحساسية. الرقمان لا يلغيان الخطر بل يحددان مقداره وما يُفعل به."}],
 "en":[{"type":"p","t":"A portfolio worth 100,000,000 with daily volatility of 1.2%; a 95% confidence level corresponds to a factor of 1.65."},
 {"type":"calc","title":"Value at risk","lines":[
  ["Portfolio value","100,000,000"],
  ["Daily volatility","1.2%"],
  ["The factor at 95%","1.65"],
  ["VaR = 100 x 1.2% x 1.65","1,980,000"],
  ["Meaning","A daily loss likely to be exceeded on 5% of days"]]},
 {"type":"p","t":"To adjust sensitivity: current beta 1.2, target 0.8, and the futures contract value is 250,000."},
 {"type":"calc","title":"The number of contracts","lines":[
  ["Change in beta = 1.2 - 0.8","0.4"],
  ["Portfolio value x the change = 100,000,000 x 0.4","40,000,000"],
  ["Contract value","250,000"],
  ["Contracts = 40,000,000 / 250,000","160 contracts sold"],
  ["The effect","Sensitivity reduced to 0.8"]]},
 {"type":"note","t":"The reading: 1,980,000 of likely daily loss and 160 contracts to adjust sensitivity. Neither number removes risk; they define its size and what to do with it."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["قيمة معرضة للخطر تقيس أسوأ حالة","تقيس حالة عند مستوى ثقة"],
  ["التغطية تلغي الخطر","تبدل نوعه"],
  ["بيتا المستهدفة تُهمل في عدد العقود","أساس الحساب"],
  ["العقود الآجلة بلا مخاطر","هامش وخطر أساسي"],
  ["الاختبارات الحادة بديل عن القياس","مكملة له"]]},
 {"type":"p","t":"واحفظ التسلسل: قِس، حدّد، استجب، ثم راقب. وأي استجابة بلا قياس هي قرار بلا أساس، وأي قياس بلا حد هو معلومة بلا أثر."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["VaR measures the worst case","It measures a case at a confidence level"],
  ["Hedging removes risk","It swaps its type"],
  ["Target beta is ignored in the contract count","It is the basis of the calculation"],
  ["Futures carry no risk","Margin and basis risk"],
  ["Stress tests replace measurement","They supplement it"]]},
 {"type":"p","t":"Learn the sequence: measure, set a limit, respond, then monitor. A response without measurement is a decision without a basis, and a measurement without a limit is information with no effect."}]})

dump('cf3-04', CR_AR, CR_EN, "إدارة المخاطر والمشتقات في المحفظة", "قيمة معرضة للخطر، وتعديل الحساسية، وحدود التغطية",
 "Risk management and derivatives in the portfolio", "Value at risk, adjusting sensitivity, and the limits of hedging",
 [{"t":"الخطوات","kids":["قياس","حد","استجابة","متابعة"]},{"t":"الأدوات","kids":["VaR","تتبع أثر","سيناريو","آجلة","مقايضة"]},{"t":"المخاطر الباقية","kids":["أساسي","سيولة","طرف مقابل"]}],
 [{"t":"Steps","kids":["Measure","Limit","Respond","Monitor"]},{"t":"Tools","kids":["VaR","Tracking error","Scenarios","Futures","Swaps"]},{"t":"Residual risks","kids":["Basis","Liquidity","Counterparty"]}],
 S,
 [{"q":"قيمة معرضة للخطر تعني:","opts":["خسارة محتملة عند مستوى ثقة","أسوأ خسارة ممكنة","العائد المتوقع","الأتعاب"],"a":0,"why":"مستوى ثقة لا أسوأ حالة."},
  {"q":"١٠٠٬٠٠٠٬٠٠٠ × ١٫٢٪ × ١٫٦٥ يساوي:","opts":["١٬٩٨٠٬٠٠٠","١٬٢٠٠٬٠٠٠","١٬٦٥٠٬٠٠٠","١٩٨٬٠٠٠"],"a":0,"why":"حاصل الضرب."},
  {"q":"فرق بيتا ٠٫٤ على ١٠٠٬٠٠٠٬٠٠٠ يساوي:","opts":["٤٠٬٠٠٠٬٠٠٠","٤٬٠٠٠٬٠٠٠","٤٠٠٬٠٠٠","١٠٬٠٠٠٬٠٠٠"],"a":0,"why":"الفرق × القيمة."},
  {"q":"٤٠٬٠٠٠٬٠٠٠ ÷ ٢٥٠٬٠٠٠ يعني:","opts":["١٦٠ عقدًا","١٦ عقدًا","١٦٠٠ عقد","٤٠ عقدًا"],"a":0,"why":"قيمة العقد."},
  {"q":"التغطية الكاملة:","opts":["تبدل نوع الخطر","تلغي الخطر","تزيد العائد","تلغي السيولة"],"a":0,"why":"خطر أساسي وطرف مقابل."},
  {"q":"تتبع أثر يقيس:","opts":["الانحراف عن المعيار","الخطر المطلق","السيولة","الأتعاب"],"a":0,"why":"انحراف نسبي."},
  {"q":"الاختبارات الحادة:","opts":["مكملة لقيمة معرضة للخطر","بديل عنها","غير لازمة","تقيس العائد"],"a":0,"why":"تكشف الذيل."},
  {"q":"بيع عقود آجلة يخفض:","opts":["الحساسية للسوق","السيولة","الأتعاب","التنويع"],"a":0,"why":"تعديل بيتا."}],
 [{"q":"Value at risk means:","opts":["A likely loss at a confidence level","The worst possible loss","The expected return","The fee"],"a":0,"why":"A confidence level, not the worst case."},
  {"q":"100,000,000 x 1.2% x 1.65 equals:","opts":["1,980,000","1,200,000","1,650,000","198,000"],"a":0,"why":"The product."},
  {"q":"A beta change of 0.4 on 100,000,000 equals:","opts":["40,000,000","4,000,000","400,000","10,000,000"],"a":0,"why":"The change times the value."},
  {"q":"40,000,000 / 250,000 means:","opts":["160 contracts","16 contracts","1,600 contracts","40 contracts"],"a":0,"why":"The contract value."},
  {"q":"A full hedge:","opts":["Swaps the type of risk","Removes risk","Raises return","Removes liquidity"],"a":0,"why":"Basis and counterparty risk remain."},
  {"q":"Tracking error measures:","opts":["Deviation from the benchmark","Absolute risk","Liquidity","Fees"],"a":0,"why":"A relative deviation."},
  {"q":"Stress tests:","opts":["Supplement value at risk","Replace it","Are unnecessary","Measure return"],"a":0,"why":"They reveal the tail."},
  {"q":"Selling futures reduces:","opts":["Sensitivity to the market","Liquidity","Fees","Diversification"],"a":0,"why":"It adjusts beta."}],
 SRC_AR % "إدارة المخاطر والمشتقات في المحفظة", SRC_EN % "risk management and derivatives in the portfolio")

# ---- cf3-05 ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قياس الأداء يجيب على سؤالين مختلفين: ماذا حقق المدير فعلًا (عائد موزون بالزمن)، وماذا حقق العميل على أمواله (عائد موزون بالمال). الأول يقيس المهارة، والثاني يقيس التجربة."},
 {"type":"table","title":"الفرق","head":["المقياس","ما يقيسه","يُستخدم في"],"rows":[
  ["موزون بالزمن","أداء المدير بلا أثر التدفقات","تقييم المهارة"],
  ["موزون بالمال","عائد أموال العميل الفعلي","تقييم النتيجة للعميل"],
  ["مقارن بالمعيار","القيمة المضافة","الحكم على التميز"],
  ["الانتساب","مصدر الفرق: تخصيص أم اختيار","تصحيح المسار"]]},
 {"type":"note","t":"قاعدة: العائد الموزون بالزمن هو المقياس الصحيح لمقارنة مديرين، لأن التدفقات قرار العميل لا قرار المدير."}],
 "en":[{"type":"p","t":"Performance measurement answers two different questions: what did the manager actually produce (time-weighted return), and what did the client earn on their money (money-weighted return). The first measures skill, the second measures experience."},
 {"type":"table","title":"The difference","head":["Measure","What it measures","Used for"],"rows":[
  ["Time-weighted","Manager performance free of flows","Assessing skill"],
  ["Money-weighted","The actual return on the client's money","Assessing the client outcome"],
  ["Benchmark relative","Value added","Judging excellence"],
  ["Attribution","Source of the gap: allocation or selection","Correcting course"]]},
 {"type":"note","t":"The rule: the time-weighted return is the right measure for comparing managers, because the flows are the client's decision rather than the manager's."}]})

S.append({"h_ar":"الأدوات","h_en":"The tools","ar":[
 {"type":"p","t":"الانتساب يفصل الفرق عن المعيار إلى قرار تخصيص (وزن فئة مختلف) وقرار اختيار (أوراق مختلفة داخل الفئة). والفصل هو ما يسمح بتصحيح السبب لا النتيجة."},
 {"type":"table","title":"نسبتان تُسألان كثيرًا","head":["النسبة","المعادلة","المعنى"],"rows":[
  ["شارب","(عائد − خالي خطر) ÷ انحراف معياري","عائد لكل وحدة خطر كلي"],
  ["إنفورميشن","(عائد − معيار) ÷ تتبع أثر","عائد لكل وحدة خطر نسبي"],
  ["تريبور","عائد ÷ بيتا","عائد لكل وحدة خطر منهجي"]]},
 {"type":"p","t":"ونسبة شارب لا تصلح لمحفظة صغيرة مبنية على قيد مطلق، ولا لمقارنة محافظ بأهداف مختلفة. النسبة أداة مقارنة لا حكم نهائي."},
 {"type":"note","t":"وسؤال متكرر: هل العائد الأعلى يعني أداءً أفضل؟ لا، قبل تعديله بالخطر وبالمعيار. والأداء يُقاس بالقيمة المضافة لا بالرقم وحده."}],
 "en":[{"type":"p","t":"Attribution separates the gap to the benchmark into an allocation decision (a different weight per class) and a selection decision (different securities within a class). Separating them allows correcting the cause rather than the result."},
 {"type":"table","title":"Two ratios often examined","head":["Ratio","Formula","Meaning"],"rows":[
  ["Sharpe","(Return - risk free) / standard deviation","Return per unit of total risk"],
  ["Information","(Return - benchmark) / tracking error","Return per unit of relative risk"],
  ["Treynor","Return / beta","Return per unit of systematic risk"]]},
 {"type":"p","t":"The Sharpe ratio is unsuitable for a small portfolio built to an absolute constraint, and for comparing portfolios with different objectives. It is a comparison tool rather than a verdict."},
 {"type":"note","t":"A recurring question: does a higher return mean better performance? Not before adjusting for risk and for the benchmark. Performance is measured by value added, not by the number alone."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"محفظة حققت ٩٪، والمعيار ٧٪، وخالي الخطر ٢٪، والانحراف المعياري ١٢٪، وتتبع الأثر ٤٪، وبيتا ١٫١."},
 {"type":"calc","title":"ثلاث نسب","lines":[
  ["شارب = (٩ − ٢) ÷ ١٢","٠٫٥٨٣"],
  ["إنفورميشن = (٩ − ٧) ÷ ٤","٠٫٥٠"],
  ["تريبور = ٩ ÷ ١٫١","٨٫١٨"],
  ["القيمة المضافة","٢٪ فوق المعيار"],
  ["القراءة","٠٫٥٠ يعني نصف وحدة عائد لكل وحدة خطر نسبي"]]},
 {"type":"p","t":"وللانتساب: وزن الأسهم في المحفظة ٧٠٪ مقابل ٦٠٪ في المعيار، وعائد الأسهم في المحفظة ١٠٪ مقابل ٨٪ في المعيار."},
 {"type":"calc","title":"تفكيك الفرق","lines":[
  ["أثر التخصيص = (٠٫٧ − ٠٫٦) × (٨ − ٧)","+٠٫١٪"],
  ["أثر الاختيار = ٠٫٧ × (١٠ − ٨)","+١٫٤٪"],
  ["مجموع الأثر على الأسهم","+١٫٥٪"],
  ["المتبقي من الفرق الكلي ٢٪","من فئات أخرى وتفاعل"],
  ["الخلاصة","الأغلب من الاختيار لا التخصيص"]]},
 {"type":"note","t":"القراءة: ١٫٤٪ من ١٫٥٪ جاءت من اختيار الأوراق لا من زيادة وزن الأسهم. من يصحح الوزن فقط يعالج السبب الأصغر."}],
 "en":[{"type":"p","t":"A portfolio returned 9% against a benchmark of 7%, with a risk free rate of 2%, a standard deviation of 12%, tracking error of 4% and beta of 1.1."},
 {"type":"calc","title":"Three ratios","lines":[
  ["Sharpe = (9 - 2) / 12","0.583"],
  ["Information = (9 - 7) / 4","0.50"],
  ["Treynor = 9 / 1.1","8.18"],
  ["Value added","2% above the benchmark"],
  ["The reading","0.50 means half a unit of return per unit of relative risk"]]},
 {"type":"p","t":"For attribution: equity weight is 70% against 60% in the benchmark, and equity return is 10% against 8% in the benchmark."},
 {"type":"calc","title":"Decomposing the gap","lines":[
  ["Allocation effect = (0.7 - 0.6) x (8 - 7)","+0.1%"],
  ["Selection effect = 0.7 x (10 - 8)","+1.4%"],
  ["Total effect on equity","+1.5%"],
  ["The remainder of the 2% total","Other classes and interaction"],
  ["The conclusion","Most of it comes from selection, not allocation"]]},
 {"type":"note","t":"The reading: 1.4% of the 1.5% came from security selection rather than the heavier equity weight. Correcting only the weight addresses the smaller cause."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["المال الموزون يقيس مهارة المدير","يقيس تجربة العميل"],
  ["شارب للمقارنة بين أهداف مختلفة","لا تصلح دائمًا"],
  ["القيمة المضافة = العائد المطلق","القيمة المضافة نسبة للمعيار"],
  ["الانتساب تفصيل شكلي","أداة تصحيح السبب"],
  ["العائد الأعلى أفضل دائمًا","يُعدل بالخطر والمعيار"]]},
 {"type":"p","t":"واحفظ السؤال المزدوج: هل الفرق من الوزن أم من الورقة؟ ثم: هل العائد يستحق الخطر الذي أُخذ؟ الجوابان معًا هما قياس الأداء."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Money-weighted return measures manager skill","It measures the client experience"],
  ["Sharpe works across different objectives","It does not always"],
  ["Value added equals absolute return","Value added is measured against the benchmark"],
  ["Attribution is a formality","A tool for correcting the cause"],
  ["The highest return is always best","It is adjusted for risk and benchmark"]]},
 {"type":"p","t":"Remember the double question: is the gap from the weight or from the security? And then: was the return worth the risk taken? Both answers together are performance measurement."}]})

dump('cf3-05', CR_AR, CR_EN, "قياس الأداء والانتساب", "الموزون بالزمن والمال، والنسب المعدلة بالخطر، وتفكيك الفرق",
 "Performance measurement and attribution", "Time and money weighting, risk adjusted ratios, and decomposing the gap",
 [{"t":"المقاييس","kids":["زمني","مالي","معيار"]},{"t":"النسب","kids":["شارب","إنفورميشن","تريبور"]},{"t":"الانتساب","kids":["تخصيص","اختيار","تفاعل"]}],
 [{"t":"Measures","kids":["Time weighted","Money weighted","Benchmark"]},{"t":"Ratios","kids":["Sharpe","Information","Treynor"]},{"t":"Attribution","kids":["Allocation","Selection","Interaction"]}],
 S,
 [{"q":"العائد الموزون بالزمن يقيس:","opts":["أداء المدير بلا أثر التدفقات","تجربة العميل","الأتعاب","السيولة"],"a":0,"why":"مهارة المدير."},
  {"q":"العائد الموزون بالمال يقيس:","opts":["عائد أموال العميل الفعلي","مهارة المدير","المعيار","الخطر"],"a":0,"why":"تجربة العميل."},
  {"q":"شارب = (٩ − ٢) ÷ ١٢ يساوي:","opts":["٠٫٥٨٣","٠٫٥٠","٠٫٧٥","٨٫١٨"],"a":0,"why":"٧ ÷ ١٢."},
  {"q":"إنفورميشن = (٩ − ٧) ÷ ٤ يساوي:","opts":["٠٫٥٠","٠٫٥٨","٢","٠٫٢٥"],"a":0,"why":"٢ ÷ ٤."},
  {"q":"أثر التخصيص (٠٫١) × (١) يساوي:","opts":["٠٫١٪","١٪","١٫٤٪","٠"],"a":0,"why":"حاصل الضرب."},
  {"q":"أثر الاختيار ٠٫٧ × (١٠ − ٨) يساوي:","opts":["١٫٤٪","٠٫٢٪","٢٪","١٪"],"a":0,"why":"٠٫٧ × ٢."},
  {"q":"شارب تصلح للمقارنة بين:","opts":["محافظ بأهداف متشابهة","كل المحافظ","المحافظ المبنية على قيد مطلق","لا شيء"],"a":0,"why":"حدود الاستخدام."},
  {"q":"القيمة المضافة تُقاس:","opts":["نسبة إلى المعيار","بالعائد المطلق","بالأتعاب","بالسيولة"],"a":0,"why":"نسبية للمعيار."}],
 [{"q":"The time-weighted return measures:","opts":["Manager performance free of flows","The client experience","Fees","Liquidity"],"a":0,"why":"Manager skill."},
  {"q":"The money-weighted return measures:","opts":["The actual return on the client's money","Manager skill","The benchmark","Risk"],"a":0,"why":"The client experience."},
  {"q":"Sharpe = (9 - 2) / 12 equals:","opts":["0.583","0.50","0.75","8.18"],"a":0,"why":"7 / 12."},
  {"q":"Information = (9 - 7) / 4 equals:","opts":["0.50","0.58","2","0.25"],"a":0,"why":"2 / 4."},
  {"q":"The allocation effect (0.1) x (1) equals:","opts":["0.1%","1%","1.4%","0"],"a":0,"why":"The product."},
  {"q":"The selection effect 0.7 x (10 - 8) equals:","opts":["1.4%","0.2%","2%","1%"],"a":0,"why":"0.7 x 2."},
  {"q":"The Sharpe ratio is suitable for comparing:","opts":["Portfolios with similar objectives","All portfolios","Portfolios built to an absolute constraint","Nothing"],"a":0,"why":"Its limits."},
  {"q":"Value added is measured:","opts":["Relative to the benchmark","By absolute return","By fees","By liquidity"],"a":0,"why":"Relative to the benchmark."}],
 SRC_AR % "قياس الأداء والانتساب", SRC_EN % "performance measurement and attribution")
