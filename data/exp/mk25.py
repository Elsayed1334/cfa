# -*- coding: utf-8 -*-
import json, os

S = []

# 1 — the idea
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"تقييم الشركة الخاصة يبدأ من فرق واحد كبير: لا يوجد سعر سوق. لا يوجد سهم يُتداول فيُعطي القيمة، ولا إفصاح دوري بالمستوى نفسه، ولا سيولة تسمح للمالك بالخروج في أي يوم. فالقيمة تُبنى من الأرباح والتدفقات والأصول، ثم تُعدَّل لتكلفة السيولة وتكلفة فقدان الرقابة."},
  {"type":"p","t":"ولذلك يُسأل أولًا: ما الغرض من التقييم وما مستوى القيمة المطلوب؟ الغرض يحدد المعيار: صفقة بيع كامل، أو حصة أقلية، أو إقرار ضريبي، أو نزاع قضائي، أو منح أسهم للموظفين، أو إعداد قوائم وفق معيار محاسبي. ومستوى القيمة يحدد ما إذا كانت القيمة قيمة سيطرة أم قيمة حصة أقلية، وهو ما يقرر أي علاوة أو خصم يُطبَّق في النهاية."},
  {"type":"table","title":"الفرق بين الشركة العامة والخاصة","head":["الوجه","الشركة العامة","الشركة الخاصة"],"rows":[
   ["سعر السوق","متاح يوميًا","غير موجود، يُقدَّر"],
   ["الإفصاح","دوري ومراجَع","محدود وبحسب الطلب"],
   ["السيولة","عالية","منخفضة جدًا"],
   ["الملكية","مشتتة","مركزة، وغالبًا عائلية"],
   ["الإدارة","منفصلة عن الملكية","المالك هو المدير في الأغلب"],
   ["الغرض من التقييم","استثمار ومقارنة","صفقة أو ضريبة أو نزاع أو منح"]]},
  {"type":"note","t":"القاعدة: الفروق لا تُعالَج بالكلام بل بتعديلات ملموسة — تسوية للأرباح، وعلاوة مخاطر في معدل الخصم، وخصم سيولة وخصم رقابة في القيمة النهائية."}],
 "en":[
  {"type":"p","t":"Private company valuation starts from one large difference: there is no market price. No traded share sets the value, no periodic disclosure at the same depth, and no liquidity that lets an owner exit any day. Value is built from earnings, cash flows and assets, then adjusted for the cost of illiquidity and the cost of lost control."},
  {"type":"p","t":"So the first questions are the purpose and the level of value. The purpose sets the standard: a sale of the whole company, a minority stake, a tax filing, litigation, an employee share grant, or statements under an accounting standard. The level of value decides whether the answer is a controlling value or a minority value, which in turn decides the premium or discount applied at the end."},
  {"type":"table","title":"Public against private","head":["Face","Public company","Private company"],"rows":[
   ["Market price","Available daily","None; must be estimated"],
   ["Disclosure","Periodic and audited","Limited, on request"],
   ["Liquidity","High","Very low"],
   ["Ownership","Dispersed","Concentrated, often family"],
   ["Management","Separate from owners","The owner usually manages"],
   ["Purpose of valuation","Investment and comparison","Deal, tax, dispute, grant"]]},
  {"type":"note","t":"The rule: the differences are handled with concrete adjustments, not prose — normalized earnings, a risk premium in the discount rate, and marketability and control discounts in the final value."}]})

# 2 — normalized earnings
S.append({
 "h_ar":"تسوية الأرباح","h_en":"Normalized earnings",
 "ar":[
  {"type":"p","t":"أهم خطوة في التقييم ليست المعادلة بل الرقم الذي تدخله فيها. أرباح الشركة الخاصة تُشوَّه بأمور لا تتكرر وبعلاقات لا تخضع لشروط السوق. فالتسوية تجعل الربح يعبّر عن الطاقة التشغيلية المستدامة كما لو كانت الشركة تُدار بمنطق تجاري بحت."},
  {"type":"table","title":"التعديلات المعتادة","head":["البند","المشكلة","التعديل"],"rows":[
   ["تعويض المالك","أعلى أو أقل من أجر السوق لدوره","يُعاد إلى أجر السوق: خصم الزائد أو إضافة الناقص"],
   ["مصاريف شخصية داخل الشركة","سيارات وسفر ومصروفات منزلية","تُضاف إلى الربح"],
   ["بنود غير متكررة","تقاضٍ، خسارة حريق، إعادة هيكلة","تُستبعد من الربح"],
   ["دخل وأصول غير تشغيلية","إيجار عقار لا يدخل النشاط","تُستبعد من الربح وتُقيَّم منفصلة"],
   ["معاملات مع أطراف ذات علاقة","إيجار أو توريد بغير شروط السوق","تُعاد إلى شروط السوق"],
   ["الضرائب","شركة شفافة ضريبيًا أو إعفاء مؤقت","تُعاد إلى أساس ضريبي قابل للمقارنة"]]},
  {"type":"calc","title":"مثال على التسوية","lines":[["صافي الربح المعلن","٩٠٠"],["تعويض المالك ٣٠٠ وأجر السوق ١٨٠ ← خصم ١٢٠","٧٨٠"],["إضافة تقاضٍ غير متكرر ٦٠","٨٤٠"],["إضافة مصاريف شخصية ٢٥","٨٦٥"],["استبعاد إيجار غير تشغيلي ٤٠","٨٢٥"],["الأرباح المسوّاة","٨٢٥"]]},
  {"type":"note","t":"قاعدة عملية: كل تعديل يحتاج سندًا. لا تُسوَّى الأرباح بالحدس، بل بعقد أجر، أو فاتورة، أو مقارنة بأجر السوق، أو بنود القوائم نفسها، ويُوثَّق كل تعديل في ملف التقييم."}],
 "en":[
  {"type":"p","t":"The most important step in the valuation is not the formula but the number fed into it. A private company's earnings are distorted by items that will not recur and by relationships that do not follow market terms. Normalizing makes profit express sustainable operating capacity as if the business were run on purely commercial terms."},
  {"type":"table","title":"The usual adjustments","head":["Item","The problem","The adjustment"],"rows":[
   ["Owner compensation","Above or below the market rate for the role","Reset to market: remove the excess or add the shortfall"],
   ["Personal expenses inside the company","Cars, travel, household costs","Add back to profit"],
   ["Non-recurring items","Litigation, fire loss, restructuring","Remove from profit"],
   ["Non-operating income and assets","Rent from a property outside the business","Remove from profit and value separately"],
   ["Related-party transactions","Rent or supply off market terms","Reset to market terms"],
   ["Tax","A pass-through entity or a temporary exemption","Reset to a comparable tax basis"]]},
  {"type":"calc","title":"A normalization","lines":[["Reported net income","900"],["Owner pay 300 against a market rate of 180, so remove 120","780"],["Add back non-recurring litigation of 60","840"],["Add back personal expenses of 25","865"],["Remove non-operating rent of 40","825"],["Normalized earnings","825"]]},
  {"type":"note","t":"A working rule: every adjustment needs support. Earnings are not normalized on judgment alone but on a pay contract, an invoice, a market salary benchmark, or the statements themselves, and each adjustment is documented in the valuation file."}]})

# 3 — the discount rate
S.append({
 "h_ar":"معدل الخصم","h_en":"The discount rate",
 "ar":[
  {"type":"p","t":"معدل الخصم في الشركة الخاصة يحمل مخاطر لا يراها نموذج السوق: تركّز الثروة عند المالك، واعتماد على شخص واحد، وإدارة رقيقة، وعملاء قلائل، وصغر الحجم، وغياب السيولة. وهذه المخاطر تُضاف صراحةً إلى معدل الخصم بدل أن تُترك ضمن بيتا لا يعبّر عنها."},
  {"type":"table","title":"النماذج الثلاثة","head":["النموذج","المكوّنات","متى يُستخدم"],"rows":[
   ["CAPM","عائد خالٍ من المخاطر + بيتا × علاوة مخاطر السوق","حين تكون الشركة قريبة من نظير عام وتُقبل بيتا السوق"],
   ["CAPM الموسَّع","CAPM + علاوة حجم + علاوة مخاطر خاصة بالشركة","الأكثر شيوعًا للشركات الخاصة"],
   ["البناء التراكمي","عائد خالٍ من المخاطر + علاوة مخاطر السوق + علاوة حجم + علاوة قطاع + علاوة خاصة بالشركة","حين لا توجد بيتا موثوقة أو حين يكون المالك غير متنوّع"]]},
  {"type":"p","t":"والفرق الجوهري: البناء التراكمي لا يستخدم بيتا لأنه يفترض مستثمرًا غير متنوّع يحمل المخاطرة كاملة، ولهذا تكون علاواته أعلى. والـCAPM الموسَّع يبقى مرتبطًا بالسوق عبر بيتا لكنه يعوّض ما لا يلتقطه السوق للشركات الصغيرة والمغلقة."},
  {"type":"calc","title":"بناء معدل الخصم","lines":[["عائد خالٍ من المخاطر","٤٪"],["علاوة مخاطر السوق","٥٪"],["علاوة حجم","٣٪"],["علاوة خاصة بالشركة (اعتماد على عميل كبير)","٢٪"],["معدل الخصم","١٤٪"]]},
  {"type":"note","t":"احذر العد المزدوج: إن عالجت تركّز العملاء بعلاوة في المعدل فلا تعالجه مرة أخرى بخصم في القيمة. المخاطرة تُحتسب مرة واحدة في مكان واحد ويُفصح عن مكانها."}],
 "en":[
  {"type":"p","t":"The discount rate for a private company carries risks the market model does not see: concentrated owner wealth, dependence on one person, thin management, few customers, small size, and no liquidity. Those risks are added explicitly to the rate instead of being left inside a beta that does not express them."},
  {"type":"table","title":"The three models","head":["Model","Components","When it is used"],"rows":[
   ["CAPM","Risk-free rate + beta x equity risk premium","Where the company is close to a public peer and a market beta is credible"],
   ["Expanded CAPM","CAPM + size premium + company-specific premium","The most common approach for private companies"],
   ["Build-up","Risk-free rate + equity risk premium + size premium + industry premium + company-specific premium","Where no reliable beta exists or the owner is undiversified"]]},
  {"type":"p","t":"The core difference: build-up drops beta because it assumes an undiversified investor bearing the whole risk, which is why its premia run higher. The expanded CAPM stays linked to the market through beta while compensating for what the market does not capture in small, closely held companies."},
  {"type":"calc","title":"Building the rate","lines":[["Risk-free rate","4%"],["Equity risk premium","5%"],["Size premium","3%"],["Company-specific premium, one large customer","2%"],["Discount rate","14%"]]},
  {"type":"note","t":"Beware double counting: if customer concentration is handled as a premium in the rate, do not handle it again as a discount in the value. A risk is charged once, in one place, and the choice is disclosed."}]})

# 4 — full example
S.append({
 "h_ar":"مثال كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"شركة خاصة بألف سهم. صافي الربح المعلن ٩٠٠، والأرباح المسوّاة ٨٢٥ كما في القسم السابق. معدل الخصم ١٤٪، والنمو المستدام ٣٪، ومضاعف الربح لنظير عام ١٠، وعلاوة السيطرة ٢٥٪."},
  {"type":"calc","title":"أسلوب الدخل","lines":[["الرسملة: ٨٢٥ × ١٫٠٣ ÷ (٠٫١٤ − ٠٫٠٣)","٧٬٧٢٥"],["القيمة للسهم على ١٬٠٠٠ سهم","٧٫٧٢٥"],["الأساس: قيمة سيطرة، لأن الأرباح سُوّيت بافتراض السيطرة","—"]]},
  {"type":"calc","title":"أسلوب السوق","lines":[["١٠ × ٨٢٥","٨٬٢٥٠"],["الأساس: حصة أقلية قابلة للتداول","—"],["+ علاوة سيطرة ٢٥٪ ← ٨٬٢٥٠ × ١٫٢٥","١٠٬٣١٢٫٥"],["لمقارنته بأسلوب الدخل يجب أن يكون على أساس السيطرة نفسه","—"]]},
  {"type":"calc","title":"الترجيح","lines":[["٦٠٪ × ٧٬٧٢٥","٤٬٦٣٥"],["٤٠٪ × ١٠٬٣١٢٫٥","٤٬١٢٥"],["القيمة المرجحة","٨٬٧٦٠"],["للسهم","٨٫٧٦"]]},
  {"type":"calc","title":"حصة أقلية ٣٠٪","lines":[["٣٠٪ × ٨٬٧٦٠","٢٬٦٢٨"],["خصم رقابة ١٥٪ ← ٢٬٦٢٨ × ٠٫٨٥","٢٬٢٣٣٫٨"],["خصم سيولة ٢٠٪ ← ٢٬٢٣٣٫٨ × ٠٫٨","١٬٧٨٧"],["أو مباشرة: الخصم المدمج = ١ − (٠٫٨٥ × ٠٫٨) = ٣٢٪","٢٬٦٢٨ × ٠٫٦٨ = ١٬٧٨٧"]]},
  {"type":"note","t":"لاحظ الترتيب: تسوية الأرباح، ثم معدل الخصم، ثم الرسملة، ثم الترجيح مع النظير على الأساس نفسه، ثم الخصومات لحصة الأقلية. أي خطوة في غير موضعها تعطي رقمًا مختلفًا."}],
 "en":[
  {"type":"p","t":"A private company with 1,000 shares. Reported net income 900 and normalized earnings 825, as in the previous section. A discount rate of 14%, sustainable growth of 3%, a public peer profit multiple of 10, and a control premium of 25%."},
  {"type":"calc","title":"Income approach","lines":[["Capitalization: 825 x 1.03 / (0.14 - 0.03)","7,725"],["Value per share across 1,000 shares","7.725"],["Basis: a controlling value, since earnings were normalized on a control premise","-"]]},
  {"type":"calc","title":"Market approach","lines":[["10 x 825","8,250"],["Basis: a marketable minority interest","-"],["Add a 25% control premium, so 8,250 x 1.25","10,312.5"],["Comparing it with the income result requires the same control basis","-"]]},
  {"type":"calc","title":"Weighting","lines":[["60% x 7,725","4,635"],["40% x 10,312.5","4,125"],["Weighted value","8,760"],["Per share","8.76"]]},
  {"type":"calc","title":"A 30% minority stake","lines":[["30% x 8,760","2,628"],["Control discount of 15%, so 2,628 x 0.85","2,233.8"],["Marketability discount of 20%, so 2,233.8 x 0.8","1,787"],["Combined discount, 1 - (0.85 x 0.8) = 32%","2,628 x 0.68 = 1,787"]]},
  {"type":"note","t":"Note the order: normalize earnings, set the discount rate, capitalize, weight against the peer on the same basis, then apply the discounts for a minority stake. Any step out of place gives a different number."}]})

# 5 — discounts and premiums
S.append({
 "h_ar":"الخصومات والعلاوات","h_en":"Discounts and premiums",
 "ar":[
  {"type":"p","t":"خصم السيولة (DLOM) يعوّض صعوبة بيع الحصة، وخصم الرقابة (DLOC) يعوّض غياب القدرة على توجيه الشركة. وهما ليسا عقوبة على الشركة بل تعديل لمستوى القيمة الذي يقيسه المستثمر."},
  {"type":"calc","title":"العلاقات","lines":[["قيمة السيطرة = قيمة الأقلية + علاوة السيطرة","—"],["قيمة الأقلية = قيمة السيطرة × (١ − خصم الرقابة)","—"],["الخصم المدمج = ١ − (١ − DLOC) × (١ − DLOM)","—"],["العلاوة والخصم ليسا معكوسين: علاوة ٢٥٪ تقابل خصمًا ٢٠٪","١ ÷ ١٫٢٥ = ٠٫٨"]]},
  {"type":"p","t":"والترتيب مهم: خصم الرقابة يُطبَّق أولًا على قيمة السيطرة، ثم خصم السيولة على الناتج. أما عكس الترتيب فيعطي رقمًا مختلفًا لأن كل خصم يُحسب على أساس مختلف."},
  {"type":"table","title":"عند أي مستوى قيمة","head":["الأساس","المصدر المعتاد","ما يُطبَّق للوصول إلى أقلية غير قابلة للتداول"],"rows":[
   ["قيمة سيطرة","أسلوب الدخل بعد التسوية، أو مضاعفات صفقات","خصم رقابة ثم خصم سيولة"],
   ["أقلية قابلة للتداول","مضاعفات شركات عامة","خصم سيولة فقط"],
   ["أقلية غير قابلة للتداول","مضاعفات شركات خاصة أو صفقات حصص صغيرة","لا خصم إضافي"]]},
  {"type":"note","t":"الخصومات ليست أرقامًا ثابتة تُحفظ: تُستند إلى أدلة من صفقات مماثلة أو دراسات قابلة للتحقق، وتُوثَّق أسبابها. ولا يجوز تطبيق خصم سيولة على قيمة سيطرة كاملة بلا مبرر."}],
 "en":[
  {"type":"p","t":"The discount for lack of marketability (DLOM) pays for the difficulty of selling the stake, and the discount for lack of control (DLOC) pays for the absence of power to direct the company. Neither punishes the company; both adjust for the level of value the investor is measuring."},
  {"type":"calc","title":"The relationships","lines":[["Controlling value = minority value + control premium","-"],["Minority value = controlling value x (1 - DLOC)","-"],["Combined discount = 1 - (1 - DLOC) x (1 - DLOM)","-"],["A premium and a discount are not mirror images: a 25% premium equals a 20% discount","1 / 1.25 = 0.8"]]},
  {"type":"p","t":"Order matters: the control discount applies first to the controlling value, then the marketability discount to the result. Reversing them gives a different number because each discount is then computed on a different base."},
  {"type":"table","title":"Which level of value","head":["Basis","Usual source","What is applied to reach an illiquid minority"],"rows":[
   ["Controlling value","Income approach after normalization, or transaction multiples","A control discount, then a marketability discount"],
   ["Marketable minority","Public company multiples","A marketability discount only"],
   ["Illiquid minority","Private company or small-stake transaction multiples","No further discount"]]},
  {"type":"note","t":"These discounts are not fixed numbers to memorize: they rest on evidence from comparable transactions or verifiable studies, with reasons documented. A marketability discount on a full controlling value is not defensible without a specific justification."}]})

# 6 — the three approaches
S.append({
 "h_ar":"الطرق الثلاث","h_en":"The three approaches",
 "ar":[
  {"type":"table","title":"المقارنة","head":["الطريقة","الأساس","متى تُرجَّح"],"rows":[
   ["الدخل","خصم التدفقات أو رسملة الأرباح المسوّاة","شركة تشغيلية بأرباح مستقرة أو قابلة للتنبؤ"],
   ["السوق","مضاعفات شركات عامة أو صفقات أو صفقات سابقة","وجود نظير قريب وبيانات صفقات كافية"],
   ["الأصول","صافي الأصول المعدَّل أو قيمة التصفية","شركة قابضة، أو موارد، أو خسائر متكررة، أو تصفية"]]},
  {"type":"calc","title":"الأصول المعدَّلة","lines":[["القيمة الدفترية","٤٬٢٠٠"],["+ زيادة قيمة أرض لم تُسجَّل","٩٠٠"],["− شطب مخزون راكد","١٥٠"],["صافي الأصول المعدَّل","٤٬٩٥٠"]]},
  {"type":"p","t":"والطريقة بالأصول تعطي أرضية لا سقفًا في الشركات التشغيلية، لأنها تتجاهل القدرة على توليد أرباح من الأصول نفسها. أما في الشركة القابضة أو التي لا تحقق أرباحًا تشغيلية فهي الطريقة الأولى لا الأخيرة."},
  {"type":"ul","items":["أسلوب الدخل يعتمد على التسوية، فضعف التسوية يفسد التقييم كله.","أسلوب السوق يعتمد على قابلية المقارنة، فالنظير الأكبر أو الأسرع نموًا يضخّم القيمة.","أسلوب الأصول يعتمد على قيم السوق للأصول، لا على الدفاتر.","الترجيح بين الطرق قرار يُبرَّر، لا متوسط أعمى.","كل تقرير تقييم يذكر الغرض ومستوى القيمة وتاريخ التقييم."]},
  {"type":"note","t":"لا يوجد تقييم واحد صحيح لشركة خاصة: يوجد تقييم مناسب لغرض ومستوى قيمة محددين. ولذلك يُقرأ التقرير بسؤاله الأول: لأي غرض صُنع؟"}],
 "en":[
  {"type":"table","title":"The comparison","head":["Approach","Basis","When it leads"],"rows":[
   ["Income","Discounted cash flows or capitalized normalized earnings","An operating company with stable or forecastable earnings"],
   ["Market","Public company multiples, transaction multiples, or prior transactions","A close peer exists and transaction data is sufficient"],
   ["Asset","Adjusted net assets or liquidation value","A holding company, a resource company, recurring losses, or a liquidation"]]},
  {"type":"calc","title":"Adjusted assets","lines":[["Book value","4,200"],["Add unrecognized land appreciation","900"],["Less a write-down of slow inventory","150"],["Adjusted net assets","4,950"]]},
  {"type":"p","t":"The asset approach gives a floor, not a ceiling, for an operating company, because it ignores the ability to generate earnings from those assets. For a holding company or one with no operating profit it is the first approach, not the last."},
  {"type":"ul","items":["The income approach rests on normalization, so weak normalization ruins the whole valuation.","The market approach rests on comparability, so a larger or faster-growing peer inflates the value.","The asset approach rests on market values of assets, not on the books.","Weighting across approaches is a justified decision, not a blind average.","Every valuation report states its purpose, level of value and valuation date."]},
  {"type":"note","t":"There is no single correct valuation of a private company: there is a valuation suited to a stated purpose and level of value. So a report is read through its first question, which purpose was it built for?"}]})

# 7 — memory points
S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["لا سعر سوق، فالقيمة تُقدَّر: تسوية، ثم معدل خصم، ثم خصومات.","تسوية الأرباح تشمل تعويض المالك والمصاريف الشخصية والبنود غير المتكررة والدخل غير التشغيلي.","CAPM الموسَّع = CAPM + علاوة حجم + علاوة خاصة بالشركة.","البناء التراكمي بلا بيتا لأنه يفترض مستثمرًا غير متنوّع.","قيمة السيطرة = قيمة الأقلية + علاوة السيطرة.","الخصم المدمج = ١ − (١ − DLOC)(١ − DLOM).","علاوة ٢٥٪ تقابل خصم ٢٠٪، لا ٢٥٪.","مضاعفات الشركات العامة أساس أقلية قابل للتداول، ومضاعفات الصفقات أساس سيطرة.","الأصول المعدَّلة أرضية في الشركات التشغيلية وأساس أول في الشركات القابضة.","الغرض ومستوى القيمة يُعلنان قبل أي رقم."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["صافي الربح المعلن","٩٠٠"],
   ["الأرباح المسوّاة","٨٢٥"],
   ["معدل الخصم","١٤٪"],
   ["قيمة أسلوب الدخل","٧٬٧٢٥"],
   ["قيمة أسلوب السوق بعد علاوة السيطرة","١٠٬٣١٢٫٥"],
   ["القيمة المرجحة","٨٬٧٦٠"],
   ["حصة ٣٠٪ بعد الخصمين","١٬٧٨٧"]]}],
 "en":[
  {"type":"ul","items":["No market price, so value is estimated: normalize, set a rate, apply discounts.","Normalization covers owner pay, personal expenses, non-recurring items and non-operating income.","Expanded CAPM = CAPM + size premium + company-specific premium.","Build-up drops beta because it assumes an undiversified investor.","Controlling value = minority value + control premium.","Combined discount = 1 - (1 - DLOC)(1 - DLOM).","A 25% premium equals a 20% discount, not a 25% discount.","Public company multiples are a marketable minority basis; transaction multiples are a control basis.","Adjusted assets are a floor for an operating company and the lead approach for a holding company.","Purpose and level of value are stated before any number."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Reported net income","900"],
   ["Normalized earnings","825"],
   ["Discount rate","14%"],
   ["Income approach value","7,725"],
   ["Market approach after the control premium","10,312.5"],
   ["Weighted value","8,760"],
   ["A 30% stake after both discounts","1,787"]]}]})

AR = {
 "title":"تقييم الشركات الخاصة",
 "sub":"المستوى الثاني · تقييم الأسهم — الفرق عن الشركات العامة، وتسوية الأرباح، ونماذج معدل الخصم، وخصومات الرقابة والسيولة، والطرق الثلاث مع مثال رقمي كامل.",
 "tree":[
  {"t":"الفروق والغرض","kids":["لا سعر سوق","الإفصاح والسيولة","مستوى القيمة","معيار التقييم"]},
  {"t":"تسوية الأرباح","kids":["تعويض المالك","مصاريف شخصية","بنود غير متكررة","دخل غير تشغيلي","أطراف ذات علاقة"]},
  {"t":"معدل الخصم","kids":["CAPM","CAPM موسَّع","البناء التراكمي","تجنب العد المزدوج"]},
  {"t":"الخصومات","kids":["DLOC","DLOM","الخصم المدمج","الترتيب"]},
  {"t":"الطرق","kids":["الدخل","السوق","الأصول","الترجيح"]}],
 "mcq":[
  {"q":"أهم فرق يؤثر في التقييم بين الشركة العامة والخاصة:","opts":["حجم المبيعات","غياب سعر السوق والسيولة","عدد الموظفين","العملة"],"a":1,"why":"لا سعر سوق ولا سيولة، فالقيمة تُقدَّر وتُعدَّل."},
  {"q":"تعويض المالك ٣٠٠ وأجر السوق ١٨٠. التعديل على الربح:","opts":["إضافة ١٢٠","خصم ١٢٠","لا تعديل","خصم ٣٠٠"],"a":1,"why":"الزائد عن أجر السوق يُستبعد."},
  {"q":"صافي الربح ٩٠٠، خصم ١٢٠، إضافة ٦٠ و٢٥، استبعاد ٤٠. الأرباح المسوّاة:","opts":["٩٠٠","٨٦٥","٨٢٥","٨٤٠"],"a":2,"why":"٩٠٠ − ١٢٠ + ٦٠ + ٢٥ − ٤٠ = ٨٢٥."},
  {"q":"CAPM الموسَّع =","opts":["CAPM + علاوة حجم + علاوة خاصة بالشركة","CAPM بلا بيتا","عائد خالٍ من المخاطر فقط","CAPM + علاوة قطاع فقط"],"a":0,"why":"يضيف الحجم والخاص بالشركة."},
  {"q":"البناء التراكمي لا يستخدم بيتا لأن:","opts":["البيتا غير متاحة دائمًا فقط","يفترض مستثمرًا غير متنوّع","البيتا تساوي واحدًا","الشركة صغيرة"],"a":1,"why":"المالك غير المتنوع يحمل المخاطرة كاملة."},
  {"q":"أرباح مسوّاة ٨٢٥ وr ١٤٪ وg ٣٪. قيمة الرسملة:","opts":["٥٬٨٩٣","٧٬٥٠٠","٧٬٧٢٥","٨٬٢٥٠"],"a":2,"why":"٨٢٥ × ١٫٠٣ ÷ ٠٫١١ = ٧٬٧٢٥."},
  {"q":"مضاعف ١٠ × ٨٢٥ ثم علاوة سيطرة ٢٥٪:","opts":["٨٬٢٥٠","١٠٬٣١٢٫٥","٩٬٩٠٠","٨٬٦٦٢"],"a":1,"why":"٨٬٢٥٠ × ١٫٢٥."},
  {"q":"DLOC ١٥٪ وDLOM ٢٠٪. الخصم المدمج:","opts":["٣٥٪","٣٢٪","٣٠٪","٢٨٪"],"a":1,"why":"١ − (٠٫٨٥ × ٠٫٨) = ٣٢٪."},
  {"q":"علاوة سيطرة ٢٥٪ تقابل خصم رقابة:","opts":["٢٥٪","٢٠٪","٣٣٪","١٥٪"],"a":1,"why":"١ ÷ ١٫٢٥ = ٠٫٨ أي خصم ٢٠٪."},
  {"q":"الأصول المعدَّلة في شركة تشغيلية مربحة:","opts":["سقف للقيمة","أرضية للقيمة","القيمة النهائية","لا تُستخدم"],"a":1,"why":"تتجاهل توليد الأرباح، فتعطي حدًا أدنى."},
  {"q":"مضاعفات الصفقات تُعطي أساس:","opts":["أقلية قابلة للتداول","سيطرة","تصفية","قيمة دفترية"],"a":1,"why":"الصفقة تشمل علاوة سيطرة."},
  {"q":"معالجة تركّز العملاء بعلاوة في المعدل ثم بخصم في القيمة:","opts":["صحيحة","عد مزدوج للمخاطرة","مطلوبة دائمًا","لا أثر لها"],"a":1,"why":"المخاطرة تُحتسب مرة واحدة."}]}

EN = {
 "title":"Private company valuation",
 "sub":"Level II · Equity valuation — how private companies differ, normalized earnings, discount rate models, control and marketability discounts, and the three approaches with a full worked example.",
 "tree":[
  {"t":"Differences and purpose","kids":["No market price","Disclosure and liquidity","Level of value","Standard of value"]},
  {"t":"Normalized earnings","kids":["Owner compensation","Personal expenses","Non-recurring items","Non-operating income","Related parties"]},
  {"t":"The discount rate","kids":["CAPM","Expanded CAPM","Build-up","Avoiding double counting"]},
  {"t":"Discounts","kids":["DLOC","DLOM","Combined discount","Order"]},
  {"t":"Approaches","kids":["Income","Market","Asset","Weighting"]}],
 "mcq":[
  {"q":"The difference that most shapes a private valuation:","opts":["Sales volume","No market price and no liquidity","Headcount","Currency"],"a":1,"why":"Value is estimated and then discounted."},
  {"q":"Owner pay 300 against a market rate of 180. The earnings adjustment is:","opts":["Add 120","Remove 120","No adjustment","Remove 300"],"a":1,"why":"The excess over market is removed."},
  {"q":"Net income 900, remove 120, add 60 and 25, remove 40. Normalized earnings:","opts":["900","865","825","840"],"a":2,"why":"900 - 120 + 60 + 25 - 40 = 825."},
  {"q":"Expanded CAPM equals:","opts":["CAPM + size premium + company-specific premium","CAPM without beta","The risk-free rate alone","CAPM + an industry premium only"],"a":0,"why":"It adds size and company-specific risk."},
  {"q":"Build-up drops beta because:","opts":["Beta is only sometimes unavailable","It assumes an undiversified investor","Beta equals one","The company is small"],"a":1,"why":"An undiversified owner bears the whole risk."},
  {"q":"Normalized earnings 825, r 14%, g 3%. The capitalized value:","opts":["5,893","7,500","7,725","8,250"],"a":2,"why":"825 x 1.03 / 0.11 = 7,725."},
  {"q":"A multiple of 10 on 825 plus a 25% control premium:","opts":["8,250","10,312.5","9,900","8,662"],"a":1,"why":"8,250 x 1.25."},
  {"q":"DLOC 15% and DLOM 20%. The combined discount:","opts":["35%","32%","30%","28%"],"a":1,"why":"1 - (0.85 x 0.8) = 32%."},
  {"q":"A 25% control premium equals a control discount of:","opts":["25%","20%","33%","15%"],"a":1,"why":"1 / 1.25 = 0.8, a 20% discount."},
  {"q":"Adjusted assets for a profitable operating company are:","opts":["A ceiling","A floor","The final value","Not used"],"a":1,"why":"They ignore earnings power, so they set a minimum."},
  {"q":"Transaction multiples give a basis of:","opts":["A marketable minority","Control","Liquidation","Book value"],"a":1,"why":"The transaction carries a control premium."},
  {"q":"Handling customer concentration as a premium in the rate and again as a discount in value is:","opts":["Correct","Double counting the risk","Always required","Without effect"],"a":1,"why":"A risk is charged once."}]}

out = {
 "slug":"cf2-25",
 "crumb_ar":"المستوى الثاني · تقييم الأسهم",
 "crumb_en":"Level II · Equity valuation",
 "chips":[["الفكرة ببساطة","The idea"],["تسوية الأرباح","Normalized earnings"],["معدل الخصم","The discount rate"],["مثال كامل","Full example"],["الخصومات والعلاوات","Discounts"],["الطرق الثلاث","The approaches"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-25.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
