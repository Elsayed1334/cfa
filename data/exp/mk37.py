# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"لا يؤثر أي حدث اقتصادي في الأسعار إلا عبر ثلاثة أبواب: أسعار الفائدة الخالية من المخاطر عبر الآجال، أو توقيت ومقدار التدفقات المتوقعة، أو علاوات المخاطرة. ومن يعرف أي باب تحرك يعرف أي أصل يتأثر وكيف."},
  {"type":"table","title":"الأبواب الثلاثة","head":["الباب","مثال","الأصول الأكثر تأثرًا"],"rows":[
   ["أسعار الفائدة","تغيير متوقع في سياسة البنك المركزي","السندات الطويلة، وأسهم النمو"],
   ["التدفقات المتوقعة","تغيّر توقعات الأرباح أو الإيجارات","الأسهم، والعقار"],
   ["علاوات المخاطرة","اتساع سبريد الائتمان أو علاوة الأسهم","الائتمان، والأسهم الدورية"]]},
  {"type":"p","t":"والأسعار تتحرك مع التغيّر في التوقعات لا مع المستوى نفسه: خبر سيئ متوقع بالكامل لا يحرك السعر، وخبر أقل سوءًا من المتوقع يرفعه. ولهذا يُسأل دائمًا: ما كان متوقعًا قبل الخبر؟"},
  {"type":"note","t":"قاعدة: التوقعات تُسعَّر مسبقًا. ومن يفسر حركة السعر بالمستوى («الاقتصاد ضعيف فالسوق ينزل») يفسر بالمقلوب؛ السوق ينزل عندما يكون الواقع أسوأ من التوقع، لا عندما يكون ضعيفًا."}],
 "en":[
  {"type":"p","t":"No economic event moves prices except through three doors: default-free interest rates across maturities, the timing and size of expected cash flows, or risk premiums. Knowing which door moved tells you which assets are affected and how."},
  {"type":"table","title":"The three doors","head":["Door","Example","Most affected assets"],"rows":[
   ["Interest rates","An expected change in central bank policy","Long bonds and growth equities"],
   ["Expected cash flows","A change in expected earnings or rents","Equities and property"],
   ["Risk premiums","Wider credit spreads or a higher equity premium","Credit and cyclical equities"]]},
  {"type":"p","t":"Prices move with the change in expectations rather than with the level: fully anticipated bad news does not move a price, and news less bad than expected lifts it. So the first question is always what was expected before the news."},
  {"type":"note","t":"The rule: expectations are priced in advance. Explaining a price move by a level, as in the economy is weak so the market falls, gets the direction wrong; the market falls when reality is worse than expected, not when it is weak."}]})

S.append({
 "h_ar":"النمو والفائدة الحقيقية","h_en":"Growth and the real rate",
 "ar":[
  {"type":"p","t":"المعدل الحقيقي القصير الأجل يرتبط بالنمو المتوقع وبتقلب ذلك النمو: اقتصاد ينمو بسرعة أكبر يحتاج معدلًا حقيقيًا أعلى، واقتصاد تقلب نموه أعلى يطلب معدلًا أعلى أيضًا لأن الادخار فيه أكثر خطرًا."},
  {"type":"calc","title":"العلاقات","lines":[
   ["نمو متوقع أعلى ← معدل حقيقي أعلى","—"],
   ["تقلب نمو أعلى ← علاوة أعلى في المعدل الحقيقي","—"],
   ["معدل اسمي ≈ معدل حقيقي + تضخم متوقع + علاوة مخاطرة تضخم","—"],
   ["علاوة مخاطرة الأسهم تعوّض ضعف التحوط الاستهلاكي","—"]]},
  {"type":"p","t":"وفكرة التحوط الاستهلاكي تشرح لماذا يختلف العائد المتوقع بين الأصول: الأصل الذي يدفع جيدًا في الأوقات السيئة (سند حكومي طويل، أو ذهب) تحوط جيد، فيقبل مستثمروه عائدًا متوقعًا أقل. والسهم ليس تحوطًا جيدًا لأنه يهبط مع ضعف الاقتصاد، فيطلب حائزه علاوة أعلى."},
  {"type":"note","t":"نتيجة غير بديهية: الأصل الأكثر أمانًا في الأزمة هو الأصل الأقل عائدًا في المتوسط. ومن يطلب أمانًا أكبر يدفع ثمنه في صورة عائد متوقع أقل، لا أعلى."}],
 "en":[
  {"type":"p","t":"The short-term real rate is tied to expected growth and to the volatility of that growth: an economy growing faster needs a higher real rate, and one whose growth is more volatile also demands a higher real rate, because saving in it is riskier."},
  {"type":"calc","title":"The relations","lines":[
   ["Higher expected growth means a higher real rate","-"],
   ["Higher growth volatility means a premium in the real rate","-"],
   ["Nominal rate is about the real rate + expected inflation + an inflation risk premium","-"],
   ["The equity risk premium pays for poor consumption hedging","-"]]},
  {"type":"p","t":"The consumption hedging idea explains why expected returns differ across assets: an asset that pays well in bad times, a long government bond or gold, is a good hedge, so its holders accept a lower expected return. An equity is a poor hedge because it falls with a weakening economy, so its holder demands more."},
  {"type":"note","t":"A counter-intuitive result: the safest asset in a crisis is the lowest-return asset on average. Someone demanding more safety pays for it in a lower expected return, not a higher one."}]})

S.append({
 "h_ar":"الدورة الاقتصادية","h_en":"The business cycle",
 "ar":[
  {"type":"table","title":"الدورة عبر الأسواق","head":["المرحلة","السياسة والمعدلات","السندات","الائتمان والأسهم"],"rows":[
   ["توسع مبكر","تيسير ومعدلات منخفضة","منحنى صاعد، أداء جيد للطويل","سبريدات ضيقة وأرباح متعافية"],
   ["توسع متأخر","تشديد ورفع معدلات","ضغط على الطويل","سبريدات تتسع تدريجيًا"],
   ["انقباض","تيسير سريع لاحقًا","منحنى قد ينقلب ثم يصعد","سبريدات تتسع وأرباح تتراجع"],
   ["تعافٍ","تيسير","أداء قوي مع انخفاض المعدلات","سبريدات تضيق تدريجيًا"]]},
  {"type":"p","t":"وشكل المنحنى يعكس المرحلة: الانقلاب (معدلات قصيرة أعلى من الطويلة) يظهر عند تشديد قوي وتوقع تباطؤ، وهو مؤشر على قيود السياسة لا تنبؤ مضمون بركود. وسبريد الائتمان يتسع في الانقباض لأن احتمال التعثر يرتفع ولأن السيولة تنقص."},
  {"type":"p","t":"وتوقعات نمو الأرباح تتحرك مع الدورة: في التوسع تُرفع التوقعات وتُرفع المضاعفات، وفي الانقباض تُخفض التوقعات ويُخفض المضاعف معها، فيتضاعف أثر التباطؤ على السعر. وهذا ما يسمى الأثر المزدوج للدورة على المضاعف والأرباح."},
  {"type":"note","t":"قاعدة التوقيت: السياسة تعمل بتأخير، والسوق يسبق الاقتصاد. ولهذا تكون ذروة التشاؤم في منتصف الانقباض تقريبًا، وذروة التفاؤل قبل انتهاء التوسع."}],
 "en":[
  {"type":"table","title":"The cycle across markets","head":["Phase","Policy and rates","Bonds","Credit and equities"],"rows":[
   ["Early expansion","Easing and low rates","A steep curve, long bonds do well","Tight spreads and recovering earnings"],
   ["Late expansion","Tightening and rising rates","Pressure on the long end","Spreads widen gradually"],
   ["Contraction","Rapid easing later","The curve may invert and then steepen","Spreads widen and earnings fall"],
   ["Recovery","Easing","Strong performance as rates fall","Spreads narrow gradually"]]},
  {"type":"p","t":"The curve's shape reflects the phase: an inversion, short rates above long, appears under forceful tightening with expected slowing, a sign of policy constraint rather than a guaranteed recession call. Credit spreads widen in contraction because default probability rises and liquidity falls."},
  {"type":"p","t":"Earnings growth expectations move with the cycle: in expansion expectations and multiples are both raised, and in contraction both are cut, so the effect of a slowdown on price doubles. That is the cycle's double effect on multiple and earnings."},
  {"type":"note","t":"A timing rule: policy works with a lag and the market leads the economy. So pessimism usually peaks near the middle of a contraction, and optimism before an expansion ends."}]})

S.append({
 "h_ar":"التضخم والائتمان","h_en":"Inflation and credit",
 "ar":[
  {"type":"calc","title":"التضخم المتوقع من الفرق","lines":[
   ["سند اسمي ٥ سنوات ٤٫٢٠٪ وسند مرتبط بالتضخم ١٫٦٠٪","—"],
   ["الفرق = ٤٫٢٠ − ١٫٦٠","٢٫٦٠٪"],
   ["الفرق يشمل تضخمًا متوقعًا + علاوة مخاطرة تضخم + فرق سيولة","—"],
   ["التضخم المتوقع الحقيقي أقل من ٢٫٦٠٪ عادةً","—"]]},
  {"type":"p","t":"ويؤثر التضخم في الأسهم عبر قدرة الشركة على تمرير التكاليف: شركة بعلامة قوية تحافظ على هامشها، وشركة بلا قدرة تسعيرية يتآكل هامشها. ولهذا لا يُقاس أثر التضخم على مؤشر الأسهم ككل بل على قدرة التسعير في كل قطاع."},
  {"type":"calc","title":"أثر اتساع السبريد","lines":[
   ["سبريد يتسع ١٥٠ نقطة أساس","—"],
   ["المدة ٣٫٦","—"],
   ["أثر السعر ≈ −١٫٥٠٪ × ٣٫٦","−٥٫٤٠٪"],
   ["قبل التعويض بعائد الكوبون","خسارة رأس مال"]]},
  {"type":"p","t":"وخصائص سوق منتجات الشركة تحدد جودتها الائتمانية: طلب مستقر، وقدرة تسعيرية، وحصة سوقية، وعدم وجود بدائل قريبة، وتنوّع العملاء. سوق يسهل فيه دخول منافس جديد لا يعطي تدفقًا نقديًا يمكن الاعتماد عليه لسداد الدين."},
  {"type":"note","t":"تحذير: الفرق بين الاسمي والمرتبط بالتضخم ليس قياسًا خالصًا للتضخم المتوقع. من يستخدمه كتوقع مباشر يبالغ في التضخم بمقدار العلاوات، وهي علاوات تتغير مع الطلب على الحماية."}],
 "en":[
  {"type":"calc","title":"Expected inflation from the gap","lines":[
   ["A five-year nominal bond at 4.20% and an inflation-linked bond at 1.60%","-"],
   ["The gap, 4.20 - 1.60","2.60%"],
   ["The gap holds expected inflation + an inflation risk premium + a liquidity difference","-"],
   ["True expected inflation is usually below 2.60%","-"]]},
  {"type":"p","t":"Inflation reaches equities through a company's power to pass on costs: a strong brand holds its margin and a company without pricing power sees it erode. The effect of inflation is therefore not read at the index level but through pricing power in each sector."},
  {"type":"calc","title":"The effect of a wider spread","lines":[
   ["A spread widening by 150 basis points","-"],
   ["Duration of 3.6","-"],
   ["The price effect, about -1.50% x 3.6","-5.40%"],
   ["Before the coupon income offsets it","a capital loss"]]},
  {"type":"p","t":"The character of a company's product market sets its credit quality: stable demand, pricing power, market share, the absence of close substitutes, and customer diversity. A market that a new entrant can enter easily gives no cash flow a lender can rely on."},
  {"type":"note","t":"A caution: the gap between nominal and inflation-linked bonds is not a clean measure of expected inflation. Using it as a direct forecast overstates inflation by the premia, and those premia move with demand for protection."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"معدل حقيقي قصير ١٫٥٪، تضخم متوقع ٢٫٥٪، علاوة مخاطرة أسهم ٤٫٥٪، عائد سند ٥ سنوات ٤٫٥٪ ومدته ٤٫٣، وسبريد ائتمان ١٨٠ نقطة ومدة ٣٫٦."},
  {"type":"calc","title":"العائد المتوقع للأسهم","lines":[
   ["معدل حقيقي ١٫٥ + تضخم ٢٫٥","٤٫٠٪"],
   ["+ علاوة مخاطرة الأسهم ٤٫٥","٨٫٥٪"],
   ["مضاعف ١٥ يعني عائد ربح ٦٫٦٧٪","والفرق يُفسر بالنمو المتوقع"]]},
  {"type":"calc","title":"أثر تغيّر المعدلات على السند","lines":[
   ["العائد الابتدائي","٤٫٥٠٪"],
   ["ارتفاع متوقع في العائد ٢٥ نقطة أساس والمدة ٤٫٣","−١٫٠٨٪ سعرًا"],
   ["العائد المتوقع للسنة ≈ ٤٫٥٠ − ١٫٠٨","٣٫٤٢٪"],
   ["لو انخفض العائد ٢٥ نقطة","٤٫٥٠ + ١٫٠٨ = ٥٫٥٨٪"]]},
  {"type":"calc","title":"أثر السبريد على الائتمان","lines":[
   ["سبريد ١٨٠ نقطة والمدة ٣٫٦","عائد إضافي ١٫٨٠٪"],
   ["اتساع ١٥٠ نقطة","−٥٫٤٠٪ سعرًا"],
   ["صافي الأثر في سنة الضغط = ١٫٨٠ − ٥٫٤٠","−٣٫٦٠٪"]]},
  {"type":"note","t":"لاحظ الأرقام معًا: نفس الخبر الاقتصادي (تباطؤ) يخفض توقعات الأرباح ويرفع العلاوات ويرفع المعدلات الحقيقية في وقت واحد، فتتضاعف الخسارة في الأصول الدورية. وهذا هو معنى أن الأبواب الثلاثة قد تتحرك في اتجاه واحد."}],
 "en":[
  {"type":"p","t":"A short real rate of 1.5%, expected inflation of 2.5%, an equity risk premium of 4.5%, a five-year bond at 4.5% with a duration of 4.3, and a credit spread of 180 basis points with a duration of 3.6."},
  {"type":"calc","title":"The equity expected return","lines":[
   ["A 1.5% real rate plus 2.5% inflation","4.0%"],
   ["Plus a 4.5% equity risk premium","8.5%"],
   ["A multiple of 15 implies a 6.67% earnings yield","the gap is explained by expected growth"]]},
  {"type":"calc","title":"The rate effect on the bond","lines":[
   ["The starting yield","4.50%"],
   ["A 25 basis point rise expected with a duration of 4.3","-1.08% in price"],
   ["The expected annual return, about 4.50 - 1.08","3.42%"],
   ["If the yield fell 25 basis points","4.50 + 1.08 = 5.58%"]]},
  {"type":"calc","title":"The spread effect on credit","lines":[
   ["A 180 basis point spread with a duration of 3.6","1.80% of extra yield"],
   ["A widening of 150 basis points","-5.40% in price"],
   ["The net effect in a stress year, 1.80 - 5.40","-3.60%"]]},
  {"type":"note","t":"Read the numbers together: one economic event, a slowdown, cuts earnings expectations, raises premia and raises the real rate at once, so the loss on cyclical assets multiplies. That is what it means for the three doors to move in one direction."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الأثر الاقتصادي يمر بثلاثة أبواب: المعدلات، والتدفقات، والعلاوات.","الأسعار تتحرك مع تغيّر التوقعات لا مع المستوى.","نمو متوقع أعلى وتقلب أعلى ← معدل حقيقي أعلى.","الاسمي ≈ حقيقي + تضخم متوقع + علاوة مخاطرة تضخم.","الأصل الذي يتحوط استهلاكيًا جيدًا له عائد متوقع أقل.","الانقلاب يعكس تشديدًا وتوقع تباطؤ، لا تنبؤًا مؤكدًا.","سبريد الائتمان يتسع في الانقباض لارتفاع التعثر ونقص السيولة.","المضاعف والأرباح يتحركان مع الدورة فيتضاعف الأثر.","الفرق بين الاسمي والمرتبط بالتضخم يشمل علاوات لا تضخمًا خالصًا.","قدرة التسعير تحدد أثر التضخم على هامش الشركة.","خصائص سوق المنتج تحدد الجودة الائتمانية.","السياسة تعمل بتأخير والسوق يسبق الاقتصاد."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["المعدل الحقيقي","١٫٥٪"],
   ["التضخم المتوقع","٢٫٥٪"],
   ["علاوة مخاطرة الأسهم","٤٫٥٪"],
   ["عائد الأسهم المتوقع","٨٫٥٪"],
   ["عائد السند المتوقع مع رفع ٢٥ نقطة","٣٫٤٢٪"],
   ["أثر اتساع السبريد","−٥٫٤٠٪"]]}],
 "en":[
  {"type":"ul","items":["An economic effect passes through three doors: rates, cash flows and premia.","Prices move with the change in expectations, not with the level.","Higher expected growth and higher volatility mean a higher real rate.","Nominal is about real + expected inflation + an inflation risk premium.","An asset that hedges consumption well carries a lower expected return.","An inversion reflects tightening and expected slowing, not a certain recession.","Credit spreads widen in contraction as defaults rise and liquidity falls.","Multiple and earnings move with the cycle, so the effect multiplies.","The nominal to linked gap holds premia, not clean inflation.","Pricing power sets how inflation hits a company's margin.","Product market characteristics set credit quality.","Policy works with a lag and the market leads the economy."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The real rate","1.5%"],
   ["Expected inflation","2.5%"],
   ["The equity risk premium","4.5%"],
   ["The expected equity return","8.5%"],
   ["The bond return with a 25 basis point rise","3.42%"],
   ["The spread widening effect","-5.40%"]]}]})

AR = {
 "title":"الاقتصاد وأسواق الاستثمار",
 "sub":"المستوى الثاني · بناء المحفظة — الأبواب الثلاثة لأثر الاقتصاد، والنمو والمعدل الحقيقي والتحوط الاستهلاكي، والدورة الاقتصادية، والتضخم والائتمان، بمثال رقمي كامل.",
 "tree":[
  {"t":"الأبواب الثلاثة","kids":["المعدلات","التدفقات","العلاوات","التوقعات"]},
  {"t":"النمو","kids":["المعدل الحقيقي","التقلب","التحوط الاستهلاكي","علاوة الأسهم"]},
  {"t":"الدورة","kids":["السياسة","شكل المنحنى","السبريدات","المضاعفات"]},
  {"t":"التضخم","kids":["التعادل","قدرة التسعير","العلاوات","المرتبط بالتضخم"]}],
 "mcq":[
  {"q":"الأثر الاقتصادي يمر عبر:","opts":["ثلاثة أبواب","باب واحد","الأسعار فقط","الأرباح فقط"],"a":0,"why":"المعدلات والتدفقات والعلاوات."},
  {"q":"الأسعار تتحرك مع:","opts":["المستوى","تغيّر التوقعات","حجم الاقتصاد","عدد المتعاملين"],"a":1,"why":"التوقعات تُسعَّر مسبقًا."},
  {"q":"تقلب النمو الأعلى:","opts":["يرفع المعدل الحقيقي","يخفضه","لا أثر","يلغي العلاوات"],"a":0,"why":"الادخار أكثر خطرًا."},
  {"q":"الاسمي ≈","opts":["حقيقي + تضخم متوقع + علاوة","حقيقي − تضخم","تضخم فقط","حقيقي × تضخم"],"a":0,"why":"بناء العائد الاسمي."},
  {"q":"الأصل الذي يتحوط استهلاكيًا جيدًا:","opts":["عائد متوقع أعلى","عائد متوقع أقل","بلا عائد","أعلى مخاطرة دائمًا"],"a":1,"why":"يقبل مستثمروه عائدًا أقل."},
  {"q":"انقلاب المنحنى يعكس:","opts":["تيسيرًا","تشديدًا وتوقع تباطؤ","تضخمًا صفريًا","نموًا مرتفعًا"],"a":1,"why":"قيود سياسة لا تنبؤ مؤكد."},
  {"q":"سبريد الائتمان في الانقباض:","opts":["يضيق","يتسع","يثبت","يصبح سالبًا"],"a":1,"why":"تعثر أعلى وسيولة أقل."},
  {"q":"الأثر المزدوج للدورة:","opts":["الأرباح والمضاعف يتحركان معًا","الأرباح فقط","المضاعف فقط","لا أثر"],"a":0,"why":"فيضاعف الأثر."},
  {"q":"الفرق بين الاسمي والمرتبط بالتضخم:","opts":["تضخم متوقع خالص","يشمل علاوات","لا معنى له","يساوي صفرًا"],"a":1,"why":"علاوة تضخم وسيولة."},
  {"q":"أثر التضخم على هامش الشركة يعتمد على:","opts":["قدرة التسعير","حجم الشركة","عدد الأسهم","العملة"],"a":0,"why":"تمرير التكاليف."},
  {"q":"عائد متوقع = ١٫٥ + ٢٫٥ + ٤٫٥:","opts":["٨٫٥٪","٦٪","٧٪","٤٪"],"a":0,"why":"الجمع."},
  {"q":"سند بعائد ٤٫٥٪ ومدة ٤٫٣ ورفع ٢٥ نقطة:","opts":["٣٫٤٢٪","٤٫٥٪","٥٫٥٨٪","٢٪"],"a":0,"why":"٤٫٥ − ١٫٠٨."}]}

EN = {
 "title":"Economics and investment markets",
 "sub":"Level II · Portfolio construction — the three doors through which economics reaches prices, growth and the real rate, consumption hedging, the business cycle, inflation and credit, with a full worked example.",
 "tree":[
  {"t":"The three doors","kids":["Rates","Cash flows","Premia","Expectations"]},
  {"t":"Growth","kids":["The real rate","Volatility","Consumption hedging","The equity premium"]},
  {"t":"The cycle","kids":["Policy","The curve","Spreads","Multiples"]},
  {"t":"Inflation","kids":["Breakeven","Pricing power","Premia","Linked bonds"]}],
 "mcq":[
  {"q":"An economic effect passes through:","opts":["Three doors","One door","Prices only","Earnings only"],"a":0,"why":"Rates, cash flows and premia."},
  {"q":"Prices move with:","opts":["The level","The change in expectations","The size of the economy","The number of traders"],"a":1,"why":"Expectations are priced in advance."},
  {"q":"Higher growth volatility:","opts":["Raises the real rate","Lowers it","Has no effect","Cancels premia"],"a":0,"why":"Saving is riskier."},
  {"q":"The nominal rate is about:","opts":["Real + expected inflation + a premium","Real - inflation","Inflation only","Real x inflation"],"a":0,"why":"The nominal build."},
  {"q":"An asset that hedges consumption well has:","opts":["A higher expected return","A lower expected return","No return","Always higher risk"],"a":1,"why":"Its holders accept less."},
  {"q":"An inverted curve reflects:","opts":["Easing","Tightening with expected slowing","Zero inflation","High growth"],"a":1,"why":"A policy constraint, not a certain call."},
  {"q":"Credit spreads in contraction:","opts":["Narrow","Widen","Stay fixed","Turn negative"],"a":1,"why":"More defaults and less liquidity."},
  {"q":"The cycle's double effect means:","opts":["Earnings and the multiple move together","Earnings only","The multiple only","No effect"],"a":0,"why":"So the effect multiplies."},
  {"q":"The nominal to linked gap is:","opts":["Clean expected inflation","Inclusive of premia","Meaningless","Zero"],"a":1,"why":"An inflation and liquidity premium."},
  {"q":"Inflation's effect on a company's margin depends on:","opts":["Pricing power","Company size","Share count","The currency"],"a":0,"why":"Passing on costs."},
  {"q":"An expected return of 1.5 + 2.5 + 4.5:","opts":["8.5%","6%","7%","4%"],"a":0,"why":"The sum."},
  {"q":"A bond at 4.5% with a duration of 4.3 and a 25 basis point rise:","opts":["3.42%","4.5%","5.58%","2%"],"a":0,"why":"4.5 - 1.08."}]}

out = {
 "slug":"cf2-37",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["النمو والمعدل الحقيقي","Growth"],["الدورة الاقتصادية","The cycle"],["التضخم والائتمان","Inflation"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-37.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
