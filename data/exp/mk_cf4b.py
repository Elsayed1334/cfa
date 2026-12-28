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

# ---- cf4-03 timeline and linking ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الجدول الزمني هو عمود فقري النموذج: تواريخ حقيقية في الأعلى، وسنة كاملة تُبنى منها الأعمدة، وأعلام (flags) تحدد متى يبدأ البند ومتى ينتهي. النموذج بلا جدول زمني لا يستطيع أن يجيب عن «متى»."},
 {"type":"table","title":"ثلاث أدوات","head":["الأداة","الوظيفة"],"rows":[
  ["عمود تاريخ حقيقي","حساب الشهر والسنة تلقائيًا"],
  ["علم (flag)","١ إذا وقع الشهر داخل الفترة و٠ خارجه"],
  ["ربط الأوراق","كل رقم يُقرأ من موضع واحد"]]},
 {"type":"note","t":"قاعدة: لا تكتب «٢٠٢٦» كنص في رأس العمود. اكتب تاريخًا، واستخرج السنة منه، وإلا انكسر النموذج عند إضافة سنة."}],
 "en":[{"type":"p","t":"The timeline is the backbone of a model: real dates across the top, a full year built from them, and flags that show when an item starts and ends. A model with no timeline cannot answer a \"when\" question."},
 {"type":"table","title":"Three tools","head":["Tool","Function"],"rows":[
  ["A real date row","Derives the month and the year automatically"],
  ["A flag","1 where the month falls inside the period, 0 outside"],
  ["Linking sheets","Every figure is read from one place"]]},
 {"type":"note","t":"The rule: never type \"2026\" as text in a column header. Write a date, derive the year from it, otherwise the model breaks when a year is added."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"أكثر حساب يتكرر في النماذج هو حساب «الدلو»: رصيد افتتاحي، إضافات، استبعادات، ورصيد ختامي. ويُبنى أفقيًا في سطر واحد حتى يُقرأ كقصة."},
 {"type":"table","title":"بنية الدلو","head":["البند","الإشارة"],"rows":[
  ["رصيد افتتاحي","من رصيد إقفال السنة السابقة"],
  ["إضافات","موجبة"],
  ["استبعادات","سالبة"],
  ["إهلاك أو إطفاء","سالبة"],
  ["رصيد ختامي","مجموع الأربعة"]]},
 {"type":"p","t":"والربط بين الأوراق يُكتب بسطر واحد لكل بند. وأي ربط يعود بالنتيجة إلى سطر يغذي نفسه يخلق حلقية، وتُحل بمفتاح تشغيل (switch) أو بحساب الفائدة على متوسط الرصيد."},
 {"type":"note","t":"وسؤال متكرر: كيف تُحل الحلقية بين الفائدة والدين؟ بمفتاح تشغيل يوقف الحلقة عند الحاجة، أو بحساب الفائدة على رصيد الافتتاح لا المتوسط. الاختيار يُوثق في ورقة الافتراضات."}],
 "en":[{"type":"p","t":"The most repeated calculation in models is the roll-forward: opening balance, additions, disposals, closing balance. It is built horizontally on one row so it reads as a story."},
 {"type":"table","title":"The roll-forward structure","head":["Line","Sign"],"rows":[
  ["Opening balance","From the prior year's closing"],
  ["Additions","Positive"],
  ["Disposals","Negative"],
  ["Depreciation or amortisation","Negative"],
  ["Closing balance","The sum of the four"]]},
 {"type":"p","t":"Linking between sheets is written one row per item. Any link that sends a result back into a row that feeds it creates circularity, resolved with a switch or by computing interest on the average balance."},
 {"type":"note","t":"A recurring question: how is the debt and interest circularity resolved? With a switch that breaks the loop when needed, or by computing interest on the opening rather than the average balance. The choice is documented on the assumptions sheet."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"سطر أصول ثابتة: رصيد افتتاحي ٥٬٠٠٠٬٠٠٠، إنفاق رأسمالي ١٬٢٠٠٬٠٠٠، استبعاد بقيمة دفترية ٢٠٠٬٠٠٠، إهلاك ٨٠٠٬٠٠٠."},
 {"type":"calc","title":"الرصيد الختامي","lines":[
  ["الافتتاحي","٥٬٠٠٠٬٠٠٠"],
  ["+ إنفاق رأسمالي","١٬٢٠٠٬٠٠٠"],
  ["− استبعاد","(٢٠٠٬٠٠٠)"],
  ["− إهلاك","(٨٠٠٬٠٠٠)"],
  ["الختامي","٥٬٢٠٠٬٠٠٠"]]},
 {"type":"p","t":"وفي الجدول الزمني: ١٢ شهرًا في السنة الأولى، فعلم الشهر = ١ داخل السنة و٠ خارجها. وإجمالي السنة يُحسب بضرب سطر الشهر في علم السنة ثم الجمع."},
 {"type":"calc","title":"من الشهر إلى السنة","lines":[
  ["مبيعات شهرية ثابتة ١٠٠٬٠٠٠","١٢ شهرًا"],
  ["علم الأشهر داخل السنة","١ في كل شهر"],
  ["إجمالي السنة = ١٠٠٬٠٠٠ × ١٢","١٬٢٠٠٬٠٠٠"],
  ["لو أضفت سنة جديدة","العلم يتحول تلقائيًا"],
  ["بلا تعديل صيغة","النموذج يتمدد"]]},
 {"type":"note","t":"القراءة: ٥٬٢٠٠٬٠٠٠ ناتجة من أربعة بنود في سطر واحد، و١٬٢٠٠٬٠٠٠ من ضرب سطر في علم. النموذج الذي يكتب الإجمالي يدويًا يخسر القدرة على التمدد."}],
 "en":[{"type":"p","t":"A fixed asset row: opening 5,000,000, capital expenditure 1,200,000, a disposal at a book value of 200,000 and depreciation of 800,000."},
 {"type":"calc","title":"The closing balance","lines":[
  ["Opening","5,000,000"],
  ["+ Capital expenditure","1,200,000"],
  ["- Disposal","(200,000)"],
  ["- Depreciation","(800,000)"],
  ["Closing","5,200,000"]]},
 {"type":"p","t":"On the timeline: 12 months in the first year, and a month flag of 1 inside the year and 0 outside it. The annual total is the month row multiplied by the year flag and then summed."},
 {"type":"calc","title":"From months to years","lines":[
  ["Monthly sales of 100,000, constant","12 months"],
  ["The flag for months inside the year","1 in each month"],
  ["Annual total = 100,000 x 12","1,200,000"],
  ["Add a new year","The flag shifts automatically"],
  ["With no formula edited","The model extends"]]},
 {"type":"note","t":"The reading: 5,200,000 comes from four lines on one row, and 1,200,000 from a row multiplied by a flag. A model that types totals loses the ability to extend."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["سنة مكتوبة كنص","تاريخ حقيقي"],
  ["إجمالي مكتوب يدويًا","جمع بعلم"],
  ["ربط بلا سطر مصدر واضح","سطر لكل بند"],
  ["حلقية بلا مفتاح","مفتاح تشغيل موثق"],
  ["أشهر بلا علم","علم داخل وخارج الفترة"]]},
 {"type":"p","t":"واحفظ أن الجدول الزمني يجيب عن ثلاثة أسئلة: متى يبدأ البند؟ متى ينتهي؟ وكم شهرًا وقع داخل السنة المالية؟ الإجابة عن الثلاثة في الأعلى تمنع أخطاء التقسيم الزمني."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A year typed as text","A real date"],
  ["A hand-typed total","A flag-based sum"],
  ["A link with no clear source row","One row per item"],
  ["Circularity with no switch","A documented switch"],
  ["Months with no flag","A flag inside and outside the period"]]},
 {"type":"p","t":"Remember that the timeline answers three questions: when does the item start, when does it end, and how many months fall inside the fiscal year? Answering all three at the top prevents timing errors."}]})

dump('cf4-03', CR_AR, CR_EN, "الجدول الزمني وربط الأوراق", "التواريخ والأعلام، والدلو الأفقي، وحل الحلقية",
 "The timeline and linking the workbook", "Dates and flags, the horizontal roll-forward, and resolving circularity",
 [{"t":"الزمن","kids":["تاريخ","شهر","سنة","علم"]},{"t":"الدلو","kids":["افتتاحي","إضافات","استبعاد","إهلاك"]},{"t":"الربط","kids":["سطر لكل بند","مصدر واحد","حلقية"]}],
 [{"t":"Time","kids":["Date","Month","Year","Flag"]},{"t":"Roll-forward","kids":["Opening","Additions","Disposals","Depreciation"]},{"t":"Linking","kids":["One row per item","Single source","Circularity"]}],
 S,
 [{"q":"رأس العمود الزمني يجب أن يكون:","opts":["تاريخًا حقيقيًا","نصًا","رقمًا","لونًا"],"a":0,"why":"لاستخراج السنة تلقائيًا."},
  {"q":"العلم (flag) يساوي:","opts":["١ داخل الفترة و٠ خارجها","رقمًا عشوائيًا","نصًا","تاريخًا"],"a":0,"why":"وظيفة العلم."},
  {"q":"٥٬٠٠٠٬٠٠٠ + ١٬٢٠٠٬٠٠٠ − ٢٠٠٬٠٠٠ − ٨٠٠٬٠٠٠ يساوي:","opts":["٥٬٢٠٠٬٠٠٠","٥٬٤٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠","٦٬٢٠٠٬٠٠٠"],"a":0,"why":"مجموع الدلو."},
  {"q":"١٠٠٬٠٠٠ × ١٢ يساوي:","opts":["١٬٢٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠","١٬٤٠٠٬٠٠٠","١٢٠٬٠٠٠"],"a":0,"why":"إجمالي السنة."},
  {"q":"الدلو الأفقي يشمل:","opts":["افتتاحي وإضافات واستبعاد وإهلاك","الافتتاحي فقط","الإهلاك فقط","الختامي فقط"],"a":0,"why":"بنية الدلو."},
  {"q":"الحلقية بين الفائدة والدين تُحل بـ:","opts":["مفتاح تشغيل أو رصيد الافتتاح","حذف الفائدة","إلغاء الدين","لا تُحل"],"a":0,"why":"حل موثق."},
  {"q":"إجمالي مكتوب يدويًا:","opts":["يمنع التمدد","يسرّع النموذج","يزيد الدقة","مطلوب"],"a":0,"why":"يفقد المرونة."},
  {"q":"الربط بين الأوراق يُكتب:","opts":["سطرًا لكل بند","بلا مصدر","بالنسخ اليدوي","بالصور"],"a":0,"why":"وضوح المصدر."}],
 [{"q":"The time header must be:","opts":["A real date","Text","A number","A colour"],"a":0,"why":"To derive the year automatically."},
  {"q":"A flag equals:","opts":["1 inside the period and 0 outside","A random number","Text","A date"],"a":0,"why":"The function of a flag."},
  {"q":"5,000,000 + 1,200,000 - 200,000 - 800,000 equals:","opts":["5,200,000","5,400,000","5,000,000","6,200,000"],"a":0,"why":"The roll-forward sum."},
  {"q":"100,000 x 12 equals:","opts":["1,200,000","1,000,000","1,400,000","120,000"],"a":0,"why":"The annual total."},
  {"q":"The horizontal roll-forward includes:","opts":["Opening, additions, disposals and depreciation","Only opening","Only depreciation","Only closing"],"a":0,"why":"The roll-forward structure."},
  {"q":"The debt and interest circularity is resolved with:","opts":["A switch or the opening balance","Deleting interest","Removing debt","It cannot be"],"a":0,"why":"A documented solution."},
  {"q":"A hand-typed total:","opts":["Prevents extension","Speeds the model","Improves accuracy","Is required"],"a":0,"why":"It loses flexibility."},
  {"q":"Linking between sheets is written:","opts":["One row per item","With no source","By manual copy","With images"],"a":0,"why":"A clear source."}],
 SRC_AR % "الجدول الزمني وربط الأوراق", SRC_EN % "the timeline and linking the workbook")

# ---- cf4-04 pivots, filtering, validation ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قبل أي تحليل، تُنظف البيانات: لا صفوف مكررة، ولا مسافات زائدة، ولا تواريخ نصية، ولا خلايا مدمجة. الجدول المحوري أداة تلخيص لا أداة تنظيف."},
 {"type":"table","title":"ثلاث خطوات","head":["الخطوة","الأداة"],"rows":[
  ["تنظيف","TRIM و CLEAN وإزالة التكرار"],
  ["تحقق","قائمة منسدلة تمنع إدخالًا خاطئًا"],
  ["تلخيص","جدول محوري أو SUMIFS"]]},
 {"type":"note","t":"قاعدة: كل جدول بيانات يُحوَّل إلى جدول منظم (Table) قبل التحليل، لأن النطاقات الثابتة تنكسر عند إضافة صف، والجدول المنظم يتمدد وحده."}],
 "en":[{"type":"p","t":"Before any analysis, clean the data: no duplicate rows, no trailing spaces, no text dates, no merged cells. A pivot table is a summarising tool rather than a cleaning tool."},
 {"type":"table","title":"Three steps","head":["Step","Tool"],"rows":[
  ["Clean","TRIM, CLEAN and remove duplicates"],
  ["Validate","A drop-down list that blocks a wrong entry"],
  ["Summarise","A pivot table or SUMIFS"]]},
 {"type":"note","t":"The rule: convert every data range into a structured Table before analysis, because fixed ranges break when a row is added while a Table extends itself."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"التحقق من صحة الإدخال هو أرخص وسيلة لمنع الخطأ: قائمة منسدلة للمناطق، وحد أعلى للمبلغ، وتاريخ لا يقبل نصًا. المنع أرخص من التصحيح بعد سنة."},
 {"type":"table","title":"أدوات التحقق","head":["الأداة","تمنع"],"rows":[
  ["قائمة منسدلة","كتابة اسم منطقة مختلف"],
  ["حد رقمي","مبلغًا خارج النطاق"],
  ["تاريخ إلزامي","تاريخًا نصيًا"],
  ["منع التكرار","رقم فاتورة مكرر"],
  ["خانة تحقق","فرقًا بين المصدر والملخص"]]},
 {"type":"p","t":"والجدول المحوري يلخص بسرعة لكنه لا يُستخدم مصدرًا للنموذج. النموذج يقرأ من الجدول الأصلي بـSUMIFS أو INDEX، لأن المحوري يحتاج تحديثًا يدويًا وقد يبقى قديمًا بلا أن يلاحظ أحد."},
 {"type":"note","t":"وسؤال متكرر: هل يكفي الجدول المحوري في التقرير الشهري؟ للتقرير نعم، وللنموذج لا. الفرق أن التقرير يُقرأ والنموذج يُحسب."}],
 "en":[{"type":"p","t":"Data validation is the cheapest way to prevent error: a drop-down for regions, an upper limit for an amount, a date field that rejects text. Prevention is cheaper than correction a year later."},
 {"type":"table","title":"Validation tools","head":["Tool","Prevents"],"rows":[
  ["A drop-down list","Typing a different region name"],
  ["A numeric limit","An amount outside the range"],
  ["A required date","A text date"],
  ["Duplicate blocking","A repeated invoice number"],
  ["A check cell","A gap between source and summary"]]},
 {"type":"p","t":"A pivot table summarises quickly but is not used as the model's source. The model reads from the original table with SUMIFS or INDEX, because a pivot needs a manual refresh and may stay stale unnoticed."},
 {"type":"note","t":"A recurring question: is a pivot enough for the monthly report? For a report yes, for a model no. The difference is that a report is read while a model is calculated."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"ملف مبيعات بألف صف: المنطقة أ ٦٠٠٬٠٠٠، والمنطقة ب ٤٠٠٬٠٠٠، والإجمالي من المصدر ١٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"التحقق من الملخص","lines":[
  ["إجمالي المصدر","١٬٠٠٠٬٠٠٠"],
  ["ملخص المنطقة أ","٦٠٠٬٠٠٠"],
  ["ملخص المنطقة ب","٤٠٠٬٠٠٠"],
  ["مجموع الملخصين","١٬٠٠٠٬٠٠٠"],
  ["فرق التحقق","صفر"]]},
 {"type":"p","t":"ولو ظهر صف بمنطقة مكتوبة «المنطقه أ» بهمزة مختلفة، لاختلف المجموع بـ٢٥٬٠٠٠، وهو خطأ إدخال لا خطأ حساب."},
 {"type":"calc","title":"أثر خطأ الإدخال","lines":[
  ["ملخص المنطقتين","٩٧٥٬٠٠٠"],
  ["المصدر","١٬٠٠٠٬٠٠٠"],
  ["الفرق","٢٥٬٠٠٠"],
  ["السبب","اسم منطقة غير مطابق"],
  ["الحل","قائمة منسدلة تمنع الكتابة الحرة"]]},
 {"type":"note","t":"القراءة: الفرق ٢٥٬٠٠٠ لم يكن في الحساب بل في التسمية. القائمة المنسدلة كانت ستمنعه قبل حدوثه، وهذا هو معنى أن المنع أرخص من التصحيح."}],
 "en":[{"type":"p","t":"A sales file with a thousand rows: region A 600,000, region B 400,000, and a source total of 1,000,000."},
 {"type":"calc","title":"Checking the summary","lines":[
  ["Source total","1,000,000"],
  ["Region A summary","600,000"],
  ["Region B summary","400,000"],
  ["Sum of the two summaries","1,000,000"],
  ["The check difference","Zero"]]},
 {"type":"p","t":"Had one row carried the region typed with a different character, the total would differ by 25,000, which is an input error rather than a calculation error."},
 {"type":"calc","title":"The effect of an input error","lines":[
  ["The two-region summary","975,000"],
  ["The source","1,000,000"],
  ["The difference","25,000"],
  ["The cause","A non-matching region name"],
  ["The fix","A drop-down that blocks free typing"]]},
 {"type":"note","t":"The reading: the 25,000 difference was in the naming rather than the calculation. A drop-down would have prevented it, which is what prevention being cheaper than correction means."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["جدول محوري مصدرًا للنموذج","المصدر الجدول الأصلي"],
  ["نطاق ثابت في الصيغة","جدول منظم"],
  ["خلايا مدمجة","خلايا منفصلة"],
  ["كتابة حرة للأسماء","قائمة منسدلة"],
  ["تحليل بلا تحقق","خانة تحقق"]]},
 {"type":"p","t":"واحفظ أن البيانات لا تُصدق لأنها كثيرة: ألف صف فيه صف مكتوب خطأ أسوأ من عشرين صفًا نظيفًا، لأن الخطأ يختفي في الحجم."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A pivot as the model's source","The original table as the source"],
  ["A fixed range in the formula","A structured Table"],
  ["Merged cells","Separate cells"],
  ["Free typing of names","A drop-down list"],
  ["Analysis with no check","A check cell"]]},
 {"type":"p","t":"Remember that data is not trustworthy because it is plentiful: a thousand rows with one mistyped is worse than twenty clean rows, because the error hides in the volume."}]})

dump('cf4-04', CR_AR, CR_EN, "الجداول المحورية والتصفية والتحقق", "تنظيف البيانات، ومنع الإدخال الخاطئ، والفرق بين التقرير والنموذج",
 "Pivot tables, filtering and validation", "Cleaning data, preventing bad input, and the difference between a report and a model",
 [{"t":"الخطوات","kids":["تنظيف","تحقق","تلخيص"]},{"t":"الأدوات","kids":["TRIM","منع التكرار","قائمة منسدلة","محوري"]},{"t":"الفرق","kids":["تقرير يُقرأ","نموذج يُحسب"]}],
 [{"t":"Steps","kids":["Clean","Validate","Summarise"]},{"t":"Tools","kids":["TRIM","Duplicate block","Drop-down","Pivot"]},{"t":"The difference","kids":["A report is read","A model is calculated"]}],
 S,
 [{"q":"قبل التحليل يجب:","opts":["تنظيف البيانات","بناء المخططات","كتابة التقرير","حذف الأعمدة"],"a":0,"why":"التنظيف أولًا."},
  {"q":"الجدول المحوري أداة:","opts":["تلخيص","تنظيف","تحقق","ربط"],"a":0,"why":"تلخيص لا تنظيف."},
  {"q":"٦٠٠٬٠٠٠ + ٤٠٠٬٠٠٠ يساوي:","opts":["١٬٠٠٠٬٠٠٠","٩٠٠٬٠٠٠","١٬١٠٠٬٠٠٠","٩٧٥٬٠٠٠"],"a":0,"why":"مجموع المنطقتين."},
  {"q":"الفرق ٢٥٬٠٠٠ بين ١٬٠٠٠٬٠٠٠ و٩٧٥٬٠٠٠ سببه:","opts":["اسم منطقة غير مطابق","خطأ في الجمع","خطأ في النسبة","خطأ في التاريخ"],"a":0,"why":"خطأ إدخال."},
  {"q":"القائمة المنسدلة:","opts":["تمنع الإدخال الخاطئ","تسرّع الحساب","تلخص البيانات","ترسم المخطط"],"a":0,"why":"منع لا علاج."},
  {"q":"استخدام المحوري مصدرًا للنموذج:","opts":["خطر بقاء البيانات قديمة","مطلوب","أسرع وأدق","محايد"],"a":0,"why":"يحتاج تحديثًا يدويًا."},
  {"q":"النطاق الثابت في الصيغة:","opts":["ينكسر عند إضافة صف","يتمدد تلقائيًا","أفضل من الجدول","مطلوب"],"a":0,"why":"الجدول المنظم يتمدد."},
  {"q":"بيانات كثيرة فيها خطأ:","opts":["يختفي الخطأ في الحجم","لا خطأ","أفضل من قليلة","لا تُفحص"],"a":0,"why":"الخطر يزيد."}],
 [{"q":"Before analysis you must:","opts":["Clean the data","Build the charts","Write the report","Delete columns"],"a":0,"why":"Cleaning first."},
  {"q":"A pivot table is a tool for:","opts":["Summarising","Cleaning","Validation","Linking"],"a":0,"why":"Summarising, not cleaning."},
  {"q":"600,000 + 400,000 equals:","opts":["1,000,000","900,000","1,100,000","975,000"],"a":0,"why":"The two regions."},
  {"q":"The 25,000 gap between 1,000,000 and 975,000 is caused by:","opts":["A non-matching region name","A sum error","A ratio error","A date error"],"a":0,"why":"An input error."},
  {"q":"A drop-down list:","opts":["Prevents a wrong entry","Speeds the calculation","Summarises data","Draws the chart"],"a":0,"why":"Prevention, not cure."},
  {"q":"Using a pivot as the model's source:","opts":["Risks stale data","Is required","Is faster and more accurate","Is neutral"],"a":0,"why":"It needs a manual refresh."},
  {"q":"A fixed range in a formula:","opts":["Breaks when a row is added","Extends automatically","Beats a Table","Is required"],"a":0,"why":"A Table extends itself."},
  {"q":"Plentiful data with an error:","opts":["Hides the error in the volume","Has no error","Is better than little data","Needs no check"],"a":0,"why":"The risk grows."}],
 SRC_AR % "الجداول المحورية والتصفية والتحقق", SRC_EN % "pivot tables, filtering and validation")

# ---- cf4-05 income statement ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قائمة الدخل تحكي كيف تحول الإيراد إلى ربح: تُطرح التكلفة المباشرة، ثم المصروف التشغيلي، ثم الإهلاك والفوائد والضريبة. وكل سطر يخبر عن شيء مختلف عن كفاءة النشاط."},
 {"type":"table","title":"السطور ومعناها","head":["السطر","ما يقيسه"],"rows":[
  ["الإيراد","حجم النشاط"],
  ["التكلفة المباشرة","كفاءة الإنتاج والتسعير"],
  ["المصروف التشغيلي","كفاءة الإدارة"],
  ["الإهلاك","استهلاك الأصول لا نقدًا"],
  ["الفوائد","تكلفة التمويل"],
  ["الضريبة","أثر التشريع"]]},
 {"type":"note","t":"قاعدة: EBITDA ليس نقدًا. هو ربح قبل الإهلاك والفوائد والضريبة، ولا يعني أن الشركة تملك هذا المبلغ في البنك."}],
 "en":[{"type":"p","t":"The income statement tells how revenue became profit: direct cost is deducted, then operating expense, then depreciation, interest and tax. Each line speaks about something different in the efficiency of the business."},
 {"type":"table","title":"The lines and their meaning","head":["Line","What it measures"],"rows":[
  ["Revenue","The scale of activity"],
  ["Direct cost","Production and pricing efficiency"],
  ["Operating expense","Management efficiency"],
  ["Depreciation","Asset consumption, not cash"],
  ["Interest","The cost of funding"],
  ["Tax","The effect of legislation"]]},
 {"type":"note","t":"The rule: EBITDA is not cash. It is profit before depreciation, interest and tax, and it does not mean the company holds that amount in the bank."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"كل رقم في القائمة يجب أن يكون مشتقًا من محرك: كمية × سعر، أو نسبة من الإيراد، أو رصيد × معدل. القائمة التي تُكتب أرقامها مباشرة لا تصلح لنموذج."},
 {"type":"table","title":"محركات شائعة","head":["البند","المحرك"],"rows":[
  ["الإيراد","كمية × سعر أو نمو سنوي"],
  ["التكلفة المباشرة","نسبة من الإيراد أو تكلفة الوحدة"],
  ["المصروف التشغيلي","عدد الموظفين × متوسط التكلفة"],
  ["الإهلاك","الرصيد × المعدل"],
  ["الفوائد","الدين × سعر الفائدة"],
  ["الضريبة","الربح قبل الضريبة × المعدل"]]},
 {"type":"p","t":"والتحليل بالحجم المشترك (common size) يجعل القائمة قابلة للمقارنة: كل بند كنسبة من الإيراد. وهو يكشف تغير الهيكل حتى لو تغير الحجم كله."},
 {"type":"note","t":"وسؤال متكرر: هل يُضاف الإهلاك مرة أخرى إلى صافي الدخل؟ في قائمة التدفقات النقدية نعم لأنه مصروف غير نقدي، وفي قائمة الدخل لا لأنه مصروف حقيقي."}],
 "en":[{"type":"p","t":"Every figure in the statement must be derived from a driver: quantity x price, a percentage of revenue, or a balance x a rate. A statement with typed figures is not usable in a model."},
 {"type":"table","title":"Common drivers","head":["Line","Driver"],"rows":[
  ["Revenue","Quantity x price, or annual growth"],
  ["Direct cost","A percentage of revenue or a unit cost"],
  ["Operating expense","Headcount x average cost"],
  ["Depreciation","Balance x rate"],
  ["Interest","Debt x interest rate"],
  ["Tax","Profit before tax x rate"]]},
 {"type":"p","t":"Common size analysis makes the statement comparable: each line as a percentage of revenue. It reveals a change in structure even where the whole scale changed."},
 {"type":"note","t":"A recurring question: is depreciation added back to net income? In the cash flow statement yes, because it is a non-cash expense; in the income statement no, because it is a real expense."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"إيراد ١٠٬٠٠٠٬٠٠٠، تكلفة مباشرة ٦٬٠٠٠٬٠٠٠، مصروف تشغيلي ٢٬٢٠٠٬٠٠٠، إهلاك ٥٠٠٬٠٠٠، فوائد ٣٠٠٬٠٠٠، ضريبة ٢٢٫٥٪."},
 {"type":"calc","title":"بناء القائمة","lines":[
  ["الإيراد","١٠٬٠٠٠٬٠٠٠"],
  ["التكلفة المباشرة","(٦٬٠٠٠٬٠٠٠)"],
  ["الهامش الإجمالي","٤٬٠٠٠٬٠٠٠"],
  ["المصروف التشغيلي","(٢٬٢٠٠٬٠٠٠)"],
  ["EBITDA","١٬٨٠٠٬٠٠٠"]]},
 {"type":"calc","title":"إلى صافي الدخل","lines":[
  ["الإهلاك","(٥٠٠٬٠٠٠)"],
  ["EBIT","١٬٣٠٠٬٠٠٠"],
  ["الفوائد","(٣٠٠٬٠٠٠)"],
  ["الربح قبل الضريبة","١٬٠٠٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","(٢٢٥٬٠٠٠)"],
  ["صافي الدخل","٧٧٥٬٠٠٠"]]},
 {"type":"calc","title":"بالنسبة إلى الإيراد","lines":[
  ["الهامش الإجمالي = ٤٬٠٠٠ ÷ ١٠٬٠٠٠","٤٠٪"],
  ["هامش EBITDA = ١٬٨٠٠ ÷ ١٠٬٠٠٠","١٨٪"],
  ["هامش EBIT","١٣٪"],
  ["هامش صافي الدخل = ٧٧٥ ÷ ١٠٬٠٠٠","٧٫٧٥٪"],
  ["القراءة","كل ١٠٠ إيراد تتحول إلى ٧٫٧٥ ربحًا"]]},
 {"type":"note","t":"القراءة: ٧٧٥٬٠٠٠ ناتجة من ستة سطور، و٧٫٧٥٪ هي نسبة الربح. ومن ينظر إلى EBITDA ١٨٪ وحده يظن الشركة أكثر ربحية مما هي."}],
 "en":[{"type":"p","t":"Revenue 10,000,000, direct cost 6,000,000, operating expense 2,200,000, depreciation 500,000, interest 300,000 and tax at 22.5%."},
 {"type":"calc","title":"Building the statement","lines":[
  ["Revenue","10,000,000"],
  ["Direct cost","(6,000,000)"],
  ["Gross margin","4,000,000"],
  ["Operating expense","(2,200,000)"],
  ["EBITDA","1,800,000"]]},
 {"type":"calc","title":"To net income","lines":[
  ["Depreciation","(500,000)"],
  ["EBIT","1,300,000"],
  ["Interest","(300,000)"],
  ["Profit before tax","1,000,000"],
  ["Tax at 22.5%","(225,000)"],
  ["Net income","775,000"]]},
 {"type":"calc","title":"As a share of revenue","lines":[
  ["Gross margin = 4,000 / 10,000","40%"],
  ["EBITDA margin = 1,800 / 10,000","18%"],
  ["EBIT margin","13%"],
  ["Net margin = 775 / 10,000","7.75%"],
  ["The reading","Every 100 of revenue becomes 7.75 of profit"]]},
 {"type":"note","t":"The reading: 775,000 comes from six lines, and 7.75% is the profit ratio. Looking only at an 18% EBITDA margin makes the company look more profitable than it is."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["EBITDA نقد","ليس نقدًا"],
  ["الإهلاك يُضاف في قائمة الدخل","يبقى مصروفًا"],
  ["الفوائد مصروف تشغيلي","بند تمويلي"],
  ["أرقام مكتوبة بلا محرك","نسبة أو كمية × سعر"],
  ["الضريبة على EBITDA","على الربح قبل الضريبة"]]},
 {"type":"p","t":"واحفظ أن كل سطر يجيب عن سؤال مختلف: الهامش الإجمالي عن التسعير، وEBITDA عن التشغيل، وEBIT عن الأصول، وصافي الدخل عن المساهم. من يخلط بينها يفسر الأداء خطأ."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["EBITDA is cash","It is not cash"],
  ["Depreciation is added back in the income statement","It stays an expense"],
  ["Interest is an operating expense","A financing line"],
  ["Figures typed with no driver","A percentage or quantity x price"],
  ["Tax on EBITDA","On profit before tax"]]},
 {"type":"p","t":"Remember that each line answers a different question: gross margin about pricing, EBITDA about operations, EBIT about assets, net income about the shareholder. Mixing them misreads performance."}]})

dump('cf4-05', CR_AR, CR_EN, "قائمة الدخل: من الإيراد إلى صافي الدخل", "المحركات، والهوامش، والتحليل بالحجم المشترك",
 "The income statement: revenue to net income", "Drivers, margins, and common size analysis",
 [{"t":"السطور","kids":["إيراد","تكلفة مباشرة","تشغيلي","إهلاك","فوائد","ضريبة"]},{"t":"المحركات","kids":["كمية × سعر","نسبة","رصيد × معدل"]},{"t":"الهوامش","kids":["إجمالي","EBITDA","EBIT","صافي"]}],
 [{"t":"Lines","kids":["Revenue","Direct cost","Operating","Depreciation","Interest","Tax"]},{"t":"Drivers","kids":["Quantity x price","Percentage","Balance x rate"]},{"t":"Margins","kids":["Gross","EBITDA","EBIT","Net"]}],
 S,
 [{"q":"EBITDA يعني:","opts":["ربحًا قبل الإهلاك والفوائد والضريبة","نقدًا في البنك","صافي الدخل","إجمالي الربح"],"a":0,"why":"ليس نقدًا."},
  {"q":"إيراد ١٠٬٠٠٠٬٠٠٠ وتكلفة ٦٬٠٠٠٬٠٠٠ يعني هامشًا إجماليًا:","opts":["٤٬٠٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٢٬٢٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠"],"a":0,"why":"الفرق."},
  {"q":"٤٬٠٠٠٬٠٠٠ − ٢٬٢٠٠٬٠٠٠ يساوي:","opts":["١٬٨٠٠٬٠٠٠","٢٬٢٠٠٬٠٠٠","١٬٣٠٠٬٠٠٠","٥٠٠٬٠٠٠"],"a":0,"why":"EBITDA."},
  {"q":"١٬٨٠٠٬٠٠٠ − ٥٠٠٬٠٠٠ يساوي:","opts":["١٬٣٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠","٧٧٥٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"EBIT."},
  {"q":"الضريبة ٢٢٫٥٪ على ١٬٠٠٠٬٠٠٠ تساوي:","opts":["٢٢٥٬٠٠٠","٢٥٠٬٠٠٠","١٠٠٬٠٠٠","٣٠٠٬٠٠٠"],"a":0,"why":"٢٢٫٥٪."},
  {"q":"صافي الدخل في المثال:","opts":["٧٧٥٬٠٠٠","١٬٠٠٠٬٠٠٠","٨٠٠٬٠٠٠","٧٥٠٬٠٠٠"],"a":0,"why":"١٬٠٠٠ − ٢٢٥."},
  {"q":"هامش صافي الدخل:","opts":["٧٫٧٥٪","١٨٪","٤٠٪","١٣٪"],"a":0,"why":"٧٧٥ ÷ ١٠٬٠٠٠."},
  {"q":"الفوائد في قائمة الدخل:","opts":["بند تمويلي","مصروف تشغيلي","إيراد","ضريبة"],"a":0,"why":"تمويل لا تشغيل."}],
 [{"q":"EBITDA means:","opts":["Profit before depreciation, interest and tax","Cash in the bank","Net income","Gross profit"],"a":0,"why":"Not cash."},
  {"q":"Revenue of 10,000,000 with cost of 6,000,000 gives gross margin of:","opts":["4,000,000","6,000,000","2,200,000","1,800,000"],"a":0,"why":"The difference."},
  {"q":"4,000,000 - 2,200,000 equals:","opts":["1,800,000","2,200,000","1,300,000","500,000"],"a":0,"why":"EBITDA."},
  {"q":"1,800,000 - 500,000 equals:","opts":["1,300,000","1,800,000","775,000","1,000,000"],"a":0,"why":"EBIT."},
  {"q":"Tax at 22.5% on 1,000,000 is:","opts":["225,000","250,000","100,000","300,000"],"a":0,"why":"22.5%."},
  {"q":"Net income in the example is:","opts":["775,000","1,000,000","800,000","750,000"],"a":0,"why":"1,000 - 225."},
  {"q":"The net margin is:","opts":["7.75%","18%","40%","13%"],"a":0,"why":"775 / 10,000."},
  {"q":"Interest in the income statement is:","opts":["A financing line","An operating expense","Revenue","Tax"],"a":0,"why":"Financing, not operating."}],
 SRC_AR % "قائمة الدخل: من الإيراد إلى صافي الدخل", SRC_EN % "the income statement: revenue to net income")
