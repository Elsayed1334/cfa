# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"التقييم الخالي من المراجحة يعني أن سعر السند يجب أن يساوي مجموع القيم الحالية لتدفقاته مخصومة بالأسعار الفورية. فإن اختلف السعر عن ذلك، صار بإمكان أي متعامل أن يشتري السند ويبيع تدفقاته كسندات صفرية (أو العكس) ويحقق ربحًا بلا مخاطرة ولا رأس مال. والسوق لا تسمح بهذا الربح طويلًا، فيعود السعر إلى القيمة المحسوبة."},
  {"type":"p","t":"والفرق بين هذا وبين خصم كل تدفق بمعدل واحد (YTM) جوهري: الخصم بالفوريين يعطي كل تدفق سعره الحقيقي، أما YTM فيفترض منحنى مسطحًا لكل سند. ولهذا قد يكون السندان متساويين في YTM ومختلفين في القيمة إذا كانا مختلفين في توقيت التدفقات."},
  {"type":"note","t":"القاعدة: سند بلا خيارات قيمته لا تعتمد على تقلب أسعار الفائدة، بل على منحنى الفوري وحده. التقلب يبدأ أثره عندما يدخل الخيار أو تعتمد التدفقات على المسار."}],
 "en":[
  {"type":"p","t":"Arbitrage-free valuation means a bond's price must equal the sum of the present values of its cash flows discounted at the spot rates. If the price differs, a dealer can buy the bond and sell its cash flows as zero-coupon pieces, or the reverse, for a riskless profit with no capital. The market does not leave that profit standing, so the price returns to the computed value."},
  {"type":"p","t":"The difference from discounting every flow at one rate is fundamental: spot discounting gives each flow its true price, while a YTM assumes a flat curve for that bond. Two bonds can therefore share a YTM and differ in value when their cash flow timing differs."},
  {"type":"note","t":"The rule: an option-free bond's value does not depend on interest rate volatility, only on the spot curve. Volatility starts to matter once an option exists or cash flows depend on the path."}]})

S.append({
 "h_ar":"الشجرة الثنائية والتقويم","h_en":"The binomial tree and calibration",
 "ar":[
  {"type":"p","t":"الشجرة الثنائية تفترض أن السعر القصير في كل خطوة يتحرك إلى قيمتين، صعودًا أو هبوطًا، باحتمال النصف لكل منهما في الشجرة المتعادلة. وهذا الافتراض ليس وصفًا للواقع بل أداة لتوليد توزيع للأسعار يمكن من خلاله تقييم أي تدفق مشروط."},
  {"type":"calc","title":"بنية الشجرة","lines":[
   ["الخطوة صفر","r₀ معروف من السوق"],
   ["الخطوة واحدة","r₁u و r₁d، والعلاقة بينهما تحدد التقلب"],
   ["التقويم","اختيار المعاملات حتى تُعيد الشجرة إنتاج منحنى الفوري نفسه"],
   ["الاحتمال","٠٫٥ لكل فرع في الشجرة المتعادلة"]]},
  {"type":"p","t":"التقويم هو ما يجعل الشجرة صالحة: شجرة غير مقوَّمة تسعّر السند خطأً ولو كانت معادلاتها صحيحة. والقاعدة العملية أن الشجرة يجب أن تعيد إنتاج سعر كل سند خالٍ من الخيارات من منحنى الفوري، وإلا فهي ليست شجرة السوق."},
  {"type":"note","t":"الشجرة ليست توقعًا لمسار الأسعار: هي أداة توزيع. ولهذا لا يُسأل «هل سترتفع الأسعار؟» بل «هل الشجرة تعيد إنتاج المنحنى الحالي، وهل تقلبها معاير لسوق الخيارات؟»"}],
 "en":[
  {"type":"p","t":"A binomial tree assumes the short rate at each step moves to one of two values, up or down, with equal probability in an equal-probability tree. That assumption is not a description of reality but a device for generating a distribution of rates against which any conditional cash flow can be valued."},
  {"type":"calc","title":"The structure","lines":[
   ["Step zero","r0, known from the market"],
   ["Step one","r1u and r1d, with the gap between them setting volatility"],
   ["Calibration","choose the parameters so the tree reproduces the spot curve"],
   ["Probability","0.5 on each branch in an equal-probability tree"]]},
  {"type":"p","t":"Calibration is what makes the tree usable: an uncalibrated tree misprices a bond even when its arithmetic is right. The working rule is that the tree must reproduce the price of every option-free bond from the spot curve, otherwise it is not the market's tree."},
  {"type":"note","t":"A tree is not a forecast of the rate path; it is a distribution device. So the question is not whether rates will rise, but whether the tree reproduces today's curve and whether its volatility is calibrated to the options market."}]})

S.append({
 "h_ar":"الاستقراء العكسي والمسارات","h_en":"Backward induction and paths",
 "ar":[
  {"type":"p","t":"الاستقراء العكسي هو طريقة التقييم: نبدأ من آخر خطوة حيث التدفق معروف، ثم نعود خطوة إلى الوراء ونحسب القيمة عند كل عقدة كمتوسط قيمتي العقدتين التاليتين مضافًا إليه التدفق، مخصومًا بسعر العقدة نفسها."},
  {"type":"calc","title":"القاعدة","lines":[
   ["V(عقدة) = [٠٫٥ × V(صعود) + ٠٫٥ × V(هبوط) + التدفق] ÷ (١ + r العقدة)","—"],
   ["عند آخر خطوة","V = التدفق الأخير وحده"],
   ["ثم نعود حتى الجذر","القيمة هي سعر السند"]]},
  {"type":"p","t":"والبديل هو التقييم بالمسارات: تُحسب القيمة على كل مسار بخصم كل تدفق بأسعار ذلك المسار، ثم تُؤخذ المتوسطات باحتمالاتها. والنتيجة يجب أن تساوي الاستقراء العكسي في الشجرة نفسها، لأن الطريقتين تعبّران عن التوزيع نفسه."},
  {"type":"p","t":"أما محاكاة مونت كارلو فتولّد عددًا كبيرًا من المسارات العشوائية للأسعار الأمامية وتقيّم الأداة على كل مسار. وتُستخدم حين تعتمد التدفقات على المسار نفسه: سداد مبكر في الأوراق المدعومة بالرهن، أو سندات بسقف وأرضية، أو خيارات مركبة. وفيها يكون التقلب والارتباط مدخلين حاسمين لا تفصيلًا."},
  {"type":"note","t":"التقييم بالمسارات والشجرة يعطيان النتيجة نفسها عند تساوي الافتراضات؛ والفرق أن الشجرة تُظهر كل حالة مرة، ومونت كارلو تُظهر الحالات الشائعة أكثر، فتحتاج عددًا كبيرًا من المسارات لتقليل خطأ التقدير."}],
 "en":[
  {"type":"p","t":"Backward induction is the valuation method: start at the last step where the cash flow is known, then step back and compute each node's value as the average of its two following nodes plus the cash flow, discounted at that node's own rate."},
  {"type":"calc","title":"The rule","lines":[
   ["V(node) = [0.5 x V(up) + 0.5 x V(down) + cash flow] / (1 + the node's rate)","-"],
   ["At the last step","V is the final cash flow alone"],
   ["Continue back to the root","that value is the bond price"]]},
  {"type":"p","t":"The alternative is pathwise valuation: compute the value along each path by discounting every cash flow at that path's rates, then average with the path probabilities. The result must equal backward induction in the same tree, since both express the same distribution."},
  {"type":"p","t":"Monte Carlo simulation generates a large number of random forward-rate paths and values the instrument along each. It is used where cash flows depend on the path itself: prepayment in mortgage-backed securities, capped and floored notes, or compound options. There volatility and correlation are critical inputs rather than details."},
  {"type":"note","t":"Pathwise valuation and the tree agree under the same assumptions; the difference is that the tree shows each state once while Monte Carlo shows common states more often, so it needs many paths to keep estimation error small."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"سند بلا خيارات، أجل سنتين، كوبون سنوي ٦٪، اسمي ١٠٠. منحنى الفوري: سنة ٤٪، سنتان ٥٪. والشجرة المقوَّمة: r₀ = ٤٪، وr₁u = ٧٪، وr₁d = ٥٪."},
  {"type":"calc","title":"أولًا: التسعير بمنحنى الفوري","lines":[
   ["٦ ÷ ١٫٠٤","٥٫٧٦٩"],
   ["١٠٦ ÷ ١٫٠٥² = ١٠٦ ÷ ١٫١٠٢٥","٩٦٫١٤٥"],
   ["القيمة الخالية من المراجحة","١٠١٫٩١٤"]]},
  {"type":"calc","title":"ثانيًا: الاستقراء العكسي","lines":[
   ["عقدة الصعود: ١٠٦ ÷ ١٫٠٧","٩٩٫٠٦٥"],
   ["عقدة الهبوط: ١٠٦ ÷ ١٫٠٥","١٠٠٫٩٥٢"],
   ["الجذر: [٠٫٥ × (٩٩٫٠٦٥ + ٦) + ٠٫٥ × (١٠٠٫٩٥٢ + ٦)] ÷ ١٫٠٤","١٠١٫٩٣٢"],
   ["الفرق عن التسعير بالفوري","٠٫٠١٨ من تدوير أسعار العقد"]]},
  {"type":"calc","title":"ثالثًا: التقييم بالمسارات","lines":[
   ["مسار الصعود: ٦ ÷ ١٫٠٤ + ١٠٦ ÷ (١٫٠٤ × ١٫٠٧)","١٠١٫٠٢٤"],
   ["مسار الهبوط: ٦ ÷ ١٫٠٤ + ١٠٦ ÷ (١٫٠٤ × ١٫٠٥)","١٠٢٫٨٣٩"],
   ["المتوسط باحتمال ٠٫٥ لكل مسار","١٠١٫٩٣٢"]]},
  {"type":"note","t":"لاحظ ما لم يظهر في الحساب: التقلب. السند بلا خيارات قيمته واحدة أيًا كان تقلب الشجرة، ما دامت الشجرة مقوَّمة إلى المنحنى نفسه. ولو أضفنا خيار استدعاء لتغيّرت القيمة مع كل مستوى تقلب."}],
 "en":[
  {"type":"p","t":"An option-free bond, two years to maturity, a 6% annual coupon and a par of 100. The spot curve is 4% at one year and 5% at two. The calibrated tree has r0 = 4%, r1u = 7% and r1d = 5%."},
  {"type":"calc","title":"First: pricing off the spot curve","lines":[
   ["6 / 1.04","5.769"],
   ["106 / 1.05^2, so 106 / 1.1025","96.145"],
   ["The arbitrage-free value","101.914"]]},
  {"type":"calc","title":"Second: backward induction","lines":[
   ["The up node: 106 / 1.07","99.065"],
   ["The down node: 106 / 1.05","100.952"],
   ["The root: [0.5 x (99.065 + 6) + 0.5 x (100.952 + 6)] / 1.04","101.932"],
   ["The gap from spot pricing","0.018, from rounding the node rates"]]},
  {"type":"calc","title":"Third: pathwise valuation","lines":[
   ["The up path: 6 / 1.04 + 106 / (1.04 x 1.07)","101.024"],
   ["The down path: 6 / 1.04 + 106 / (1.04 x 1.05)","102.839"],
   ["The average at 0.5 per path","101.932"]]},
  {"type":"note","t":"Note what never appears in the arithmetic: volatility. An option-free bond has one value whatever the tree's volatility, so long as the tree is calibrated to the same curve. Add a call option and the value moves with every volatility level."}]})

S.append({
 "h_ar":"النماذج والمقارنة","h_en":"Models and comparison",
 "ar":[
  {"type":"table","title":"نماذج هيكل المهلة","head":["النوع","الخصائص","الاستخدام"],"rows":[
   ["نماذج توازنية","تعتمد على متغيرات اقتصادية وتُفسّر شكل المنحنى، ولا تُقوَّم بالضرورة إلى المنحنى الحالي","فهم السلوك والاتجاه طويل الأجل"],
   ["نماذج خالية من المراجحة","تُقوَّم إلى منحنى السوق الحالي وتُعيد إنتاج أسعار السندات الأساسية","التسعير والتحوط اليومي"],
   ["عامل واحد","كل الأسعار تتحرك بمتغير واحد، مع عودة إلى المتوسط","تسعير بسيط وتحوط بمدة واحدة"],
   ["متعدد العوامل","يسمح بحركات مستقلة للمستوى والانحدار والتقوّس","إدارة مخاطر المنحنى بدقة"]]},
  {"type":"calc","title":"الفوري مقابل الشجرة","lines":[
   ["سند بلا خيارات","القيمتان متساويتان إذا كانت الشجرة مقوَّمة"],
   ["سند بخيار","الشجرة ضرورية، لأن التدفق يعتمد على المسار"],
   ["السرعة","الفوري أسرع وأبسط"],
   ["الشفافية","الشجرة تُظهر أثر التقلب صراحةً"]]},
  {"type":"p","t":"وأخيرًا: النموذج أداة لا حقيقة. النموذج الخالي من المراجحة يضمن الاتساق مع السوق اليوم، ولا يضمن أن السوق على حق في الغد. ولهذا تُختبر النماذج باختبار التحوط: هل تُنتج فروقًا سعرية صغيرة بين السند والنموذج، أم تتكرر الأخطاء في اتجاه واحد؟"},
  {"type":"note","t":"عند اختيار النموذج: ابدأ من الغرض. تقييم سند بسيط يحتاج منحنى فوريًا فقط. تقييم سند بخيار يحتاج شجرة أو محاكاة. إدارة مخاطر محفظة تحتاج نموذجًا متعدد العوامل ومدد نقاط رئيسية."}],
 "en":[
  {"type":"table","title":"Term structure models","head":["Type","Properties","Use"],"rows":[
   ["Equilibrium models","Built on economic variables and explain the curve's shape; not necessarily calibrated to today's curve","Understanding long-run behaviour"],
   ["Arbitrage-free models","Calibrated to today's market curve and reproduce the prices of basic bonds","Day-to-day pricing and hedging"],
   ["One-factor","All rates move through one variable, with mean reversion","Simple pricing and single-duration hedging"],
   ["Multi-factor","Allow independent level, steepness and curvature moves","Precise curve risk management"]]},
  {"type":"calc","title":"Spots against a tree","lines":[
   ["An option-free bond","the two values are equal when the tree is calibrated"],
   ["A bond with an option","the tree is necessary, since the cash flow depends on the path"],
   ["Speed","spot pricing is faster and simpler"],
   ["Transparency","the tree shows the effect of volatility explicitly"]]},
  {"type":"p","t":"Finally: a model is a tool, not a truth. An arbitrage-free model guarantees consistency with today's market, not that the market is right about tomorrow. Models are therefore tested by hedging: does the model produce small price differences against the bond, or do errors repeat in one direction?"},
  {"type":"note","t":"Choosing a model starts from the purpose. Valuing a plain bond needs only a spot curve. Valuing a bond with an option needs a tree or a simulation. Managing portfolio risk needs a multi-factor model and key rate durations."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["القيمة الخالية من المراجحة = مجموع التدفقات مخصومة بالفوريين.","السند بلا خيارات لا تتأثر قيمته بالتقلب.","الشجرة الثنائية المتعادلة: احتمال ٠٫٥ لكل فرع.","التقويم شرط الصلاحية: الشجرة تُعيد إنتاج منحنى الفوري.","الاستقراء العكسي: من آخر خطوة إلى الجذر.","V = [٠٫٥ V(صعود) + ٠٫٥ V(هبوط) + التدفق] ÷ (١ + r).","التقييم بالمسارات = متوسط القيم على المسارات باحتمالاتها.","مونت كارلو للتدفقات المعتمدة على المسار.","النماذج التوازنية تشرح، والخالية من المراجحة تُقوَّم إلى السوق.","عامل واحد للتسعير البسيط، ومتعدد العوامل لمخاطر المنحنى.","التقلب والارتباط مدخلان حاسمان في المحاكاة."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["r₀","٤٪"],
   ["r₁u","٧٪"],
   ["r₁d","٥٪"],
   ["قيمة الفوري","١٠١٫٩١٤"],
   ["قيمة الشجرة","١٠١٫٩٣٢"],
   ["قيمة المسار الصاعد","١٠١٫٠٢٤"],
   ["قيمة المسار الهابط","١٠٢٫٨٣٩"]]}],
 "en":[
  {"type":"ul","items":["Arbitrage-free value = every cash flow discounted at the spot rates.","An option-free bond's value is unaffected by volatility.","An equal-probability tree puts 0.5 on each branch.","Calibration is the test of validity: the tree reproduces the spot curve.","Backward induction runs from the last step to the root.","V = [0.5 V(up) + 0.5 V(down) + cash flow] / (1 + r).","Pathwise valuation averages path values at their probabilities.","Monte Carlo is for cash flows that depend on the path.","Equilibrium models explain; arbitrage-free models calibrate to the market.","One factor for simple pricing, multi-factor for curve risk.","Volatility and correlation are critical simulation inputs."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["r0","4%"],
   ["r1u","7%"],
   ["r1d","5%"],
   ["Spot curve value","101.914"],
   ["Tree value","101.932"],
   ["Up path value","101.024"],
   ["Down path value","102.839"]]}]})

AR = {
 "title":"الإطار الخالي من المراجحة",
 "sub":"المستوى الثاني · الدخل الثابت — التسعير بمنحنى الفوري، والشجرة الثنائية وتقويمها، والاستقراء العكسي والتقييم بالمسارات ومونت كارلو، ونماذج هيكل المهلة، بمثال رقمي كامل.",
 "tree":[
  {"t":"المبدأ","kids":["القيمة من الفوريين","المراجحة","YTM مقابل الفوري","التقلب"]},
  {"t":"الشجرة","kids":["البنية","التقلب","التقويم","الاحتمالات"]},
  {"t":"التقييم","kids":["الاستقراء العكسي","المسارات","مونت كارلو","التدفقات المعتمدة على المسار"]},
  {"t":"النماذج","kids":["توازنية","خالية من المراجحة","عامل واحد","متعدد العوامل"]}],
 "mcq":[
  {"q":"التقييم الخالي من المراجحة يعني:","opts":["الخصم بـYTM واحد","الخصم بأسعار الفوري","الخصم بسعر واحد بلا مخاطرة","استخدام مضاعفات السوق"],"a":1,"why":"كل تدفق بفوريه."},
  {"q":"سند بلا خيارات قيمته تتغير بتغير التقلب:","opts":["نعم","لا","فقط إذا كان طويلًا","فقط إذا كان قصيرًا"],"a":1,"why":"لا خيار فلا أثر للتقلب."},
  {"q":"في الشجرة المتعادلة احتمال كل فرع:","opts":["٠٫٢٥","٠٫٥","حسب التقلب","حسب السعر"],"a":1,"why":"افتراض الشجرة المتعادلة."},
  {"q":"التقويم يعني:","opts":["اختيار تقلب منخفض","جعل الشجرة تُعيد إنتاج منحنى الفوري","استخدام YTM","حذف الاحتمالات"],"a":1,"why":"الاتساق مع السوق."},
  {"q":"٦ ÷ ١٫٠٤ + ١٠٦ ÷ ١٫١٠٢٥ =","opts":["١٠٠","١٠١٫٩١٤","١٠٣٫٢","٩٨٫٥"],"a":1,"why":"٥٫٧٦٩ + ٩٦٫١٤٥."},
  {"q":"عقدة صعود r=٧٪ والتدفق ١٠٦. قيمتها:","opts":["١٠٠","٩٩٫٠٦٥","١٠١","٩٨٫١"],"a":1,"why":"١٠٦ ÷ ١٫٠٧."},
  {"q":"الجذر في المثال:","opts":["١٠١٫٩١٤","١٠١٫٩٣٢","١٠٠","١٠٣"],"a":1,"why":"متوسط العقدتين مع الكوبون مخصومًا بـ٤٪."},
  {"q":"التقييم بالمسارات في الشجرة نفسها:","opts":["يعطي نتيجة مختلفة","يساوي الاستقراء العكسي","لا يحتاج احتمالات","يصلح للخيارات فقط"],"a":1,"why":"التوزيع نفسه."},
  {"q":"مونت كارلو تُستخدم أساسًا عندما:","opts":["التدفقات معتمدة على المسار","السند بلا خيارات","المنحنى مسطح","لا يوجد تقلب"],"a":0,"why":"مثل السداد المبكر."},
  {"q":"النموذج الخالي من المراجحة:","opts":["يشرح شكل المنحنى اقتصاديًا","يُقوَّم إلى منحنى السوق","لا يحتاج بيانات سوق","يفترض تقلبًا صفريًا"],"a":1,"why":"شرطه الاتساق مع السوق اليوم."},
  {"q":"نموذج متعدد العوامل يلزم عندما:","opts":["نريد تسعير سند بسيط","نريد إدارة مخاطر المستوى والانحدار والتقوّس","لا يوجد تقلب","المنحنى أفقي"],"a":1,"why":"حركات مستقلة للمنحنى."},
  {"q":"ارتفاع التقلب في شجرة مقوَّمة:","opts":["يرفع قيمة السند بلا خيارات","لا يغيّر قيمة السند بلا خيارات","يخفض قيمة كل السندات","يمنع التقويم"],"a":1,"why":"التدفق غير مشروط."}]}

EN = {
 "title":"The arbitrage-free valuation framework",
 "sub":"Level II · Fixed income — pricing off the spot curve, the binomial tree and its calibration, backward induction, pathwise valuation and Monte Carlo, and term structure models, with a full worked example.",
 "tree":[
  {"t":"The principle","kids":["Value from spots","Arbitrage","YTM against spots","Volatility"]},
  {"t":"The tree","kids":["Structure","Volatility","Calibration","Probabilities"]},
  {"t":"Valuation","kids":["Backward induction","Pathwise","Monte Carlo","Path-dependent flows"]},
  {"t":"Models","kids":["Equilibrium","Arbitrage-free","One factor","Multi-factor"]}],
 "mcq":[
  {"q":"Arbitrage-free valuation means discounting at:","opts":["One YTM","The spot rates","One risk-free rate","Market multiples"],"a":1,"why":"Each flow at its own spot."},
  {"q":"An option-free bond's value changes with volatility:","opts":["Yes","No","Only if long","Only if short"],"a":1,"why":"No option, so volatility is irrelevant."},
  {"q":"In an equal-probability tree each branch carries:","opts":["0.25","0.5","Depends on volatility","Depends on the rate"],"a":1,"why":"The tree's defining assumption."},
  {"q":"Calibration means:","opts":["Choosing low volatility","Making the tree reproduce the spot curve","Using a YTM","Dropping probabilities"],"a":1,"why":"Consistency with the market."},
  {"q":"6 / 1.04 + 106 / 1.1025 equals:","opts":["100","101.914","103.2","98.5"],"a":1,"why":"5.769 + 96.145."},
  {"q":"An up node at r = 7% with a 106 cash flow is worth:","opts":["100","99.065","101","98.1"],"a":1,"why":"106 / 1.07."},
  {"q":"The root in the example:","opts":["101.914","101.932","100","103"],"a":1,"why":"The two nodes plus the coupon, discounted at 4%."},
  {"q":"Pathwise valuation in the same tree:","opts":["Gives a different result","Equals backward induction","Needs no probabilities","Only works for options"],"a":1,"why":"Same distribution."},
  {"q":"Monte Carlo is used mainly where:","opts":["Cash flows depend on the path","The bond has no options","The curve is flat","There is no volatility"],"a":0,"why":"Prepayment, for example."},
  {"q":"An arbitrage-free model:","opts":["Explains the curve economically","Is calibrated to the market curve","Needs no market data","Assumes zero volatility"],"a":1,"why":"Its condition is consistency with today's market."},
  {"q":"A multi-factor model is needed to:","opts":["Price a plain bond","Manage level, steepness and curvature risk","Work with no volatility","Handle a flat curve"],"a":1,"why":"Independent curve moves."},
  {"q":"Higher volatility in a calibrated tree:","opts":["Raises an option-free bond's value","Leaves an option-free bond's value unchanged","Lowers every bond's value","Prevents calibration"],"a":1,"why":"The cash flow is unconditional."}]}

out = {
 "slug":"cf2-27",
 "crumb_ar":"المستوى الثاني · الدخل الثابت",
 "crumb_en":"Level II · Fixed income",
 "chips":[["الفكرة ببساطة","The idea"],["الشجرة والتقويم","The tree"],["الاستقراء والمسارات","Induction and paths"],["مثال كامل","Full example"],["النماذج","Models"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-27.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
