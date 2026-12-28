# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"الاستثمار العقاري عبر أوراق مالية متداولة يعني شراء حصة في محفظة عقارات من خلال سهم يُتداول يوميًا. فتحصل على سيولة وتقييم يومي وتنويع، لكنك تحصل أيضًا على سعر سوق قد يبتعد عن قيمة الأصول، وعلى إدارة قد تختلف مصالحها عن مصالحك."},
  {"type":"table","title":"الأدوات","head":["الأداة","الطبيعة","الملاحظة"],"rows":[
   ["صندوق عقاري (REIT)","يملك ويشغّل عقارات مدرّة للدخل","توزيعات إلزامية بنسبة من الدخل وفق النظام الضريبي المحلي"],
   ["شركة عقارية متداولة","تطوّر وتبيع وتملك","لا تخضع لقواعد التوزيع الإلزامي"],
   ["صندوق مؤشر عقاري","يتتبع مؤشرًا","التعرض للسوق لا لعقار بعينه"],
   ["أوراق مدعومة بالرهن","تدفقات من قروض عقارية","مخاطرة ائتمان وسداد مبكر"]]},
  {"type":"p","t":"والفرق الجوهري عن العقار المباشر: أنت لا تُقيَّم بالتقييم الدوري بل بسعر السوق كل لحظة، ولهذا صار السؤال المركزي هو: هل السعر يقل عن قيمة الأصول أم يزيد؟ وهذا ما يقيسه صافي قيمة الأصول للسهم."},
  {"type":"note","t":"قاعدة: السهم العقاري يُقاس بشيئين لا ثالث لهما — قيمة الأصول (NAVPS) والتدفق النقدي التشغيلي (FFO/AFFO). الربح المحاسبي وحده مضلّل لأن الاستهلاك يخفضه بلا خروج نقدي."}],
 "en":[
  {"type":"p","t":"Investing in real estate through publicly traded securities means buying a share in a property portfolio through a stock that trades daily. You get liquidity, daily pricing and diversification, but you also get a market price that can drift from asset value and a management whose interests may differ from yours."},
  {"type":"table","title":"The vehicles","head":["Vehicle","Nature","Note"],"rows":[
   ["A REIT","Owns and operates income-producing property","Distribution requirements set by the local tax regime"],
   ["A real estate operating company","Develops, sells and owns","Not bound by distribution rules"],
   ["A real estate index fund","Tracks an index","Exposure to the market rather than to one property"],
   ["Mortgage-backed securities","Cash flows from mortgage loans","Credit and prepayment risk"]]},
  {"type":"p","t":"The essential difference from direct property: you are not valued periodically but priced by the market every moment, so the central question becomes whether the price sits below or above asset value. That is what net asset value per share measures."},
  {"type":"note","t":"The rule: a property share is measured by two things and no third, asset value (NAVPS) and operating cash flow (FFO/AFFO). Accounting profit alone misleads, because depreciation reduces it with no cash leaving."}]})

S.append({
 "h_ar":"صافي قيمة الأصول","h_en":"Net asset value",
 "ar":[
  {"type":"calc","title":"البناء","lines":[
   ["قيمة الأصول الإجمالية = صافي الدخل التشغيلي المتوقع ÷ معدل الرسملة","—"],
   ["+ النقد والأصول الأخرى","—"],
   ["− الدين","—"],
   ["= صافي قيمة الأصول","NAV"],
   ["÷ عدد الأسهم","NAVPS"]]},
  {"type":"p","t":"ولهذا تُقيَّم الصناديق العقارية بمقارنة السعر بـNAVPS: سعر أقل من القيمة بخصم يعني فرصة أو قلقًا من الإدارة أو من جودة الأصول، وسعر أعلى يعني توقع نمو أو مبالغة في التفاؤل. والخصم ليس إشارة شراء تلقائيًا بل سؤالًا عن سببه."},
  {"type":"calc","title":"مثال سريع","lines":[
   ["صافي دخل متوقع ١٢ مليونًا ÷ ٦٪","٢٠٠ مليون قيمة أصول"],
   ["+ نقد ٥ ملايين − دين ٨٠ مليونًا","١٢٥ مليون صافي أصول"],
   ["÷ ١٠ ملايين سهم","١٢٫٥٠ للسهم"],
   ["لو كان السعر ١١","خصم ١٢٪ عن القيمة"]]},
  {"type":"note","t":"حساسية NAVPS عالية: تغيير معدل الرسملة ربع نقطة يحرك قيمة الأصول ملايين. ومن يقارن صندوقين بـNAVPS يجب أن يتأكد أن المعدلات المستخدمة متسقة، وإلا قارن تقديرين لا قيمتين."}],
 "en":[
  {"type":"calc","title":"The build","lines":[
   ["Gross asset value = forecast cash NOI / the cap rate","-"],
   ["Plus cash and other assets","-"],
   ["Less debt","-"],
   ["Equals net asset value","NAV"],
   ["Divided by shares outstanding","NAVPS"]]},
  {"type":"p","t":"That is why property funds are assessed by comparing price with NAVPS: a price below value means an opportunity, or concern about management or asset quality, and a price above means expected growth or excessive optimism. A discount is not an automatic buy signal but a question about its cause."},
  {"type":"calc","title":"A quick example","lines":[
   ["A forecast NOI of 12 million / 6%","200 million of asset value"],
   ["Plus 5 million cash, less 80 million debt","125 million of net assets"],
   ["Divided by 10 million shares","12.50 per share"],
   ["A price of 11","a 12% discount to value"]]},
  {"type":"note","t":"NAVPS is highly sensitive: a quarter point on the cap rate moves asset value by millions. Anyone comparing two funds on NAVPS must confirm the rates are consistent, otherwise they compare two estimates rather than two values."}]})

S.append({
 "h_ar":"التدفق التشغيلي: FFO وAFFO","h_en":"FFO and AFFO",
 "ar":[
  {"type":"calc","title":"التعريفان","lines":[
   ["FFO = صافي الربح + الاستهلاك والإطفاء − أرباح بيع الأصول","+ البنود غير المتكررة بحسب التعريف"],
   ["AFFO = FFO − capex المتكرر − تعديل الإيجار بالقسط الثابت − مصاريف غير نقدية أخرى","التدفق القابل للتوزيع"],
   ["FFO للسهم = FFO ÷ عدد الأسهم","—"],
   ["مضاعف السعر إلى FFO = سعر السهم ÷ FFO للسهم","—"]]},
  {"type":"p","t":"السبب في استخدام FFO أن الاستهلاك المحاسبي للعقار لا يعبّر عن تدهور اقتصادي حقيقي: المبنى غالبًا يحافظ على قيمته أو يزيدها، فإضافة الاستهلاك إلى الربح تُعيد الرقم إلى التدفق النقدي. وAFFO يزيد الحساب دقة بخصم ما يلزم فعليًا للحفاظ على الأصل."},
  {"type":"table","title":"ما يُخصم في AFFO","head":["البند","السبب"],"rows":[
   ["capex المتكرر","صيانة وتحسينات ضرورية للحفاظ على الدخل"],
   ["تعديل الإيجار بالقسط الثابت","الإيجار المتعاقد عليه يزيد بخط مستقيم بلا نقد"],
   ["مصاريف غير نقدية","تعويضات بالأسهم ونحوها"],
   ["إيرادات غير متكررة","تُستبعد من الأساس"]]},
  {"type":"note","t":"FFO وAFFO ليسا معيارين محاسبيين موحّدين بالكامل: الشركات قد تختلف في التعديلات. ولهذا تُقرأ طريقة الحساب من الإفصاح قبل المقارنة بين شركتين."}],
 "en":[
  {"type":"calc","title":"The two definitions","lines":[
   ["FFO = net income + depreciation and amortisation - gains on asset sales","plus non-recurring items per the definition"],
   ["AFFO = FFO - recurring capex - the straight-line rent adjustment - other non-cash items","the distributable flow"],
   ["FFO per share = FFO / shares","-"],
   ["The price to FFO multiple = the share price / FFO per share","-"]]},
  {"type":"p","t":"FFO exists because accounting depreciation of property does not express real economic decay: a building usually holds or gains value, so adding depreciation back returns the figure to cash flow. AFFO sharpens it by deducting what is actually needed to keep the asset standing."},
  {"type":"table","title":"What AFFO deducts","head":["Item","Reason"],"rows":[
   ["Recurring capex","Maintenance and improvements needed to keep the income"],
   ["The straight-line rent adjustment","Contractual rent rises on a straight line with no cash"],
   ["Non-cash expenses","Share-based compensation and similar"],
   ["Non-recurring income","Removed from the base"]]},
  {"type":"note","t":"FFO and AFFO are not fully standardised accounting measures: companies differ in their adjustments. Read the calculation from the disclosure before comparing two companies."}]})

S.append({
 "h_ar":"طرق التقييم","h_en":"Valuation approaches",
 "ar":[
  {"type":"table","title":"الطرق","head":["الطريقة","الأساس","ما تقيسه"],"rows":[
   ["صافي قيمة الأصول","الأصول ناقص الدين ÷ الأسهم","قيمة المحفظة اليوم"],
   ["مضاعف السعر إلى FFO","السعر ÷ FFO للسهم","مقارنة نسبية بالسوق"],
   ["مضاعف السعر إلى AFFO","السعر ÷ AFFO للسهم","أدق لأنه يخصم capex"],
   ["خصم التدفقات","AFFO أو التوزيعات مع نمو","القيمة بحسب التوقعات"]]},
  {"type":"calc","title":"خصم التدفقات بمعدل نمو ثابت","lines":[
   ["القيمة للسهم = AFFO للسهم × (١ + g) ÷ (r − g)","—"],
   ["AFFO ٠٫٨٥ وg ٣٪ وr ٨٪","٠٫٨٥ × ١٫٠٣ ÷ ٠٫٠٥ = ١٧٫٥١"],
   ["لو ارتفع r إلى ٩٪","١٧٫٥١ × ٠٫٠٥ ÷ ٠٫٠٦ = ١٤٫٥٩"]]},
  {"type":"p","t":"ولا توجد طريقة واحدة صحيحة: NAVPS يجيب عن سؤال قيمة الأصول، والمضاعف يجيب عن سؤال السعر النسبي، وخصم التدفقات يجيب عن سؤال القيمة بحسب خطة الإدارة. ومن يستخدم واحدة فقط يرى نصف الصورة."},
  {"type":"note","t":"تحقق دائم: إن كان السعر أقل من NAVPS بكثير مع نمو FFO إيجابي، فالخصم يحتاج تفسيرًا — مخاطر أصول، أو دين قريب الاستحقاق، أو حوكمة، أو ببساطة سيولة ضعيفة في السهم."}],
 "en":[
  {"type":"table","title":"The methods","head":["Method","Basis","What it measures"],"rows":[
   ["Net asset value","Assets less debt / shares","The portfolio's value today"],
   ["Price to FFO","The price / FFO per share","Relative comparison with the market"],
   ["Price to AFFO","The price / AFFO per share","Sharper, since it deducts capex"],
   ["Discounted flow","AFFO or dividends with growth","Value under the forecasts"]]},
  {"type":"calc","title":"A constant-growth flow model","lines":[
   ["Value per share = AFFO per share x (1 + g) / (r - g)","-"],
   ["AFFO of 0.85, g of 3% and r of 8%","0.85 x 1.03 / 0.05 = 17.51"],
   ["If r rises to 9%","17.51 x 0.05 / 0.06 = 14.59"]]},
  {"type":"p","t":"No single method is right: NAVPS answers what the assets are worth, a multiple answers how the price compares, and a flow model answers what the value is under management's plan. Using one alone shows half the picture."},
  {"type":"note","t":"Always check: a price far below NAVPS with positive FFO growth needs an explanation, whether asset risk, near-dated debt, governance, or simply thin trading in the shares."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"صندوق عقاري: صافي دخل تشغيلي متوقع ١٢ مليونًا، معدل رسملة ٦٪، نقد ٥ ملايين، دين ٨٠ مليونًا، ١٠ ملايين سهم، سعر السهم ١٥. صافي الربح ٩ ملايين، الاستهلاك والإطفاء ٦ ملايين، ربح بيع أصول ٢ مليون، capex متكرر ٤ ملايين، تعديل إيجار ٠٫٥ مليون."},
  {"type":"calc","title":"NAVPS","lines":[
   ["١٢ ÷ ٠٫٠٦","٢٠٠ مليون"],
   ["+ ٥ − ٨٠","١٢٥ مليون"],
   ["÷ ١٠ ملايين سهم","١٢٫٥٠"],
   ["السعر ١٥ مقابل ١٢٫٥٠","علاوة ٢٠٪ على القيمة"]]},
  {"type":"calc","title":"FFO وAFFO","lines":[
   ["٩ + ٦ − ٢","١٣ مليون FFO"],
   ["١٣ ÷ ١٠ ملايين سهم","١٫٣٠ للسهم"],
   ["AFFO = ١٣ − ٤ − ٠٫٥","٨٫٥ ملايين"],
   ["AFFO للسهم","٠٫٨٥"]]},
  {"type":"calc","title":"المضاعفات وخصم التدفقات","lines":[
   ["السعر ÷ FFO للسهم = ١٥ ÷ ١٫٣٠","١١٫٥ مرة"],
   ["السعر ÷ AFFO للسهم = ١٥ ÷ ٠٫٨٥","١٧٫٦ مرة"],
   ["خصم التدفقات: ٠٫٨٥ × ١٫٠٣ ÷ (٠٫٠٨ − ٠٫٠٣)","١٧٫٥١"],
   ["السعر ١٥ أقل من قيمة التدفقات بـ٢٫٥١","والعلاوة على NAVPS ٢٠٪"]]},
  {"type":"note","t":"القراءة المتكاملة: السوق يدفع أكثر من قيمة الأصول (علاوة ٢٠٪) وأقل من قيمة التدفق المتوقع (خصم ١٤٪). هذا ليس تناقضًا بل سؤال: هل النمو المتوقع في التدفق يستحق العلاوة على الأصول؟ ومن يجيب بـ«نعم» بلا نمو مبرر يدفع مقابل أمل."}],
 "en":[
  {"type":"p","t":"A property fund: forecast NOI of 12 million, a 6% cap rate, 5 million of cash, 80 million of debt, 10 million shares, and a share price of 15. Net income is 9 million, depreciation and amortisation 6 million, a gain on asset sales of 2 million, recurring capex of 4 million, and a rent adjustment of 0.5 million."},
  {"type":"calc","title":"NAVPS","lines":[
   ["12 / 0.06","200 million"],
   ["Plus 5, less 80","125 million"],
   ["Divided by 10 million shares","12.50"],
   ["A price of 15 against 12.50","a 20% premium to value"]]},
  {"type":"calc","title":"FFO and AFFO","lines":[
   ["9 + 6 - 2","13 million of FFO"],
   ["13 / 10 million shares","1.30 per share"],
   ["AFFO = 13 - 4 - 0.5","8.5 million"],
   ["AFFO per share","0.85"]]},
  {"type":"calc","title":"Multiples and the flow model","lines":[
   ["Price / FFO per share = 15 / 1.30","11.5 times"],
   ["Price / AFFO per share = 15 / 0.85","17.6 times"],
   ["The flow model: 0.85 x 1.03 / (0.08 - 0.03)","17.51"],
   ["A price of 15 sits 2.51 below the flow value","and 20% above NAVPS"]]},
  {"type":"note","t":"The full reading: the market pays more than asset value, a 20% premium, and less than the expected flow value, a 14% discount. That is not a contradiction but a question: does the expected flow growth justify the premium to assets? Answering yes with no grounded growth pays for hope."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["السهم العقاري يعطي سيولة وتقييمًا يوميًا، لكن السعر قد يبتعد عن قيمة الأصول.","NAVPS = (قيمة الأصول + نقد − دين) ÷ الأسهم.","قيمة الأصول = صافي الدخل المتوقع ÷ معدل الرسملة.","FFO = صافي الربح + الاستهلاك − أرباح بيع الأصول.","AFFO = FFO − capex متكرر − تعديل إيجار − بنود غير نقدية.","FFO وAFFO ليسا معيارين موحّدين، فتُقرأ التعديلات من الإفصاح.","مضاعف السعر إلى FFO = السعر ÷ FFO للسهم.","خصم التدفقات: القيمة = AFFO × (١+g) ÷ (r − g).","الخصم عن NAVPS يحتاج تفسيرًا لا شراءً تلقائيًا.","العلاوة على NAVPS تعني توقع نمو أو تفاؤلًا.","حساسية NAVPS لمعدل الرسملة عالية جدًا.","الصناديق العقارية تخضع لقواعد توزيع بحسب النظام المحلي."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["قيمة الأصول","٢٠٠ مليون"],
   ["صافي الأصول","١٢٥ مليون"],
   ["NAVPS","١٢٫٥٠"],
   ["FFO للسهم","١٫٣٠"],
   ["AFFO للسهم","٠٫٨٥"],
   ["قيمة خصم التدفقات","١٧٫٥١"]]}],
 "en":[
  {"type":"ul","items":["A property share gives liquidity and daily pricing, but the price can drift from asset value.","NAVPS = (asset value + cash - debt) / shares.","Asset value = forecast NOI / the cap rate.","FFO = net income + depreciation - gains on sales.","AFFO = FFO - recurring capex - the rent adjustment - non-cash items.","FFO and AFFO are not standardised, so read the adjustments from the disclosure.","Price to FFO = the price / FFO per share.","The flow model: value = AFFO x (1 + g) / (r - g).","A discount to NAVPS needs an explanation, not an automatic purchase.","A premium to NAVPS means expected growth or optimism.","NAVPS is highly sensitive to the cap rate.","REIT distribution rules follow the local tax regime."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Asset value","200 million"],
   ["Net assets","125 million"],
   ["NAVPS","12.50"],
   ["FFO per share","1.30"],
   ["AFFO per share","0.85"],
   ["The flow model value","17.51"]]}]})

AR = {
 "title":"الاستثمار العقاري عبر أوراق مالية متداولة",
 "sub":"المستوى الثاني · البدائل — الصناديق والشركات العقارية المتداولة، وصافي قيمة الأصول للسهم، وFFO وAFFO، وطرق التقييم، بمثال رقمي كامل.",
 "tree":[
  {"t":"الأدوات","kids":["صندوق عقاري","شركة عقارية","صندوق مؤشر","أوراق مدعومة بالرهن"]},
  {"t":"القيمة","kids":["NAVPS","معدل الرسملة","الدين","الخصم والعلاوة"]},
  {"t":"التدفق","kids":["FFO","AFFO","capex","تعديل الإيجار"]},
  {"t":"التقييم","kids":["NAVPS","مضاعف FFO","مضاعف AFFO","خصم التدفقات"]}],
 "mcq":[
  {"q":"NAVPS =","opts":["(قيمة الأصول + نقد − دين) ÷ الأسهم","قيمة الأصول ÷ الأسهم","السعر ÷ FFO","FFO ÷ الأسهم"],"a":0,"why":"صافي الأصول للسهم."},
  {"q":"قيمة الأصول بدخل ١٢ مليونًا ومعدل ٦٪:","opts":["١٢٠ مليونًا","٢٠٠ مليون","٧٢ مليونًا","٦٠ مليونًا"],"a":1,"why":"١٢÷٠٫٠٦."},
  {"q":"نفس الصندوق بنقد ٥ ودين ٨٠ و١٠ ملايين سهم:","opts":["١٢٫٥٠","٢٠٫٠٠","١١٫٠٠","٨٫٠٠"],"a":0,"why":"١٢٥÷١٠."},
  {"q":"FFO =","opts":["الربح + الاستهلاك − أرباح بيع الأصول","الربح − الاستهلاك","الربح + التوزيعات","المبيعات − المصاريف"],"a":0,"why":"التعريف."},
  {"q":"ربح ٩ واستهلاك ٦ وربح بيع ٢. FFO:","opts":["١٧","١٣","١٥","١١"],"a":1,"why":"٩+٦−٢."},
  {"q":"AFFO يخصم من FFO:","opts":["capex المتكرر وتعديل الإيجار","الدين","الضرائب فقط","التوزيعات"],"a":0,"why":"للحفاظ على الأصل."},
  {"q":"AFFO ٨٫٥ ملايين على ١٠ ملايين سهم:","opts":["٠٫٨٥","١٫٣٠","٨٫٥","١٫٧٠"],"a":0,"why":"القسمة."},
  {"q":"السعر ١٥ وFFO للسهم ١٫٣٠. المضاعف:","opts":["١١٫٥","١٧٫٦","١٥","١٣"],"a":0,"why":"١٥÷١٫٣٠."},
  {"q":"القيمة بخصم التدفقات: AFFO ٠٫٨٥ وg ٣٪ وr ٨٪:","opts":["١٧٫٥١","١٠٫٦٣","٢٠","١٤٫٥٩"],"a":0,"why":"٠٫٨٧٥٥÷٠٫٠٥."},
  {"q":"سعر أقل من NAVPS يعني:","opts":["خصمًا يحتاج تفسيرًا","شراءً مؤكدًا","خطأً في الحساب","نموًا مرتفعًا"],"a":0,"why":"السبب يُسأل عنه."},
  {"q":"الاستهلاك يُضاف إلى الربح في FFO لأن:","opts":["العقار لا يستهلك اقتصاديًا بنفس المعدل","الاستهلاك غير قانوني","التوزيعات إلزامية","الدين يُستبعد"],"a":0,"why":"لا خروج نقدي."},
  {"q":"FFO وAFFO:","opts":["معياران محاسبيان موحّدان تمامًا","ليسا موحّدين بالكامل فتُقرأ التعديلات","يساويان صافي الربح","لا يُستخدمان"],"a":1,"why":"اختلاف التعديلات بين الشركات."}]}

EN = {
 "title":"Real estate through publicly traded securities",
 "sub":"Level II · Alternatives — REITs and listed property companies, net asset value per share, FFO and AFFO, and the valuation approaches, with a full worked example.",
 "tree":[
  {"t":"Vehicles","kids":["REIT","Operating company","Index fund","Mortgage-backed"]},
  {"t":"Value","kids":["NAVPS","The cap rate","Debt","Discount and premium"]},
  {"t":"Cash flow","kids":["FFO","AFFO","Capex","The rent adjustment"]},
  {"t":"Valuation","kids":["NAVPS","The FFO multiple","The AFFO multiple","Discounted flow"]}],
 "mcq":[
  {"q":"NAVPS equals:","opts":["(asset value + cash - debt) / shares","Asset value / shares","The price / FFO","FFO / shares"],"a":0,"why":"Net assets per share."},
  {"q":"Asset value on an income of 12 million and a 6% rate:","opts":["120 million","200 million","72 million","60 million"],"a":1,"why":"12 / 0.06."},
  {"q":"The same fund with 5 cash, 80 debt and 10 million shares:","opts":["12.50","20.00","11.00","8.00"],"a":0,"why":"125 / 10."},
  {"q":"FFO equals:","opts":["Profit + depreciation - gains on sales","Profit - depreciation","Profit + distributions","Sales - expenses"],"a":0,"why":"The definition."},
  {"q":"A profit of 9, depreciation of 6 and a gain of 2. FFO:","opts":["17","13","15","11"],"a":1,"why":"9 + 6 - 2."},
  {"q":"AFFO deducts from FFO:","opts":["Recurring capex and the rent adjustment","Debt","Taxes only","Distributions"],"a":0,"why":"To keep the asset standing."},
  {"q":"AFFO of 8.5 million across 10 million shares:","opts":["0.85","1.30","8.5","1.70"],"a":0,"why":"The division."},
  {"q":"A price of 15 and FFO per share of 1.30. The multiple:","opts":["11.5","17.6","15","13"],"a":0,"why":"15 / 1.30."},
  {"q":"The flow model with AFFO of 0.85, g of 3% and r of 8%:","opts":["17.51","10.63","20","14.59"],"a":0,"why":"0.8755 / 0.05."},
  {"q":"A price below NAVPS means:","opts":["A discount that needs an explanation","A certain purchase","An arithmetic error","High growth"],"a":0,"why":"The cause is the question."},
  {"q":"Depreciation is added back in FFO because:","opts":["Property does not decay economically at that rate","Depreciation is illegal","Distributions are mandatory","Debt is excluded"],"a":0,"why":"No cash leaves."},
  {"q":"FFO and AFFO are:","opts":["Fully standardised accounting measures","Not fully standardised, so read the adjustments","Equal to net income","Unused"],"a":1,"why":"Adjustments differ between companies."}]}

out = {
 "slug":"cf2-35",
 "crumb_ar":"المستوى الثاني · البدائل",
 "crumb_en":"Level II · Alternatives",
 "chips":[["الفكرة ببساطة","The idea"],["صافي قيمة الأصول","NAVPS"],["FFO وAFFO","FFO and AFFO"],["طرق التقييم","Valuation"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-35.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
