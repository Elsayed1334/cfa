# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"الإدارة النشطة تُقاس بقيمتها المضافة: العائد النشط = عائد المحفظة − عائد المؤشر، والمخاطرة النشطة = انحراف هذا الفرق. والقيمة المضافة ليست العائد الزائد وحده، بل العائد الزائد مقابل المخاطرة التي أُخذت للحصول عليه."},
  {"type":"calc","title":"الأساسيات","lines":[
   ["العائد النشط = R(p) − R(b)","—"],
   ["المخاطرة النشطة = الانحراف المعياري للعائد النشط","تتبع الخطأ"],
   ["نسبة المعلومات = العائد النشط ÷ المخاطرة النشطة","IR"],
   ["نسبة شارب = (عائد المحفظة − الخالي من المخاطر) ÷ الانحراف الكلي","—"]]},
  {"type":"p","t":"والفرق بين النسبتين جوهري: شارب يقيس العائد مقابل المخاطرة الكلية، ونسبة المعلومات تقيس المهارة مقابل المخاطرة النشطة وحدها. فمحفظة مقيدة بمؤشر قد تكون ضعيفة بشارب وقوية بنسبة المعلومات، لأن معظم مخاطرتها منهجية ومجانية."},
  {"type":"note","t":"قاعدة: نسبة المعلومات لا تُقارن إلا بين محافظ لها مؤشر مرجعي متشابه. مقارنة صندوق أسهم صغيرة بصندوق سندات بنسبة المعلومات مقارنة بلا معنى."}],
 "en":[
  {"type":"p","t":"Active management is measured by the value it adds: active return is the portfolio return minus the benchmark return, and active risk is the dispersion of that difference. Value added is not the excess return alone but the excess return against the risk taken to earn it."},
  {"type":"calc","title":"The basics","lines":[
   ["Active return = R(p) - R(b)","-"],
   ["Active risk = the standard deviation of the active return","tracking error"],
   ["The information ratio = active return / active risk","IR"],
   ["The Sharpe ratio = (portfolio return - the risk-free rate) / total standard deviation","-"]]},
  {"type":"p","t":"The difference between the two ratios is essential: Sharpe measures return against total risk, and the information ratio measures skill against active risk alone. A benchmark-constrained portfolio can be weak on Sharpe and strong on the information ratio, because most of its risk is systematic and comes free."},
  {"type":"note","t":"A rule: the information ratio is only compared across portfolios with similar benchmarks. Comparing a small-cap fund with a bond fund on the information ratio compares nothing."}]})

S.append({
 "h_ar":"القانون الأساسي للإدارة النشطة","h_en":"The fundamental law",
 "ar":[
  {"type":"calc","title":"الصيغة","lines":[
   ["IR = TC × IC × √BR","—"],
   ["IC = معامل المعلومات: دقة التوقع في كل قرار","—"],
   ["BR = عدد القرارات المستقلة في السنة","—"],
   ["TC = معامل التحويل: نسبة التوقع التي تصل فعلًا إلى المحفظة","—"],
   ["المخاطرة النشطة = درجة العدوانية","—"]]},
  {"type":"p","t":"المعنى الاقتصادي واضح: النتيجة تتحسن بدقة التوقع، وبتكرار القرارات المستقلة، وبمدى قدرة المدير على ترجمة توقعه إلى مركز بلا قيود. والجذر التربيعي في BR هو ما يجعل الميزة الأكبر في تكرار القرارات لا في دقتها وحدها: مضاعفة العدد أربع مرات تضاعف النسبة مرتين."},
  {"type":"table","title":"ماذا يخفض النسبة","head":["العامل","الأثر"],"rows":[
   ["قيود على المراكز","تخفض معامل التحويل"],
   ["تكاليف التداول","تخفض العائد النشط المحقق"],
   ["قرارات مترابطة","تخفض BR الفعلي"],
   ["توقعات ضعيفة","تخفض IC"],
   ["تركيز مفرط","يرفع المخاطرة النشطة بلا نسبة أفضل"]]},
  {"type":"note","t":"تحذير: BR في القانون هو عدد القرارات المستقلة فعلًا، لا عدد الأسهم في المحفظة. مئة سهم تتحرك معًا قرار واحد لا مئة، ومن يضاعف العدد بلا استقلال لا يضاعف النسبة."}],
 "en":[
  {"type":"calc","title":"The formula","lines":[
   ["IR = TC x IC x the square root of BR","-"],
   ["IC, the information coefficient: forecast accuracy per decision","-"],
   ["BR, breadth: the number of independent decisions a year","-"],
   ["TC, the transfer coefficient: the share of the forecast that reaches the portfolio","-"],
   ["Active risk is the aggressiveness","-"]]},
  {"type":"p","t":"The economics are plain: the result improves with forecast accuracy, with the number of independent decisions, and with the manager's ability to turn a view into a position without constraint. The square root on breadth is what makes breadth the larger lever: quadrupling the count doubles the ratio."},
  {"type":"table","title":"What lowers the ratio","head":["Factor","Effect"],"rows":[
   ["Position constraints","Lower the transfer coefficient"],
   ["Trading costs","Lower realized active return"],
   ["Correlated decisions","Lower the effective breadth"],
   ["Weak forecasts","Lower IC"],
   ["Excess concentration","Raise active risk with no better ratio"]]},
  {"type":"note","t":"A caution: breadth in the law is the number of decisions that are truly independent, not the number of holdings. A hundred stocks that move together are one decision, not a hundred, and multiplying holdings without independence does not multiply the ratio."}]})

S.append({
 "h_ar":"الانتقاء والتوقيت","h_en":"Selection and timing",
 "ar":[
  {"type":"table","title":"مقارنة","head":["الوجه","انتقاء الأوراق","توقيت السوق"],"rows":[
   ["القرار","أي ورقة تُشترى داخل الفئة","متى تكون الفئة كلها في المحفظة"],
   ["BR","مرتفع لأن القرارات كثيرة ومستقلة","منخفض لأنه قرار واحد متكرر"],
   ["IC","أعلى عادةً في التحليل الجزئي","أقل عادةً لأن التوقيت صعب"],
   ["الأثر على المخاطرة","محدود لأن التعرض للسوق ثابت","كبير لأن التعرض للسوق يتغير"]]},
  {"type":"p","t":"ولهذا يكون أثر تحسين الانتقاء على نسبة المعلومات أكبر عادةً من أثر تحسين التوقيت: الأول يعمل على BR مرتفع، والثاني على BR منخفض جدًا. ومن يبني استراتيجيته على التوقيت يحتاج دقة استثنائية ليحصل على نسبة مقبولة."},
  {"type":"p","t":"وتظهر القيود في معامل التحويل: مدير يرى فرصة كبيرة لكن قواعد الصندوق تمنعه من تجاوز وزن معين، أو من البيع المكشوف، لا يستطيع تحويل توقعه إلى مركز. وهذا ما يفسر فجوة الأداء بين مديرين بنفس جودة التحليل."},
  {"type":"note","t":"قاعدة التقييم: عندما يشرح مدير أداءه، اسأله أين يقع في القانون — هل دقته أعلى، أم تكراره أكبر، أم قيوده أقل؟ الجواب يكشف ما إذا كانت النتيجة مهارة قابلة للتكرار أم صدفة."}],
 "en":[
  {"type":"table","title":"The comparison","head":["Face","Security selection","Market timing"],"rows":[
   ["The decision","Which security to buy within the class","When the whole class sits in the portfolio"],
   ["Breadth","High, since decisions are many and independent","Low, since it is one repeated decision"],
   ["IC","Usually higher in bottom-up analysis","Usually lower, since timing is hard"],
   ["Effect on risk","Limited, since market exposure is stable","Large, since market exposure shifts"]]},
  {"type":"p","t":"Improving selection therefore usually lifts the information ratio more than improving timing: the first works on high breadth, the second on very low breadth. A strategy built on timing needs exceptional accuracy to reach an acceptable ratio."},
  {"type":"p","t":"Constraints appear in the transfer coefficient: a manager who sees a large opportunity but is barred by mandate from exceeding a weight, or from shorting, cannot turn the view into a position. That explains the performance gap between managers of equal analytical quality."},
  {"type":"note","t":"An assessment rule: when a manager explains performance, ask where they sit in the law, whether higher accuracy, greater breadth, or fewer constraints. The answer shows whether the result is repeatable skill or luck."}]})

S.append({
 "h_ar":"اختيار المدير ومستوى المخاطرة","h_en":"Manager choice and risk level",
 "ar":[
  {"type":"p","t":"نسبة المعلومات أداة اختيار مدير: مدير بنسبة ٠٫٦ أفضل من مدير بنسبة ٠٫٣ على المدى الطويل، لأن النسبة تعبّر عن المهارة لكل وحدة مخاطرة نشطة، لا عن الحجم. ومن يختار بالعائد النشط وحده يختار المدير الأكثر عدوانية لا الأكثر مهارة."},
  {"type":"calc","title":"اختيار مستوى المخاطرة النشطة","lines":[
   ["القيمة المضافة المتوقعة = IR × المخاطرة النشطة","—"],
   ["IR ٠٫٤ ومخاطرة نشطة ٢٪","+٠٫٨٪ قيمة مضافة"],
   ["IR ٠٫٤ ومخاطرة نشطة ٥٪","+٢٫٠٪"],
   ["الحد: عند مستوى معين تبدأ التكاليف والقيود في خفض IR","—"]]},
  {"type":"p","t":"والقيمة المضافة تنمو خطيًا مع المخاطرة النشطة ما دامت النسبة ثابتة، لكنها لا تبقى ثابتة: زيادة المخاطرة تعني مراكز أكبر، وتكاليف أعلى، وسيولة أقل، وقيودًا أكثر. ولهذا يوجد مستوى أمثل للمخاطرة النشطة لا حد أقصى دائمًا."},
  {"type":"note","t":"مقياس مفيد للمستثمر: نسبة المعلومات المتوقعة × المخاطرة النشطة = العائد النشط المتوقع. ومن لا يستطيع تقدير النسبة بثقة لا يستطيع تقدير قيمة مدير جديد، ويبقى قراره تخمينًا."}],
 "en":[
  {"type":"p","t":"The information ratio is a selection tool: a manager at 0.6 beats one at 0.3 over time, because the ratio expresses skill per unit of active risk rather than size. Choosing on active return alone picks the most aggressive manager, not the most skilled."},
  {"type":"calc","title":"Choosing the level of active risk","lines":[
   ["Expected value added = IR x active risk","-"],
   ["An IR of 0.4 and 2% active risk","+0.8% of value added"],
   ["An IR of 0.4 and 5% active risk","+2.0%"],
   ["The limit: beyond some level, costs and constraints lower the IR","-"]]},
  {"type":"p","t":"Value added grows linearly with active risk while the ratio holds, but it does not hold: more active risk means larger positions, higher costs, less liquidity and more constraints. There is therefore an optimal level of active risk, not always a maximum."},
  {"type":"note","t":"A useful measure for the investor: expected information ratio x active risk = expected active return. Someone who cannot estimate the ratio with confidence cannot estimate a new manager's value, and the decision stays a guess."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"محفظة عائدها ٩٪ وانحرافها الكلي ١٢٪، ومؤشرها ٧٫٥٪ بانحراف ١٥٪، والخالي من المخاطر ٢٪، والمخاطرة النشطة ٤٪. ثم مدير بـIC ٠٫٠٥ وBR ١٠٠ وTC ٠٫٨."},
  {"type":"calc","title":"نسبة المعلومات وشارب","lines":[
   ["العائد النشط = ٩ − ٧٫٥","١٫٥٪"],
   ["نسبة المعلومات = ١٫٥ ÷ ٤","٠٫٣٧٥"],
   ["شارب المحفظة = (٩ − ٢) ÷ ١٢","٠٫٥٨٣"],
   ["شارب المؤشر = (٧٫٥ − ٢) ÷ ١٥","٠٫٣٦٧"]]},
  {"type":"calc","title":"القانون الأساسي","lines":[
   ["IR = ٠٫٨ × ٠٫٠٥ × √١٠٠","٠٫٤٠"],
   ["لو ارتفع BR إلى ٤٠٠","٠٫٨ × ٠٫٠٥ × ٢٠ = ٠٫٨٠"],
   ["لو انخفض TC إلى ٠٫٤ بالقيود","٠٫٤ × ٠٫٠٥ × ١٠ = ٠٫٢٠"]]},
  {"type":"calc","title":"القيمة المضافة المتوقعة","lines":[
   ["بمخاطرة نشطة ٣٪ وIR ٠٫٤","+١٫٢٪"],
   ["بمخاطرة نشطة ٦٪ وIR ٠٫٤","+٢٫٤٪"],
   ["لو انخفض IR إلى ٠٫٣ عند ٦٪","+١٫٨٪ فقط"]]},
  {"type":"note","t":"لاحظ الحساب الأخير: مضاعفة المخاطرة النشطة لم تضاعف القيمة المضافة لأن النسبة انخفضت مع القيود والتكاليف. وهذا هو الفرق بين الحساب النظري وقرار التوزيع العملي: المخاطرة النشطة مورد يُستهلك، لا مضاعف بلا ثمن."}],
 "en":[
  {"type":"p","t":"A portfolio returning 9% with 12% total volatility, a benchmark at 7.5% with 15% volatility, a 2% risk-free rate and 4% active risk. Then a manager with an IC of 0.05, breadth of 100 and a transfer coefficient of 0.8."},
  {"type":"calc","title":"The information ratio and Sharpe","lines":[
   ["Active return, 9 - 7.5","1.5%"],
   ["The information ratio, 1.5 / 4","0.375"],
   ["The portfolio's Sharpe, (9 - 2) / 12","0.583"],
   ["The benchmark's Sharpe, (7.5 - 2) / 15","0.367"]]},
  {"type":"calc","title":"The fundamental law","lines":[
   ["IR = 0.8 x 0.05 x the root of 100","0.40"],
   ["If breadth rises to 400","0.8 x 0.05 x 20 = 0.80"],
   ["If constraints cut the transfer coefficient to 0.4","0.4 x 0.05 x 10 = 0.20"]]},
  {"type":"calc","title":"Expected value added","lines":[
   ["At 3% active risk and an IR of 0.4","+1.2%"],
   ["At 6% active risk and an IR of 0.4","+2.4%"],
   ["If the IR falls to 0.3 at 6%","+1.8% only"]]},
  {"type":"note","t":"Note the last calculation: doubling active risk did not double value added, because the ratio fell with constraints and costs. That is the gap between theory and an allocation decision: active risk is a resource that gets consumed, not a free multiplier."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["العائد النشط = عائد المحفظة − عائد المؤشر.","المخاطرة النشطة = انحراف العائد النشط.","نسبة المعلومات = العائد النشط ÷ المخاطرة النشطة.","شارب يستخدم المخاطرة الكلية، ونسبة المعلومات المخاطرة النشطة.","IR = TC × IC × √BR.","BR هو عدد القرارات المستقلة لا عدد الأسهم.","مضاعفة BR أربع مرات تضاعف النسبة مرتين.","القيود تخفض معامل التحويل.","الانتقاء يعمل على BR مرتفع والتوقيت على BR منخفض.","القيمة المضافة = IR × المخاطرة النشطة.","الاختيار بالنسب لا بالعائد النشط.","زيادة المخاطرة النشطة تخفض النسبة عند حد معين."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["العائد النشط","١٫٥٪"],
   ["نسبة المعلومات","٠٫٣٧٥"],
   ["شارب المحفظة","٠٫٥٨٣"],
   ["IR من القانون الأساسي","٠٫٤٠"],
   ["BR ٤٠٠","٠٫٨٠"],
   ["القيمة المضافة عند ٦٪ مخاطرة","+٢٫٤٪"]]}],
 "en":[
  {"type":"ul","items":["Active return = portfolio return - benchmark return.","Active risk = the standard deviation of active return.","The information ratio = active return / active risk.","Sharpe uses total risk, the information ratio uses active risk.","IR = TC x IC x the root of BR.","Breadth is the number of independent decisions, not the number of holdings.","Quadrupling breadth doubles the ratio.","Constraints lower the transfer coefficient.","Selection works on high breadth and timing on low breadth.","Value added = IR x active risk.","Choose managers on the ratio, not on active return.","Beyond a point, more active risk lowers the ratio."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Active return","1.5%"],
   ["The information ratio","0.375"],
   ["The portfolio's Sharpe","0.583"],
   ["The IR from the law","0.40"],
   ["At a breadth of 400","0.80"],
   ["Value added at 6% active risk","+2.4%"]]}]})

AR = {
 "title":"تحليل الإدارة النشطة للمحافظ",
 "sub":"المستوى الثاني · بناء المحفظة — القيمة المضافة، ونسبة المعلومات مقابل شارب، والقانون الأساسي بمكوناته، والانتقاء مقابل التوقيت، واختيار مستوى المخاطرة، بمثال رقمي كامل.",
 "tree":[
  {"t":"المفاهيم","kids":["العائد النشط","المخاطرة النشطة","نسبة المعلومات","شارب"]},
  {"t":"القانون","kids":["IC","BR","TC","درجة العدوانية"]},
  {"t":"القرارات","kids":["الانتقاء","التوقيت","القيود","التكاليف"]},
  {"t":"التطبيق","kids":["اختيار المدير","مستوى المخاطرة","القيمة المضافة"]}],
 "mcq":[
  {"q":"العائد النشط =","opts":["عائد المحفظة − عائد المؤشر","عائد المحفظة − الخالي من المخاطر","عائد المؤشر − الخالي من المخاطر","العائد ÷ المخاطرة"],"a":0,"why":"التعريف."},
  {"q":"نسبة المعلومات =","opts":["العائد النشط ÷ المخاطرة النشطة","العائد ÷ المخاطرة الكلية","المخاطرة ÷ العائد","العائد النشط × المخاطرة"],"a":0,"why":"المهارة لكل وحدة مخاطرة نشطة."},
  {"q":"شارب يستخدم:","opts":["المخاطرة الكلية","المخاطرة النشطة","الانحراف عن المؤشر","صفر مخاطرة"],"a":0,"why":"فرق جوهري بين النسبتين."},
  {"q":"عائد ٩ ومؤشر ٧٫٥ ومخاطرة نشطة ٤٪. IR:","opts":["٠٫٣٧٥","٠٫٤٠","١٫٥","٠٫٥٨"],"a":0,"why":"١٫٥÷٤."},
  {"q":"القانون الأساسي:","opts":["IR = TC × IC × √BR","IR = IC × BR","IR = TC + IC + BR","IR = BR ÷ IC"],"a":0,"why":"الصيغة."},
  {"q":"IC ٠٫٠٥ وBR ١٠٠ وTC ٠٫٨:","opts":["٠٫٤٠","٠٫٠٥","٠٫٨٠","٠٫٢٠"],"a":0,"why":"٠٫٨×٠٫٠٥×١٠."},
  {"q":"مضاعفة BR أربع مرات:","opts":["تضاعف IR مرتين","تضاعفها أربع مرات","لا أثر","تخفضها"],"a":0,"why":"الجذر التربيعي."},
  {"q":"BR يقيس:","opts":["عدد القرارات المستقلة","عدد الأسهم","حجم المحفظة","التكاليف"],"a":0,"why":"الاستقلال شرط."},
  {"q":"القيود على المراكز تخفض:","opts":["معامل التحويل","IC","BR","العائد المرجعي"],"a":0,"why":"التوقع لا يصل للمحفظة."},
  {"q":"التوقيت يعمل على:","opts":["BR منخفض","BR مرتفع","IC صفر","مخاطرة صفرية"],"a":0,"why":"قرار واحد متكرر."},
  {"q":"القيمة المضافة =","opts":["IR × المخاطرة النشطة","IR ÷ المخاطرة","IC × BR","العائد النشط × ٢"],"a":0,"why":"تقدير متوقع."},
  {"q":"زيادة المخاطرة النشطة كثيرًا:","opts":["ترفع القيمة بلا حد","قد تخفض IR فتصبح القيمة أقل","تلغي المخاطرة","ترفع IC"],"a":1,"why":"التكاليف والقيود."}]}

EN = {
 "title":"Analysis of active portfolio management",
 "sub":"Level II · Portfolio construction — value added, the information ratio against Sharpe, the fundamental law and its terms, selection against timing, and choosing the level of active risk, with a full worked example.",
 "tree":[
  {"t":"Concepts","kids":["Active return","Active risk","The information ratio","Sharpe"]},
  {"t":"The law","kids":["IC","BR","TC","Aggressiveness"]},
  {"t":"Decisions","kids":["Selection","Timing","Constraints","Costs"]},
  {"t":"Application","kids":["Manager choice","Risk level","Value added"]}],
 "mcq":[
  {"q":"Active return equals:","opts":["Portfolio return - benchmark return","Portfolio return - the risk-free rate","Benchmark - the risk-free rate","Return / risk"],"a":0,"why":"The definition."},
  {"q":"The information ratio equals:","opts":["Active return / active risk","Return / total risk","Risk / return","Active return x active risk"],"a":0,"why":"Skill per unit of active risk."},
  {"q":"Sharpe uses:","opts":["Total risk","Active risk","Deviation from the benchmark","Zero risk"],"a":0,"why":"A key difference between the two ratios."},
  {"q":"A return of 9, a benchmark of 7.5 and 4% active risk. The IR:","opts":["0.375","0.40","1.5","0.58"],"a":0,"why":"1.5 / 4."},
  {"q":"The fundamental law is:","opts":["IR = TC x IC x the root of BR","IR = IC x BR","IR = TC + IC + BR","IR = BR / IC"],"a":0,"why":"The formula."},
  {"q":"An IC of 0.05, breadth of 100 and a TC of 0.8:","opts":["0.40","0.05","0.80","0.20"],"a":0,"why":"0.8 x 0.05 x 10."},
  {"q":"Quadrupling breadth:","opts":["Doubles the IR","Quadruples it","Has no effect","Lowers it"],"a":0,"why":"The square root."},
  {"q":"Breadth measures:","opts":["The number of independent decisions","The number of holdings","Portfolio size","Costs"],"a":0,"why":"Independence is the condition."},
  {"q":"Position constraints lower:","opts":["The transfer coefficient","IC","Breadth","The benchmark return"],"a":0,"why":"The forecast does not reach the portfolio."},
  {"q":"Timing works on:","opts":["Low breadth","High breadth","Zero IC","Zero risk"],"a":0,"why":"One repeated decision."},
  {"q":"Value added equals:","opts":["IR x active risk","IR / active risk","IC x BR","Active return x 2"],"a":0,"why":"The expected estimate."},
  {"q":"Raising active risk a great deal:","opts":["Raises value without limit","Can lower the IR so value falls","Removes risk","Raises IC"],"a":1,"why":"Costs and constraints."}]}

out = {
 "slug":"cf2-38",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["القانون الأساسي","The law"],["الانتقاء والتوقيت","Selection"],["اختيار المخاطرة","Risk level"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-38.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
