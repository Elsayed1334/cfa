# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"مقايضة العجز عن السداد عقد تأمين على ائتمان مُصدر مرجعي. المشتري للحماية يدفع سبريدًا دوريًا، والبائع للحماية يدفع تعويضًا عند وقوع حدث ائتماني. ولا يلزم أن يملك المشتري سند المُصدر: المقايضة أداة مستقلة تُتداول، ولهذا صارت المرجع الأول لتسعير مخاطر الائتمان."},
  {"type":"p","t":"وثلاثة أرقام تحدد العقد: الاسمي، والأجل، والسبريد. ويُضاف إليها المُصدر المرجعي والالتزام المرجعي والعملة ووثائق العقد. وأي تغيير في أحدها يغيّر السعر، ولهذا لا تُقارن مقايضتان قبل التأكد من تطابق هذه المعاملات."},
  {"type":"table","title":"الأنواع","head":["النوع","الأساس","الاستخدام"],"rows":[
   ["مقايضة اسم واحد","مُصدر واحد","التحوط على اسم محدد أو التعبير عن رأي فيه"],
   ["مقايضة مؤشر","سلة مُصدرين بأوزان","التحوط على محفظة أو على القطاع كله"],
   ["مقايضة على شريحة","شريحة من سلة بحسب الترتيب","تسعير الخسائر المتراكمة في المحفظة"]]},
  {"type":"note","t":"القاعدة: المقايضة تفصل مخاطر الائتمان عن مخاطر السعر. فمن يشتري الحماية على سند يملكه يحوّل مركزه من مخاطرة ائتمان إلى مخاطرة سعر خالصة، وهذا هو أصل استخدامها في إدارة المخاطر."}],
 "en":[
  {"type":"p","t":"A credit default swap is insurance on the credit of a reference entity. The protection buyer pays a periodic spread and the protection seller pays compensation when a credit event occurs. The buyer need not own the reference entity's bond: the swap is an independent traded instrument, which is why it became the primary reference for pricing credit risk."},
  {"type":"p","t":"Three numbers define the contract: notional, tenor and spread. The reference entity, the reference obligation, the currency and the documentation are added to them. Changing any one changes the price, so two swaps are not compared before those terms are confirmed to match."},
  {"type":"table","title":"The types","head":["Type","The basis","Use"],"rows":[
   ["Single-name","One entity","Hedging a specific name or expressing a view on it"],
   ["Index","A basket of entities with weights","Hedging a portfolio or a whole sector"],
   ["Tranche","A slice of a basket by seniority","Pricing accumulated losses in a portfolio"]]},
  {"type":"note","t":"The rule: the swap separates credit risk from price risk. An investor who buys protection on a bond they hold turns the position from credit risk into pure interest rate risk, which is the origin of its risk management use."}]})

S.append({
 "h_ar":"البنية والحدث الائتماني","h_en":"Structure and the credit event",
 "ar":[
  {"type":"p","t":"العقد يُنظَّم بوثائق معيارية تصدرها رابطة المقايضات والمشتقات الدولية (ISDA)، وهي التي تحدد الأحداث الائتمانية وطريقة التسوية والالتزامات القابلة للتسليم. وتُقرأ التعريفات من الوثيقة الرسمية لأنها تُحدَّث دوريًا وتختلف بين الأقاليم."},
  {"type":"table","title":"الأحداث الائتمانية المعتادة","head":["الحدث","المعنى"],"rows":[
   ["الإفلاس","إجراء قانوني أو تعثر رسمي"],
   ["العجز عن السداد","عدم سداد مبلغ مستحق بعد فترة سماح"],
   ["إعادة الهيكلة","تغيير شروط الدين بما يضر الدائن، ويختلف تضمينه بحسب الإقليم"],
   ["عدم الوفاء بالالتزام","إخلال عام بالدين"],
   ["تسريع الاستحقاق","إعلان الدين مستحقًا قبل أجله"]]},
  {"type":"p","t":"والتسوية إما عينية بتسليم التزامات مؤهلة مقابل الاسمي، أو نقدية عبر مزاد تحدده لجنة من المتعاملين لتحديد سعر الاسترداد. والمزاد هو ما يجعل التسوية النقدية قابلة للتطبيق على نطاق واسع، ويحدد سعر الاسترداد الذي يُستخدم في الحساب."},
  {"type":"p","t":"ومن التفاصيل التي تُسأل: ما الالتزامات القابلة للتسليم؟ وما ترتيب المُصدر في حال الاندماج أو التقسيم (حدث الخلافة)؟ ومن يقرر وقوع الحدث؟ هذه كلها في الوثائق وفي قرارات اللجان المختصة، لا في اجتهاد المتعامل."},
  {"type":"note","t":"قاعدة عملية: قبل التحوط تحقق من الالتزام المرجعي القابل للتسليم ومن تعريف إعادة الهيكلة. التحوط الذي يغطي حدثًا لا يشمل سندك ليس تحوطًا."}],
 "en":[
  {"type":"p","t":"The contract is governed by standard documentation from the International Swaps and Derivatives Association (ISDA), which sets the credit events, the settlement method and the deliverable obligations. The definitions are read from the official document because they are updated periodically and differ by region."},
  {"type":"table","title":"The usual credit events","head":["Event","Meaning"],"rows":[
   ["Bankruptcy","A legal proceeding or formal insolvency"],
   ["Failure to pay","Non-payment of an amount due after a grace period"],
   ["Restructuring","A change in debt terms that hurts creditors, included or not by region"],
   ["Obligation default","A general breach of the debt terms"],
   ["Acceleration","Debt declared due before maturity"]]},
  {"type":"p","t":"Settlement is either physical, delivering eligible obligations against par, or cash through an auction run by a dealer committee to fix the recovery price. The auction is what makes cash settlement work at scale, and it produces the recovery rate used in the arithmetic."},
  {"type":"p","t":"The details that get asked: which obligations are deliverable, how the entity's seniority is treated after a merger or split (a succession event), and who decides that an event occurred. All of that sits in the documentation and in committee determinations, not in a dealer's judgment."},
  {"type":"note","t":"A working rule: before hedging, confirm the deliverable reference obligation and the treatment of restructuring. A hedge that covers an event your bond does not fall under is not a hedge."}]})

S.append({
 "h_ar":"التسعير","h_en":"Pricing",
 "ar":[
  {"type":"p","t":"السبريد هو ثمن الحماية، ويُقارن بالخسارة المتوقعة: السبريد ≈ احتمال التعثر × الخسارة عند التعثر. ومنه تُشتق شدة التعثر، ثم تُبنى منحنى الائتمان (السبريد لكل أجل) ليعكس توقعات التعثر عبر الزمن."},
  {"type":"calc","title":"العلاقات","lines":[
   ["شدة التعثر = السبريد ÷ (١ − نسبة الاسترداد)","λ"],
   ["احتمال التعثر التراكمي = ١ − e^(−λ t)","—"],
   ["الدفعة المقدمة = القيمة الحالية لذراع الحماية − القيمة الحالية لأقساط الحماية","upfront"],
   ["تغيّر القيمة ≈ تغيّر السبريد × المدة × الاسمي","mark-to-market"]]},
  {"type":"p","t":"والعقود القياسية تعمل بكوبون ثابت (مثل ١٠٠ أو ٥٠٠ نقطة أساس)، والفرق بين السبريد السوقي والكوبون يُدفع مقدمًا. فإذا كان السبريد ٢٠٠ والكوبون ١٠٠، دفع مشتري الحماية الفرق مقدمًا، وانعكس الاتجاه لو كان السبريد أقل من الكوبون."},
  {"type":"p","t":"وفرق السند والمقايضة (basis) = سبريد المقايضة − سبريد السند. الفرق السالب يعني أن السند أرخص من مخاطرة المقايضة، وهو ما يفتح فرصة تحكيم للمستثمر الذي يشتري السند ويشتري الحماية معًا، بشرط أن تبقى تكاليف التمويل والتمويل بالهامش أقل من الفرق."},
  {"type":"note","t":"المقايضة تحمل مخاطرة الطرف المقابل أيضًا: بائع الحماية قد لا يدفع. ولهذا اتجه السوق إلى المقاصة المركزية وهامش يومي، وهي تفاصيل تُقرأ من قواعد غرفة المقاصة لا من الذاكرة."}],
 "en":[
  {"type":"p","t":"The spread is the price of protection, and it is compared with expected loss: spread is about default probability x loss given default. The default intensity follows from it, and the credit curve, the spread at each maturity, then reflects expectations across time."},
  {"type":"calc","title":"The relations","lines":[
   ["Default intensity = spread / (1 - recovery rate)","lambda"],
   ["Cumulative default probability = 1 - e^(-lambda t)","-"],
   ["Upfront = the present value of the protection leg - the present value of the premium leg","upfront"],
   ["Value change is about the spread change x duration x notional","mark-to-market"]]},
  {"type":"p","t":"Standard contracts trade with a fixed coupon, such as 100 or 500 basis points, and the gap between the market spread and that coupon is paid upfront. At a 200 spread against a 100 coupon the protection buyer pays the difference upfront, and the direction reverses when the spread sits below the coupon."},
  {"type":"p","t":"The CDS-bond basis is the swap spread minus the bond spread. A negative basis means the bond is cheap against the swap's risk, which opens an arbitrage for an investor who buys the bond and buys protection, provided funding and margin costs stay below the gap."},
  {"type":"note","t":"The swap also carries counterparty risk: a protection seller may not pay. That is why the market moved to central clearing and daily margin, details read from the clearing house's own rules rather than from memory."}]})

S.append({
 "h_ar":"الاستخدامات","h_en":"What it is used for",
 "ar":[
  {"type":"table","title":"الاستخدامات","head":["الغرض","المركز","ما يُراقب"],"rows":[
   ["التحوط على مركز سندات","شراء حماية","تطابق الالتزام المرجعي وتعريف الحدث"],
   ["التعبير عن رأي في الائتمان","شراء أو بيع حماية بلا مركز نقدي","السبريد والمدة"],
   ["الرهان على شكل منحنى الائتمان","آجال مختلفة في الاتجاهين","فرق السبريد بين الأجلين"],
   ["التحكيم بين الأسواق","سند مقابل مقايضة، أو قرض مقابل مقايضة","الفرق بعد تكاليف التمويل"],
   ["إدارة محفظة","مؤشر مقابل أسماء مفردة","أوزان المؤشر والارتباط"]]},
  {"type":"p","t":"والرهان على شكل المنحنى واضح المعنى: من يتوقع اتساع الفرق بين الأجل القصير والطويل يبيع حماية قصيرة ويشتري حماية طويلة. الربح يأتي من تغيّر الفرق لا من تغيّر المستوى، وهذا يجعله أقل تأثرًا باتجاه السوق العام."},
  {"type":"p","t":"أما التحكيم بين الأسواق فيقوم على أن المخاطرة الائتمانية نفسها يجب أن تُسعَّر بسعر واحد. فإن اختلف سعرها في السند عن المقايضة عن القرض عن السهم، ظهر فرق قابل للاستغلال. والقيد العملي أن تكاليف التمويل والاقتراض والسيولة قد تلتهم الفرق كله."},
  {"type":"note","t":"المقايضة أداة رافعة: لا تحتاج رأس مال يساوي الاسمي، ولهذا تكون الخسائر والمرابح كبيرة نسبةً إلى الهامش المدفوع. وهذا سبب وجيه لأن تُقرأ أحجام المراكز قبل قراءة العوائد."}],
 "en":[
  {"type":"table","title":"The uses","head":["Purpose","The position","What to watch"],"rows":[
   ["Hedging a bond position","Buy protection","Matching the reference obligation and the event definition"],
   ["A view on credit","Buy or sell protection with no cash position","The spread and the duration"],
   ["A bet on the credit curve","Different tenors in opposite directions","The spread between the tenors"],
   ["Cross-market arbitrage","A bond against a swap, or a loan against a swap","The gap after funding costs"],
   ["Portfolio management","An index against single names","Index weights and correlation"]]},
  {"type":"p","t":"A curve bet is clear: someone expecting the gap between the short and long tenors to widen sells short protection and buys long protection. The profit comes from the gap rather than the level, which makes it less exposed to the market's overall direction."},
  {"type":"p","t":"Cross-market arbitrage rests on one credit risk deserving one price. If the bond, the swap, the loan and the equity price it differently, a gap appears. The practical constraint is that funding, borrowing and liquidity costs can consume the whole gap."},
  {"type":"note","t":"The swap is a leveraged instrument: it needs no capital equal to the notional, so gains and losses are large against the margin paid. That is a good reason to read position sizes before reading returns."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"مقايضة اسم واحد، اسمي ١٠ ملايين، أجل ٥ سنوات، سبريد ٢٠٠ نقطة أساس، نسبة استرداد ٤٠٪، ومنحنى خالٍ من المخاطر ٤٪."},
  {"type":"calc","title":"من السبريد إلى الاحتمال","lines":[
   ["شدة التعثر = ٢٪ ÷ ٠٫٦","٣٫٣٣٣٪"],
   ["احتمال التعثر التراكمي ٥ سنوات = ١ − e^(−٠٫١٦٦٧)","١٥٫٣٦٪"],
   ["الخسارة عند التعثر = ٦٠٪ × ١٠ ملايين","٦ ملايين"],
   ["الخسارة المتوقعة = ١٥٫٣٦٪ × ٦ ملايين","٩٢١٬٦٠٠"]]},
  {"type":"calc","title":"ذراعا المقايضة","lines":[
   ["قسط سنوي = ٢٠٠ نقطة × ١٠ ملايين","٢٠٠٬٠٠٠"],
   ["القيمة الحالية للأقساط (معاملات الخصم ٤٪ لمدة ٥ سنوات)","٢٠٠٬٠٠٠ × ٤٫٤٥١٨ = ٨٩٠٬٣٦٠"],
   ["القيمة الحالية للتعويض المتوقع","≈ ٩٢١٬٦٠٠ مع تعديل البقاء"],
   ["النتيجة: الذراعان متقاربان عند سبريد عادل","—"]]},
  {"type":"calc","title":"الدفعة المقدمة والقيمة السوقية","lines":[
   ["كوبون قياسي ١٠٠ نقطة والسبريد السوقي ٢٠٠","الفرق ١٠٠ نقطة"],
   ["الدفعة المقدمة ≈ ١٪ × ٤٫٤٥ × ١٠ ملايين","٤٤٥٬٠٠٠ يدفعها مشتري الحماية"],
   ["بعد سنة انضغط السبريد إلى ١٥٠ نقطة والمدة المتبقية ٣٫٩","—"],
   ["ربح مشتري الحماية ≈ ٠٫٥٪ × ٣٫٩ × ١٠ ملايين","١٩٥٬٠٠٠"]]},
  {"type":"calc","title":"فرق السند والمقايضة","lines":[
   ["سبريد المقايضة","٢٠٠ نقطة"],
   ["سبريد السند","١٨٠ نقطة"],
   ["الفرق = ٢٠٠ − ١٨٠","+٢٠ نقطة"],
   ["الفرق السالب يعني سندًا رخيصًا مقابل المقايضة","فرصة تحكيم مشروطة بالتمويل"]]},
  {"type":"note","t":"لاحظ أن ٩٢١٬٦٠٠ مقابل ٨٩٠٬٣٦٠ ليسا متساويين تمامًا: السبريد السوقي يحتوي علاوة مخاطرة وسيولة فوق الخسارة المتوقعة، والفرق بين الرقمين هو تقريبًا تلك العلاوة. ومن يظن أن السبريد خسارة متوقعة صافية يخطئ في هذا الفرق بالذات."}],
 "en":[
  {"type":"p","t":"A single-name swap, 10 million notional, five years, a 200 basis point spread, 40% recovery, and a 4% risk-free curve."},
  {"type":"calc","title":"From spread to probability","lines":[
   ["Default intensity = 2% / 0.6","3.333%"],
   ["Five-year cumulative default = 1 - e^(-0.1667)","15.36%"],
   ["Loss given default = 60% x 10 million","6 million"],
   ["Expected loss = 15.36% x 6 million","921,600"]]},
  {"type":"calc","title":"The two legs","lines":[
   ["Annual premium = 200 basis points x 10 million","200,000"],
   ["The present value of the premiums at 4% over five years","200,000 x 4.4518 = 890,360"],
   ["The present value of the expected payout","about 921,600, survival-adjusted"],
   ["The result: the legs are close at a fair spread","-"]]},
  {"type":"calc","title":"Upfront and mark-to-market","lines":[
   ["A 100 basis point standard coupon against a 200 market spread","a 100 basis point gap"],
   ["Upfront, about 1% x 4.45 x 10 million","445,000 paid by the protection buyer"],
   ["A year later the spread tightens to 150 with 3.9 years left","-"],
   ["The buyer's gain, about 0.5% x 3.9 x 10 million","195,000"]]},
  {"type":"calc","title":"The CDS-bond basis","lines":[
   ["The swap spread","200 basis points"],
   ["The bond spread","180 basis points"],
   ["The basis, 200 - 180","+20 basis points"],
   ["A negative basis means a cheap bond against the swap","an arbitrage conditional on funding"]]},
  {"type":"note","t":"Note that 921,600 against 890,360 is not an exact match: the market spread carries a risk and liquidity premium above expected loss, and the gap between the two numbers is roughly that premium. Reading the spread as pure expected loss gets this difference wrong."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["مشتري الحماية يدفع السبريد ويستلم التعويض عند الحدث.","المعاملات: الاسمي والأجل والسبريد والمُصدر المرجعي والالتزام والعملة والوثائق.","الأحداث: إفلاس، عجز عن السداد، إعادة هيكلة، إخلال بالالتزام، تسريع الاستحقاق.","التسوية عينية أو نقدية عبر مزاد يحدد الاسترداد.","شدة التعثر = السبريد ÷ (١ − الاسترداد).","الاحتمال التراكمي = ١ − e^(−λ t).","الدفعة المقدمة = الفرق بين السبريد والكوبون × المدة × الاسمي.","تغيّر القيمة ≈ تغيّر السبريد × المدة × الاسمي.","فرق السند والمقايضة = سبريد المقايضة − سبريد السند.","الفرق السالب فرصة تحكيم مشروطة بتكاليف التمويل.","الرهان على المنحنى يعتمد على فرق الأجلين لا على المستوى.","المقايضة رافعة وتحمل مخاطرة الطرف المقابل، والمقاصة المركزية تعالجها."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["الاسمي","١٠ ملايين"],
   ["السبريد","٢٠٠ نقطة أساس"],
   ["شدة التعثر","٣٫٣٣٣٪"],
   ["التعثر التراكمي ٥ سنوات","١٥٫٣٦٪"],
   ["الخسارة المتوقعة","٩٢١٬٦٠٠"],
   ["الدفعة المقدمة","٤٤٥٬٠٠٠"],
   ["فرق السند والمقايضة","+٢٠ نقطة"]]}],
 "en":[
  {"type":"ul","items":["The protection buyer pays the spread and receives the payout on an event.","The terms: notional, tenor, spread, reference entity, obligation, currency and documentation.","Events: bankruptcy, failure to pay, restructuring, obligation default, acceleration.","Settlement is physical or cash through an auction that fixes recovery.","Intensity = spread / (1 - recovery).","Cumulative default = 1 - e^(-lambda t).","Upfront = the gap between the spread and the coupon x duration x notional.","Value change is about the spread change x duration x notional.","The CDS-bond basis = the swap spread - the bond spread.","A negative basis is an arbitrage conditional on funding costs.","A curve bet rests on the gap between tenors, not the level.","The swap is leveraged and carries counterparty risk, addressed by central clearing."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Notional","10 million"],
   ["The spread","200 basis points"],
   ["Default intensity","3.333%"],
   ["Five-year cumulative default","15.36%"],
   ["Expected loss","921,600"],
   ["Upfront","445,000"],
   ["The CDS-bond basis","+20 basis points"]]}]})

AR = {
 "title":"مقايضات العجز عن السداد",
 "sub":"المستوى الثاني · الدخل الثابت — بنية المقايضة والأحداث الائتمانية والتسوية، والتسعير والدفعة المقدمة ومنحنى الائتمان، والاستخدامات والتحكيم، بمثال رقمي كامل.",
 "tree":[
  {"t":"البنية","kids":["مشتري الحماية","بائع الحماية","اسم واحد","مؤشر","شرائح"]},
  {"t":"الحدث والتسوية","kids":["الأحداث الائتمانية","التسوية العينية","المزاد","الخلافة"]},
  {"t":"التسعير","kids":["شدة التعثر","الاحتمال التراكمي","الدفعة المقدمة","منحنى الائتمان"]},
  {"t":"الاستخدامات","kids":["التحوط","الرأي في الائتمان","شكل المنحنى","فرق السند والمقايضة"]}],
 "mcq":[
  {"q":"مشتري الحماية في المقايضة:","opts":["يدفع سبريدًا ويستلم تعويضًا عند الحدث","يستلم سبريدًا","يملك السند إلزاميًا","لا يدفع شيئًا"],"a":0,"why":"هذا دوره."},
  {"q":"سبريد ٢٠٠ نقطة واسترداد ٤٠٪. شدة التعثر:","opts":["٢٪","٣٫٣٣٣٪","٥٪","١٫٢٪"],"a":1,"why":"٢٪ ÷ ٠٫٦."},
  {"q":"التعثر التراكمي ٥ سنوات عند λ=٣٫٣٣٣٪:","opts":["١٦٫٦٧٪","١٥٫٣٦٪","٥٪","٢٠٪"],"a":1,"why":"١ − e^(−٠٫١٦٦٧)."},
  {"q":"الخسارة عند التعثر على اسمي ١٠ ملايين واسترداد ٤٠٪:","opts":["٤ ملايين","٦ ملايين","١٠ ملايين","٢ مليون"],"a":1,"why":"٦٠٪ × ١٠ ملايين."},
  {"q":"الدفعة المقدمة تنتج عن:","opts":["الفرق بين السبريد والكوبون القياسي","الفرق بين الأجلين","نسبة الاسترداد","الاسمي وحده"],"a":0,"why":"العقود القياسية بكوبون ثابت."},
  {"q":"تغيّر قيمة المركز ≈","opts":["تغيّر السبريد × المدة × الاسمي","السبريد × الاسترداد","المدة ÷ السبريد","الاسمي ÷ المدة"],"a":0,"why":"تقدير قياسي."},
  {"q":"فرق السند والمقايضة =","opts":["سبريد المقايضة − سبريد السند","سبريد السند − سبريد المقايضة","السبريد × المدة","نسبة الاسترداد − ١"],"a":0,"why":"التعريف."},
  {"q":"الفرق السالب يعني:","opts":["سندًا رخيصًا مقابل المقايضة","سندًا غاليًا","لا معنى له","تعثرًا مؤكدًا"],"a":0,"why":"فرصة تحكيم مشروطة."},
  {"q":"التسوية النقدية تُحدد نسبة الاسترداد عبر:","opts":["مزاد","تقدير المُصدر","سبريد السوق","التصنيف"],"a":0,"why":"مزاد لجنة المتعاملين."},
  {"q":"الرهان على شكل منحنى الائتمان يعتمد على:","opts":["مستوى السبريد","الفرق بين الأجلين","نسبة الاسترداد","الاسمي"],"a":1,"why":"حركة الفرق لا المستوى."},
  {"q":"أي حدث ائتماني يختلف تضمينه بين الأقاليم؟","opts":["الإفلاس","إعادة الهيكلة","العجز عن السداد","تسريع الاستحقاق"],"a":1,"why":"يُحدد في وثائق ISDA بحسب الإقليم."},
  {"q":"المقايضة تحمل مخاطرة إضافية هي:","opts":["مخاطرة الطرف المقابل","مخاطرة التضخم","مخاطرة العملة فقط","لا مخاطرة"],"a":0,"why":"بائع الحماية قد لا يدفع."}]}

EN = {
 "title":"Credit default swaps",
 "sub":"Level II · Fixed income — swap structure, credit events and settlement, pricing, upfront and the credit curve, uses and arbitrage, with a full worked example.",
 "tree":[
  {"t":"Structure","kids":["Protection buyer","Protection seller","Single-name","Index","Tranches"]},
  {"t":"Events and settlement","kids":["Credit events","Physical settlement","The auction","Succession"]},
  {"t":"Pricing","kids":["Intensity","Cumulative probability","Upfront","The credit curve"]},
  {"t":"Uses","kids":["Hedging","A credit view","Curve shape","The CDS-bond basis"]}],
 "mcq":[
  {"q":"The protection buyer in a swap:","opts":["Pays a spread and receives a payout on an event","Receives a spread","Must own the bond","Pays nothing"],"a":0,"why":"That is its role."},
  {"q":"A 200 basis point spread and 40% recovery. The intensity:","opts":["2%","3.333%","5%","1.2%"],"a":1,"why":"2% / 0.6."},
  {"q":"The five-year cumulative default at an intensity of 3.333%:","opts":["16.67%","15.36%","5%","20%"],"a":1,"why":"1 - e^(-0.1667)."},
  {"q":"Loss given default on a 10 million notional at 40% recovery:","opts":["4 million","6 million","10 million","2 million"],"a":1,"why":"60% x 10 million."},
  {"q":"The upfront payment arises from:","opts":["The gap between the spread and the standard coupon","The gap between tenors","The recovery rate","The notional alone"],"a":0,"why":"Standard contracts use a fixed coupon."},
  {"q":"The change in a position's value is about:","opts":["The spread change x duration x notional","The spread x recovery","Duration / spread","Notional / duration"],"a":0,"why":"The standard estimate."},
  {"q":"The CDS-bond basis equals:","opts":["The swap spread - the bond spread","The bond spread - the swap spread","The spread x duration","Recovery - 1"],"a":0,"why":"The definition."},
  {"q":"A negative basis means:","opts":["A cheap bond against the swap","An expensive bond","Nothing","Certain default"],"a":0,"why":"An arbitrage conditional on funding."},
  {"q":"Cash settlement fixes the recovery rate through:","opts":["An auction","The issuer's estimate","The market spread","The rating"],"a":0,"why":"A dealer committee auction."},
  {"q":"A credit curve bet rests on:","opts":["The spread level","The gap between tenors","The recovery rate","The notional"],"a":1,"why":"The gap, not the level."},
  {"q":"Which credit event's inclusion differs by region?","opts":["Bankruptcy","Restructuring","Failure to pay","Acceleration"],"a":1,"why":"Set in the ISDA definitions by region."},
  {"q":"The swap carries an extra risk:","opts":["Counterparty risk","Inflation risk","Currency risk alone","No risk"],"a":0,"why":"A protection seller may not pay."}]}

out = {
 "slug":"cf2-30",
 "crumb_ar":"المستوى الثاني · الدخل الثابت",
 "crumb_en":"Level II · Fixed income",
 "chips":[["الفكرة ببساطة","The idea"],["البنية والحدث","Structure"],["التسعير","Pricing"],["الاستخدامات","Uses"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-30.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
