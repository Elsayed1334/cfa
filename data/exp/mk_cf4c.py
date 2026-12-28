# -*- coding: utf-8 -*-
import json, os
CH = [['الفكرة ببساطة','The idea'],['القواعد','The rules'],['مثال تطبيقي','Applied example'],['أخطاء شائعة','Common mistakes'],['أسئلة','Questions']]
def dump(slug, crumb_ar, crumb_en, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, secs, mcq_ar, mcq_en, src_ar, src_en):
    d = {"slug":slug,"crumb_ar":crumb_ar,"crumb_en":crumb_en,"chips":CH,"sections":secs,
         "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
         "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
         "source_ar":src_ar,"source_en":src_en}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), len(mcq_ar), len(mcq_en), len(secs))
SRC_AR = "مسار FMVA لشهادة CFI — %s. الشرح والأمثلة والأسئلة من تأليفنا، ولا ننقل مواد CFI ولا أسئلتها، ولا ندّعي أننا نمنح شهادة CFI. تفاصيل المسار والرسوم تُقرأ من موقع CFI الرسمي: https://corporatefinanceinstitute.com/"
SRC_EN = "The CFI FMVA path - %s. Explanations, examples and questions are ours; we reproduce no CFI material or questions and we do not award the CFI certificate. Path details and fees are read from CFI's official site: https://corporatefinanceinstitute.com/"
CR_AR = "مسار FMVA · النمذجة المالية"; CR_EN = "FMVA path · Financial modeling"

# ---- cf4-06 balance sheet ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الميزانية صورة في لحظة: ما تملكه، وما عليك، وما يبقى للمالك. وفي النموذج تُبنى كدورة رأس مال عامل وأصول ثابتة ودين، لا كأرقام تُكتب."},
 {"type":"table","title":"ثلاث دوائر تُبنى","head":["الدائرة","المكوّنات"],"rows":[
  ["رأس المال العامل","مدينون، مخزون، دائنون"],
  ["الأصول الثابتة","رصيد افتتاحي، إنفاق، إهلاك"],
  ["الدين وحقوق الملكية","سحب وسداد، أرباح محتجزة"]]},
 {"type":"note","t":"قاعدة: الميزانية لا تُوازن نفسها. توازنها نتيجة أن كل رقم مبني على محرك، وأي «بند موازنة» يُدس لإغلاق الفرق يخفي الخطأ ولا يحله."}],
 "en":[{"type":"p","t":"The balance sheet is a snapshot: what you own, what you owe, and what remains for the owner. In a model it is built as a working capital cycle, fixed assets and debt, not as typed figures."},
 {"type":"table","title":"Three circles to build","head":["Circle","Components"],"rows":[
  ["Working capital","Receivables, inventory, payables"],
  ["Fixed assets","Opening balance, capex, depreciation"],
  ["Debt and equity","Drawdowns and repayments, retained earnings"]]},
 {"type":"note","t":"The rule: the balance sheet does not balance itself. Its balance is the result of every figure being driven, and a \"balancing line\" slipped in to close a gap hides the error without solving it."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"رأس المال العامل يُبنى بأيام لا بأرقام: أيام التحصيل، وأيام المخزون، وأيام السداد. ومنها تُشتق الأرصدة من الإيراد والتكلفة، فيتحرك النموذج مع النشاط."},
 {"type":"table","title":"الحسابات","head":["المقياس","المعادلة"],"rows":[
  ["أيام التحصيل","المدينون ÷ الإيراد × ٣٦٥"],
  ["أيام المخزون","المخزون ÷ التكلفة × ٣٦٥"],
  ["أيام السداد","الدائنون ÷ التكلفة × ٣٦٥"],
  ["دورة التحويل النقدي","تحصيل + مخزون − سداد"]]},
 {"type":"p","t":"والأرباح المحتجزة دورة أيضًا: رصيد افتتاحي + صافي الدخل − توزيعات = رصيد ختامي. وأي قفزة فيها بلا توزيعات أو خسارة تعني خطأ في مكان آخر."},
 {"type":"note","t":"وسؤال متكرر: لماذا لا تُبنى المدينون كنسبة من الإيراد فقط؟ لأن النسبة تفترض أيام تحصيل ثابتة، وهي تتغير بقرار الائتمان. الأيام أوضح وأقرب إلى الواقع."}],
 "en":[{"type":"p","t":"Working capital is built in days rather than figures: collection days, inventory days and payment days. The balances are then derived from revenue and cost, so the model moves with activity."},
 {"type":"table","title":"The computations","head":["Measure","Formula"],"rows":[
  ["Collection days","Receivables / revenue x 365"],
  ["Inventory days","Inventory / cost x 365"],
  ["Payment days","Payables / cost x 365"],
  ["Cash conversion cycle","Collection + inventory - payment"]]},
 {"type":"p","t":"Retained earnings are a roll-forward too: opening balance + net income - distributions = closing balance. A jump with no distribution or loss means an error elsewhere."},
 {"type":"note","t":"A recurring question: why not build receivables as a percentage of revenue only? Because a percentage assumes constant collection days, which change with credit policy. Days are clearer and closer to reality."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"إيراد ١٠٬٠٠٠٬٠٠٠، تكلفة ٦٬٠٠٠٬٠٠٠، مدينون ١٬٥٠٠٬٠٠٠، مخزون ١٬٢٠٠٬٠٠٠، دائنون ٩٠٠٬٠٠٠."},
 {"type":"calc","title":"الأيام","lines":[
  ["أيام التحصيل = ١٬٥٠٠ ÷ ١٠٬٠٠٠ × ٣٦٥","٥٤٫٧٥ يومًا"],
  ["أيام المخزون = ١٬٢٠٠ ÷ ٦٬٠٠٠ × ٣٦٥","٧٣ يومًا"],
  ["أيام السداد = ٩٠٠ ÷ ٦٬٠٠٠ × ٣٦٥","٥٤٫٧٥ يومًا"],
  ["دورة التحويل = ٥٤٫٧٥ + ٧٣ − ٥٤٫٧٥","٧٣ يومًا"],
  ["المعنى","النقد يخرج ٧٣ يومًا قبل أن يعود"]]},
 {"type":"p","t":"ولو قررت الشركة تقصير أيام التحصيل إلى ٤٥ يومًا، فإن المدينين تنخفض إلى ١٬٢٣٢٬٨٧٧ (٤٥ ÷ ٣٦٥ × ١٠٬٠٠٠٬٠٠٠)، فيتحرر نقد قدره ٢٦٧٬١٢٣."},
 {"type":"calc","title":"أثر تقصير التحصيل","lines":[
  ["المدينون قبل","١٬٥٠٠٬٠٠٠"],
  ["المدينون بعد ٤٥ يومًا","١٬٢٣٢٬٨٧٧"],
  ["النقد المتحرر","٢٦٧٬١٢٣"],
  ["دورة التحويل الجديدة","٦٣ يومًا"],
  ["الأثر","سيولة أفضل بلا تمويل جديد"]]},
 {"type":"note","t":"القراءة: ٢٦٧٬١٢٣ نقدًا محررًا من إدارة التحصيل لا من زيادة مبيعات. ومن يبني المدينين بنسبة ثابتة لا يرى هذه الفرصة أبدًا."}],
 "en":[{"type":"p","t":"Revenue 10,000,000, cost 6,000,000, receivables 1,500,000, inventory 1,200,000 and payables 900,000."},
 {"type":"calc","title":"The days","lines":[
  ["Collection days = 1,500 / 10,000 x 365","54.75 days"],
  ["Inventory days = 1,200 / 6,000 x 365","73 days"],
  ["Payment days = 900 / 6,000 x 365","54.75 days"],
  ["The cycle = 54.75 + 73 - 54.75","73 days"],
  ["Meaning","Cash leaves 73 days before it returns"]]},
 {"type":"p","t":"If the company shortened collection to 45 days, receivables would fall to 1,232,877 (45 / 365 x 10,000,000), releasing cash of 267,123."},
 {"type":"calc","title":"The effect of faster collection","lines":[
  ["Receivables before","1,500,000"],
  ["Receivables at 45 days","1,232,877"],
  ["Cash released","267,123"],
  ["The new cycle","63 days"],
  ["The effect","Better liquidity with no new funding"]]},
 {"type":"note","t":"The reading: 267,123 of cash released by managing collection rather than by selling more. A model that builds receivables on a fixed percentage never sees that opportunity."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["بند موازنة لإغلاق الفرق","البحث عن الخطأ"],
  ["مدينون بنسبة ثابتة","أيام تحصيل"],
  ["الأرباح المحتجزة رقم مكتوب","دورة افتتاحي + ربح − توزيع"],
  ["الإهلاك يُنسى في الأصول","دورة كاملة"],
  ["الدين بلا جدول سداد","جدول سحب وسداد"]]},
 {"type":"p","t":"واحفظ أن توازن الميزانية اختبار لا هدف: إن لم تتوازن فثمة خطأ في الربط أو في دورة، والبحث عنه هو العمل لا إخفاؤه."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A balancing line to close the gap","Find the error"],
  ["Receivables on a fixed percentage","Collection days"],
  ["Retained earnings typed","Opening + profit - distributions"],
  ["Depreciation forgotten in assets","A full roll-forward"],
  ["Debt with no repayment schedule","A drawdown and repayment schedule"]]},
 {"type":"p","t":"Remember that a balanced sheet is a test rather than a goal: if it does not balance there is an error in a link or a roll-forward, and finding it is the work rather than hiding it."}]})

dump('cf4-06', CR_AR, CR_EN, "الميزانية: رأس المال العامل والأصول والالتزامات", "الأيام لا النسب، ودورة الأرباح المحتجزة، وتوازن كاختبار",
 "The balance sheet: working capital, assets and liabilities", "Days rather than percentages, the retained earnings roll-forward, and balance as a test",
 [{"t":"الدوائر","kids":["رأس مال عامل","أصول ثابتة","دين","حقوق"]},{"t":"الأيام","kids":["تحصيل","مخزون","سداد","دورة"]},{"t":"الاختبار","kids":["توازن","لا بند موازنة","ربط"]}],
 [{"t":"Circles","kids":["Working capital","Fixed assets","Debt","Equity"]},{"t":"Days","kids":["Collection","Inventory","Payment","Cycle"]},{"t":"The test","kids":["Balance","No plug","Linking"]}],
 S,
 [{"q":"الميزانية تُبنى كـ:","opts":["دوائر محركة","أرقام مكتوبة","نسب فقط","صور"],"a":0,"why":"محركات لا أرقام."},
  {"q":"أيام التحصيل = ١٬٥٠٠ ÷ ١٠٬٠٠٠ × ٣٦٥ تساوي:","opts":["٥٤٫٧٥","٧٣","٤٥","٦٠"],"a":0,"why":"مدينون ÷ إيراد × ٣٦٥."},
  {"q":"أيام المخزون = ١٬٢٠٠ ÷ ٦٬٠٠٠ × ٣٦٥ تساوي:","opts":["٧٣","٥٤٫٧٥","٦٠","٩٠"],"a":0,"why":"مخزون ÷ تكلفة."},
  {"q":"دورة التحويل = ٥٤٫٧٥ + ٧٣ − ٥٤٫٧٥ تساوي:","opts":["٧٣","٥٤٫٧٥","١٢٧","٦٣"],"a":0,"why":"المجموع."},
  {"q":"المدينون بعد ٤٥ يومًا على إيراد ١٠٬٠٠٠٬٠٠٠:","opts":["١٬٢٣٢٬٨٧٧","١٬٥٠٠٬٠٠٠","٩٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"٤٥ ÷ ٣٦٥ × ١٠ مليون."},
  {"q":"النقد المتحرر من تقصير التحصيل:","opts":["٢٦٧٬١٢٣","١٥٠٬٠٠٠","٥٠٠٬٠٠٠","٧٣٠٬٠٠٠"],"a":0,"why":"الفرق."},
  {"q":"بند موازنة لإغلاق الفرق:","opts":["يخفي الخطأ","يحل الخطأ","مطلوب","يزيد الدقة"],"a":0,"why":"يجب البحث عن السبب."},
  {"q":"الأرباح المحتجزة تُبنى كـ:","opts":["دورة افتتاحي + ربح − توزيع","رقم مكتوب","نسبة من الإيراد","بند موازنة"],"a":0,"why":"دورة كاملة."}],
 [{"q":"The balance sheet is built as:","opts":["Driven circles","Typed figures","Percentages only","Images"],"a":0,"why":"Drivers, not figures."},
  {"q":"Collection days = 1,500 / 10,000 x 365 equals:","opts":["54.75","73","45","60"],"a":0,"why":"Receivables / revenue x 365."},
  {"q":"Inventory days = 1,200 / 6,000 x 365 equals:","opts":["73","54.75","60","90"],"a":0,"why":"Inventory / cost."},
  {"q":"The cycle = 54.75 + 73 - 54.75 equals:","opts":["73","54.75","127","63"],"a":0,"why":"The sum."},
  {"q":"Receivables at 45 days on revenue of 10,000,000 are:","opts":["1,232,877","1,500,000","900,000","1,000,000"],"a":0,"why":"45 / 365 x 10 million."},
  {"q":"The cash released by faster collection is:","opts":["267,123","150,000","500,000","730,000"],"a":0,"why":"The difference."},
  {"q":"A balancing line to close a gap:","opts":["Hides the error","Solves it","Is required","Improves accuracy"],"a":0,"why":"Find the cause."},
  {"q":"Retained earnings are built as:","opts":["Opening + profit - distributions","A typed figure","A share of revenue","A balancing line"],"a":0,"why":"A full roll-forward."}],
 SRC_AR % "الميزانية: رأس المال العامل والأصول والالتزامات", SRC_EN % "the balance sheet: working capital, assets and liabilities")

# ---- cf4-07 cash flow ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قائمة التدفقات تجيب عن سؤال واحد: هل تحرّك النقد فعلًا؟ والربح قد يكون موجبًا والنقد سالبًا، وهذا ليس تناقضًا بل نتيجة توقيت التحصيل والإنفاق."},
 {"type":"table","title":"ثلاثة أقسام","head":["القسم","ما يشمله"],"rows":[
  ["التشغيل","الربح المعدل بالتغير في رأس المال العامل"],
  ["الاستثمار","شراء وبيع الأصول"],
  ["التمويل","دين وتوزيعات ورأس مال"]]},
 {"type":"note","t":"قاعدة: الإهلاك يُضاف مرة أخرى في التشغيل لأنه لم يخرج نقدًا، والإنفاق الرأسمالي يظهر في الاستثمار لأنه خرج. من يخلط بينهما يضاعف الأثر."}],
 "en":[{"type":"p","t":"The cash flow statement answers one question: did the cash actually move? Profit can be positive while cash is negative, and that is not a contradiction but the timing of collection and spending."},
 {"type":"table","title":"Three sections","head":["Section","What it contains"],"rows":[
  ["Operating","Profit adjusted for the change in working capital"],
  ["Investing","Purchase and sale of assets"],
  ["Financing","Debt, distributions and capital"]]},
 {"type":"note","t":"The rule: depreciation is added back in operating because it never left as cash, and capital expenditure appears in investing because it did. Mixing the two doubles the effect."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"الطريقة غير المباشرة تبدأ من صافي الدخل، ثم تعدل بالبنود غير النقدية، ثم بالتغير في رأس المال العامل، ثم تُغلق على النقد. والإغلاق هو الاختبار: الرصيد الختامي يجب أن يساوي نقد الميزانية."},
 {"type":"table","title":"اتجاه التعديل","head":["التغير","الأثر على النقد"],"rows":[
  ["زيادة المدينين","سالب"],
  ["زيادة المخزون","سالب"],
  ["زيادة الدائنين","موجب"],
  ["زيادة الإهلاك","موجب"],
  ["شراء أصل","سالب"],
  ["سداد دين","سالب"]]},
 {"type":"p","t":"والقائمة تُبنى من الميزانية وقائمة الدخل لا بشكل مستقل. أي رقم فيها لا يمكن تتبعه إلى إحداهما يعني أن هناك خطأ في الربط أو في التصنيف."},
 {"type":"note","t":"وسؤال متكرر: هل توزيعات الأرباح تدفق تشغيلي؟ لا، بل تمويلي، لأنها قرار تمويل للمالك لا نتيجة تشغيل."}],
 "en":[{"type":"p","t":"The indirect method starts from net income, adjusts for non-cash items, then for the change in working capital, and closes on cash. The closing is the test: the final balance must equal the cash on the balance sheet."},
 {"type":"table","title":"The direction of the adjustment","head":["Change","Effect on cash"],"rows":[
  ["A rise in receivables","Negative"],
  ["A rise in inventory","Negative"],
  ["A rise in payables","Positive"],
  ["A rise in depreciation","Positive"],
  ["Buying an asset","Negative"],
  ["Repaying debt","Negative"]]},
 {"type":"p","t":"The statement is built from the balance sheet and the income statement rather than independently. Any figure that cannot be traced to one of them signals an error in linking or classification."},
 {"type":"note","t":"A recurring question: are dividends an operating flow? No, a financing one, because they are a funding decision for the owner rather than an operating result."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"صافي الدخل ٧٧٥٬٠٠٠، إهلاك ٥٠٠٬٠٠٠، زيادة رأس المال العامل ١٥٠٬٠٠٠، إنفاق رأسمالي ١٬٢٠٠٬٠٠٠، زيادة دين ٥٠٠٬٠٠٠، توزيعات ٢٠٠٬٠٠٠، ونقد افتتاحي ٤٠٠٬٠٠٠."},
 {"type":"calc","title":"التشغيل","lines":[
  ["صافي الدخل","٧٧٥٬٠٠٠"],
  ["+ إهلاك","٥٠٠٬٠٠٠"],
  ["− زيادة رأس المال العامل","(١٥٠٬٠٠٠)"],
  ["التدفق التشغيلي","١٬١٢٥٬٠٠٠"]]},
 {"type":"calc","title":"الاستثمار والتمويل","lines":[
  ["إنفاق رأسمالي","(١٬٢٠٠٬٠٠٠)"],
  ["زيادة دين","٥٠٠٬٠٠٠"],
  ["توزيعات","(٢٠٠٬٠٠٠)"],
  ["صافي التغير = ١٬١٢٥ − ١٬٢٠٠ + ٥٠٠ − ٢٠٠","٢٢٥٬٠٠٠"],
  ["النقد الختامي = ٤٠٠ + ٢٢٥","٦٢٥٬٠٠٠"]]},
 {"type":"note","t":"القراءة: الربح ٧٧٥٬٠٠٠ والنقد تحرك ٢٢٥٬٠٠٠ فقط. الفرق كله في الإنفاق الرأسمالي ورأس المال العامل، وهو ما لا تراه قائمة الدخل."}],
 "en":[{"type":"p","t":"Net income 775,000, depreciation 500,000, a working capital increase of 150,000, capital expenditure 1,200,000, a debt increase of 500,000, dividends of 200,000 and opening cash of 400,000."},
 {"type":"calc","title":"Operating","lines":[
  ["Net income","775,000"],
  ["+ Depreciation","500,000"],
  ["- Working capital increase","(150,000)"],
  ["Operating cash flow","1,125,000"]]},
 {"type":"calc","title":"Investing and financing","lines":[
  ["Capital expenditure","(1,200,000)"],
  ["Debt increase","500,000"],
  ["Dividends","(200,000)"],
  ["Net change = 1,125 - 1,200 + 500 - 200","225,000"],
  ["Closing cash = 400 + 225","625,000"]]},
 {"type":"note","t":"The reading: profit of 775,000 while cash moved by only 225,000. The whole gap is capital expenditure and working capital, which the income statement never shows."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["الربح يعني نقدًا","الربح محاسبي والنقد منفصل"],
  ["التوزيعات تشغيلية","تمويلية"],
  ["زيادة المدينين موجبة","سالبة"],
  ["الإهلاك يظهر في الاستثمار","يُضاف في التشغيل"],
  ["قائمة مستقلة عن الميزانية","مبنية منها"]]},
 {"type":"p","t":"واحفظ الاختبار الأخير: النقد الختامي في القائمة = النقد في الميزانية. إن اختلفا، فالتغير في رأس المال العامل أو في الدين غير مربوط."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Profit means cash","Profit is accounting, cash is separate"],
  ["Dividends are operating","Financing"],
  ["A rise in receivables is positive","Negative"],
  ["Depreciation appears in investing","It is added back in operating"],
  ["A statement independent of the balance sheet","Built from it"]]},
 {"type":"p","t":"Remember the final test: closing cash in the statement equals cash on the balance sheet. If they differ, the change in working capital or in debt is not linked."}]})

dump('cf4-07', CR_AR, CR_EN, "قائمة التدفقات النقدية: التشغيل والاستثمار والتمويل", "الطريقة غير المباشرة، واتجاه التعديلات، واختبار النقد",
 "The cash flow statement: operating, investing and financing", "The indirect method, the direction of adjustments, and the cash test",
 [{"t":"الأقسام","kids":["تشغيل","استثمار","تمويل"]},{"t":"التعديلات","kids":["إهلاك","مدينون","مخزون","دائنون"]},{"t":"الاختبار","kids":["نقد الميزانية","ربط","تصنيف"]}],
 [{"t":"Sections","kids":["Operating","Investing","Financing"]},{"t":"Adjustments","kids":["Depreciation","Receivables","Inventory","Payables"]},{"t":"The test","kids":["Balance sheet cash","Linking","Classification"]}],
 S,
 [{"q":"الربح الموجب مع نقد سالب:","opts":["ممكن بسبب التوقيت","مستحيل","خطأ دائمًا","غش"],"a":0,"why":"توقيت التحصيل والإنفاق."},
  {"q":"الإهلاك في الطريقة غير المباشرة:","opts":["يُضاف في التشغيل","يُطرح","يُهمل","يظهر في التمويل"],"a":0,"why":"مصروف غير نقدي."},
  {"q":"٧٧٥٬٠٠٠ + ٥٠٠٬٠٠٠ − ١٥٠٬٠٠٠ يساوي:","opts":["١٬١٢٥٬٠٠٠","١٬٢٧٥٬٠٠٠","٩٧٥٬٠٠٠","١٬٠٥٠٬٠٠٠"],"a":0,"why":"التدفق التشغيلي."},
  {"q":"١٬١٢٥٬٠٠٠ − ١٬٢٠٠٬٠٠٠ + ٥٠٠٬٠٠٠ − ٢٠٠٬٠٠٠ يساوي:","opts":["٢٢٥٬٠٠٠","١٢٥٬٠٠٠","٣٢٥٬٠٠٠","(٢٢٥٬٠٠٠)"],"a":0,"why":"صافي التغير."},
  {"q":"٤٠٠٬٠٠٠ + ٢٢٥٬٠٠٠ يساوي:","opts":["٦٢٥٬٠٠٠","٥٢٥٬٠٠٠","٧٢٥٬٠٠٠","٤٢٥٬٠٠٠"],"a":0,"why":"النقد الختامي."},
  {"q":"زيادة المدينين:","opts":["تخفض النقد","ترفعه","لا أثر","تضاعفه"],"a":0,"why":"تحصيل لم يحدث."},
  {"q":"التوزيعات:","opts":["تدفق تمويلي","تشغيلي","استثماري","غير نقدي"],"a":0,"why":"قرار تمويل."},
  {"q":"اختبار القائمة:","opts":["النقد الختامي = نقد الميزانية","الربح = النقد","الإهلاك = النقد","لا اختبار"],"a":0,"why":"الإغلاق على النقد."}],
 [{"q":"Positive profit with negative cash is:","opts":["Possible because of timing","Impossible","Always an error","Fraud"],"a":0,"why":"Timing of collection and spending."},
  {"q":"Depreciation in the indirect method is:","opts":["Added back in operating","Deducted","Ignored","Shown in financing"],"a":0,"why":"A non-cash expense."},
  {"q":"775,000 + 500,000 - 150,000 equals:","opts":["1,125,000","1,275,000","975,000","1,050,000"],"a":0,"why":"Operating cash flow."},
  {"q":"1,125,000 - 1,200,000 + 500,000 - 200,000 equals:","opts":["225,000","125,000","325,000","(225,000)"],"a":0,"why":"The net change."},
  {"q":"400,000 + 225,000 equals:","opts":["625,000","525,000","725,000","425,000"],"a":0,"why":"Closing cash."},
  {"q":"A rise in receivables:","opts":["Reduces cash","Raises it","Has no effect","Doubles it"],"a":0,"why":"Collection not received."},
  {"q":"Dividends are:","opts":["A financing flow","Operating","Investing","Non-cash"],"a":0,"why":"A funding decision."},
  {"q":"The statement's test is:","opts":["Closing cash equals balance sheet cash","Profit equals cash","Depreciation equals cash","No test"],"a":0,"why":"It closes on cash."}],
 SRC_AR % "قائمة التدفقات النقدية: التشغيل والاستثمار والتمويل", SRC_EN % "the cash flow statement: operating, investing and financing")
