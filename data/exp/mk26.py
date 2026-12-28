# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"منحنى العائد يصف اليوم أسعار الفائدة لأجل كل استحقاق. والسعر الفوري (spot) هو العائد على قرض يبدأ الآن وينتهي في تاريخ محدد، والسعر الآجل (forward) هو العائد الذي يتفق عليه اليوم لقرض يبدأ لاحقًا، والعائد حتى الاستحقاق (YTM) هو معدل واحد يخصم كل التدفقات — أي أنه متوسط مرجَّح للأسعار الفورية، وليس سعرًا فوريًا."},
  {"type":"p","t":"والفرق بين الثلاثة ليس أكاديميًا: من يشتري سندًا ويعيد بيعه قبل الاستحقاق لا يحصل على YTM، بل على عائد محقق يعتمد على الأسعار الفورية التي ستسود عند البيع. ولهذا يُسأل دائمًا: أي عائد نقيس — متوقع أم محقق؟"},
  {"type":"table","title":"المفاهيم الأربعة","head":["المفهوم","ما يقيسه","الاستخدام"],"rows":[
   ["السعر الفوري","عائد قرض يبدأ الآن لاستحقاق محدد","تسعير دقيق لأي تدفق"],
   ["السعر الآجل","عائد متفق عليه اليوم لقرض يبدأ لاحقًا","اختبار توقعات السوق"],
   ["العائد حتى الاستحقاق","معدل واحد لخصم كل التدفقات","عرض ومقارنة سريعة"],
   ["العائد المحقق","ما يحصل عليه المستثمر فعليًا","قياس الأداء الحقيقي"]]},
  {"type":"note","t":"القاعدة: YTM وعد لا يتحقق إلا إذا أُعيد استثمار كل تدفق بسعر الفائدة نفسه حتى الاستحقاق. وهذا الافتراض هو مصدر معظم الأخطاء في قراءة الأداء."}],
 "en":[
  {"type":"p","t":"The yield curve describes today's interest rates for every maturity. The spot rate is the return on a loan starting now and ending at a set date, the forward rate is the rate agreed today for a loan starting later, and the yield to maturity is a single rate discounting all cash flows, which makes it a weighted average of spot rates rather than a spot rate itself."},
  {"type":"p","t":"The gap between them is not academic: an investor who buys a bond and sells it before maturity does not earn the YTM but a realized return set by the spot rates in force at the sale. So the first question is always which return is being measured, expected or realized."},
  {"type":"table","title":"The four ideas","head":["Concept","What it measures","Use"],"rows":[
   ["Spot rate","The return on a loan starting now for a set maturity","Precise pricing of any cash flow"],
   ["Forward rate","A rate agreed today for a loan starting later","Testing market expectations"],
   ["Yield to maturity","One rate discounting every cash flow","Fast display and comparison"],
   ["Realized return","What the investor actually earns","Measuring real performance"]]},
  {"type":"note","t":"The rule: the YTM is a promise that holds only if every cash flow is reinvested at that same rate to maturity. That assumption is the source of most errors in reading performance."}]})

S.append({
 "h_ar":"المعادلات","h_en":"The equations",
 "ar":[
  {"type":"calc","title":"الفوري والآجل","lines":[
   ["(١ + z₂)² = (١ + z₁)(١ + f₁,₁)","فوري سنتين من فوري سنة وآجل سنة"],
   ["f₁,₁ = (١ + z₂)² ÷ (١ + z₁) − ١","الآجل سنة تبدأ بعد سنة"],
   ["f₂,₁ = (١ + z₃)³ ÷ (١ + z₂)² − ١","الآجل سنة تبدأ بعد سنتين"],
   ["(١ + z_n)^n = حاصل ضرب (١ + f) لكل السنوات","السلسلة الكاملة"]]},
  {"type":"calc","title":"الاستخراج التدريجي من منحنى التعادل","lines":[
   ["سند تعادل سنة: ١٠٠ = ١٠٤ ÷ (١ + z₁)","z₁ = ٤٫٠٠٪"],
   ["سند تعادل سنتين: ١٠٠ = ٥ ÷ ١٫٠٤ + ١٠٥ ÷ (١ + z₂)²","z₂ = ٥٫٠٢٢٪"],
   ["سند تعادل ٣ سنوات: ١٠٠ = ٦ ÷ ١٫٠٤ + ٦ ÷ ١٫١٠٣٠٣ + ١٠٦ ÷ (١ + z₃)³","z₃ = ٦٫٠٨٤٪"]]},
  {"type":"p","t":"الاستخراج التدريجي (bootstrapping) هو الطريقة المعيارية: كل سند تعادل يعطي سعرًا فوريًا واحدًا جديدًا، لأن التدفقات الأقصر صارت معروفة الأسعار من الخطوات السابقة."},
  {"type":"calc","title":"سبريد المقايضة","lines":[
   ["سبريد المقايضة = معدل المقايضة الثابت − عائد سند الخزانة بنفس الاستحقاق","نقطة أساس"],
   ["مثال: مقايضة ٥ سنوات ٤٫٦٠٪ وخزانة ٥ سنوات ٤٫١٠٪","٥٠ نقطة أساس"]]},
  {"type":"note","t":"السعر الآجل ليس توقعًا بالضرورة: هو سعر تعادلي يُشتق من الفوريين. ما إذا كان يساوي السعر المتوقع فعليًا هو سؤال النظريات في القسم التالي."}],
 "en":[
  {"type":"calc","title":"Spot and forward","lines":[
   ["(1 + z2)^2 = (1 + z1)(1 + f1,1)","a two-year spot from a one-year spot and a one-year forward"],
   ["f1,1 = (1 + z2)^2 / (1 + z1) - 1","the one-year rate starting in one year"],
   ["f2,1 = (1 + z3)^3 / (1 + z2)^2 - 1","the one-year rate starting in two years"],
   ["(1 + z_n)^n = the product of (1 + f) over every year","the full chain"]]},
  {"type":"calc","title":"Bootstrapping a par curve","lines":[
   ["A one-year par bond: 100 = 104 / (1 + z1)","z1 = 4.00%"],
   ["A two-year par bond: 100 = 5 / 1.04 + 105 / (1 + z2)^2","z2 = 5.022%"],
   ["A three-year par bond: 100 = 6 / 1.04 + 6 / 1.10303 + 106 / (1 + z3)^3","z3 = 6.084%"]]},
  {"type":"p","t":"Bootstrapping is the standard route: each par bond yields one new spot rate, because the shorter cash flows have already been priced in the earlier steps."},
  {"type":"calc","title":"The swap spread","lines":[
   ["Swap spread = the fixed swap rate - the Treasury yield at the same maturity","basis points"],
   ["Example: a five-year swap at 4.60% against a five-year Treasury at 4.10%","50 basis points"]]},
  {"type":"note","t":"A forward rate is not necessarily a forecast: it is an equilibrium price derived from spots. Whether it equals the expected future spot is the question the theories answer."}]})

S.append({
 "h_ar":"المقايضة والسبريدات قصيرة الأجل","h_en":"Swaps and short-term spreads",
 "ar":[
  {"type":"p","t":"منحنى معدلات المقايضة أصبح مرجعًا عمليًا في التسعير لأنه: متاح لكل الاستحقاقات، وقابل للمقارنة بين العملات، ويحمل مخاطر ائتمان ضئيلة نسبيًا بين الطرفين. ويُستخدم لتسعير السندات (بإضافة سبريد فوق منحنى المقايضة) وللتحوط ولقياس تكلفة التمويل."},
  {"type":"p","t":"وسبريد المقايضة نفسه مؤشر: اتساعه يعني قلقًا على الائتمان السيادي أو ضغطًا في التمويل، وانقباضه يعني طلبًا على سندات الخزانة أو فائض سيولة. وقد يصبح سالبًا في الآجال الطويلة، ولهذا لا يُقرأ كإشارة واحدة بل مع السياق."},
  {"type":"table","title":"السبريدات قصيرة الأجل","head":["السبريد","الطرفان","ما يقيسه"],"rows":[
   ["سبريد سعر الإقراض بين البنوك مقابل سند الخزانة","معدل إقراض بين البنوك لأجل ٣ أشهر مقابل خزانة ٣ أشهر","مخاطر البنوك وسيولة التمويل"],
   ["سبريد معدل الإقراض مقابل معدل الليل المُضمون","معدل الإقراض مقابل معدل OIS","مخاطر ائتمان البنوك وحدها تقريبًا"],
   ["سبريد الأوراق التجارية مقابل الخزانة","سند شركة قصير الأجل مقابل خزانة","مخاطر ائتمان الشركات"],
   ["سبريد سند الخزانة مقابل OIS","خزانة مقابل OIS","الطلب على الملاذ الآمن والسيولة"]]},
  {"type":"note","t":"قاعدة القراءة: كل سبريد يخلط بين مخاطر الائتمان ومخاطر السيولة بنسب مختلفة. السبريد مقابل OIS أنقى لقياس الائتمان، والسبريد مقابل سند الخزانة أنقى لقياس السيولة والطلب على الملاذ الآمن."},
  {"type":"p","t":"وبعد التحول العالمي عن أسعار الإقراض بين البنوك إلى المعدلات البديلة (MRR مثل SOFR)، تغيّر تعريف بعض هذه السبريدات في المصادر الرسمية، فتُقرأ التعريفات من المصدر الرسمي للبنك المركزي أو لجنة المعايير قبل استخدامها في التحليل."}],
 "en":[
  {"type":"p","t":"The swap rate curve has become a practical pricing reference because it exists at every maturity, compares across currencies, and carries relatively little credit risk between counterparties. It is used to price bonds, by adding a spread over the swap curve, to hedge, and to measure funding cost."},
  {"type":"p","t":"The swap spread is itself a signal: widening points to concern about sovereign credit or funding pressure, and narrowing to demand for government bonds or surplus liquidity. It can turn negative at long maturities, so it is read in context rather than as a single signal."},
  {"type":"table","title":"Short-term spreads","head":["Spread","The two sides","What it measures"],"rows":[
   ["Interbank lending rate against Treasury bills","A three-month interbank rate against a three-month bill","Bank risk and funding liquidity"],
   ["Interbank rate against the overnight indexed swap rate","The lending rate against OIS","Bank credit risk almost alone"],
   ["Commercial paper against Treasuries","Short corporate paper against a bill","Corporate credit risk"],
   ["Treasuries against OIS","A bill against OIS","Safe-haven demand and liquidity"]]},
  {"type":"note","t":"A reading rule: every spread mixes credit risk and liquidity risk in different proportions. The spread to OIS is the cleaner credit measure, and the spread to Treasuries is the cleaner liquidity and safe-haven measure."},
  {"type":"p","t":"After the global move away from interbank offered rates toward alternative reference rates such as SOFR, the official definition of some of these spreads changed, so definitions are read from the official central bank or standards body source before being used in analysis."}]})

S.append({
 "h_ar":"نظريات هيكل المهلة","h_en":"Theories of the term structure",
 "ar":[
  {"type":"table","title":"النظريات الخمس","head":["النظرية","الافتراض","أثرها على الآجل وشكل المنحنى"],"rows":[
   ["التوقعات الخالصة","السعر الآجل = السعر الفوري المتوقع","شكل المنحنى يعكس التوقعات فقط، ولا علاوة"],
   ["توقعات محلية","عائد السند على أفق قصير = المعدل الخالي من المخاطر","تُسعَّر السندات بحيث يتساوى العائد القصير المتوقع"],
   ["تفضيل السيولة","الآجل = المتوقع + علاوة سيولة","المنحنى يميل للصعود أكثر مما تقوله التوقعات"],
   ["الأسواق المجزأة","كل استحقاق سوق مستقل بعرضه وطلبه","لا علاقة ضرورية بين الآجال، فالمنحنى قد يكون أي شكل"],
   ["الموطن المفضل","المستثمرون يفضلون آجالًا محددة لكن يخرجون عنها بعلاوة","يجمع بين التجزئة والتوقعات"]]},
  {"type":"p","t":"والفرق العملي بين النظريات يظهر في سؤال واحد: إذا كان المنحنى صاعدًا، فهل السوق يتوقع ارتفاع الأسعار، أم أن المستثمرين يطلبون تعويضًا لحمل سندات أطول؟ النظرية الأولى تقول توقعًا، والثالثة تقول تعويضًا، والنتيجة على استراتيجية الاستثمار مختلفة تمامًا."},
  {"type":"p","t":"أما استراتيجية «الانحدار على المنحنى» فتعتمد على بقاء المنحنى على حاله: شراء أجل أطول وبيعه بعد أن يقصر أجله يعطي عائدًا أعلى من الفوري القصير. وهي استراتيجية نشطة، وليست عائدًا مضمونًا، لأن المنحنى قد يتحرك ضد المركز."},
  {"type":"note","t":"الاختبار الذكي: إن كان المنحنى صاعدًا بشدة والآجل قصير الأجل أعلى بكثير من الفوري، فالسوق إما يتوقع ارتفاعًا حادًا أو يطلب علاوة سيولة كبيرة. النظرية التي تتبناها تحدد ما تفعله بهذه المعلومة."}],
 "en":[
  {"type":"table","title":"The five theories","head":["Theory","The assumption","Effect on forwards and the curve"],"rows":[
   ["Pure expectations","The forward rate equals the expected future spot","The curve reflects expectations only, with no premium"],
   ["Local expectations","A bond's return over a short horizon equals the risk-free rate","Bonds are priced so expected short returns match"],
   ["Liquidity preference","Forward = expected spot + a liquidity premium","The curve slopes up more than expectations alone imply"],
   ["Segmented markets","Each maturity is its own market of supply and demand","Maturities need not relate, so any curve shape is possible"],
   ["Preferred habitat","Investors prefer certain maturities but leave them for a premium","Combines segmentation with expectations"]]},
  {"type":"p","t":"The practical difference shows up in one question: if the curve slopes up, is the market expecting higher rates, or are investors demanding compensation for holding longer bonds? The first theory says expectations, the third says compensation, and the answer changes the strategy completely."},
  {"type":"p","t":"Riding the yield curve rests on the curve staying put: buy a longer maturity and sell it after its maturity shortens, earning more than the short spot rate. It is an active strategy rather than a guaranteed return, because the curve can move against the position."},
  {"type":"note","t":"A useful test: if the curve is steeply upward and the short forward far exceeds the spot, the market either expects a sharp rise or demands a large liquidity premium. Which theory you hold decides what you do with that information."}]})

S.append({
 "h_ar":"مخاطر المنحنى والتقلب","h_en":"Curve risk and volatility",
 "ar":[
  {"type":"p","t":"المدة الفعلية تقيس الحساسية لتحرك متوازٍ في المنحنى، لكن المنحنى لا يتحرك متوازيًا: يتغير مستواه، وانحداره، وتقوّسه. ولذلك تُقاس الحساسية بمدة كل نقطة أساس رئيسية (key rate duration) لكل أجل."},
  {"type":"calc","title":"تفكيك الحركة","lines":[
   ["تحرك المستوى","كل الآجال تتحرك بالمقدار نفسه"],
   ["الالتواء (steepness)","الفرق بين الأجل القصير والطويل يتغير"],
   ["التقوّس (curvature)","الأجل المتوسط يتحرك عكس الطرفين"],
   ["مجموع مدد النقاط الرئيسية ≈ المدة الفعلية","للسند الخالي من الخيارات"]]},
  {"type":"p","t":"وتوزيع المخاطر يختلف: محفظة الرصاصة (bullet) تركّز في أجل واحد، ومحفظة الدمبل (barbell) توزّع بين طرفين. عند تساوي المدة الفعلية، تكون الدمبل أكثر حساسية لتغير الانحدار، والرصاصة أكثر حساسية لحركة الأجل المتوسط."},
  {"type":"p","t":"وتقلبات الأسعار ليست واحدة على المنحنى: الأسعار القصيرة أكثر تقلبًا من الطويلة عادةً، لأن البنك المركزي يحركها مباشرة، بينما تعكس الطويلة توقعات التضخم والنمو. وأثر التقلب على سعر السند يمر عبر المدة: تقلب أعلى في الأسعار يعني تقلبًا أعلى في الأسعار، ويظهر أثره أكبر في السندات الطويلة وفي السندات ذات الخيارات."},
  {"type":"note","t":"التقلب ليس تفصيلًا: ارتفاع تقلب الأسعار يرفع قيمة الخيار المدمج، فينخفض سعر السند القابل للاستدعاء ويرتفع سعر السند القابل للطرح، ويتغير معهما العائد المعدَّل بالخيار."}],
 "en":[
  {"type":"p","t":"Effective duration measures sensitivity to a parallel move in the curve, but the curve does not move in parallel: its level, steepness and curvature all change. Sensitivity is therefore measured with a key rate duration at each maturity."},
  {"type":"calc","title":"Breaking the move down","lines":[
   ["A level shift","every maturity moves by the same amount"],
   ["A steepness change","the gap between the short and the long end changes"],
   ["A curvature change","the middle moves against both ends"],
   ["The sum of key rate durations is about the effective duration","for an option-free bond"]]},
  {"type":"p","t":"The risk differs by construction: a bullet portfolio concentrates in one maturity while a barbell spreads across the two ends. At the same effective duration the barbell is more sensitive to a change in steepness and the bullet to a move at the middle maturity."},
  {"type":"p","t":"Price volatility is not uniform along the curve: short rates are usually more volatile than long rates, because a central bank moves them directly while long rates reflect inflation and growth expectations. The effect of volatility on a bond price travels through duration, so higher rate volatility means higher price volatility, most visibly in long bonds and in bonds with options."},
  {"type":"note","t":"Volatility is not a detail: higher rate volatility raises the value of the embedded option, which lowers a callable bond price and raises a putable bond price, and moves their option-adjusted spreads with them."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"منحنى التعادل: سنة ٤٫٠٠٪، سنتان ٥٫٠٠٪، ثلاث سنوات ٦٫٠٠٪، تدفقات سنوية على أساس ١٠٠ اسمي. نستخرج الفوري ثم الآجل ثم نختبر الانحدار على المنحنى."},
  {"type":"calc","title":"من التعادل إلى الفوري","lines":[
   ["z₁ = ٤٫٠٠٪ مباشرة","٤٫٠٠٠٪"],
   ["١٠٠ = ٥ ÷ ١٫٠٤ + ١٠٥ ÷ (١ + z₂)² ← (١ + z₂)² = ١٫١٠٣٠٣","z₂ = ٥٫٠٢٢٪"],
   ["١٠٠ = ٦ ÷ ١٫٠٤ + ٦ ÷ ١٫١٠٣٠٣ + ١٠٦ ÷ (١ + z₃)³ ← (١ + z₃)³ = ١٫١٩٣٨٢","z₃ = ٦٫٠٨٤٪"]]},
  {"type":"calc","title":"الأسعار الآجلة","lines":[
   ["f₁,₁ = ١٫١٠٣٠٣ ÷ ١٫٠٤ − ١","٦٫٠٦١٪"],
   ["f₂,₁ = ١٫١٩٣٨٢ ÷ ١٫١٠٣٠٣ − ١","٨٫٢٣٠٪"],
   ["تحقق: ١٫٠٤ × ١٫٠٦٠٦١ × ١٫٠٨٢٣٠","١٫١٩٣٨٣ ≈ (١ + z₃)³"]]},
  {"type":"calc","title":"الانحدار على المنحنى","lines":[
   ["شراء سند ٣ سنوات تعادل بسعر ١٠٠ وكوبون ٦٪","١٠٠"],
   ["بعد سنة: سند سنتان بكوبون ٦٪ يُسعَّر بالفوريين ٤٪ و٥٫٠٢٢٪","٦ ÷ ١٫٠٤ + ١٠٦ ÷ ١٫١٠٣٠٣ = ١٠١٫٨٦٨"],
   ["العائد المحقق = (١٠١٫٨٦٨ + ٦ − ١٠٠) ÷ ١٠٠","٧٫٨٧٪"],
   ["مقابل سند سنة واحدة","٤٫٠٠٪"],
   ["الفارق من الانحدار وحده","٣٫٨٧ نقطة مئوية"]]},
  {"type":"note","t":"الرقم ٧٫٨٧٪ مشروط ببقاء المنحنى على حاله. لو ارتفع الفوري سنتين إلى ٦٪ عند البيع لانخفض سعر البيع إلى ١٠٠ وانخفض العائد المحقق إلى ٦٪، ولو ارتفع أكثر لصار العائد أقل من ٤٪. هذا هو معنى أن الانحدار استراتيجية لا وعد."}],
 "en":[
  {"type":"p","t":"Par curve: 4.00% at one year, 5.00% at two, 6.00% at three, annual coupons on a nominal 100. We derive spots, then forwards, then test riding the curve."},
  {"type":"calc","title":"From par to spot","lines":[
   ["z1 = 4.00% directly","4.000%"],
   ["100 = 5 / 1.04 + 105 / (1 + z2)^2, so (1 + z2)^2 = 1.10303","z2 = 5.022%"],
   ["100 = 6 / 1.04 + 6 / 1.10303 + 106 / (1 + z3)^3, so (1 + z3)^3 = 1.19382","z3 = 6.084%"]]},
  {"type":"calc","title":"The forward rates","lines":[
   ["f1,1 = 1.10303 / 1.04 - 1","6.061%"],
   ["f2,1 = 1.19382 / 1.10303 - 1","8.230%"],
   ["Check: 1.04 x 1.06061 x 1.08230","1.19383, about (1 + z3)^3"]]},
  {"type":"calc","title":"Riding the curve","lines":[
   ["Buy the three-year par bond at 100 with a 6% coupon","100"],
   ["A year later it is a two-year 6% bond priced off the 4% and 5.022% spots","6 / 1.04 + 106 / 1.10303 = 101.868"],
   ["Realized return = (101.868 + 6 - 100) / 100","7.87%"],
   ["Against a one-year bond","4.00%"],
   ["The roll-down alone","3.87 percentage points"]]},
  {"type":"note","t":"The 7.87% depends on the curve staying put. If the two-year spot rose to 6% before the sale, the price would fall to 100 and the return to 6%; a larger rise would leave less than 4%. That is what makes rolling the curve a strategy rather than a promise."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["السعر الفوري لأجل محدد؛ الآجل يُشتق منه؛ YTM متوسط مرجَّح للفوريين.","(١ + z_n)^n = حاصل ضرب (١ + f) لكل السنوات.","الاستخراج التدريجي: كل سند تعادل يعطي فوريًا جديدًا.","YTM يتحقق فقط بإعادة استثمار كل تدفق بالسعر نفسه.","سبريد المقايضة = المقايضة الثابت − الخزانة بنفس الأجل.","السبريد مقابل OIS يقيس الائتمان، ومقابل الخزانة يقيس السيولة.","التوقعات الخالصة: الآجل = المتوقع. تفضيل السيولة: الآجل = المتوقع + علاوة.","الأسواق المجزأة: لكل أجل سوقه. الموطن المفضل يجمع التجزئة والتوقعات.","المستوى والانحدار والتقوّس ثلاث حركات، ومدد النقاط الرئيسية تقيسها.","الأسعار القصيرة أكثر تقلبًا، والتقلب يرفع قيمة الخيار المدمج.","الانحدار على المنحنى عائد مشروط بثبات المنحنى لا عائد مضمون."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["الفوري سنة","٤٫٠٠٠٪"],
   ["الفوري سنتين","٥٫٠٢٢٪"],
   ["الفوري ٣ سنوات","٦٫٠٨٤٪"],
   ["الآجل سنة بعد سنة","٦٫٠٦١٪"],
   ["الآجل سنة بعد سنتين","٨٫٢٣٠٪"],
   ["عائد الانحدار المحقق","٧٫٨٧٪"]]}],
 "en":[
  {"type":"ul","items":["A spot rate is for one maturity; forwards derive from spots; the YTM is a weighted average of spots.","(1 + z_n)^n is the product of (1 + f) across every year.","Bootstrapping: each par bond yields one new spot rate.","A YTM is realized only if every cash flow is reinvested at that rate.","Swap spread = the fixed swap rate - the Treasury yield at the same maturity.","The spread to OIS measures credit; the spread to Treasuries measures liquidity.","Pure expectations: forward = expected spot. Liquidity preference: forward = expected spot + premium.","Segmented markets: each maturity has its own market. Preferred habitat blends segmentation with expectations.","Level, steepness and curvature are three moves, measured by key rate durations.","Short rates are more volatile, and volatility raises the value of an embedded option.","Riding the curve is a conditional return, not a guaranteed one."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["One-year spot","4.000%"],
   ["Two-year spot","5.022%"],
   ["Three-year spot","6.084%"],
   ["The one-year forward starting in one year","6.061%"],
   ["The one-year forward starting in two years","8.230%"],
   ["Realized roll-down return","7.87%"]]}]})

AR = {
 "title":"هيكل المهلة وديناميكية أسعار الفائدة",
 "sub":"المستوى الثاني · الدخل الثابت — الفوري والآجل والعائد حتى الاستحقاق، والاستخراج التدريجي، ومنحنى المقايضة وسبريداتها، ونظريات الهيكل، ومخاطر المنحنى والتقلب، بمثال رقمي كامل.",
 "tree":[
  {"t":"المفاهيم","kids":["السعر الفوري","السعر الآجل","العائد حتى الاستحقاق","العائد المحقق"]},
  {"t":"الاشتقاق","kids":["الاستخراج التدريجي","سلسلة الآجل","منحنى التعادل","التسعير"]},
  {"t":"المقايضة","kids":["منحنى المقايضة","سبريد المقايضة","سبريدات قصيرة الأجل","الائتمان والسيولة"]},
  {"t":"النظريات","kids":["التوقعات الخالصة","تفضيل السيولة","الأسواق المجزأة","الموطن المفضل"]},
  {"t":"المخاطر","kids":["المستوى","الانحدار","التقوّس","مدد النقاط الرئيسية","تقلب الأسعار"]}],
 "mcq":[
  {"q":"السعر الآجل سنة تبدأ بعد سنة =","opts":["(١+z₂)² ÷ (١+z₁) − ١","z₂ − z₁","z₂ ÷ z₁","(١+z₁) ÷ (١+z₂) − ١"],"a":0,"why":"من سلسلة الفوريين."},
  {"q":"فوري سنة ٤٪ وفوري سنتين ٥٫٠٢٢٪. الآجل سنة بعد سنة:","opts":["٥٫٠٢٢٪","٦٫٠٦١٪","١٫٠٢٢٪","٨٫٢٣٠٪"],"a":1,"why":"١٫١٠٣٠٣ ÷ ١٫٠٤ − ١."},
  {"q":"الاستخراج التدريجي يبدأ بـ:","opts":["أطول أجل","أقصر أجل","السعر الآجل","العائد حتى الاستحقاق"],"a":1,"why":"أقصر أجل يعطي فوريًا مباشرة."},
  {"q":"سند تعادل سنتان بكوبون ٥٪ وفوري سنة ٤٪. الفوري سنتين:","opts":["٥٫٠٠٠٪","٥٫٠٢٢٪","٦٫٠٠٠٪","٤٫٥٠٠٪"],"a":1,"why":"(١٠٥÷٩٥٫١٩٢٣)^٠٫٥ − ١."},
  {"q":"سبريد المقايضة =","opts":["المقايضة الثابت − الخزانة بنفس الأجل","المقايضة − OIS","الخزانة − OIS","الآجل − الفوري"],"a":0,"why":"تعريفه القياسي."},
  {"q":"السبريد الأنقى لقياس ائتمان البنوك:","opts":["مقابل الخزانة","مقابل OIS","مقابل الأوراق التجارية","مقابل التضخم"],"a":1,"why":"OIS يقرّب مخاطر السيولة من الصفر."},
  {"q":"نظرية تفضيل السيولة تقول إن الآجل:","opts":["يساوي المتوقع","يساوي المتوقع + علاوة","أقل من المتوقع","لا علاقة له بالمتوقع"],"a":1,"why":"علاوة لحمل أجل أطول."},
  {"q":"الأسواق المجزأة تعني:","opts":["كل أجل سوق مستقل","المنحنى دائمًا صاعد","الآجل = المتوقع","لا وجود لعلاوة"],"a":0,"why":"عرض وطلب لكل أجل."},
  {"q":"مجموع مدد النقاط الرئيسية لسند خالٍ من الخيارات:","opts":["أكبر من المدة الفعلية","يساوي المدة الفعلية تقريبًا","صفر","لا معنى له"],"a":1,"why":"تفكيك للمدة الفعلية."},
  {"q":"سند ٣ سنوات تعادل ٦٪ وفوري سنتين بعد سنة ٥٫٠٢٢٪. سعر البيع بعد سنة:","opts":["١٠٠","١٠١٫٨٦٨","١٠٣","٩٨٫١"],"a":1,"why":"٦÷١٫٠٤ + ١٠٦÷١٫١٠٣٠٣."},
  {"q":"عائد الانحدار المحقق في المثال:","opts":["٤٪","٦٪","٧٫٨٧٪","٨٫٢٣٪"],"a":2,"why":"(١٠١٫٨٦٨+٦−١٠٠)÷١٠٠."},
  {"q":"ارتفاع تقلب أسعار الفائدة:","opts":["يرفع سعر السند القابل للاستدعاء","يخفض سعر السند القابل للاستدعاء ويرفع القابل للطرح","لا أثر له","يخفض سعر السندين"],"a":1,"why":"قيمة الخيار ترتفع، فيخسر حامل القابل للاستدعاء."}]}

EN = {
 "title":"The term structure and interest rate dynamics",
 "sub":"Level II · Fixed income — spot, forward and yield to maturity, bootstrapping, the swap curve and its spreads, the theories of the term structure, and curve and volatility risk, with a full worked example.",
 "tree":[
  {"t":"Concepts","kids":["Spot rate","Forward rate","Yield to maturity","Realized return"]},
  {"t":"Derivation","kids":["Bootstrapping","The forward chain","Par curve","Pricing"]},
  {"t":"Swaps","kids":["The swap curve","The swap spread","Short-term spreads","Credit and liquidity"]},
  {"t":"Theories","kids":["Pure expectations","Liquidity preference","Segmented markets","Preferred habitat"]},
  {"t":"Risk","kids":["Level","Steepness","Curvature","Key rate durations","Rate volatility"]}],
 "mcq":[
  {"q":"The one-year forward starting in one year equals:","opts":["(1+z2)^2 / (1+z1) - 1","z2 - z1","z2 / z1","(1+z1) / (1+z2) - 1"],"a":0,"why":"From the spot chain."},
  {"q":"A 4% one-year spot and a 5.022% two-year spot. The one-year forward in one year:","opts":["5.022%","6.061%","1.022%","8.230%"],"a":1,"why":"1.10303 / 1.04 - 1."},
  {"q":"Bootstrapping starts from:","opts":["The longest maturity","The shortest maturity","A forward rate","The yield to maturity"],"a":1,"why":"The shortest maturity gives a spot directly."},
  {"q":"A two-year par bond with a 5% coupon and a 4% one-year spot. The two-year spot:","opts":["5.000%","5.022%","6.000%","4.500%"],"a":1,"why":"(105/95.1923)^0.5 - 1."},
  {"q":"The swap spread equals:","opts":["The fixed swap rate - the Treasury yield at the same maturity","The swap rate - OIS","Treasuries - OIS","Forward - spot"],"a":0,"why":"Its standard definition."},
  {"q":"The cleaner measure of bank credit risk is the spread to:","opts":["Treasuries","OIS","Commercial paper","Inflation"],"a":1,"why":"OIS strips out most liquidity risk."},
  {"q":"Liquidity preference theory says the forward rate:","opts":["Equals the expected spot","Equals the expected spot plus a premium","Is below the expected spot","Is unrelated to expectations"],"a":1,"why":"A premium for holding a longer maturity."},
  {"q":"Segmented markets means:","opts":["Each maturity is its own market","The curve always slopes up","The forward equals the expected spot","There is no premium"],"a":0,"why":"Supply and demand at each maturity."},
  {"q":"For an option-free bond, the sum of key rate durations is:","opts":["Above effective duration","About equal to effective duration","Zero","Meaningless"],"a":1,"why":"They decompose effective duration."},
  {"q":"A three-year 6% par bond and a 5.022% two-year spot. The sale price after one year:","opts":["100","101.868","103","98.1"],"a":1,"why":"6/1.04 + 106/1.10303."},
  {"q":"The realized roll-down return in the example:","opts":["4%","6%","7.87%","8.23%"],"a":2,"why":"(101.868 + 6 - 100) / 100."},
  {"q":"Higher interest rate volatility:","opts":["Raises the callable bond price","Lowers the callable bond price and raises the putable price","Has no effect","Lowers both prices"],"a":1,"why":"The option is worth more, which costs the callable holder."}]}

out = {
 "slug":"cf2-26",
 "crumb_ar":"المستوى الثاني · الدخل الثابت",
 "crumb_en":"Level II · Fixed income",
 "chips":[["الفكرة ببساطة","The idea"],["المعادلات","The equations"],["المقايضة والسبريدات","Swaps and spreads"],["النظريات","Theories"],["مخاطر المنحنى","Curve risk"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-26.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
