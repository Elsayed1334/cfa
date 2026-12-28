# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"سعر أي التزام آجل يُبنى على فكرة واحدة: من يشتري الأصل اليوم ويموّله بالاقتراض يجب أن يحصل على النتيجة نفسها التي يحصل عليها من يتعاقد اليوم على الشراء الآجل. وإلا صار بإمكانه أن يربح بلا مخاطرة بالشراء في السوق والبيع الآجل، أو العكس."},
  {"type":"p","t":"ولهذا السعر الآجل = تكلفة حمل الأصل: سعر الأصل اليوم + تكلفة التمويل − ما يدره الأصل من دخل. والسند الذي يدفع كوبونًا أرخص آجلًا من سند لا يدفع، والسهم الذي يوزع أرباحًا كذلك. ومن هنا تسمية «نموذج تحكيم الحمل»."},
  {"type":"table","title":"عناصر السعر الآجل","head":["العنصر","الأثر على السعر الآجل","السبب"],"rows":[
   ["سعر الأصل اليوم","الأساس","نقطة الانطلاق"],
   ["تكلفة التمويل","يرفع السعر","الاقتراض لشراء الأصل"],
   ["الدخل (توزيع أو كوبون)","يخفض السعر","المشتري الآجل لا يستلمه"],
   ["تكاليف التخزين","ترفع السعر","في السلع"],
   ["عائد الراحة","يرفع السعر","في السلع أيضًا"]]},
  {"type":"note","t":"القاعدة: القيمة الابتدائية للعقد الآجل صفر، لأن السعر الآجل يُختار بحيث لا يدفع أحد للآخر شيئًا اليوم. وبعد التعاقد تتغير القيمة مع تغيّر السعر الفوري والأسعار."}],
 "en":[
  {"type":"p","t":"The price of any forward commitment is built on one idea: someone who buys the asset today and funds it by borrowing must end up with the same result as someone who contracts today to buy it later. Otherwise they could buy in the market and sell forward for a riskless profit, or the reverse."},
  {"type":"p","t":"So the forward price is the cost of carrying the asset: today's price plus the funding cost minus the income the asset pays. A bond paying a coupon has a lower forward price than one that does not, and a dividend-paying share the same. That is why it is called the carry arbitrage model."},
  {"type":"table","title":"The components","head":["Component","Effect on the forward price","Reason"],"rows":[
   ["Today's price","The base","The starting point"],
   ["Funding cost","Raises it","Borrowing to buy the asset"],
   ["Income, a dividend or coupon","Lowers it","The forward buyer does not receive it"],
   ["Storage cost","Raises it","For commodities"],
   ["Convenience yield","Raises it","For commodities too"]]},
  {"type":"note","t":"The rule: a forward's initial value is zero, because the forward price is chosen so neither side pays the other today. After the contract is struck its value moves with the spot price and with rates."}]})

S.append({
 "h_ar":"الأسهم والسندات","h_en":"Equity and bonds",
 "ar":[
  {"type":"calc","title":"السهم","lines":[
   ["بلا توزيعات: F₀ = S₀ × (١ + r)^T","—"],
   ["بتوزيع مقطوع: F₀ = [S₀ − القيمة الحالية للتوزيع] × (١ + r)^T","—"],
   ["بعائد توزيع مستمر q: F₀ = S₀ × e^((r − q)T)","—"],
   ["قيمة المركز الطويل بعد t: V = [S − القيمة الحالية للدخل] − F₀ ÷ (١ + r)^(T−t)","—"]]},
  {"type":"calc","title":"السند","lines":[
   ["F₀ = [سعر السند − القيمة الحالية للكوبونات] × (١ + r)^T","—"],
   ["القاعدة نفسها: الكوبون دخل يخفض السعر الآجل","—"],
   ["لو كان الكوبون قريبًا فاثره أكبر","لأن قيمته الحالية أعلى"]]},
  {"type":"p","t":"والمنطق واحد في الحالتين: ما يهم هو التدفق الذي سيحصل عليه حائز الأصل خلال مدة العقد. فكل توزيع أو كوبون يُستبعد من الأساس قبل رفعه بفائدة التمويل، لأن المشتري الآجل لا يملك الأصل اليوم فلا يستلمه."},
  {"type":"note","t":"خطأ شائع: خصم التوزيع ثم رفع السعر الكامل بفائدة الفترة نفسها. الصحيح أن يُستبعد الدخل بقيمته الحالية من السعر الفوري أولًا، ثم يُرفع الناتج إلى تاريخ التسليم."}],
 "en":[
  {"type":"calc","title":"Equity","lines":[
   ["Without dividends: F0 = S0 x (1 + r)^T","-"],
   ["With a discrete dividend: F0 = [S0 - the dividend's present value] x (1 + r)^T","-"],
   ["With a continuous yield q: F0 = S0 x e^((r - q)T)","-"],
   ["The long's value after t: V = [S - the present value of income] - F0 / (1 + r)^(T - t)","-"]]},
  {"type":"calc","title":"Bonds","lines":[
   ["F0 = [the bond price - the present value of coupons] x (1 + r)^T","-"],
   ["The same rule: a coupon is income that lowers the forward price","-"],
   ["A near coupon matters more","its present value is higher"]]},
  {"type":"p","t":"The logic is identical in both cases: what matters is the cash flow the asset holder receives during the contract. Every dividend or coupon is removed from the base before it is grown at the funding rate, because the forward buyer does not own the asset today and does not receive it."},
  {"type":"note","t":"A common error: discounting the dividend and then growing the full price over the same period. The right order is to remove the income at its present value from the spot price first, then grow the result to delivery."}]})

S.append({
 "h_ar":"الأسعار والمقايضات والعملة","h_en":"Rates, swaps and currency",
 "ar":[
  {"type":"calc","title":"سعر الفائدة الآجل والمقايضة","lines":[
   ["سعر آجل بين أجلين: [(١ + L_طويل)^T ÷ (١ + L_قصير)^t]^(١ ÷ (T−t)) − ١","—"],
   ["معدل مقايضة التعادل = (١ − آخر معامل خصم) ÷ مجموع معاملات الخصم","—"],
   ["قيمة المقايضة للدافع الثابت = قيمة الذراع العائم − قيمة الذراع الثابت","—"],
   ["بعد إعادة التسعير يصبح العائم قيمته الاسمية","—"]]},
  {"type":"p","t":"معدل المقايضة التعادلي هو المعدل الثابت الذي يجعل قيمة المقايضة صفرًا اليوم. ولهذا يُشتق مباشرة من معاملات الخصم: مجموع معاملات الخصم هو قيمة ذراع ثابت بمعدل ١٪، والفرق (١ − آخر معامل) هو قيمة الذراع العائم، والقسمة تعطي المعدل الذي يوازنهما."},
  {"type":"calc","title":"العملة","lines":[
   ["السعر الآجل = السعر الفوري × (١ + فائدة عملة التسعير)^T ÷ (١ + فائدة العملة الأخرى)^T","—"],
   ["القاعدة: العملة ذات الفائدة الأعلى تُسعَّر آجلًا بخصم","—"],
   ["مقايضة العملات: تُقيَّم الذراعان بمنحنيي الفائدة المختلفين","—"],
   ["مقايضة الأسهم: تُقيَّم بالفرق بين ذراع العائد الكلي وذراع المعدل الثابت","—"]]},
  {"type":"p","t":"وفي كل هذه الأدوات يبقى المبدأ واحدًا: لا قيمة ابتدائية لأي عقد، ثم تتغير القيمة مع تغيّر المدخلات. ومن يفهم هذا يستطيع تقييم أي التزام آجل ولو لم يحفظ معادلته: ما التدفقات؟ وما معدل خصمها؟ وما البديل الذي كان يمكن تنفيذه اليوم؟"},
  {"type":"note","t":"تعدد المنحنيات في المقايضات والعملات ليس تعقيدًا بلا سبب: كل عملة لها منحنى فائدتها، وكل ذراع تُخصم بمنحناها. استخدام منحنى واحد لكل العملات خطأ يظهر أثره في المقايضات الطويلة."}],
 "en":[
  {"type":"calc","title":"Forward rates and swaps","lines":[
   ["A rate between two tenors: [(1 + L_long)^T / (1 + L_short)^t]^(1 / (T - t)) - 1","-"],
   ["The par swap rate = (1 - the last discount factor) / the sum of discount factors","-"],
   ["A swap's value to the fixed payer = the floating leg - the fixed leg","-"],
   ["After a reset the floating leg is worth its notional","-"]]},
  {"type":"p","t":"The par swap rate is the fixed rate that makes a swap worth zero today, which is why it comes straight out of the discount factors: their sum is the value of a fixed leg at a 1% rate, the gap (1 - the last factor) is the floating leg, and dividing one by the other gives the rate that balances them."},
  {"type":"calc","title":"Currency","lines":[
   ["Forward rate = spot x (1 + the pricing currency's rate)^T / (1 + the other currency's rate)^T","-"],
   ["The rule: the higher-yielding currency is priced at a forward discount","-"],
   ["A currency swap values both legs on their own curves","-"],
   ["An equity swap values the total return leg against the fixed leg","-"]]},
  {"type":"p","t":"Across all of these the principle holds: no contract has an initial value, and the value then moves with the inputs. Someone who understands that can value any forward commitment without memorizing its formula: what are the cash flows, what discounts them, and what alternative was available today?"},
  {"type":"note","t":"Multiple curves in swaps and currencies are not complexity for its own sake: each currency has its own rate curve, and each leg is discounted on its own. Using one curve for every currency is an error that shows up in long-dated swaps."}]})

S.append({
 "h_ar":"مثال كامل: سهم وسند","h_en":"A full example: equity and a bond",
 "ar":[
  {"type":"p","t":"سهم سعره ١٠٠، فائدة ٤٪ سنويًا، توزيع ٣ يُدفع بعد ٦ أشهر، وعقد آجل سنة واحدة. وسند سعره ١٠٢، كوبون ٥ بعد ٣ أشهر، وعقد آجل ٦ أشهر."},
  {"type":"calc","title":"السهم","lines":[
   ["القيمة الحالية للتوزيع = ٣ ÷ ١٫٠٤^٠٫٥","٢٫٩٤٢"],
   ["الأساس بعد استبعاد التوزيع = ١٠٠ − ٢٫٩٤٢","٩٧٫٠٥٨"],
   ["السعر الآجل = ٩٧٫٠٥٨ × ١٫٠٤","١٠٠٫٩٤٠"],
   ["قيمة عقد آجل مسعّر عند ١٠٠ = ٩٧٫٠٥٨ − ١٠٠ ÷ ١٫٠٤","٠٫٩٠٤"]]},
  {"type":"calc","title":"السند","lines":[
   ["القيمة الحالية للكوبون = ٥ ÷ ١٫٠٤^٠٫٢٥","٤٫٩٥١"],
   ["الأساس = ١٠٢ − ٤٫٩٥١","٩٧٫٠٤٩"],
   ["السعر الآجل = ٩٧٫٠٤٩ × ١٫٠٤^٠٫٥","٩٨٫٩٧١"]]},
  {"type":"note","t":"تحقق سريع: قيمة العقد المسعّر عند ١٠٠ يجب أن تساوي القيمة الحالية للفرق بين السعر الآجل والسعر المتفق عليه: (١٠٠٫٩٤٠ − ١٠٠) ÷ ١٫٠٤ = ٠٫٩٠٤. الطريقتان تعطيان الرقم نفسه، وهذا هو اختبار صحتك في الحساب."}],
 "en":[
  {"type":"p","t":"A share at 100, a 4% annual rate, a dividend of 3 paid in six months, and a one-year forward. And a bond at 102, a coupon of 5 in three months, and a six-month forward."},
  {"type":"calc","title":"The share","lines":[
   ["The dividend's present value, 3 / 1.04^0.5","2.942"],
   ["The base after removing it, 100 - 2.942","97.058"],
   ["The forward price, 97.058 x 1.04","100.940"],
   ["The value of a forward struck at 100, 97.058 - 100 / 1.04","0.904"]]},
  {"type":"calc","title":"The bond","lines":[
   ["The coupon's present value, 5 / 1.04^0.25","4.951"],
   ["The base, 102 - 4.951","97.049"],
   ["The forward price, 97.049 x 1.04^0.5","98.971"]]},
  {"type":"note","t":"A quick check: the value of the contract struck at 100 must equal the present value of the gap between the forward price and the agreed price, so (100.940 - 100) / 1.04 = 0.904. Both routes give the same number, which is the test that the arithmetic is sound."}]})

S.append({
 "h_ar":"مثال كامل: مقايضة وعملة","h_en":"A full example: a swap and a currency",
 "ar":[
  {"type":"p","t":"منحنى الفوري: سنة ٤٪، سنتان ٥٪. معامل خصم سنة ٠٫٩٦١٥٤، ومعامل خصم سنتين ٠٫٩٠٧٠٣. وسعر صرف ١٫١٠ دولار لليورو، وفائدة الدولار ٤٪ وفائدة اليورو ٢٪."},
  {"type":"calc","title":"معدل المقايضة التعادلي","lines":[
   ["١ − ٠٫٩٠٧٠٣","٠٫٠٩٢٩٧"],
   ["مجموع معاملات الخصم = ٠٫٩٦١٥٤ + ٠٫٩٠٧٠٣","١٫٨٦٨٥٧"],
   ["معدل المقايضة = ٠٫٠٩٢٩٧ ÷ ١٫٨٦٨٥٧","٤٫٩٧٥٥٪"]]},
  {"type":"calc","title":"قيمة المقايضة بعد سنة","lines":[
   ["مقايضة مدتها سنتان بمعدل ثابت ٥٪ واسمي ١٠٠","—"],
   ["بعد سنة صار الفوري سنة واحدة ٣٪","—"],
   ["الذراع العائم يعيد التسعير إلى الاسمي","١٠٠"],
   ["الذراع الثابت = ١٠٥ ÷ ١٫٠٣","١٠١٫٩٤٢"],
   ["قيمة المقايضة للدافع الثابت = ١٠٠ − ١٠١٫٩٤٢","−١٫٩٤٢ (خسارة)"]]},
  {"type":"calc","title":"السعر الآجل للعملة","lines":[
   ["١٫١٠ × ١٫٠٤ ÷ ١٫٠٢","١٫١٢١٦"],
   ["اليورو بفائدة أقل ← يُسعَّر آجلًا بعلاوة","+١٫٩٦٪"],
   ["الدولار بفائدة أعلى ← خصم آجل","—"]]},
  {"type":"note","t":"لاحظ الاتجاهين: دافع المعدل الثابت في المقايضة يخسر عندما تنخفض الأسعار، وحائز العملة ذات الفائدة الأعلى يخسر آجلًا لأن سعرها الآجل أقل من الفوري. الحسابان نتيجة واحدة: العقد يقيَّم ببديله اليوم."}],
 "en":[
  {"type":"p","t":"The spot curve: 4% at one year and 5% at two. The one-year discount factor is 0.96154 and the two-year is 0.90703. The exchange rate is 1.10 dollars per euro, with a 4% dollar rate and a 2% euro rate."},
  {"type":"calc","title":"The par swap rate","lines":[
   ["1 - 0.90703","0.09297"],
   ["The sum of the discount factors, 0.96154 + 0.90703","1.86857"],
   ["The swap rate, 0.09297 / 1.86857","4.9755%"]]},
  {"type":"calc","title":"The swap's value a year later","lines":[
   ["A two-year swap at a 5% fixed rate, notional 100","-"],
   ["A year later the one-year rate is 3%","-"],
   ["The floating leg resets to par","100"],
   ["The fixed leg, 105 / 1.03","101.942"],
   ["The fixed payer's value, 100 - 101.942","-1.942, a loss"]]},
  {"type":"calc","title":"The currency forward","lines":[
   ["1.10 x 1.04 / 1.02","1.1216"],
   ["The euro, at the lower rate, is priced at a forward premium","+1.96%"],
   ["The dollar, at the higher rate, at a forward discount","-"]]},
  {"type":"note","t":"Note the two directions: the fixed payer in a swap loses when rates fall, and the holder of the higher-yielding currency loses forward because its forward price is below spot. Both follow from one idea: the contract is valued against today's alternative."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["السعر الآجل = (السعر الفوري − القيمة الحالية للدخل) × (١ + r)^T.","القيمة الابتدائية للعقد الآجل صفر.","قيمة المركز الطويل بعد t = (S − PV الدخل) − F₀ ÷ (١ + r)^(T−t).","التوزيع والكوبون يخفضان السعر الآجل لأنهما دخل لا يستلمه المشتري الآجل.","معدل المقايضة التعادلي = (١ − آخر معامل خصم) ÷ مجموع معاملات الخصم.","بعد إعادة التسعير تصبح قيمة الذراع العائم اسمية.","قيمة المقايضة للدافع الثابت = العائم − الثابت.","السعر الآجل للعملة = الفوري × (١ + فائدة عملة التسعير) ÷ (١ + فائدة العملة الأخرى).","العملة ذات الفائدة الأعلى تُسعَّر آجلًا بخصم.","مقايضة العملات تُقيَّم على منحنيين لا منحنى واحد.","مقايضة الأسهم = ذراع عائد كلي مقابل ذراع معدل ثابت.","كل تقييم آجل يُختبر بسؤال: ما البديل اليوم؟"]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["السعر الآجل للسهم","١٠٠٫٩٤٠"],
   ["قيمة عقد السهم عند ١٠٠","٠٫٩٠٤"],
   ["السعر الآجل للسند","٩٨٫٩٧١"],
   ["معدل المقايضة التعادلي","٤٫٩٧٥٥٪"],
   ["قيمة المقايضة بعد سنة","−١٫٩٤٢"],
   ["السعر الآجل للعملة","١٫١٢١٦"]]}],
 "en":[
  {"type":"ul","items":["Forward price = (spot - the present value of income) x (1 + r)^T.","A forward's initial value is zero.","The long's value after t = (S - PV of income) - F0 / (1 + r)^(T - t).","Dividends and coupons lower the forward price because the forward buyer does not receive them.","The par swap rate = (1 - the last discount factor) / the sum of discount factors.","After a reset the floating leg is worth its notional.","A swap's value to the fixed payer = floating - fixed.","A currency forward = spot x (1 + the pricing currency's rate) / (1 + the other currency's rate).","The higher-yielding currency trades at a forward discount.","A currency swap is valued on two curves, not one.","An equity swap is a total return leg against a fixed leg.","Every forward valuation is tested by asking what the alternative is today."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The share's forward price","100.940"],
   ["The value of the contract at 100","0.904"],
   ["The bond's forward price","98.971"],
   ["The par swap rate","4.9755%"],
   ["The swap's value a year later","-1.942"],
   ["The currency forward","1.1216"]]}]})

AR = {
 "title":"تسعير وتقييم الالتزامات الآجلة",
 "sub":"المستوى الثاني · المشتقات — نموذج تحكيم الحمل، والآجل على الأسهم والسندات، والمقايضات وأسعار الفائدة الآجلة والعملات، بمثالين رقميين كاملين.",
 "tree":[
  {"t":"المبدأ","kids":["تحكيم الحمل","تكلفة التمويل","الدخل","القيمة الابتدائية صفر"]},
  {"t":"الأسهم والسندات","kids":["السعر الآجل","التوزيع","الكوبون","قيمة المركز"]},
  {"t":"الأسعار","kids":["الآجل بين أجلين","معدل المقايضة","الذراعان","إعادة التسعير"]},
  {"t":"العملة","kids":["تعادل الفائدة","العلاوة والخصم","منحنيان","مقايضة الأسهم"]}],
 "mcq":[
  {"q":"السعر الآجل بلا دخل =","opts":["S₀ × (١+r)^T","S₀ ÷ (١+r)^T","S₀ + r","S₀ − r"],"a":0,"why":"تكلفة الحمل."},
  {"q":"التوزيع في السعر الآجل:","opts":["يرفعه","يخفضه","لا أثر له","يضاعفه"],"a":1,"why":"دخل لا يستلمه المشتري الآجل."},
  {"q":"سهم ١٠٠ وتوزيع قيمته الحالية ٢٫٩٤٢ وr ٤٪ لسنة. السعر الآجل:","opts":["١٠٤","١٠٠٫٩٤٠","٩٧٫٠٥٨","١٠٢٫٩٤"],"a":1,"why":"٩٧٫٠٥٨ × ١٫٠٤."},
  {"q":"قيمة العقد الآجل عند التسعير:","opts":["صفر","قيمة الدخل","السعر الفوري","الاسمي"],"a":0,"why":"لا يدفع أحد شيئًا اليوم."},
  {"q":"سند ١٠٢ وكوبون ٥ بعد ٣ أشهر وr ٤٪ لستة أشهر. الأساس:","opts":["١٠٢","٩٧٫٠٤٩","١٠٧","٩٩٫٩"],"a":1,"why":"١٠٢ − ٤٫٩٥١."},
  {"q":"معدل المقايضة التعادلي =","opts":["(١ − آخر معامل خصم) ÷ مجموع المعاملات","مجموع المعاملات ÷ آخر معامل","آخر معامل − ١","متوسط المعاملات"],"a":0,"why":"تساوي الذراعين."},
  {"q":"معاملات ٠٫٩٦١٥٤ و٠٫٩٠٧٠٣. المعدل التعادلي:","opts":["٤٪","٤٫٩٧٥٥٪","٥٪","٢٪"],"a":1,"why":"٠٫٠٩٢٩٧ ÷ ١٫٨٦٨٥٧."},
  {"q":"بعد إعادة التسعير قيمة الذراع العائم:","opts":["صفر","الاسمي","الفرق بين المعدلين","لا تُحسب"],"a":1,"why":"يعيد التسعير إلى الاسمي."},
  {"q":"دافع المعدل الثابت يخسر عندما:","opts":["ترتفع الأسعار","تنخفض الأسعار","يثبت المنحنى","يزيد الاسمي"],"a":1,"why":"الثابت يصبح أعلى من العائم."},
  {"q":"سعر الصرف الآجل ١٫١٠ وفائدة الدولار ٤٪ واليورو ٢٪:","opts":["١٫١٢١٦","١٫٠٧٨٤","١٫١٠","١٫٠٢"],"a":0,"why":"١٫١ × ١٫٠٤ ÷ ١٫٠٢."},
  {"q":"العملة ذات الفائدة الأعلى آجلًا:","opts":["بعلاوة","بخصم","بلا تغيير","لا تُسعَّر"],"a":1,"why":"تعادل الفائدة المغطى."},
  {"q":"مقايضة العملات تُقيَّم:","opts":["بمنحنى واحد","بمنحنيي فائدة","بالسعر الفوري فقط","بلا خصم"],"a":1,"why":"كل عملة بمنحناها."}]}

EN = {
 "title":"Pricing and valuation of forward commitments",
 "sub":"Level II · Derivatives — the carry arbitrage model, forwards on equity and bonds, forward rates, swaps and currency, with two full worked examples.",
 "tree":[
  {"t":"The principle","kids":["Carry arbitrage","Funding cost","Income","Zero initial value"]},
  {"t":"Equity and bonds","kids":["The forward price","Dividends","Coupons","Position value"]},
  {"t":"Rates","kids":["The forward between tenors","The swap rate","The two legs","Reset"]},
  {"t":"Currency","kids":["Interest parity","Premium and discount","Two curves","Equity swaps"]}],
 "mcq":[
  {"q":"A forward price with no income equals:","opts":["S0 x (1 + r)^T","S0 / (1 + r)^T","S0 + r","S0 - r"],"a":0,"why":"The cost of carry."},
  {"q":"A dividend in the forward price:","opts":["Raises it","Lowers it","Has no effect","Doubles it"],"a":1,"why":"Income the forward buyer does not receive."},
  {"q":"A share at 100, a dividend worth 2.942 today, r of 4% for a year. The forward price:","opts":["104","100.940","97.058","102.94"],"a":1,"why":"97.058 x 1.04."},
  {"q":"A forward's value at the moment it is struck:","opts":["Zero","The income's value","The spot price","The notional"],"a":0,"why":"Neither side pays today."},
  {"q":"A bond at 102 with a coupon of 5 in three months and r of 4% for six months. The base:","opts":["102","97.049","107","99.9"],"a":1,"why":"102 - 4.951."},
  {"q":"The par swap rate equals:","opts":["(1 - the last discount factor) / the sum of factors","The sum of factors / the last factor","The last factor - 1","The average factor"],"a":0,"why":"It equates the two legs."},
  {"q":"Factors of 0.96154 and 0.90703. The par rate:","opts":["4%","4.9755%","5%","2%"],"a":1,"why":"0.09297 / 1.86857."},
  {"q":"After a reset the floating leg is worth:","opts":["Zero","The notional","The gap between the rates","Nothing computed"],"a":1,"why":"It resets to par."},
  {"q":"The fixed payer loses when:","opts":["Rates rise","Rates fall","The curve is flat","The notional grows"],"a":1,"why":"The fixed leg sits above the floating."},
  {"q":"A spot of 1.10, a 4% dollar rate and a 2% euro rate. The forward:","opts":["1.1216","1.0784","1.10","1.02"],"a":0,"why":"1.10 x 1.04 / 1.02."},
  {"q":"The higher-yielding currency trades forward at:","opts":["A premium","A discount","No change","No price"],"a":1,"why":"Covered interest parity."},
  {"q":"A currency swap is valued on:","opts":["One curve","Two rate curves","The spot rate alone","No discounting"],"a":1,"why":"Each currency on its own curve."}]}

out = {
 "slug":"cf2-31",
 "crumb_ar":"المستوى الثاني · المشتقات",
 "crumb_en":"Level II · Derivatives",
 "chips":[["الفكرة ببساطة","The idea"],["الأسهم والسندات","Equity and bonds"],["الأسعار والمقايضات","Rates and swaps"],["مثال الأسهم","Equity example"],["مثال المقايضة","Swap example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-31.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
