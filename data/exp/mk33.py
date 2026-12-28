# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"السلعة ليست ورقة مالية: لا تدفع توزيعات ولا كوبونات، وتكلفتها في التخزين والنقل، وسعرها يتبع العرض والطلب الفيزيائي أكثر من أرباح الشركات. ولهذا لا تُقيَّم بالخصم، بل بمقارنة السعر الفوري بالآجل وبفهم بنية المنحنى."},
  {"type":"table","title":"القطاعات","head":["القطاع","أمثلة","المحرك الأساسي"],"rows":[
   ["الطاقة","نفط وغاز","العرض والطلب العالمي والتوترات"],
   ["المعادن الصناعية","نحاس وألومنيوم","دورة النشاط الصناعي"],
   ["المعادن النفيسة","ذهب وفضة","الفائدة الحقيقية والطلب على الملاذ"],
   ["الحبوب والبذور","قمح وذرة وصويا","الطقس والمخزون"],
   ["المواشي","أبقار وخنازير","الأعلاف والدورة الإنتاجية"],
   ["السلع اللينة","بن وسكر وقطن","الطقس والإنتاج الموسمي"]]},
  {"type":"p","t":"ودورة حياة القطاع تشرح سلوك السعر: في الإنتاج تكون الطاقة محدودة والطلب على المخزون مرتفعًا، وفي التخزين والنقل تُضاف التكاليف إلى السعر، وعند الاستهلاك يقترب السعر الفوري من قيمة الاستخدام. ومن يفهم موقع القطاع في الدورة يفهم لماذا يكون منحنى بعض السلع صاعدًا وأخرى هابطًا."},
  {"type":"note","t":"القاعدة: السلعة لا تنتج نقدًا، فالعائد يأتي من ثلاثة مصادر فقط — تغيّر السعر الفوري، وعائد التدوير، وعائد الضمان. ومن ينسى أحد الثلاثة يفسر أداء صندوق السلع تفسيرًا خاطئًا."}],
 "en":[
  {"type":"p","t":"A commodity is not a security: it pays no dividend or coupon, it costs money to store and move, and its price follows physical supply and demand more than company earnings. It is therefore not valued by discounting but by comparing the spot price with the futures price and by reading the shape of the curve."},
  {"type":"table","title":"The sectors","head":["Sector","Examples","The main driver"],"rows":[
   ["Energy","Oil and gas","Global supply and demand, and geopolitics"],
   ["Industrial metals","Copper and aluminium","The industrial cycle"],
   ["Precious metals","Gold and silver","Real rates and safe-haven demand"],
   ["Grains and oilseeds","Wheat, corn, soybeans","Weather and inventories"],
   ["Livestock","Cattle and hogs","Feed costs and the breeding cycle"],
   ["Softs","Coffee, sugar, cotton","Weather and seasonal output"]]},
  {"type":"p","t":"A sector's life cycle explains its price behaviour: at production, capacity is limited and demand for inventory is high; in storage and transport, costs are added to the price; at consumption, the spot price converges on use value. Knowing where a sector sits in the cycle explains why one curve slopes up and another down."},
  {"type":"note","t":"The rule: a commodity generates no cash, so its return has only three sources, the change in the spot price, the roll return and the collateral return. Anyone who forgets one misreads a commodity fund's performance."}]})

S.append({
 "h_ar":"المنحنى والعائد الكلي","h_en":"The curve and total return",
 "ar":[
  {"type":"table","title":"حالتا المنحنى","head":["الحالة","الوصف","عائد التدوير"],"rows":[
   ["كونتانجو","الآجل أعلى من الفوري","سالب، لأنك تبيع الرخيص وتشتري الغالي"],
   ["باكورديشن","الآجل أقل من الفوري","موجب، لأنك تبيع الغالي وتشتري الرخيص"]]},
  {"type":"calc","title":"تفكيك العائد","lines":[
   ["العائد الكلي = عائد السعر الفوري + عائد التدوير + عائد الضمان","—"],
   ["عائد السعر الفوري = (السعر الفوري نهاية الفترة − البداية) ÷ البداية","—"],
   ["عائد التدوير = (سعر العقد القريب − سعر العقد البعيد) ÷ سعر العقد البعيد","—"],
   ["عائد الضمان = عائد السندات القصيرة على الهامش","—"]]},
  {"type":"p","t":"وعائد التدوير هو ما يجعل صندوق السلع يخالف السعر الفوري: في سوق الكونتانجو يخسر الصندوق عند كل تدوير ولو ارتفع السعر الفوري، وفي الباكورديشن يكسب من التدوير. ولهذا يقول المحلل: السلعة ارتفعت والصندوق لم يرتفع."},
  {"type":"note","t":"الكونتانجو ليس عيبًا في السوق بل ثمن التخزين: من يشتري الآجل يدفع تكلفة تخزين وتأمين وتمويل. والباكورديشن إشارة ندرة فيزيائية: من يملك السلعة اليوم يطلب علاوة للتخلي عنها."}],
 "en":[
  {"type":"table","title":"The two curve states","head":["State","Description","Roll return"],"rows":[
   ["Contango","Futures above spot","Negative, since you sell cheap and buy dear"],
   ["Backwardation","Futures below spot","Positive, since you sell dear and buy cheap"]]},
  {"type":"calc","title":"Decomposing the return","lines":[
   ["Total return = spot return + roll return + collateral return","-"],
   ["Spot return = (the spot at the end - the spot at the start) / the start","-"],
   ["Roll return = (the near contract - the far contract) / the far contract","-"],
   ["Collateral return = the return on short-term bonds posted as margin","-"]]},
  {"type":"p","t":"The roll return is what makes a commodity fund diverge from the spot price: in contango the fund loses on every roll even when spot rises, and in backwardation it gains from rolling. That is why an analyst says the commodity rose and the fund did not."},
  {"type":"note","t":"Contango is not a market defect but the price of storage: a buyer of the futures pays for storage, insurance and funding. Backwardation signals physical scarcity, since whoever holds the commodity today demands a premium to give it up."}]})

S.append({
 "h_ar":"المشاركون والنظريات","h_en":"Participants and theories",
 "ar":[
  {"type":"table","title":"المشاركون","head":["المشارك","الدافع","أثره على المنحنى"],"rows":[
   ["المنتج","التحوط على سعر البيع","يبيع الآجل، فيضغط الأسعار"],
   ["المستهلك","التحوط على سعر الشراء","يشتري الآجل"],
   ["المضارب","الربح من التوقع","يوفر السيولة ويقبل المخاطرة"],
   ["المراجح","فرق بين أسواق أو آجال","يعيد الأسعار إلى الاتساق"],
   ["مستثمر المؤشر","التعرض للسلع كفئة أصول","يؤثر في الآجال الطويلة"]]},
  {"type":"table","title":"النظريات","head":["النظرية","الفكرة","النتيجة على العائد المتوقع"],"rows":[
   ["ضغط التحوط","المنتجون يبيعون الآجل فيطلبون تعويضًا","علاوة مخاطرة للمشتري الآجل في الباكورديشن"],
   ["نظرية التخزين","السعر يعكس المخزون وتكلفة الحمل","الباكورديشن عند نقص المخزون"],
   ["تكلفة الحمل","الآجل = الفوري + التخزين + التمويل − عائد الراحة","تفسير الكونتانجو"],
   ["التوقعات","الآجل = السعر الفوري المتوقع","لا علاوة ولا خصم"]]},
  {"type":"p","t":"والنظريات ليست بدائل متنافية بل تفسيرات متوازية لحالات مختلفة: في سوق المخزون مرتفع يسود الكونتانجو وتفسره تكلفة الحمل، وفي سوق النقص يسود الباكورديشن وتفسره نظرية التخزين وضغط التحوط."},
  {"type":"note","t":"نتيجة عملية: من يستثمر في السلع عبر الآجل لا يشتري السعر الفوري، بل يشتري بنية المنحنى. ولهذا يكون اختيار السلعة واختيار طريقة التدوير أهم من توقع اتجاه السعر وحده."}],
 "en":[
  {"type":"table","title":"The participants","head":["Participant","Motive","Effect on the curve"],"rows":[
   ["Producer","Hedging the selling price","Sells futures, pressing prices"],
   ["Consumer","Hedging the buying price","Buys futures"],
   ["Speculator","Profit from a view","Supplies liquidity and bears risk"],
   ["Arbitrageur","A gap across markets or tenors","Pushes prices back into line"],
   ["Index investor","Exposure to commodities as an asset class","Shapes longer tenors"]]},
  {"type":"table","title":"The theories","head":["Theory","The idea","Effect on expected return"],"rows":[
   ["Hedging pressure","Producers sell futures and demand compensation","A risk premium for the futures buyer in backwardation"],
   ["Theory of storage","The price reflects inventory and carrying cost","Backwardation when inventory is short"],
   ["Cost of carry","Futures = spot + storage + funding - convenience yield","Explains contango"],
   ["Expectations","Futures = the expected spot","No premium and no discount"]]},
  {"type":"p","t":"The theories are not exclusive alternatives but parallel explanations of different states: a market with ample inventory shows contango that the cost of carry explains, and a market with scarcity shows backwardation that storage and hedging pressure explain."},
  {"type":"note","t":"A practical consequence: an investor in commodities through futures does not buy the spot price but the shape of the curve. Choosing the commodity and the rolling method therefore matters more than forecasting the price direction alone."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"سعر فوري ١٠٠ في بداية السنة و١٠٥ في نهايتها. العقد الآجل بعد سنة ٩٦ (باكورديشن ٤٪). عائد الضمان ٢٪. ثم نكرر الحساب في سوق كونتانجو بعقد آجل ١٠٤."},
  {"type":"calc","title":"حالة الباكورديشن","lines":[
   ["عائد السعر الفوري = (١٠٥ − ١٠٠) ÷ ١٠٠","+٥٫٠٠٪"],
   ["عائد التدوير = (١٠٠ − ٩٦) ÷ ٩٦","+٤٫١٧٪"],
   ["عائد الضمان","+٢٫٠٠٪"],
   ["العائد الكلي","+١١٫١٧٪"]]},
  {"type":"calc","title":"حالة الكونتانجو","lines":[
   ["عائد السعر الفوري","+٥٫٠٠٪"],
   ["عائد التدوير = (١٠٠ − ١٠٤) ÷ ١٠٤","−٣٫٨٥٪"],
   ["عائد الضمان","+٢٫٠٠٪"],
   ["العائد الكلي","+٣٫١٥٪"]]},
  {"type":"calc","title":"أثر المنحنى وحده","lines":[
   ["فرق العائد بين الحالتين = ١١٫١٧ − ٣٫١٥","٨٫٠٢ نقطة مئوية"],
   ["منه من التدوير = ٤٫١٧ + ٣٫٨٥","٨٫٠٢"],
   ["السعر الفوري والضمان لم يتغيرا","الفرق كله من بنية المنحنى"]]},
  {"type":"note","t":"هذا هو الدرس العملي: نفس السلعة ونفس حركة السعر ونفس عائد الضمان، والفارق ٨ نقاط مئوية في السنة بسبب شكل المنحنى وحده. ومن يشتري سلعة دون أن يقرأ منحناها يشتري خطرًا لا يراه."}],
 "en":[
  {"type":"p","t":"A spot price of 100 at the start of the year and 105 at the end. The one-year futures contract trades at 96, a 4% backwardation. The collateral return is 2%. Then the same calculation in a contango market with futures at 104."},
  {"type":"calc","title":"The backwardation case","lines":[
   ["Spot return = (105 - 100) / 100","+5.00%"],
   ["Roll return = (100 - 96) / 96","+4.17%"],
   ["Collateral return","+2.00%"],
   ["Total return","+11.17%"]]},
  {"type":"calc","title":"The contango case","lines":[
   ["Spot return","+5.00%"],
   ["Roll return = (100 - 104) / 104","-3.85%"],
   ["Collateral return","+2.00%"],
   ["Total return","+3.15%"]]},
  {"type":"calc","title":"The curve's own effect","lines":[
   ["The gap between the two cases, 11.17 - 3.15","8.02 percentage points"],
   ["Of which the roll, 4.17 + 3.85","8.02"],
   ["The spot and the collateral did not change","the whole gap is the curve"]]},
  {"type":"note","t":"That is the practical lesson: the same commodity, the same price move and the same collateral, and an 8 percentage point difference in a year from the shape of the curve alone. Buying a commodity without reading its curve is buying risk you cannot see."}]})

S.append({
 "h_ar":"المقايضات والمؤشرات","h_en":"Swaps and indexes",
 "ar":[
  {"type":"p","t":"مقايضة السلع تمنح التعرض دون التعامل بالعقود: طرف يدفع عائدًا كليًا على السلعة (سعر + تدوير) ويستلم معدلًا ثابتًا أو عائمًا. وتُستخدم للتحوط طويل الأجل وللتعرض من دون إدارة هوامش يومية."},
  {"type":"calc","title":"مثال: مستهلك يتحوط","lines":[
   ["المستهلك يدفع ٦٠ دولارًا للبرميل ثابتًا ويستلم العائم","—"],
   ["متوسط السعر العائم في السوق","٦٥ دولارًا"],
   ["صافي ما يستلمه من المقايضة","+٥ دولارات"],
   ["تكلفته الفعلية = ٦٥ − ٥","٦٠ دولارًا كما أراد"]]},
  {"type":"p","t":"وبناء المؤشر يؤثر في العائد بقدر ما يؤثر السعر: أوزان السلع، وطريقة التدوير (دورية، أو محسّنة، أو بالحجم)، وقواعد إعادة التوازن. مؤشران على السلع نفسها يمكن أن يختلف عائدهما نقطة مئوية كاملة بسبب طريقة التدوير وحدها."},
  {"type":"note","t":"قاعدة المقارنة: لا تقارن مؤشر سلع بمؤشر آخر قبل قراءة منهج التدوير والأوزان. الفرق في المنهج ليس تفصيلًا إداريًا بل هو مصدر العائد أو الخسارة."}],
 "en":[
  {"type":"p","t":"A commodity swap grants exposure without trading contracts: one side pays the commodity's total return, price plus roll, and receives a fixed or floating rate. It is used for long-dated hedging and for exposure without daily margin management."},
  {"type":"calc","title":"A consumer hedging","lines":[
   ["The consumer pays a fixed 60 dollars a barrel and receives the floating price","-"],
   ["The average floating price in the market","65 dollars"],
   ["What the swap pays them net","+5 dollars"],
   ["Their effective cost, 65 - 5","60 dollars, as intended"]]},
  {"type":"p","t":"Index construction affects the return as much as the price does: the commodity weights, the rolling method (periodic, optimised or volume-based) and the rebalancing rules. Two indexes on the same commodities can differ by a full percentage point from the rolling method alone."},
  {"type":"note","t":"A comparison rule: do not compare two commodity indexes before reading the rolling method and the weights. A difference in methodology is not an administrative detail, it is where the return or the loss comes from."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["السلعة لا تنتج نقدًا، فالعائد من السعر والتدوير والضمان.","الكونتانجو: الآجل أعلى من الفوري، وعائد التدوير سالب.","الباكورديشن: الآجل أقل من الفوري، وعائد التدوير موجب.","عائد التدوير = (القريب − البعيد) ÷ البعيد.","تكلفة الحمل = التخزين + التمويل − عائد الراحة.","نظرية التخزين تفسر الباكورديشن بالنقص الفيزيائي.","ضغط التحوط يمنح المشتري الآجل علاوة في الباكورديشن.","نفس حركة السعر تعطي عائدًا مختلفًا بحسب شكل المنحنى.","المقايضة تمنح التعرض بلا هوامش يومية.","بناء المؤشر وطريقة التدوير يفسران فروق الأداء بين المؤشرات.","المنتج يبيع الآجل والمستهلك يشتري الآجل والمضارب يقبل المخاطرة.","المنحنى نفسه هو ما يشتريه مستثمر السلع عبر الآجل."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["عائد السعر الفوري","+٥٫٠٠٪"],
   ["عائد التدوير في الباكورديشن","+٤٫١٧٪"],
   ["العائد الكلي في الباكورديشن","+١١٫١٧٪"],
   ["عائد التدوير في الكونتانجو","−٣٫٨٥٪"],
   ["العائد الكلي في الكونتانجو","+٣٫١٥٪"],
   ["الفارق من المنحنى","٨٫٠٢ نقطة"]]}],
 "en":[
  {"type":"ul","items":["A commodity produces no cash, so return comes from price, roll and collateral.","Contango: futures above spot, and the roll return is negative.","Backwardation: futures below spot, and the roll return is positive.","Roll return = (near - far) / far.","Cost of carry = storage + funding - convenience yield.","The theory of storage explains backwardation through physical scarcity.","Hedging pressure gives the futures buyer a premium in backwardation.","The same price move gives a different return depending on the curve.","A swap grants exposure without daily margin.","Index construction and the rolling method explain performance gaps.","Producers sell futures, consumers buy them, speculators bear the risk.","The curve itself is what a futures-based commodity investor buys."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Spot return","+5.00%"],
   ["Roll return in backwardation","+4.17%"],
   ["Total return in backwardation","+11.17%"],
   ["Roll return in contango","-3.85%"],
   ["Total return in contango","+3.15%"],
   ["The gap from the curve","8.02 points"]]}]})

AR = {
 "title":"مقدمة في السلع ومشتقاتها",
 "sub":"المستوى الثاني · البدائل — قطاعات السلع ودورة حياتها، والكونتانجو والباكورديشن، وتفكيك العائد الكلي، والمشاركون والنظريات، والمقايضات والمؤشرات، بمثال رقمي كامل.",
 "tree":[
  {"t":"القطاعات","kids":["الطاقة","المعادن","الحبوب","المواشي","السلع اللينة"]},
  {"t":"المنحنى","kids":["الكونتانجو","الباكورديشن","تكلفة الحمل","عائد الراحة"]},
  {"t":"العائد","kids":["عائد السعر","عائد التدوير","عائد الضمان","التفكيك"]},
  {"t":"المشاركون","kids":["المنتج","المستهلك","المضارب","المؤشر"]},
  {"t":"الأدوات","kids":["المقايضة","بناء المؤشر","طريقة التدوير"]}],
 "mcq":[
  {"q":"مصادر العائد الكلي للسلعة:","opts":["السعر والتدوير والضمان","السعر وحده","التوزيعات","الكوبونات"],"a":0,"why":"ثلاثة مصادر لا رابع."},
  {"q":"الكونتانجو يعني:","opts":["الآجل أعلى من الفوري","الآجل أقل من الفوري","الآجل يساوي الفوري","لا منحنى"],"a":0,"why":"تكلفة التخزين والتمويل."},
  {"q":"عائد التدوير في الباكورديشن:","opts":["سالب","موجب","صفر","لا يُحسب"],"a":1,"why":"تشتري أرخص وتبيع أغلى."},
  {"q":"فوري ١٠٠ وآجل ٩٦. عائد التدوير:","opts":["+٤٪","+٤٫١٧٪","−٤٪","+٥٪"],"a":1,"why":"(١٠٠−٩٦)÷٩٦."},
  {"q":"فوري ١٠٠ وآجل ١٠٤. عائد التدوير:","opts":["+٤٪","−٣٫٨٥٪","−٤٪","صفر"],"a":1,"why":"(١٠٠−١٠٤)÷١٠٤."},
  {"q":"عائد كلي ٥٪ سعر + ٤٫١٧٪ تدوير + ٢٪ ضمان:","opts":["١١٫١٧٪","٧٪","٩٪","١٠٪"],"a":0,"why":"الجمع المباشر."},
  {"q":"تكلفة الحمل =","opts":["التخزين + التمويل − عائد الراحة","التخزين − التمويل","عائد الراحة وحدها","الفوري + الآجل"],"a":0,"why":"تفسير الكونتانجو."},
  {"q":"الباكورديشن إشارة:","opts":["وفرة","ندرة فيزيائية","انخفاض الطلب دائمًا","خطأ تسعير"],"a":1,"why":"نظرية التخزين."},
  {"q":"المنتج في سوق الآجل:","opts":["يبيع للتحوط","يشتري للتحوط","لا يشارك","يشتري المضاربة"],"a":0,"why":"يحمي سعر البيع."},
  {"q":"نفس حركة السعر في كونتانجو وباكورديشن تعطي:","opts":["العائد نفسه","عائدًا مختلفًا","صفرًا","لا عائد"],"a":1,"why":"عائد التدوير يختلف."},
  {"q":"المقايضة تمنح التعرض:","opts":["بهوامش يومية","بلا هوامش يومية","بلا سعر مرجعي","بلا أجل"],"a":1,"why":"عقد خارج البورصة."},
  {"q":"فروق أداء مؤشرات السلع تُفسر أساسًا بـ:","opts":["بناء المؤشر وطريقة التدوير","العملة فقط","عدد السلع فقط","سعر الفائدة"],"a":0,"why":"المنهج هو المصدر."}]}

EN = {
 "title":"Introduction to commodities and commodity derivatives",
 "sub":"Level II · Alternatives — commodity sectors and their life cycle, contango and backwardation, decomposing total return, participants and theories, swaps and indexes, with a full worked example.",
 "tree":[
  {"t":"Sectors","kids":["Energy","Metals","Grains","Livestock","Softs"]},
  {"t":"The curve","kids":["Contango","Backwardation","Cost of carry","Convenience yield"]},
  {"t":"Return","kids":["Spot return","Roll return","Collateral return","Decomposition"]},
  {"t":"Participants","kids":["Producer","Consumer","Speculator","Index investor"]},
  {"t":"Instruments","kids":["Swaps","Index construction","Rolling method"]}],
 "mcq":[
  {"q":"The sources of a commodity's total return:","opts":["Price, roll and collateral","Price alone","Dividends","Coupons"],"a":0,"why":"Three sources, not four."},
  {"q":"Contango means:","opts":["Futures above spot","Futures below spot","Futures equal spot","No curve"],"a":0,"why":"Storage and funding costs."},
  {"q":"The roll return in backwardation is:","opts":["Negative","Positive","Zero","Not computed"],"a":1,"why":"You buy cheaper and sell dearer."},
  {"q":"A spot of 100 and futures at 96. The roll return:","opts":["+4%","+4.17%","-4%","+5%"],"a":1,"why":"(100 - 96) / 96."},
  {"q":"A spot of 100 and futures at 104. The roll return:","opts":["+4%","-3.85%","-4%","Zero"],"a":1,"why":"(100 - 104) / 104."},
  {"q":"A total return of 5% spot, 4.17% roll and 2% collateral:","opts":["11.17%","7%","9%","10%"],"a":0,"why":"Simple addition."},
  {"q":"The cost of carry equals:","opts":["Storage + funding - convenience yield","Storage - funding","The convenience yield alone","Spot + futures"],"a":0,"why":"It explains contango."},
  {"q":"Backwardation signals:","opts":["Abundance","Physical scarcity","Falling demand always","A pricing error"],"a":1,"why":"The theory of storage."},
  {"q":"A producer in the futures market:","opts":["Sells to hedge","Buys to hedge","Does not participate","Buys to speculate"],"a":0,"why":"Protecting the selling price."},
  {"q":"The same price move in contango and in backwardation gives:","opts":["The same return","A different return","Zero","No return"],"a":1,"why":"The roll return differs."},
  {"q":"A swap grants exposure:","opts":["With daily margin","Without daily margin","With no reference price","With no tenor"],"a":1,"why":"An over-the-counter contract."},
  {"q":"Performance gaps between commodity indexes come mainly from:","opts":["Index construction and the rolling method","The currency alone","The number of commodities alone","The interest rate"],"a":0,"why":"Methodology is the source."}]}

out = {
 "slug":"cf2-33",
 "crumb_ar":"المستوى الثاني · البدائل",
 "crumb_en":"Level II · Alternatives",
 "chips":[["الفكرة ببساطة","The idea"],["المنحنى والعائد","The curve"],["المشاركون والنظريات","Participants"],["مثال كامل","Full example"],["المقايضات والمؤشرات","Swaps"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-33.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
