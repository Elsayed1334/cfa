# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"العقار أصل غير متجانس: كل عقار فريد في موقعه وحالته وعقوده، وتكلفة بيعه مرتفعة، وسعره لا يُقرأ من شاشة بل يُقدَّر بالتقييم. ولهذا تُبنى قراراته على التدفق النقدي وعلى العقود، لا على حركة سعر يومية."},
  {"type":"table","title":"خصائص الاستثمار العقاري","head":["الخاصة","الأثر"],"rows":[
   ["عدم التجانس","لا يوجد سعر سوق واحد، فالتقييم ضرورة"],
   ["السيولة المنخفضة","بيع يستغرق أشهرًا وتكاليفه مرتفعة"],
   ["الرفع المالي","يضخّم العائد ويضخّم المخاطرة"],
   ["الدخل التعاقدي","إيجارات بعقود طويلة تعطي تدفقًا متوقعًا"],
   ["التحوط ضد التضخم","الإيجارات والتكاليف تتحرك مع الأسعار"],
   ["الإدارة التشغيلية","قيمة العقار تعتمد على إدارته لا على موقعه وحده"]]},
  {"type":"p","t":"والفرق عن السهم ليس في المخاطرة فقط بل في طبيعة العائد: السهم يعطي أرباحًا متغيرة، والعقار يعطي إيجارًا تعاقديًا مع تكاليف تشغيل. ولهذا تُقرأ قوائم العقار بمنطق مختلف: صافي دخل تشغيلي، لا ربح محاسبي."},
  {"type":"note","t":"القاعدة: العقار يُقيَّم بتدفقه النقدي وبعقوده، لا بسعر آخر عقار بيع في الحي إلا كدليل مساعد. ومن يشتري على أساس سعر الجار يشتري مقارنةً لا قيمة."}],
 "en":[
  {"type":"p","t":"Real estate is a heterogeneous asset: every property is unique in location, condition and leases, the cost of selling is high, and its price is not read from a screen but estimated by valuation. Its decisions therefore rest on cash flow and on contracts rather than on a daily price."},
  {"type":"table","title":"Investment features","head":["Feature","The effect"],"rows":[
   ["Heterogeneity","No single market price, so valuation is necessary"],
   ["Low liquidity","A sale takes months and costs are high"],
   ["Leverage","Magnifies return and magnifies risk"],
   ["Contractual income","Long leases give a predictable cash flow"],
   ["An inflation hedge","Rents and costs move with prices"],
   ["Operating management","Value depends on management, not location alone"]]},
  {"type":"p","t":"The difference from a share is not only risk but the nature of the return: a share pays variable earnings, a property pays contractual rent against operating costs. Its statements are therefore read on a different logic, net operating income rather than accounting profit."},
  {"type":"note","t":"The rule: property is valued on its cash flow and its leases, with the last comparable sale in the neighbourhood as supporting evidence only. Buying off a neighbour's price buys a comparison, not a value."}]})

S.append({
 "h_ar":"محركات القيمة","h_en":"Value drivers",
 "ar":[
  {"type":"calc","title":"صافي الدخل التشغيلي","lines":[
   ["الإيراد الإجمالي المحتمل = الإيجار السوقي × المساحة","—"],
   ["− خسارة الشواغر وخسائر التحصيل","—"],
   ["+ إيرادات أخرى (مواقف، خدمات)","—"],
   ["− مصاريف التشغيل (صيانة، تأمين، ضرائب عقارية، إدارة)","—"],
   ["= صافي الدخل التشغيلي (NOI)","قبل التمويل والاستهلاك والضرائب"]]},
  {"type":"table","title":"المحركات الخارجية","head":["المحرك","أثره"],"rows":[
   ["النمو الاقتصادي والتوظيف","يرفع الطلب على المساحات والإيجارات"],
   ["أسعار الفائدة","ترفع تكلفة التمويل وتخفض المضاعف"],
   ["النمو السكاني","يدعم السكن والبيع بالتجزئة"],
   ["المعروض الجديد","يحدد القدرة على رفع الإيجار"],
   ["الموقع والبنية التحتية","يحدد الطلب طويل الأجل"],
   ["التضخم","يرفع الإيجارات والتكاليف بدرجات مختلفة"]]},
  {"type":"p","t":"ومعدل الرسملة هو الجسر بين الدخل والقيمة: القيمة = صافي الدخل التشغيلي ÷ معدل الرسملة. ومعدل الرسملة ليس رقمًا سوقيًا ثابتًا بل يعكس مخاطر العقار وسيولته ونموه وتكلفة التمويل في السوق في تلك اللحظة."},
  {"type":"note","t":"تحذير: صافي الدخل التشغيلي لا يشمل capex الرأسمالي ولا الاستهلاك. ومن يقارن معدل رسملة عقار قديم بعقار جديد دون حساب رأس المال المطلوب للصيانة يقارن رقمين غير قابلين للمقارنة."}],
 "en":[
  {"type":"calc","title":"Net operating income","lines":[
   ["Potential gross income = market rent x area","-"],
   ["Less vacancy and collection loss","-"],
   ["Plus other income, parking and services","-"],
   ["Less operating expenses, maintenance, insurance, property tax, management","-"],
   ["Equals net operating income (NOI)","before financing, depreciation and tax"]]},
  {"type":"table","title":"External drivers","head":["Driver","Effect"],"rows":[
   ["Growth and employment","Raises demand for space and rents"],
   ["Interest rates","Raise funding cost and lower the multiple"],
   ["Population growth","Supports housing and retail"],
   ["New supply","Limits the ability to raise rent"],
   ["Location and infrastructure","Sets long-run demand"],
   ["Inflation","Raises rents and costs at different rates"]]},
  {"type":"p","t":"The cap rate is the bridge between income and value: value = net operating income / cap rate. The cap rate is not a fixed market number but reflects the property's risk, liquidity and growth and the cost of finance at that moment."},
  {"type":"note","t":"A warning: net operating income excludes capital expenditure and depreciation. Comparing the cap rate of an old building with a new one without counting the capital the old one needs compares two unlike numbers."}]})

S.append({
 "h_ar":"أنواع العقارات التجارية","h_en":"Commercial property types",
 "ar":[
  {"type":"table","title":"الأنواع","head":["النوع","العقود","الحساسية للدورة"],"rows":[
   ["مكاتب","طويلة، وأحيانًا بزيادات ثابتة","عالية، تتأثر بالتوظيف"],
   ["بيع بالتجزئة","قصيرة أو مرتبطة بالمبيعات","عالية، وتتأثر بالتجارة الإلكترونية"],
   ["صناعي ولوجستي","طويلة ومرتبطة بالتشغيل","متوسطة، مدعومة بالتجارة الإلكترونية"],
   ["سكن متعدد","سنة أو أقل، إعادة تسعير سريعة","متوسطة، مدعومة بالسكان"],
   ["فندقي","ليلي، بلا عقود","عالية جدًا، سياحية"],
   ["رعاية صحية","طويلة مع مستأجر متخصص","منخفضة نسبيًا"],
   ["مراكز بيانات","طويلة ومرتبطة بالطاقة","منخفضة حاليًا ومرتبطة بالطلب التقني"]]},
  {"type":"p","t":"والفرق الجوهري بين الأنواع هو مدة العقد وسرعة إعادة التسعير: العقار ذو العقود الطويلة يعطي تدفقًا مستقرًا لكنه لا يستفيد سريعًا من ارتفاع الإيجارات، والعقار ذو العقود القصيرة يستفيد سريعًا ويتعرض سريعًا للهبوط."},
  {"type":"note","t":"قاعدة الاختيار: مدة العقد تحدّد حساسية العقار للتضخم وللدورة معًا. العقود الطويلة تحمي في الهبوط وتخسر في الصعود، والعكس صحيح، وهذا ما يُقاس بمتوسط الأجل المرجَّح للعقود."}],
 "en":[
  {"type":"table","title":"The types","head":["Type","Leases","Cycle sensitivity"],"rows":[
   ["Office","Long, often with fixed steps","High, driven by employment"],
   ["Retail","Short or turnover-based","High, exposed to e-commerce"],
   ["Industrial and logistics","Long and operationally linked","Moderate, supported by e-commerce"],
   ["Multifamily","A year or less, quick repricing","Moderate, supported by population"],
   ["Hospitality","Nightly, no leases","Very high, tourism-driven"],
   ["Healthcare","Long, with a specialist tenant","Relatively low"],
   ["Data centres","Long, power-linked","Currently low and tied to technology demand"]]},
  {"type":"p","t":"The essential difference between the types is lease length and the speed of repricing: a building with long leases gives stable cash flow but does not capture rising rents quickly, and one with short leases captures the rise quickly and is exposed to a fall just as quickly."},
  {"type":"note","t":"A selection rule: lease length sets both inflation sensitivity and cycle sensitivity. Long leases protect in a downturn and lose in an upturn, and the measure of that is the weighted average lease term."}]})

S.append({
 "h_ar":"التقييم والعناية الواجبة","h_en":"Valuation and due diligence",
 "ar":[
  {"type":"table","title":"طرق التقييم","head":["الطريقة","الأساس","متى تُستخدم"],"rows":[
   ["الرسملة المباشرة","صافي الدخل ÷ معدل الرسملة","عقار مستقر بدخل متوقع ثابت"],
   ["خصم التدفقات","تدفقات سنوات + قيمة البيع","عقار بنمو أو capex أو تمويل"],
   ["مقارنة البيوع","سعر لكل متر أو لكل وحدة","عقار سكني أو سوق نشط"],
   ["التكلفة","تكلفة إعادة الإنشاء − الاستهلاك","عقار خاص لا نظير له"]]},
  {"type":"p","t":"والعناية الواجبة ليست شكليًا: تُفحص ملكية العقار وسنداته، والعقود وشروطها وحقوق المستأجرين، والحالة الفنية للمبنى، والالتزامات البيئية، والوضع التنظيمي (استخدام الأرض والتراخيص)، وسوق الإيجار في المنطقة. خطأ في أحدها يغيّر القيمة أكثر من أي تغيير في معدل الرسملة."},
  {"type":"calc","title":"ما يُفحص في العقود","lines":[
   ["مدة العقد وخيارات التجديد","تحدد استمرار الدخل"],
   ["الزيادات المتفق عليها","تحدد النمو التعاقدي"],
   ["من يدفع المصاريف والتأمين والضرائب","تحدد صافي الدخل"],
   ["شروط الإنهاء والضمانات","تحدد مخاطر الشواغر"],
   ["حقوق التطوير والاستخدام","تحدد القيمة البديلة"]]},
  {"type":"note","t":"الترتيب الصحيح: العناية الواجبة أولًا ثم التقييم. التقييم على عقود لم تُفحص هو حساب دقيق على أساس غير موثوق."}],
 "en":[
  {"type":"table","title":"Valuation methods","head":["Method","Basis","When it is used"],"rows":[
   ["Direct capitalization","NOI / the cap rate","A stable property with a steady expected income"],
   ["Discounted cash flow","Yearly flows plus a sale value","A property with growth, capex or financing"],
   ["Sales comparison","Price per square metre or per unit","Residential or an active market"],
   ["Cost","Replacement cost less depreciation","A special-purpose property with no comparable"]]},
  {"type":"p","t":"Due diligence is not a formality: title and deeds are checked, along with the leases and their terms and tenant rights, the building's physical condition, environmental liabilities, planning and licensing, and the local rental market. An error in any of these moves value more than any change in the cap rate."},
  {"type":"calc","title":"What the leases are checked for","lines":[
   ["Term and renewal options","they set the continuity of income"],
   ["Agreed rent steps","they set contractual growth"],
   ["Who pays expenses, insurance and tax","it sets net income"],
   ["Termination clauses and guarantees","they set vacancy risk"],
   ["Development and use rights","they set the alternative value"]]},
  {"type":"note","t":"The right order: due diligence first, then valuation. A valuation on leases nobody checked is precise arithmetic on an unreliable base."}]})

S.append({
 "h_ar":"المؤشرات والتحيزات","h_en":"Indexes and biases",
 "ar":[
  {"type":"p","t":"مؤشرات العقار نوعان: مؤشرات مبنية على التقييم الدوري، ومؤشرات مبنية على بيوع فعلية. الأول يغطي سوقًا أوسع لكنه يحمل عيوبًا بنيوية، والثاني أدق في كل صفقة لكنه لا يمثل السوق كله."},
  {"type":"table","title":"التحيزات","head":["التحيز","السبب","الأثر"],"rows":[
   ["التنعيم","التقييم يُبنى جزئيًا على التقييم السابق","تقلب مقلَّل وارتباط مقلَّل"],
   ["التأخر","التقييم يتأخر عن السوق","الاستجابة البطيئة للأحداث"],
   ["الانتقاء","العقارات المتداولة ليست عشوائية","تمثيل غير كامل"],
   ["عدم السيولة","قلة الصفقات","أسعار غير قابلة للتحقق في كل وقت"]]},
  {"type":"p","t":"وأثر التنعيم خطير في إدارة المحافظ: ارتباط العقار بالسهم يظهر منخفضًا في البيانات المقيَّمة، فيبدو العقار مخففًا للمخاطرة أكثر مما هو. ومن يبني توزيع الأصول على هذا الارتباط يبالغ في وزن العقار."},
  {"type":"note","t":"قاعدة القراءة: اسأل دائمًا هل المؤشر مبني على تقييم أم على صفقات. الأول يقلل التقلب ويؤخر الاستجابة، والثاني يعطي صورة أصدق عن المخاطرة ولو كانت تغطيته أضيق."}],
 "en":[
  {"type":"p","t":"Real estate indexes come in two kinds: those built on periodic appraisals and those built on actual sales. The first covers a wider market but carries structural flaws, the second is more accurate per transaction but does not represent the whole market."},
  {"type":"table","title":"The biases","head":["Bias","Cause","Effect"],"rows":[
   ["Smoothing","An appraisal partly anchored on the previous one","Volatility understated and correlation understated"],
   ["Lagging","Appraisals trail the market","A slow response to events"],
   ["Selection","The properties that trade are not random","Incomplete representation"],
   ["Illiquidity","Few transactions","Prices unverifiable at any moment"]]},
  {"type":"p","t":"Smoothing matters in portfolio management: the correlation of property with equities looks low in appraisal data, so property appears to diversify risk more than it does. Anyone sizing an allocation off that correlation overweights property."},
  {"type":"note","t":"A reading rule: always ask whether an index rests on appraisals or on sales. The first understates volatility and delays response, the second gives a truer picture of risk even where coverage is narrower."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"عقار بصافي دخل تشغيلي في السنة الأولى ٨٥٠٬٠٠٠، ونمو سنوي ٣٪، ومعدل رسملة سوقي ٦٫٥٪، ومعدل خصم ٨٪، ومعدل رسملة عند البيع ٦٫٧٥٪ بعد خمس سنوات."},
  {"type":"calc","title":"الرسملة المباشرة","lines":[
   ["٨٥٠٬٠٠٠ ÷ ٠٫٠٦٥","١٣٬٠٧٦٬٩٢٣"],
   ["القيمة لكل وحدة لو كان ٢٠ وحدة","٦٥٣٬٨٤٦"]]},
  {"type":"calc","title":"خصم التدفقات","lines":[
   ["السنة ١: ٨٥٠٬٠٠٠ ÷ ١٫٠٨","٧٨٧٬٠٣٧"],
   ["السنة ٢: ٨٧٥٬٥٠٠ ÷ ١٫١٦٦٤","٧٥٠٬٦٠٠"],
   ["السنة ٣: ٩٠١٬٧٦٥ ÷ ١٫٢٥٩٧","٧١٥٬٨٥٠"],
   ["السنة ٤: ٩٢٨٬٨١٨ ÷ ١٫٣٦٠٥","٦٨٢٬٧٠٩"],
   ["السنة ٥ + البيع: (٩٥٦٬٦٨٢ + ١٤٬٥٩٨٬٢٦٦) ÷ ١٫٤٦٩٣","١٠٬٥٨٦٬٤٣٧"],
   ["الإجمالي","١٣٬٥٢٢٬٦٣٣"]]},
  {"type":"calc","title":"قيمة البيع","lines":[
   ["صافي دخل السنة ٦ = ٩٥٦٬٦٨٢ × ١٫٠٣","٩٨٥٬٣٨٢"],
   ["قيمة البيع = ٩٨٥٬٣٨٣ ÷ ٠٫٠٦٧٥","١٤٬٥٩٨٬٢٦٦"],
   ["معدل الرسملة عند البيع أعلى من الحالي","يعكس مخاطرة عمر المبنى"]]},
  {"type":"note","t":"لاحظ الفرق: الرسملة المباشرة أعطت ١٣٫٠٨ مليونًا وخصم التدفقات ١٣٫٥٢ مليونًا. السبب أن خصم التدفقات يحتسب نمو الإيجار خمس سنوات ثم يبيع بمعدل رسملة أعلى، والرسملة المباشرة تفترض دخلًا ثابتًا. أي الطريقتين أصح يعتمد على العقود: عقود بزيادات تعاقدية تُرجّح خصم التدفقات."}],
 "en":[
  {"type":"p","t":"A property with net operating income of 850,000 in year one, 3% annual growth, a market cap rate of 6.5%, an 8% discount rate, and a 6.75% cap rate on sale after five years."},
  {"type":"calc","title":"Direct capitalization","lines":[
   ["850,000 / 0.065","13,076,923"],
   ["Value per unit across 20 units","653,846"]]},
  {"type":"calc","title":"Discounted cash flow","lines":[
   ["Year 1: 850,000 / 1.08","787,037"],
   ["Year 2: 875,500 / 1.1664","750,600"],
   ["Year 3: 901,765 / 1.2597","715,850"],
   ["Year 4: 928,818 / 1.3605","682,709"],
   ["Year 5 plus the sale: (956,682 + 14,598,266) / 1.4693","10,586,437"],
   ["The total","13,522,633"]]},
  {"type":"calc","title":"The sale value","lines":[
   ["Year 6 NOI, 956,682 x 1.03","985,382"],
   ["Sale value, 985,383 / 0.0675","14,598,266"],
   ["The exit cap rate is above the current one","it reflects the building's ageing risk"]]},
  {"type":"note","t":"Note the gap: direct capitalization gives 13.08 million and the discounted flow 13.52 million. The reason is that the flow model counts five years of rent growth and then sells at a higher cap rate, while direct capitalization assumes a level income. Which is right depends on the leases: contracts with agreed steps favour the flow model."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["العقار غير متجانس وقليل السيولة ويُقيَّم بالتقييم لا بالسعر.","صافي الدخل التشغيلي قبل التمويل والاستهلاك والضرائب.","القيمة بالرسملة = صافي الدخل ÷ معدل الرسملة.","معدل الرسملة يعكس المخاطرة والسيولة والنمو والتمويل.","خصم التدفقات يضيف قيمة البيع بمعدل رسملة خروج.","العقود الطويلة تحمي في الهبوط وتخسر في الصعود.","متوسط الأجل المرجَّح للعقود يقيس حساسية العقار.","العناية الواجبة تسبق التقييم: ملكية وعقود وحالة وبيئة وتنظيم.","مؤشرات التقييم تعاني التنعيم والتأخر والانتقاء.","التنعيم يقلل التقلب والارتباط فيبدو العقار مخففًا أكثر مما هو.","مؤشرات البيوع أصدق في المخاطرة وأضيق في التغطية.","الرفع يضخم العائد والمخاطرة معًا."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["صافي الدخل السنة ١","٨٥٠٬٠٠٠"],
   ["معدل الرسملة","٦٫٥٪"],
   ["قيمة الرسملة المباشرة","١٣٬٠٧٦٬٩٢٣"],
   ["قيمة خصم التدفقات","١٣٬٥٢٢٬٦٣٣"],
   ["قيمة البيع","١٤٬٥٩٨٬٢٥٢"],
   ["القيمة لكل وحدة","٦٥٣٬٨٤٦"]]}],
 "en":[
  {"type":"ul","items":["Property is heterogeneous, illiquid and valued by appraisal rather than by price.","Net operating income is before financing, depreciation and tax.","Value by capitalization = NOI / the cap rate.","The cap rate reflects risk, liquidity, growth and finance cost.","A flow model adds a sale value at an exit cap rate.","Long leases protect in a downturn and lose in an upturn.","The weighted average lease term measures a property's sensitivity.","Due diligence precedes valuation: title, leases, condition, environment, planning.","Appraisal indexes suffer smoothing, lagging and selection.","Smoothing understates volatility and correlation, making property look more diversifying than it is.","Sales-based indexes are truer on risk and narrower in coverage.","Leverage magnifies both return and risk."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Year 1 NOI","850,000"],
   ["The cap rate","6.5%"],
   ["Direct capitalization value","13,076,923"],
   ["Discounted cash flow value","13,522,633"],
   ["The sale value","14,598,266"],
   ["Value per unit","653,846"]]}]})

AR = {
 "title":"مدخل إلى أنواع الاستثمار العقاري",
 "sub":"المستوى الثاني · البدائل — خصائص العقار ومحركات قيمته، وأنواع العقارات التجارية، والتقييم والعناية الواجبة، ومؤشرات العقار وتحيزاتها، بمثال رقمي كامل.",
 "tree":[
  {"t":"الخصائص","kids":["عدم التجانس","السيولة","الرفع","الدخل التعاقدي","التضخم"]},
  {"t":"القيمة","kids":["صافي الدخل التشغيلي","معدل الرسملة","النمو","التمويل"]},
  {"t":"الأنواع","kids":["مكاتب","تجزئة","لوجستي","سكن","فندقي"]},
  {"t":"التقييم","kids":["الرسملة","خصم التدفقات","المقارنة","التكلفة"]},
  {"t":"المؤشرات","kids":["التنعيم","التأخر","الانتقاء","الارتباط"]}],
 "mcq":[
  {"q":"صافي الدخل التشغيلي يُحسب:","opts":["قبل التمويل والاستهلاك والضرائب","بعد الضرائب","بعد خدمة الدين","بعد الاستهلاك"],"a":0,"why":"تعريفه."},
  {"q":"القيمة بالرسملة المباشرة =","opts":["صافي الدخل ÷ معدل الرسملة","معدل الرسملة ÷ الدخل","الدخل × المدة","الدخل − المصاريف"],"a":0,"why":"الجسر بين الدخل والقيمة."},
  {"q":"دخل ٨٥٠٬٠٠٠ ومعدل ٦٫٥٪. القيمة:","opts":["٨٫٥ ملايين","١٣٬٠٧٦٬٩٢٣","١٠ ملايين","١٤٬٥٩٨٬٢٥٢"],"a":1,"why":"٨٥٠٬٠٠٠÷٠٫٠٦٥."},
  {"q":"ارتفاع معدل الرسملة السوقي:","opts":["يرفع القيمة","يخفض القيمة","لا أثر","يرفع الدخل"],"a":1,"why":"المقام يكبر."},
  {"q":"معدل الرسملة عند البيع في المثال:","opts":["٦٫٥٪","٦٫٧٥٪","٨٪","٣٪"],"a":1,"why":"أعلى من الحالي لمخاطرة العمر."},
  {"q":"العقود الطويلة:","opts":["تحمي في الهبوط وتخسر في الصعود","تخسر في الهبوط دائمًا","لا علاقة لها","ترفع الشواغر"],"a":0,"why":"إعادة تسعير بطيئة."},
  {"q":"التنعيم في مؤشرات العقار:","opts":["يرفع التقلب","يقلل التقلب والارتباط","لا أثر","يزيد الشفافية"],"a":1,"why":"التقييم يعتمد على السابق."},
  {"q":"مؤشرات البيوع:","opts":["أصدق في المخاطرة وأضيق تغطية","أوسع وأدق","بلا تحيز","غير موجودة"],"a":0,"why":"صفقات فعلية لا تقديرات."},
  {"q":"العناية الواجبة تشمل:","opts":["الملكية والعقود والحالة والبيئة والتنظيم","السعر فقط","المستأجر فقط","التمويل فقط"],"a":0,"why":"خمسة محاور."},
  {"q":"طريقة التكلفة تُستخدم عند:","opts":["وجود نظير قريب","غياب النظير","الدخل الثابت","البيع السريع"],"a":1,"why":"عقار خاص بلا مقارنة."},
  {"q":"الرفع المالي في العقار:","opts":["يضخم العائد والمخاطرة","يقلل المخاطرة","لا أثر","يلغي الدخل"],"a":0,"why":"أثر مضاعف في الاتجاهين."},
  {"q":"أي بند لا يدخل في صافي الدخل التشغيلي؟","opts":["التأمين","الصيانة","خدمة الدين","الضرائب العقارية"],"a":2,"why":"التمويل يُستبعد."}]}

EN = {
 "title":"Overview of types of real estate investment",
 "sub":"Level II · Alternatives — real estate features and value drivers, commercial property types, valuation and due diligence, and real estate indexes and their biases, with a full worked example.",
 "tree":[
  {"t":"Features","kids":["Heterogeneity","Liquidity","Leverage","Contractual income","Inflation"]},
  {"t":"Value","kids":["NOI","The cap rate","Growth","Financing"]},
  {"t":"Types","kids":["Office","Retail","Logistics","Residential","Hospitality"]},
  {"t":"Valuation","kids":["Capitalization","Discounted flow","Comparison","Cost"]},
  {"t":"Indexes","kids":["Smoothing","Lagging","Selection","Correlation"]}],
 "mcq":[
  {"q":"Net operating income is computed:","opts":["Before financing, depreciation and tax","After tax","After debt service","After depreciation"],"a":0,"why":"Its definition."},
  {"q":"Value by direct capitalization equals:","opts":["NOI / the cap rate","The cap rate / income","Income x duration","Income - expenses"],"a":0,"why":"The bridge from income to value."},
  {"q":"An income of 850,000 and a 6.5% rate. The value:","opts":["8.5 million","13,076,923","10 million","14,598,252"],"a":1,"why":"850,000 / 0.065."},
  {"q":"A higher market cap rate:","opts":["Raises value","Lowers value","Has no effect","Raises income"],"a":1,"why":"The denominator grows."},
  {"q":"The exit cap rate in the example:","opts":["6.5%","6.75%","8%","3%"],"a":1,"why":"Above the current rate for ageing risk."},
  {"q":"Long leases:","opts":["Protect in a downturn and lose in an upturn","Always lose in a downturn","Are unrelated","Raise vacancy"],"a":0,"why":"Slow repricing."},
  {"q":"Smoothing in real estate indexes:","opts":["Raises volatility","Understates volatility and correlation","Has no effect","Adds transparency"],"a":1,"why":"Appraisals anchor on the previous one."},
  {"q":"Sales-based indexes:","opts":["Are truer on risk and narrower in coverage","Are wider and more accurate","Have no bias","Do not exist"],"a":0,"why":"Actual transactions rather than estimates."},
  {"q":"Due diligence covers:","opts":["Title, leases, condition, environment and planning","The price alone","The tenant alone","Financing alone"],"a":0,"why":"Five areas."},
  {"q":"The cost approach is used where:","opts":["A close comparable exists","No comparable exists","Income is stable","A quick sale is needed"],"a":1,"why":"A special-purpose property."},
  {"q":"Leverage in real estate:","opts":["Magnifies return and risk","Reduces risk","Has no effect","Cancels income"],"a":0,"why":"A multiplier in both directions."},
  {"q":"Which item is excluded from net operating income?","opts":["Insurance","Maintenance","Debt service","Property tax"],"a":2,"why":"Financing is excluded."}]}

out = {
 "slug":"cf2-34",
 "crumb_ar":"المستوى الثاني · البدائل",
 "crumb_en":"Level II · Alternatives",
 "chips":[["الفكرة ببساطة","The idea"],["محركات القيمة","Value drivers"],["الأنواع","The types"],["التقييم والعناية","Valuation"],["المؤشرات","Indexes"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-34.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
