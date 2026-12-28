# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"النماذج متعددة العوامل تشرح عائد الأصل بمجموعة صغيرة من المخاطر المشتركة بدل عامل واحد. فالسهم لا يتحرك مع السوق فقط، بل مع النمو والقطاع والحجم والقيمة والزخم، وكل عامل منها له علاوة مخاطرة خاصة به."},
  {"type":"p","t":"ونظرية تسعير المراجحة (APT) هي الأساس النظري: إن كان عاملان يفسران العائد، فالأصول التي لها التعرض نفسه يجب أن يكون لها العائد المتوقع نفسه، وإلا ظهرت مراجحة. ولهذا تُبنى المعادلة على التعرضات والعلاوات لا على أصل مرجعي واحد."},
  {"type":"calc","title":"المعادلة","lines":[
   ["E(R) = الخالي من المخاطر + مجموع (β × علاوة العامل)","—"],
   ["β = حساسية الأصل للعامل","—"],
   ["علاوة العامل = العائد الزائد الذي يطلبه السوق لهذا التعرض","—"],
   ["المراجحة: تعرضان متساويان وعائدان مختلفان","تُستغل بمركزين متعاكسين"]]},
  {"type":"note","t":"قاعدة: في APT لا يوجد «أصل مرجعي» واحد كما في CAPM. ما يهم هو أن الأصول ذات التعرضات المتساوية لا يمكن أن تختلف في العائد المتوقع، وهذا هو شرط عدم المراجحة."}],
 "en":[
  {"type":"p","t":"Multifactor models explain an asset's return through a few shared risks instead of one. A share does not move only with the market but with growth, the sector, size, value and momentum, and each factor carries its own risk premium."},
  {"type":"p","t":"Arbitrage pricing theory is the foundation: where two factors explain returns, assets with the same exposures must have the same expected return, or an arbitrage exists. The equation is therefore built on exposures and premia rather than on a single reference asset."},
  {"type":"calc","title":"The equation","lines":[
   ["E(R) = the risk-free rate + the sum of (beta x the factor premium)","-"],
   ["Beta is the asset's sensitivity to the factor","-"],
   ["A factor premium is the excess return the market demands for that exposure","-"],
   ["Arbitrage: equal exposures with different expected returns","exploited with two offsetting positions"]]},
  {"type":"note","t":"The rule: APT has no single reference asset as the CAPM does. What matters is that assets with equal exposures cannot differ in expected return, and that is the no-arbitrage condition."}]})

S.append({
 "h_ar":"ثلاثة أنواع من النماذج","h_en":"Three kinds of model",
 "ar":[
  {"type":"table","title":"المقارنة","head":["النوع","المدخلات","الاستخدام الغالب"],"rows":[
   ["اقتصادي كلي","مفاجآت في متغيرات الاقتصاد (نمو، تضخم، فائدة)","تفسير العائد وفهم المخاطرة المنهجية"],
   ["أساسي","خصائص الشركة (حجم، قيمة، ربحية)","بناء نماذج المخاطرة وإدارة المحافظ"],
   ["إحصائي","تحليل العوامل على سلسلة العوائد نفسها","استخلاص عوامل غير ملاحظة"]]},
  {"type":"p","t":"الفرق العملي بين الأنواع في قابلية التفسير: النموذج الاقتصادي يخبرك ما الذي تحرّك (تضخم أو نمو)، والنموذج الأساسي يخبرك أي نوع من الأسهم يتحرك (صغيرة أو قيمة)، والإحصائي يعطي عوامل لا تُسمّى بالضرورة، فيصلح للتقدير لا للشرح."},
  {"type":"calc","title":"نموذج اقتصادي بسيط","lines":[
   ["العائد = الثابت + β(نمو) × مفاجأة النمو + β(تضخم) × مفاجأة التضخم + خطأ","—"],
   ["المفاجأة = الفعلي − المتوقع","—"],
   ["ما هو متوقع لا يحرك السعر","الأسعار تُسعَّر مسبقًا"]]},
  {"type":"note","t":"تحذير: استخدام عوامل إحصائية بلا تفسير في قرار استثماري خطر. العامل الذي لا تعرف مصدره لا تعرف متى يتوقف عن العمل."}],
 "en":[
  {"type":"table","title":"The comparison","head":["Type","Inputs","Usual use"],"rows":[
   ["Macroeconomic","Surprises in economic variables, growth, inflation, rates","Explaining returns and understanding systematic risk"],
   ["Fundamental","Company attributes, size, value, profitability","Building risk models and managing portfolios"],
   ["Statistical","Factor analysis on the return series itself","Extracting unobserved factors"]]},
  {"type":"p","t":"The practical difference is interpretability: a macro model tells you what moved, inflation or growth; a fundamental model tells you what kind of stock moved, small or value; a statistical model gives factors that need not be named, so it suits estimation rather than explanation."},
  {"type":"calc","title":"A simple macro model","lines":[
   ["Return = the intercept + beta(growth) x the growth surprise + beta(inflation) x the inflation surprise + error","-"],
   ["The surprise is the actual minus the expected","-"],
   ["What is expected does not move the price","prices are set in advance"]]},
  {"type":"note","t":"A caution: using statistical factors with no interpretation in an investment decision is risky. A factor whose source you do not know is one whose stopping is unpredictable."}]})

S.append({
 "h_ar":"الاستخدامات والمخاطرة النشطة","h_en":"Uses and active risk",
 "ar":[
  {"type":"table","title":"استخدامات النماذج","head":["الاستخدام","ما تعطيه"],"rows":[
   ["قياس التعرض","كم من عائد المحفظة يأتي من كل عامل"],
   ["إدارة المخاطرة","تفكيك المخاطرة إلى عوامل وخطأ خاص"],
   ["بناء المحفظة","التحكم في التعرضات المستهدفة"],
   ["تقييم الأداء","هل العائد من اختيار الأوراق أم من تحيز لعامل"],
   ["تحديد مصدر المخاطرة النشطة","فرق التعرض عن المؤشر"]]},
  {"type":"calc","title":"تفكيك المخاطرة النشطة","lines":[
   ["المخاطرة النشطة الكلية = جذر(مخاطرة العوامل² + المخاطرة الخاصة²)","—"],
   ["مثال: عوامل ٤٪ وخطأ خاص ٣٪","جذر(١٦ + ٩) = ٥٪"],
   ["المخاطرة الخاصة قابلة للتنويع داخل المحفظة","مخاطرة العوامل لا تُنوَّع"]]},
  {"type":"p","t":"وهذا التفكيك يشرح مصدر نسبة المعلومات: مدير يعتمد على تحيزات عوامل يحصل على مخاطرة نشطة كبيرة بلا مهارة اختيار، ومدير يعتمد على الانتقاء يحصل على مخاطرة خاصة قابلة للتنويع. والثاني يستطيع أن يبني نسبة معلومات أعلى بنفس المخاطرة."},
  {"type":"note","t":"قاعدة التقييم: اسأل عن مصدر العائد النشط قبل الحكم على المدير. عائد من تحيز لعامل قيمة أو حجم يمكن الحصول عليه بصندوق مؤشر عامل بتكلفة أقل."}],
 "en":[
  {"type":"table","title":"What the models are used for","head":["Use","What it gives"],"rows":[
   ["Measuring exposure","How much of the portfolio's return comes from each factor"],
   ["Risk management","Breaking risk into factors and specific error"],
   ["Portfolio construction","Controlling the intended exposures"],
   ["Performance evaluation","Whether return came from selection or a factor tilt"],
   ["Locating active risk","The exposure gap to the benchmark"]]},
  {"type":"calc","title":"Decomposing active risk","lines":[
   ["Total active risk = the root of (factor risk squared + specific risk squared)","-"],
   ["Example: 4% from factors and 3% specific","the root of (16 + 9) = 5%"],
   ["Specific risk diversifies within the portfolio","factor risk does not"]]},
  {"type":"p","t":"This decomposition explains where an information ratio comes from: a manager relying on factor tilts gets large active risk with no selection skill, and one relying on selection gets specific risk that diversifies. The second can build a higher information ratio on the same risk."},
  {"type":"note","t":"An assessment rule: ask where the active return came from before judging the manager. A return from a tilt to value or size can be bought in a factor index fund for less."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"خالٍ من المخاطر ٣٪، علاوة عامل النمو ٢٪، علاوة عامل التضخم ١٫٥٪. سهم بحساسية ١٫٢ للنمو و−٠٫٥ للتضخم، ومحفظة بحساسية ١٫٠ و٠٫٥."},
  {"type":"calc","title":"العائد المتوقع","lines":[
   ["السهم = ٣ + (١٫٢ × ٢) + (−٠٫٥ × ١٫٥)","٤٫٦٥٪"],
   ["المحفظة = ٣ + (١٫٠ × ٢) + (٠٫٥ × ١٫٥)","٥٫٧٥٪"],
   ["الفارق بسبب التعرض للتضخم","١٫١٠ نقطة"]]},
  {"type":"calc","title":"اختبار المراجحة","lines":[
   ["محفظتان بنفس التعرضات: ١٫٠ للنمو و٠٫٥ للتضخم","—"],
   ["الأولى عائدها المتوقع ٥٫٧٥٪ والثانية ٦٫٧٥٪","—"],
   ["المراجحة: شراء الثانية وبيع الأولى","مركز صافٍ صفري"],
   ["الربح المتوقع ١٪ قبل تكاليف التمويل","وبعد ٠٫٣٪ تمويل يبقى ٠٫٧٪"]]},
  {"type":"calc","title":"تفكيك المخاطرة النشطة","lines":[
   ["مخاطرة عوامل ٤٪ ومخاطرة خاصة ٣٪","٥٪ إجمالًا"],
   ["لو ضاعفنا التعرض للعوامل إلى ٨٪","جذر(٦٤ + ٩) = ٨٫٥٤٪"],
   ["المخاطرة النشطة ترتفع بلا زيادة في المهارة","نسبة المعلومات تنخفض"]]},
  {"type":"note","t":"الدرس: التعرض لعامل ليس مهارة. من يضاعف تعرضه للعوامل يضاعف مخاطرته النشطة بلا تحسين نسبته، لأن مخاطرة العوامل لا تُنوَّع ولا تُكتسب بالتحليل الجزئي."}],
 "en":[
  {"type":"p","t":"A risk-free rate of 3%, a growth factor premium of 2% and an inflation factor premium of 1.5%. A share with a 1.2 sensitivity to growth and -0.5 to inflation, and a portfolio with 1.0 and 0.5."},
  {"type":"calc","title":"The expected return","lines":[
   ["The share, 3 + (1.2 x 2) + (-0.5 x 1.5)","4.65%"],
   ["The portfolio, 3 + (1.0 x 2) + (0.5 x 1.5)","5.75%"],
   ["The gap comes from the inflation exposure","1.10 points"]]},
  {"type":"calc","title":"An arbitrage test","lines":[
   ["Two portfolios with the same exposures, 1.0 to growth and 0.5 to inflation","-"],
   ["The first expects 5.75% and the second 6.75%","-"],
   ["The arbitrage: buy the second and short the first","a zero net position"],
   ["An expected 1% before financing costs","0.7% after 0.3% of financing"]]},
  {"type":"calc","title":"Decomposing active risk","lines":[
   ["4% of factor risk and 3% specific","5% in total"],
   ["Doubling the factor exposure to 8%","the root of (64 + 9) = 8.54%"],
   ["Active risk rises with no added skill","so the information ratio falls"]]},
  {"type":"note","t":"The lesson: a factor exposure is not skill. Doubling the factor exposure doubles active risk without improving the ratio, because factor risk neither diversifies nor comes from bottom-up analysis."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["E(R) = الخالي من المخاطر + مجموع (β × علاوة العامل).","APT لا يحتاج أصلًا مرجعيًا، بل تعرضات متساوية بعائد متساوٍ.","المراجحة: تعرضان متساويان وعائدان مختلفان.","النموذج الاقتصادي يفسر، والأساسي يُستخدم للمخاطرة، والإحصائي للتقدير.","المفاجأة = الفعلي − المتوقع، وهي ما يحرك السعر.","المخاطرة النشطة = جذر(عوامل² + خاصة²).","المخاطرة الخاصة تُنوَّع، ومخاطرة العوامل لا.","التعرض لعامل ليس مهارة.","تقييم الأداء يبدأ بتفكيك العائد إلى عوامل وانتقاء.","عدد العوامل ليس دقة: العوامل المترابطة تكرر المعلومة.","العامل بلا تفسير لا يُستخدم في القرار.","عائد تحيز عامل يمكن الحصول عليه بتكلفة أقل عبر صندوق عامل."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["الخالي من المخاطر","٣٪"],
   ["علاوة النمو","٢٪"],
   ["علاوة التضخم","١٫٥٪"],
   ["عائد السهم المتوقع","٤٫٦٥٪"],
   ["عائد المحفظة المتوقع","٥٫٧٥٪"],
   ["ربح المراجحة بعد التمويل","٠٫٧٪"]]}],
 "en":[
  {"type":"ul","items":["E(R) = the risk-free rate + the sum of (beta x the factor premium).","APT needs no reference asset, only equal exposures with equal returns.","Arbitrage: equal exposures with different returns.","A macro model explains, a fundamental one serves risk, a statistical one estimates.","The surprise is the actual minus the expected, and it moves the price.","Active risk = the root of (factor risk squared + specific risk squared).","Specific risk diversifies; factor risk does not.","A factor exposure is not skill.","Performance evaluation starts by splitting return into factors and selection.","More factors is not more accuracy: correlated factors repeat information.","A factor without an interpretation stays out of the decision.","A factor tilt's return can be bought more cheaply in a factor fund."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The risk-free rate","3%"],
   ["The growth premium","2%"],
   ["The inflation premium","1.5%"],
   ["The share's expected return","4.65%"],
   ["The portfolio's expected return","5.75%"],
   ["The arbitrage profit after financing","0.7%"]]}]})

AR = {
 "title":"استخدام النماذج متعددة العوامل",
 "sub":"المستوى الثاني · بناء المحفظة — نظرية تسعير المراجحة، والعائد المتوقع من التعرضات والعلاوات، والنماذج الاقتصادية والأساسية والإحصائية، وتفكيك المخاطرة النشطة، بمثال رقمي كامل.",
 "tree":[
  {"t":"الأساس","kids":["APT","التعرضات","علاوات العوامل","عدم المراجحة"]},
  {"t":"النماذج","kids":["اقتصادي كلي","أساسي","إحصائي","المقارنة"]},
  {"t":"المخاطرة","kids":["عوامل","خاصة","تفكيك","نسبة المعلومات"]},
  {"t":"التقييم","kids":["مصدر العائد","تحيز العامل","التكلفة","القرار"]}],
 "mcq":[
  {"q":"E(R) في APT =","opts":["الخالي من المخاطر + مجموع (β × علاوة)","الخالي من المخاطر + β × علاوة السوق","العائد ÷ المخاطرة","متوسط العوائد"],"a":0,"why":"الصيغة متعددة العوامل."},
  {"q":"APT يحتاج:","opts":["تعرضات متساوية بعائد متساوٍ","أصلًا مرجعيًا واحدًا","مؤشرًا واحدًا","لا شيء"],"a":0,"why":"شرط عدم المراجحة."},
  {"q":"خالٍ ٣٪ وβ نمو ١٫٢ وعلاوة ٢٪ وβ تضخم −٠٫٥ وعلاوة ١٫٥٪:","opts":["٤٫٦٥٪","٥٫٧٥٪","٦٫٠٪","٣٫٩٪"],"a":0,"why":"٣ + ٢٫٤ − ٠٫٧٥."},
  {"q":"المراجحة تظهر عندما:","opts":["تتساوى التعرضات وتختلف العوائد المتوقعة","تختلف التعرضات","ترتفع الفائدة","ينخفض التضخم"],"a":0,"why":"فرصة بلا مخاطرة."},
  {"q":"النموذج الاقتصادي الكلي مدخلاته:","opts":["مفاجآت المتغيرات الاقتصادية","خصائص الشركة","سلسلة العوائد","التصنيف الائتماني"],"a":0,"why":"الفرق عن المتوقع."},
  {"q":"النموذج الأساسي يستخدم عادةً في:","opts":["نماذج المخاطرة وإدارة المحافظ","شرح التضخم","التنبؤ بالسياسة","تسعير الخيارات"],"a":0,"why":"خصائص الشركة."},
  {"q":"ما يحرك السعر:","opts":["المفاجأة لا المستوى","المستوى","المتوسط","عدد المتعاملين"],"a":0,"why":"الأسعار تُسعَّر مسبقًا."},
  {"q":"المخاطرة النشطة =","opts":["جذر(عوامل² + خاصة²)","عوامل + خاصة","عوامل ÷ خاصة","الخاصة وحدها"],"a":0,"why":"تفكيك الجذر."},
  {"q":"المخاطرة الخاصة:","opts":["تُنوَّع داخل المحفظة","لا تُنوَّع","تساوي مخاطرة السوق","تُهمل دائمًا"],"a":0,"why":"خاصة بالورقة."},
  {"q":"مضاعفة التعرض للعوامل:","opts":["ترفع المخاطرة النشطة بلا مهارة","ترفع نسبة المعلومات","لا أثر","تخفض المخاطرة"],"a":0,"why":"مخاطرة العوامل لا تُكتسب بالتحليل."},
  {"q":"عائد تحيز عامل يمكن الحصول عليه:","opts":["بصندوق عامل بتكلفة أقل","فقط بالتحليل الجزئي","بلا تكلفة","لا يمكن الحصول عليه"],"a":0,"why":"لا يستحق أتعاب إدارة نشطة."},
  {"q":"عدد العوامل الأكبر:","opts":["ليس دقة تلقائية","دقة أعلى دائمًا","يُلغي المخاطرة","يخفض التكلفة"],"a":0,"why":"العوامل المترابطة تكرر المعلومة."}]}

EN = {
 "title":"Using multifactor models",
 "sub":"Level II · Portfolio construction — arbitrage pricing theory, expected return from exposures and premia, macro, fundamental and statistical models, and decomposing active risk, with a full worked example.",
 "tree":[
  {"t":"The basis","kids":["APT","Exposures","Factor premia","No arbitrage"]},
  {"t":"Models","kids":["Macro","Fundamental","Statistical","Comparison"]},
  {"t":"Risk","kids":["Factors","Specific","Decomposition","The information ratio"]},
  {"t":"Evaluation","kids":["Return source","A factor tilt","Cost","The decision"]}],
 "mcq":[
  {"q":"E(R) under APT equals:","opts":["The risk-free rate + the sum of (beta x premium)","The risk-free rate + beta x the market premium","Return / risk","The average of returns"],"a":0,"why":"The multifactor form."},
  {"q":"APT needs:","opts":["Equal exposures with equal returns","One reference asset","One index","Nothing"],"a":0,"why":"The no-arbitrage condition."},
  {"q":"A 3% risk-free rate, a 1.2 growth beta with a 2% premium and a -0.5 inflation beta with a 1.5% premium:","opts":["4.65%","5.75%","6.0%","3.9%"],"a":0,"why":"3 + 2.4 - 0.75."},
  {"q":"Arbitrage appears where:","opts":["Exposures match and expected returns differ","Exposures differ","Rates rise","Inflation falls"],"a":0,"why":"A riskless opportunity."},
  {"q":"A macro model's inputs are:","opts":["Surprises in economic variables","Company attributes","The return series","Credit ratings"],"a":0,"why":"The difference from the expected."},
  {"q":"A fundamental model is usually used for:","opts":["Risk models and portfolio management","Explaining inflation","Forecasting policy","Pricing options"],"a":0,"why":"Company attributes."},
  {"q":"What moves a price is:","opts":["The surprise, not the level","The level","The average","The number of traders"],"a":0,"why":"Prices are set in advance."},
  {"q":"Active risk equals:","opts":["The root of (factor squared + specific squared)","Factors + specific","Factors / specific","Specific alone"],"a":0,"why":"The root decomposition."},
  {"q":"Specific risk:","opts":["Diversifies within the portfolio","Does not diversify","Equals market risk","Is always ignored"],"a":0,"why":"It is security-specific."},
  {"q":"Doubling the factor exposure:","opts":["Raises active risk with no skill","Raises the information ratio","Has no effect","Lowers risk"],"a":0,"why":"Factor risk is not earned by analysis."},
  {"q":"The return from a factor tilt can be obtained:","opts":["In a factor fund for less","Only through bottom-up work","For free","Not at all"],"a":0,"why":"It does not justify active fees."},
  {"q":"More factors:","opts":["Is not automatically more accuracy","Is always more accurate","Removes risk","Lowers cost"],"a":0,"why":"Correlated factors repeat information."}]}

out = {
 "slug":"cf2-40",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["أنواع النماذج","The models"],["الاستخدامات","Uses"],["مثال كامل","Full example"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-40.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
