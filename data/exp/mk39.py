# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"الصندوق المتداول ورقة تُشترى في البورصة مثل السهم، لكنه وعاء يحمل محفظة أصول. والجسر بين السوق الثانوي والأصول هو آلية الإنشاء والاسترداد: متعاملون معتمدون يسلّمون سلة الأصول ويستلمون وحدات، أو العكس، وهذا ما يبقي السعر قريبًا من صافي قيمة الأصول."},
  {"type":"table","title":"ثلاثة أوعية","head":["الوجه","صندوق متداول","صندوق مشترك","عقود آجلة"],"rows":[
   ["التداول","طوال الجلسة بسعر سوق","بسعر إغلاق يومي","بسعر متعاقد عليه"],
   ["الكفاءة الضريبية","مرتفعة نسبيًا لآلية الإنشاء","أقل","تعتمد على المعالجة"],
   ["التكلفة","نسبة مصاريف منخفضة عادةً","أعلى عادةً","لا مصاريف إدارة، لكن توجد هوامش"],
   ["الشفافية","محفظة معلنة يوميًا","أقل تكرارًا","مركز واحد"]]},
  {"type":"p","t":"ولهذا لا يُقاس الصندوق المتداول بسعره وحده بل بثلاثة: صافي قيمة الأصول، والفرق بين السعر والقيمة، والتكلفة الكلية للملكية (مصاريف + فرق سعر الشراء والبيع). صندوق رخيص المصاريف وفرق سعره واسع قد يكون أغلى من صندوق أعلى مصاريف وأضيق فرقًا."},
  {"type":"note","t":"قاعدة: آلية الإنشاء والاسترداد هي ما يمنع انحراف السعر عن القيمة. فإذا تعطلت — سوق مغلق، أو قيود على السلة، أو أصل غير سائل — اتسع الفرق وبقيت الفرصة مفتوحة."}],
 "en":[
  {"type":"p","t":"An exchange-traded fund is a security bought on an exchange like a share, but its wrapper holds a portfolio of assets. The bridge between the secondary market and the assets is creation and redemption: authorized participants deliver a basket of assets for units, or the reverse, and that is what keeps the price near net asset value."},
  {"type":"table","title":"Three wrappers","head":["Face","ETF","Mutual fund","Futures"],"rows":[
   ["Trading","All session at a market price","At the daily closing price","At a contracted price"],
   ["Tax efficiency","Relatively high through the creation mechanism","Lower","Depends on the treatment"],
   ["Cost","Usually a low expense ratio","Usually higher","No management fee, but there are margins"],
   ["Transparency","A portfolio disclosed daily","Less often","A single position"]]},
  {"type":"p","t":"An ETF is therefore not measured by its price alone but by three things: net asset value, the gap between price and value, and the total cost of ownership, meaning expenses plus the buy-sell spread. A cheap fund with a wide spread can cost more than a dearer fund with a narrow one."},
  {"type":"note","t":"The rule: the creation and redemption mechanism is what stops the price drifting from value. Where it breaks, through a closed market, basket constraints or an illiquid asset, the gap widens and the opportunity stays open."}]})

S.append({
 "h_ar":"الإنشاء والاسترداد","h_en":"Creation and redemption",
 "ar":[
  {"type":"p","t":"المتعامل المعتمد هو طرف مخوَّل بتسليم سلة الأصول مقابل وحدات جديدة، أو بإعادة وحدات مقابل السلة. وربحه من فرق صغير يتكرر: إن كان سعر الوحدة أعلى من قيمة الأصول، اشترى السلة وسلّمها وباع الوحدات؛ وإن كان أقل، اشترى الوحدات واستردها."},
  {"type":"calc","title":"مثال على التحكيم","lines":[
   ["قيمة سلة الأصول لوحدة إنشاء (١٬٠٠٠ سهم)","١٠٠٬٠٠٠"],
   ["قيمة السهم الواحد","١٠٠٫٠٠"],
   ["سعر التداول ١٠٠٫٢٠","الوحدة بـ١٠٠٬٢٠٠"],
   ["الربح الإجمالي من الإنشاء والبيع","٢٠٠"],
   ["بعد التكاليف والعمولة","قد يصبح صفرًا أو سالبًا"]]},
  {"type":"p","t":"وهذا يفسر لماذا يكون الفرق بين السعر والقيمة صغيرًا في الصناديق الكبيرة: أي انحراف أكبر من تكلفة التحكيم يُستغل فورًا، فيعود السعر. أما في الصناديق الصغيرة أو في أصول غير سائلة فيكون الفرق أوسع وأطول."},
  {"type":"note","t":"تنبيه: الإنشاء لا يحدث في كل لحظة، فقد يكون بحد أدنى وبشروط وبموافقة. ومن يظن أن التحكيم فوري دائمًا يفسر انحرافات السعر تفسيرًا خاطئًا."}],
 "en":[
  {"type":"p","t":"An authorized participant is a party allowed to deliver a basket of assets for new units, or to return units for the basket. Its profit is a small gap repeated: where the unit trades above asset value it buys the basket, delivers it and sells the units, and where it trades below it buys units and redeems them."},
  {"type":"calc","title":"An arbitrage example","lines":[
   ["The basket value for a creation unit of 1,000 shares","100,000"],
   ["Value per share","100.00"],
   ["A market price of 100.20 a share","100,200 for the unit"],
   ["The gross profit from creating and selling","200"],
   ["After costs and commission","it may fall to zero or below"]]},
  {"type":"p","t":"This explains why the gap between price and value stays small in large funds: any deviation beyond the cost of arbitrage is taken at once and the price returns. In small funds, or in illiquid assets, the gap is wider and lasts longer."},
  {"type":"note","t":"A caution: creation does not happen at every moment, and it may carry a minimum size, conditions and approval. Assuming arbitrage is always instant misreads price deviations."}]})

S.append({
 "h_ar":"تتبع المؤشر والتكاليف","h_en":"Tracking and costs",
 "ar":[
  {"type":"calc","title":"مصادر خطأ التتبع","lines":[
   ["المصاريف","تخفض عائد الصندوق عن المؤشر"],
   ["الاحتفاظ بالنقد","يخفض العائد في سوق صاعد"],
   ["إعادة التوازن والتداول","تكاليف وفرق توقيت"],
   ["الاقتراض بالأوراق","تكلفة إضافية عند الحاجة"],
   ["الضريبة والتحويلات","تؤثر في بعض الأسواق"]]},
  {"type":"calc","title":"الفرق بين التتبع والانحراف","lines":[
   ["عائد الصندوق ٧٫٨٪ والمؤشر ٨٫٠٪","فرق −٠٫٢٪ سنويًا"],
   ["خطأ التتبع = انحراف الفرق الشهري","مقياس التقلب حول الفرق"],
   ["الفرق قد يكون ثابتًا وخطأ التتبع صغيرًا","الأهم هو الاستقرار لا الحجم"]]},
  {"type":"table","title":"عوامل فرق السعر (bid-ask)","head":["العامل","الأثر"],"rows":[
   ["سيولة الأصول الأساسية","أصول سائلة ← فرق أضيق"],
   ["سيولة الصندوق نفسه","تداول كثيف ← فرق أضيق"],
   ["تقلب السوق","تقلب أعلى ← فرق أوسع"],
   ["تكلفة الإنشاء والاسترداد","تُنقل جزئيًا إلى الفرق"],
   ["حجم الطلب","طلبات كبيرة تتحرك داخل دفتر الأوامر"]]},
  {"type":"note","t":"قاعدة القياس: لا تحكم على صندوق بمصاريفه وحدها. التكلفة الكلية = مصاريف + نصف فرق السعر عند الشراء + نصفه عند البيع + أثر الانحراف عن القيمة. الحكم بالمصاريف وحدها يضلّل."}],
 "en":[
  {"type":"calc","title":"Sources of tracking error","lines":[
   ["Expenses","lower the fund's return against the index"],
   ["Holding cash","lowers the return in a rising market"],
   ["Rebalancing and trading","costs and timing gaps"],
   ["Securities lending","an extra cost where needed"],
   ["Tax and conversions","they matter in some markets"]]},
  {"type":"calc","title":"Difference against deviation","lines":[
   ["A fund at 7.8% and an index at 8.0%","a -0.2% annual difference"],
   ["Tracking error is the deviation of the monthly difference","a measure of dispersion around it"],
   ["The difference can be steady with a small tracking error","stability matters more than size"]]},
  {"type":"table","title":"What drives the bid-ask spread","head":["Factor","Effect"],"rows":[
   ["Liquidity of the underlying","liquid assets give a narrower spread"],
   ["The fund's own liquidity","heavy trading narrows it"],
   ["Market volatility","more volatility widens it"],
   ["Creation and redemption cost","passed partly into the spread"],
   ["Order size","large orders move through the book"]]},
  {"type":"note","t":"A measuring rule: do not judge a fund on its expense ratio alone. Total cost = expenses + half the spread on buying + half on selling + the effect of any gap to value. Judging on expenses alone misleads."}]})

S.append({
 "h_ar":"أنواع المخاطرة والاستخدامات","h_en":"Risks and portfolio uses",
 "ar":[
  {"type":"table","title":"أنواع المخاطرة","head":["النوع","المعنى"],"rows":[
   ["مخاطرة السوق","الأصل الأساسي يتحرك"],
   ["مخاطرة التتبع","الانحراف عن المؤشر"],
   ["مخاطرة السيولة","الفرق يتسع عند الحاجة للبيع"],
   ["مخاطرة الإغلاق","تعطل الإنشاء فيتسع الفرق"],
   ["مخاطرة الطرف المقابل","في الأوعية المركبة والاقراض"],
   ["مخاطرة التركيز","صندوق مركّز في قطاع أو بلد"]]},
  {"type":"table","title":"الاستخدامات","head":["الاستخدام","الغرض"],"rows":[
   ["التعرض الأساسي","شراء فئة أصول بتكلفة منخفضة"],
   ["تعديل النقد","تحويل النقد إلى تعرض مؤقت"],
   ["إكمال المحفظة","تغطية جزء ناقص من التعرض"],
   ["إدارة الانتقال","الانتقال بين مديرين بأقل انقطاع"],
   ["التعبير التكتيكي","زيادة أو خفض تعرض بسرعة"]]},
  {"type":"p","t":"والقيمة العملية للصندوق المتداول في إدارة المحفظة أنه يجعل التعرض قابلًا للقياس والتعديل السريع: من يريد تعرضًا لسوق في يوم واحد لا يستطيع تحقيقه بشراء مئة سهم، لكنه يستطيع بشراء صندوق واحد، ثم يستبدله بمرور الوقت بالأسهم الفردية."},
  {"type":"note","t":"تحذير في الاستخدام التكتيكي: سيولة الصندوق في الشاشة لا تساوي سيولة الأصول تحته. في أوقات الضغط يتداول الصندوق بخصم كبير عن قيمته، ومن يبيع حينها يبيع الأصل بخصم السيولة لا بسعره العادل."}],
 "en":[
  {"type":"table","title":"The risks","head":["Type","Meaning"],"rows":[
   ["Market risk","The underlying asset moves"],
   ["Tracking risk","Deviation from the index"],
   ["Liquidity risk","The spread widens when you need to sell"],
   ["Closure risk","Creation breaks down and the gap widens"],
   ["Counterparty risk","In synthetic and lending structures"],
   ["Concentration risk","A fund concentrated in a sector or country"]]},
  {"type":"table","title":"The uses","head":["Use","Purpose"],"rows":[
   ["Core exposure","Buying an asset class cheaply"],
   ["Cash equitization","Turning cash into temporary exposure"],
   ["Completion","Filling a missing piece of exposure"],
   ["Transition management","Moving between managers with little interruption"],
   ["A tactical view","Raising or cutting exposure quickly"]]},
  {"type":"p","t":"The practical value of an ETF in portfolio management is that it makes exposure measurable and quickly adjustable: someone wanting a market exposure in one day cannot buy a hundred stocks, but can buy one fund and later replace it with individual shares."},
  {"type":"note","t":"A caution in tactical use: the fund's on-screen liquidity is not the liquidity of the assets beneath it. In stress the fund trades at a large discount to value, and a seller then sells the liquidity discount rather than the fair price."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"صندوق على مؤشر: قيمة أصول الوحدة ١٠٠٬٠٠٠ لألف سهم، والسعر في السوق ١٠٠٫٢٠ للسهم، ومصاريف ٠٫٢٠٪، وفرق سعر ٠٫٠٦٪، وعائد المؤشر ٨٪."},
  {"type":"calc","title":"التحكيم والتكلفة","lines":[
   ["قيمة السهم ١٠٠٫٠٠ والسعر ١٠٠٫٢٠","علاوة ٠٫٢٠٪"],
   ["تكلفة التحكيم (عمولة وتنفيذ) ٠٫١٠٪","الفرصة متاحة ٠٫١٠٪"],
   ["التكلفة الكلية للملكية = ٠٫٢٠ + ٠٫٠٦","٠٫٢٦٪ سنويًا"],
   ["عائد الصندوق المتوقع = ٨٪ − ٠٫٢٦٪","٧٫٧٤٪"]]},
  {"type":"calc","title":"أثر الفرق السعري عند التداول","lines":[
   ["شراء بـ١٠٠٫٢٠ وبيع لاحقًا بـ١٠٠٫٠٠","−٠٫٢٠٪"],
   ["إضافة نصف فرق السعر مرتين","−٠٫٠٦٪"],
   ["مجموع أثر التداول","−٠٫٢٦٪ في السنة الأولى"]]},
  {"type":"calc","title":"مقارنة بصندوق مشترك","lines":[
   ["صندوق مشترك بمصاريف ٠٫٧٠٪ بلا فرق سعر","٧٫٣٠٪"],
   ["الصندوق المتداول بتكلفة كلية ٠٫٢٦٪","٧٫٧٤٪"],
   ["الفارق","٠٫٤٤ نقطة مئوية سنويًا"]]},
  {"type":"note","t":"الدرس: الفارق الحقيقي بين الوعاءين ليس في المصاريف المعلنة فقط بل في التكلفة الكلية. وفي صندوق صغير بفرق سعر ٠٫٥٠٪ وفترة احتفاظ قصيرة قد ينقلب الفارق لصالح الصندوق المشترك."}],
 "en":[
  {"type":"p","t":"A fund on an index: asset value per creation unit of 100,000 for a thousand shares, a market price of 100.20 a share, 0.20% expenses, a 0.06% spread, and an index return of 8%."},
  {"type":"calc","title":"Arbitrage and cost","lines":[
   ["A share value of 100.00 against a price of 100.20","a 0.20% premium"],
   ["An arbitrage cost of 0.10% in commission and execution","a 0.10% opportunity left"],
   ["Total cost of ownership, 0.20 + 0.06","0.26% a year"],
   ["The fund's expected return, 8% - 0.26%","7.74%"]]},
  {"type":"calc","title":"The effect of the trading gap","lines":[
   ["Buying at 100.20 and later selling at 100.00","-0.20%"],
   ["Adding half the spread twice","-0.06%"],
   ["The total trading effect","-0.26% in the first year"]]},
  {"type":"calc","title":"Against a mutual fund","lines":[
   ["A mutual fund at 0.70% expenses with no spread","7.30%"],
   ["The ETF at a 0.26% total cost","7.74%"],
   ["The gap","0.44 percentage points a year"]]},
  {"type":"note","t":"The lesson: the real difference between the two wrappers is not the published expense ratio but the total cost. In a small fund with a 0.50% spread and a short holding period the gap can reverse in the mutual fund's favour."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المتعامل المعتمد ينشئ ويسترد مقابل سلة أصول.","الإنشاء والاسترداد يبقيان السعر قريبًا من صافي قيمة الأصول.","الانحراف يُستغل حتى حدود تكلفة التحكيم.","التكلفة الكلية = مصاريف + فرق السعر + أثر الانحراف.","خطأ التتبع مصادره: مصاريف، نقد، إعادة توازن، اقراض.","فرق السعر يتسع مع تقلب أعلى وسيولة أقل.","مخاطر: سوق، تتبع، سيولة، إغلاق، طرف مقابل، تركيز.","الاستخدامات: تعرض أساسي، تعديل نقد، إكمال، انتقال، تكتيك.","سيولة الشاشة لا تساوي سيولة الأصول تحته.","الصندوق قد يتداول بخصم كبير في أوقات الضغط.","الصندوق المتداول لا يوزع ربحًا رأسماليًا بسهولة بسبب آلية الإنشاء.","الوعاء لا يغيّر مخاطرة الأصل، بل يغيّر طريقة الوصول والتكلفة."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["قيمة السهم","١٠٠٫٠٠"],
   ["سعر السوق","١٠٠٫٢٠"],
   ["العلاوة","٠٫٢٠٪"],
   ["التكلفة الكلية","٠٫٢٦٪"],
   ["عائد الصندوق المتوقع","٧٫٧٤٪"],
   ["الفارق عن صندوق مشترك ٠٫٧٠٪","٠٫٤٤ نقطة"]]}],
 "en":[
  {"type":"ul","items":["An authorized participant creates and redeems against a basket of assets.","Creation and redemption hold the price near net asset value.","A deviation is taken up to the cost of arbitrage.","Total cost = expenses + the spread + the effect of any deviation.","Tracking error comes from expenses, cash, rebalancing and lending.","The spread widens with more volatility and less liquidity.","Risks: market, tracking, liquidity, closure, counterparty, concentration.","Uses: core exposure, cash equitization, completion, transition, tactical.","On-screen liquidity is not the liquidity of the assets beneath.","A fund can trade at a large discount in stress.","The creation mechanism limits capital gains distributions.","The wrapper changes access and cost, not the asset's risk."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Value per share","100.00"],
   ["The market price","100.20"],
   ["The premium","0.20%"],
   ["Total cost","0.26%"],
   ["The fund's expected return","7.74%"],
   ["The gap to a 0.70% mutual fund","0.44 points"]]}]})

AR = {
 "title":"الصناديق المتداولة: الآلية والتطبيقات",
 "sub":"المستوى الثاني · بناء المحفظة — الإنشاء والاسترداد والمتعامل المعتمد، وتتبع المؤشر والتكلفة الكلية، وأنواع المخاطرة، واستخدامات المحفظة، بمثال رقمي كامل.",
 "tree":[
  {"t":"الآلية","kids":["المتعامل المعتمد","سلة الأصول","الإنشاء","الاسترداد"]},
  {"t":"السعر","kids":["صافي قيمة الأصول","الفرق السعري","التحكيم","الخصم"]},
  {"t":"التكلفة","kids":["المصاريف","فرق السعر","خطأ التتبع","الاحتفاظ بالنقد"]},
  {"t":"الاستخدام","kids":["تعرض أساسي","تعديل نقد","إكمال","تكتيك"]}],
 "mcq":[
  {"q":"المتعامل المعتمد:","opts":["ينشئ ويسترد مقابل سلة أصول","يحدد سعر الإغلاق","يدير المحفظة","يضمن العائد"],"a":0,"why":"وظيفته الأساسية."},
  {"q":"آلية الإنشاء والاسترداد تؤدي إلى:","opts":["قرب السعر من صافي قيمة الأصول","ارتفاع المصاريف","إلغاء التداول","ثبات العائد"],"a":0,"why":"التحكيم يعيد السعر."},
  {"q":"قيمة السهم ١٠٠ والسعر ١٠٠٫٢٠:","opts":["علاوة ٠٫٢٠٪","خصم ٠٫٢٠٪","تساوٍ","علاوة ٢٪"],"a":0,"why":"(١٠٠٫٢٠−١٠٠)÷١٠٠."},
  {"q":"التكلفة الكلية للملكية تشمل:","opts":["المصاريف وفرق السعر وأثر الانحراف","المصاريف فقط","فرق السعر فقط","العمولة فقط"],"a":0,"why":"ثلاثة مكونات."},
  {"q":"خطأ التتبع يقيس:","opts":["انحراف الفرق عن متوسطه","حجم المصاريف","سيولة الصندوق","عدد الأسهم"],"a":0,"why":"تقلب الفرق."},
  {"q":"فرق السعر يتسع عند:","opts":["تقلب أعلى وسيولة أقل","تقلب أقل","تداول أكثف","مصاريف أقل"],"a":0,"why":"مخاطرة تنفيذ أعلى."},
  {"q":"مخاطرة الإغلاق تعني:","opts":["تعطل الإنشاء فيتسع الفرق","إغلاق البورصة","إغلاق الصندوق نهائيًا","توقف التوزيعات"],"a":0,"why":"آلية التحكيم تتعطل."},
  {"q":"استخدام «تعديل النقد» يعني:","opts":["تحويل نقد إلى تعرض مؤقت","بيع المحفظة","زيادة النقد","تحويل الصندوق"],"a":0,"why":"تعرض سريع."},
  {"q":"سيولة الصندوق في الشاشة:","opts":["لا تساوي سيولة الأصول تحته","تساويها دائمًا","أعلى دائمًا","لا معنى لها"],"a":0,"why":"في الضغط يظهر الفرق."},
  {"q":"عائد مؤشر ٨٪ وتكلفة كلية ٠٫٢٦٪:","opts":["٧٫٧٤٪","٨٫٢٦٪","٧٫٢٦٪","٨٪"],"a":0,"why":"الطرح."},
  {"q":"الصندوق المتداول مقارنة بالمشترك في الكفاءة الضريبية:","opts":["أعلى نسبيًا بسبب الإنشاء","أقل","متساوٍ","لا علاقة"],"a":0,"why":"الاسترداد العيني."},
  {"q":"في أوقات الضغط قد يتداول الصندوق:","opts":["بخصم كبير عن القيمة","بعلاوة كبيرة دائمًا","بالقيمة تمامًا","بلا سعر"],"a":0,"why":"خصم السيولة."}]}

EN = {
 "title":"Exchange-traded funds: mechanics and applications",
 "sub":"Level II · Portfolio construction — creation and redemption and the authorized participant, tracking and total cost, the types of risk, and portfolio uses, with a full worked example.",
 "tree":[
  {"t":"Mechanics","kids":["The authorized participant","The basket","Creation","Redemption"]},
  {"t":"Price","kids":["Net asset value","The spread","Arbitrage","The discount"]},
  {"t":"Cost","kids":["Expenses","The spread","Tracking error","Cash drag"]},
  {"t":"Uses","kids":["Core exposure","Cash equitization","Completion","Tactical"]}],
 "mcq":[
  {"q":"An authorized participant:","opts":["Creates and redeems against a basket","Sets the closing price","Manages the portfolio","Guarantees the return"],"a":0,"why":"Its core function."},
  {"q":"Creation and redemption lead to:","opts":["A price close to net asset value","Higher expenses","No trading","A fixed return"],"a":0,"why":"Arbitrage pulls the price back."},
  {"q":"A share value of 100 and a price of 100.20:","opts":["A 0.20% premium","A 0.20% discount","Parity","A 2% premium"],"a":0,"why":"(100.20 - 100) / 100."},
  {"q":"The total cost of ownership includes:","opts":["Expenses, the spread and the deviation effect","Expenses only","The spread only","Commission only"],"a":0,"why":"Three components."},
  {"q":"Tracking error measures:","opts":["The dispersion of the difference around its mean","The size of expenses","Fund liquidity","The number of holdings"],"a":0,"why":"The volatility of the difference."},
  {"q":"The spread widens with:","opts":["More volatility and less liquidity","Less volatility","Heavier trading","Lower expenses"],"a":0,"why":"Higher execution risk."},
  {"q":"Closure risk means:","opts":["Creation breaks down and the gap widens","The exchange closes","The fund shuts down","Distributions stop"],"a":0,"why":"The arbitrage mechanism fails."},
  {"q":"Cash equitization means:","opts":["Turning cash into temporary exposure","Selling the portfolio","Raising cash","Converting the fund"],"a":0,"why":"Quick exposure."},
  {"q":"On-screen fund liquidity:","opts":["Is not the liquidity of the assets beneath","Always equals it","Is always higher","Means nothing"],"a":0,"why":"Stress reveals the gap."},
  {"q":"An index return of 8% and a 0.26% total cost:","opts":["7.74%","8.26%","7.26%","8%"],"a":0,"why":"The subtraction."},
  {"q":"An ETF against a mutual fund on tax efficiency:","opts":["Relatively higher through creation","Lower","Equal","Unrelated"],"a":0,"why":"In-kind redemption."},
  {"q":"In stress an ETF may trade:","opts":["At a large discount to value","At a large premium always","Exactly at value","With no price"],"a":0,"why":"A liquidity discount."}]}

out = {
 "slug":"cf2-39",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["الإنشاء والاسترداد","Creation"],["التتبع والتكاليف","Tracking"],["المخاطر والاستخدام","Risks"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-39.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
