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

# ---- cf4-01 Excel for analysts ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"إكسيل للمحلل ليس برنامج حساب، بل أداة بناء نموذج يفهمه غيرك بعد سنة. ولذلك المرجع الصحيح والاسم المعرّف والدالة المناسبة أهم من سرعة الكتابة."},
 {"type":"table","title":"ثلاث أدوات تحل معظم العمل","head":["الأداة","الاستخدام"],"rows":[
  ["مرجع مطلق $","تثبيت خلية أو صف عند النسخ"],
  ["INDEX و MATCH","بحث مرن لا يعتمد على ترتيب الأعمدة"],
  ["SUMIFS","جمع بشرط أو أكثر"],
  ["IFERROR","منع رسائل الخطأ من الظهور في التقرير"]]},
 {"type":"note","t":"قاعدة: كل خلية إدخال تُلوَّن بلون مختلف عن الصيغة. النموذج الذي لا يفرّق بين ما تكتبه وما يحسبه يُخطئ فيه من يقرأه."}],
 "en":[{"type":"p","t":"Excel for an analyst is not a calculator but a tool for building a model someone else can understand a year later. Correct references, defined names and the right function matter more than typing speed."},
 {"type":"table","title":"Three tools that do most of the work","head":["Tool","Use"],"rows":[
  ["An absolute reference $","Locks a cell or row when copying"],
  ["INDEX and MATCH","Flexible lookup independent of column order"],
  ["SUMIFS","Summing on one or more conditions"],
  ["IFERROR","Keeps error messages out of a report"]]},
 {"type":"note","t":"The rule: every input cell is coloured differently from a formula. A model that does not separate what you type from what it calculates is a model someone will get wrong."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"النموذج الجيد يُقرأ من أعلى لأسفل ومن اليسار لليمين: نفس ترتيب القوائم المالية في كل ورقة، وسطر واحد لكل منطق، وصيغة واحدة تُنسخ على السطر كله بلا استثناءات."},
 {"type":"table","title":"قواعد لا تُخالف","head":["القاعدة","السبب"],"rows":[
  ["لا أرقام مكتوبة داخل الصيغة","تغييرها يحتاج بحثًا في كل خلية"],
  ["سطر واحد لكل حساب","تسهيل المراجعة والتدقيق"],
  ["أسماء معرّفة للمعدلات","قراءة أسهل وتغيير من موضع واحد"],
  ["تحقق من الاتساق في الأعلى","كشف الخطأ قبل أن ينتشر"],
  ["حماية الورقة","منع الكتابة على الصيغ"]]},
 {"type":"p","t":"والدوال المالية تُبنى على افتراضات لا على نتائج: معدل النمو، والهامش، ودورة التحصيل. النموذج الذي يكتب النتيجة مباشرة لا يستطيع الإجابة على «ماذا لو»."},
 {"type":"note","t":"وسؤال متكرر: هل VLOOKUP كافية؟ تعمل، لكنها تتعطل عند إضافة عمود. INDEX و MATCH تبقى صحيحة، ولهذا تُفضّل في النماذج التي ستُحدَّث."}],
 "en":[{"type":"p","t":"A good model reads top to bottom and left to right: the same order as the statements on every sheet, one row per logic, and one formula copied across the row with no exceptions."},
 {"type":"table","title":"Rules not to break","head":["Rule","Reason"],"rows":[
  ["No numbers typed inside a formula","Changing them means hunting every cell"],
  ["One row per calculation","Easier review and audit"],
  ["Defined names for rates","Easier reading, one place to change"],
  ["A consistency check at the top","Catches the error before it spreads"],
  ["Sheet protection","Prevents writing over formulas"]]},
 {"type":"p","t":"Financial functions are built on assumptions rather than results: growth rate, margin, collection period. A model that types the result directly cannot answer a what-if question."},
 {"type":"note","t":"A recurring question: is VLOOKUP enough? It works, but it breaks when a column is inserted. INDEX and MATCH stay correct, which is why they are preferred in models that will be updated."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"جدول مبيعات بأربعة صفوف: منتج أ ٤٠٠٬٠٠٠، منتج ب ٢٥٠٬٠٠٠، منتج ج ١٥٠٬٠٠٠، منتج د ٢٠٠٬٠٠٠، والهامش الإجمالي ٤٠٪ والتكاليف الثابتة ٣٠٠٬٠٠٠."},
 {"type":"calc","title":"من الجدول إلى النتيجة","lines":[
  ["إجمالي المبيعات = SUM","١٬٠٠٠٬٠٠٠"],
  ["الهامش الإجمالي ٤٠٪","٤٠٠٬٠٠٠"],
  ["التكاليف الثابتة","(٣٠٠٬٠٠٠)"],
  ["الربح التشغيلي","١٠٠٬٠٠٠"],
  ["هامش الربح = ١٠٠ ÷ ١٬٠٠٠","١٠٪"]]},
 {"type":"p","t":"ولو أردت مبيعات منتج أ فقط بشرط المنطقة «الوسطى»، فالصيغة SUMIFS تجمع بشرطين بلا فرز يدوي، والناتج يتغير تلقائيًا عند تغيير الشرط."},
 {"type":"calc","title":"التحقق من الاتساق","lines":[
  ["مجموع الصفوف","١٬٠٠٠٬٠٠٠"],
  ["الإجمالي المستخدم في قائمة الدخل","١٬٠٠٠٬٠٠٠"],
  ["فرق التحقق","صفر"],
  ["إن ظهر فرق","خطأ في الربط لا في الحساب"],
  ["القاعدة","خانة تحقق واحدة تكشف عشرين خطأ"]]},
 {"type":"note","t":"القراءة: النتيجة ١٠٠٬٠٠٠ لا تُكتب بل تُحسب من الافتراضات. وخانة تحقق بصفر تعني أن الأرقام مربوطة، لا أنها صحيحة بالضرورة."}],
 "en":[{"type":"p","t":"A sales table with four rows: product A 400,000, B 250,000, C 150,000 and D 200,000, with a gross margin of 40% and fixed costs of 300,000."},
 {"type":"calc","title":"From the table to the result","lines":[
  ["Total sales = SUM","1,000,000"],
  ["Gross margin at 40%","400,000"],
  ["Fixed costs","(300,000)"],
  ["Operating profit","100,000"],
  ["Profit margin = 100 / 1,000","10%"]]},
 {"type":"p","t":"To total product A for the central region only, SUMIFS adds on two conditions with no manual sorting, and the result changes automatically when a condition changes."},
 {"type":"calc","title":"The consistency check","lines":[
  ["Sum of the rows","1,000,000"],
  ["The total used in the income statement","1,000,000"],
  ["The check difference","Zero"],
  ["If a difference appears","A linking error, not a calculation error"],
  ["The rule","One check cell catches twenty errors"]]},
 {"type":"note","t":"The reading: the 100,000 is calculated from the assumptions rather than typed. And a check cell at zero means the numbers are linked, not that they are right."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["أرقام مكتوبة داخل الصيغة","مرجع إلى خلية"],
  ["VLOOKUP في نموذج يتغير","INDEX و MATCH"],
  ["نسخ صيغة بمرجع نسبي خطأ","مرجع مطلق"],
  ["إخفاء الخطأ بـ IFERROR بلا فحص","فحص السبب أولًا"],
  ["ورقة بلا تحقق","خانة تحقق إلزامية"]]},
 {"type":"p","t":"واحفظ ثلاثية النموذج النظيف: إدخال ملوّن، صيغة موحدة على السطر، تحقق بصفر. من التزم بها يستطيع أن يسلّم النموذج لغيره بلا شرح."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Numbers typed inside a formula","A reference to a cell"],
  ["VLOOKUP in a model that changes","INDEX and MATCH"],
  ["Copying a formula with the wrong relative reference","An absolute reference"],
  ["Hiding an error with IFERROR and no check","Find the cause first"],
  ["A sheet with no check","A mandatory check cell"]]},
 {"type":"p","t":"Remember the clean model triad: coloured inputs, one formula across the row, a check at zero. Anyone who keeps it can hand the model to someone else without explaining it."}]})

dump('cf4-01', CR_AR, CR_EN, "إكسيل للمحلل: المراجع والدوال والتحكم", "المرجع المطلق، والبحث المرن، والدوال الشرطية، وخانة التحقق",
 "Excel for analysts: references, functions and control", "Absolute references, flexible lookups, conditional functions and the check cell",
 [{"t":"الأدوات","kids":["مرجع مطلق","INDEX/MATCH","SUMIFS","IFERROR"]},{"t":"القواعد","kids":["إدخال ملوّن","سطر لكل حساب","أسماء معرّفة"]},{"t":"التحقق","kids":["خانة صفر","حماية","مراجعة"]}],
 [{"t":"Tools","kids":["Absolute ref","INDEX/MATCH","SUMIFS","IFERROR"]},{"t":"Rules","kids":["Coloured inputs","One row per logic","Defined names"]},{"t":"Control","kids":["Zero check","Protection","Review"]}],
 S,
 [{"q":"المرجع المطلق يُستخدم لـ:","opts":["تثبيت خلية عند النسخ","تغيير الصيغة","حذف الصف","تلوين الخلية"],"a":0,"why":"تثبيت المرجع."},
  {"q":"INDEX و MATCH أفضل من VLOOKUP لأنها:","opts":["لا تعتمد على ترتيب الأعمدة","أسرع دائمًا","أقصر","تعمل بلا بيانات"],"a":0,"why":"مرونة البحث."},
  {"q":"SUMIFS تجمع:","opts":["بشرط أو أكثر","بلا شرط","بالفرز فقط","باللون"],"a":0,"why":"جمع شرطي."},
  {"q":"٤٠٠ + ٢٥٠ + ١٥٠ + ٢٠٠ يساوي:","opts":["١٬٠٠٠","٩٠٠","١٬١٠٠","٩٥٠"],"a":0,"why":"مجموع المبيعات (بالآلاف)."},
  {"q":"هامش ٤٠٪ على ١٬٠٠٠٬٠٠٠ وتكاليف ثابتة ٣٠٠٬٠٠٠ يعني ربحًا:","opts":["١٠٠٬٠٠٠","٤٠٠٬٠٠٠","٧٠٠٬٠٠٠","٥٠٬٠٠٠"],"a":0,"why":"٤٠٠ − ٣٠٠."},
  {"q":"خانة تحقق بصفر تعني:","opts":["الأرقام مربوطة","الأرقام صحيحة","لا أخطاء","النموذج مكتمل"],"a":0,"why":"ربط لا صحة."},
  {"q":"كتابة رقم داخل الصيغة:","opts":["تصعّب التحديث","تسهّل المراجعة","مطلوبة","محايدة"],"a":0,"why":"تغييرها يحتاج بحثًا."},
  {"q":"IFERROR بلا فحص السبب:","opts":["تخفي الخطأ","تحل الخطأ","تحسّن الدقة","مطلوبة"],"a":0,"why":"إخفاء لا حل."}],
 [{"q":"An absolute reference is used to:","opts":["Lock a cell when copying","Change the formula","Delete the row","Colour the cell"],"a":0,"why":"Locking the reference."},
  {"q":"INDEX and MATCH beat VLOOKUP because they:","opts":["Do not depend on column order","Are always faster","Are shorter","Work without data"],"a":0,"why":"Flexible lookup."},
  {"q":"SUMIFS sums:","opts":["On one or more conditions","With no condition","By sorting only","By colour"],"a":0,"why":"Conditional summing."},
  {"q":"400 + 250 + 150 + 200 equals:","opts":["1,000","900","1,100","950"],"a":0,"why":"Total sales in thousands."},
  {"q":"A 40% margin on 1,000,000 with fixed costs of 300,000 gives profit of:","opts":["100,000","400,000","700,000","50,000"],"a":0,"why":"400 - 300."},
  {"q":"A check cell at zero means:","opts":["The numbers are linked","The numbers are right","There are no errors","The model is complete"],"a":0,"why":"Linking, not correctness."},
  {"q":"Typing a number inside a formula:","opts":["Makes updating harder","Makes review easier","Is required","Is neutral"],"a":0,"why":"Changing it needs a hunt."},
  {"q":"IFERROR without finding the cause:","opts":["Hides the error","Solves it","Improves accuracy","Is required"],"a":0,"why":"Concealment, not a fix."}],
 SRC_AR % "إكسيل للمحلل: المراجع والدوال والتحكم", SRC_EN % "Excel for analysts: references, functions and control")

# ---- cf4-02 modeling best practice ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"النموذج المالي الجيد ليس الذي يعطي رقمًا، بل الذي يستطيع شخص آخر أن يتبعه ويصححه. والبنية والتنسيق ليسا تجميلًا بل جزءًا من الدقة."},
 {"type":"table","title":"ثلاث ركائز","head":["الركيزة","المعنى"],"rows":[
  ["بنية","أوراق بترتيب منطقي: افتراضات، بيانات، حسابات، مخرجات"],
  ["تنسيق","ألوان وأرقام ووحدات متسقة"],
  ["تحكم","خانات تحقق وسياسة أخطاء"]]},
 {"type":"note","t":"قاعدة: النموذج الذي لا يعرف قارئه من أين يبدأ ليس نموذجًا، بل جدولًا كبيرًا. ورقة الافتراضات أولًا هي ما يجعل النموذج قابلًا للنقاش."}],
 "en":[{"type":"p","t":"A good financial model is not the one that produces a number but the one another person can follow and correct. Structure and formatting are part of accuracy, not decoration."},
 {"type":"table","title":"Three pillars","head":["Pillar","Meaning"],"rows":[
  ["Structure","Sheets in a logical order: assumptions, data, calculations, outputs"],
  ["Formatting","Consistent colours, numbers and units"],
  ["Control","Check cells and an error policy"]]},
 {"type":"note","t":"The rule: a model whose reader does not know where to start is not a model but a large table. An assumptions sheet first is what makes it discussable."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"الألوان في النماذج ليست ذوقًا: أزرق للإدخال، أسود للصيغة، أخضر للربط بين الأوراق. من يفتح النموذج يعرف فورًا ما يمكن تغييره وما لا يُلمس."},
 {"type":"table","title":"معايير عملية","head":["المعيار","التطبيق"],"rows":[
  ["لون الإدخال","أزرق وخط رفيع"],
  ["لون الصيغة","أسود"],
  ["الربط بين الأوراق","أخضر"],
  ["الأرقام","وحدات موحدة وآلاف أو ملايين"],
  ["الوقت","سنة في العمود أو في الصف لا الاثنان"],
  ["التحقق","سطر أعلى الورقة يظهر صفرًا"]]},
 {"type":"p","t":"والقاعدة الأهم: لا صيغة تُكتب مرتين. إن احتجت الحساب نفسه في ورقتين، فاكتبه في ورقة الحسابات واربط به. النسخ المزدوج هو مصدر كل تناقض لاحق."},
 {"type":"note","t":"وسؤال متكرر: هل التنسيق الشرطي مطلوب؟ ليس إلزاميًا لكنه يكشف الأخطاء بصريًا: خانة تحقق حمراء عند الفرق، وحدود إنفاق حمراء عند التجاوز."}],
 "en":[{"type":"p","t":"Colours in a model are not taste: blue for input, black for formula, green for a link between sheets. Whoever opens the model immediately knows what may be changed and what must not be touched."},
 {"type":"table","title":"Practical standards","head":["Standard","Application"],"rows":[
  ["Input colour","Blue, thin font"],
  ["Formula colour","Black"],
  ["Cross-sheet link","Green"],
  ["Numbers","Consistent units, thousands or millions"],
  ["Time","Years in columns or in rows, never both"],
  ["Check","A line at the top of the sheet showing zero"]]},
 {"type":"p","t":"The most important rule: never write the same formula twice. If the calculation is needed on two sheets, write it on the calculations sheet and link to it. Duplicated logic is the source of every later inconsistency."},
 {"type":"note","t":"A recurring question: is conditional formatting required? Not compulsory, but it exposes errors visually: a red check cell when a difference appears, red limits when spending is breached."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"نموذج بسيط: إيراد ٢٬٠٠٠٬٠٠٠، تكلفة متغيرة ٦٠٪، تكاليف ثابتة ٥٠٠٬٠٠٠، وإهلاك ١٠٠٬٠٠٠، وفوائد ٥٠٬٠٠٠، ومعدل ضريبة ٢٢٫٥٪."},
 {"type":"calc","title":"من الافتراضات إلى صافي الدخل","lines":[
  ["الإيراد","٢٬٠٠٠٬٠٠٠"],
  ["التكلفة المتغيرة ٦٠٪","(١٬٢٠٠٬٠٠٠)"],
  ["الهامش الإجمالي","٨٠٠٬٠٠٠"],
  ["التكاليف الثابتة","(٥٠٠٬٠٠٠)"],
  ["EBITDA","٣٠٠٬٠٠٠"]]},
 {"type":"calc","title":"تكملة القائمة","lines":[
  ["الإهلاك","(١٠٠٬٠٠٠)"],
  ["EBIT","٢٠٠٬٠٠٠"],
  ["الفوائد","(٥٠٬٠٠٠)"],
  ["الربح قبل الضريبة","١٥٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","(٣٣٬٧٥٠)"],
  ["صافي الدخل","١١٦٬٢٥٠"]]},
 {"type":"p","t":"وخانة التحقق: مجموع بنود قائمة الدخل ناقص صافي الدخل = صفر. ولو تغيّر أي افتراض في ورقة الافتراضات، تتغير النتيجة كلها بلا تعديل صيغة."},
 {"type":"note","t":"القراءة: ١١٦٬٢٥٠ ناتج سلسلة كاملة، وأي رقم فيها مكتوب يدويًا يقطع السلسلة. النموذج الجيد يجعل تغيير الافتراض هو الطريقة الوحيدة للتغيير."}],
 "en":[{"type":"p","t":"A simple model: revenue 2,000,000, variable cost 60%, fixed costs 500,000, depreciation 100,000, interest 50,000 and a tax rate of 22.5%."},
 {"type":"calc","title":"From assumptions to net income","lines":[
  ["Revenue","2,000,000"],
  ["Variable cost at 60%","(1,200,000)"],
  ["Gross margin","800,000"],
  ["Fixed costs","(500,000)"],
  ["EBITDA","300,000"]]},
 {"type":"calc","title":"Completing the statement","lines":[
  ["Depreciation","(100,000)"],
  ["EBIT","200,000"],
  ["Interest","(50,000)"],
  ["Profit before tax","150,000"],
  ["Tax at 22.5%","(33,750)"],
  ["Net income","116,250"]]},
 {"type":"p","t":"And the check cell: the sum of the income statement lines less net income equals zero. If an assumption changes on the assumptions sheet, the whole result changes with no formula edited."},
 {"type":"note","t":"The reading: 116,250 is the product of a complete chain, and any figure typed by hand breaks it. A good model makes changing the assumption the only way to change the answer."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["حساب مكرر في ورقتين","حساب واحد وربط"],
  ["ألوان بلا معنى","أزرق إدخال وأسود صيغة وأخضر ربط"],
  ["وحدات مختلطة","وحدة واحدة في النموذج"],
  ["سنة في العمود والصف معًا","اتجاه زمني واحد"],
  ["لا خانة تحقق","تحقق إلزامي"]]},
 {"type":"p","t":"واحفظ أن التنسيق جزء من الدقة: رقم بلا وحدة أو بآلاف في مكان وملايين في آخر يُنتج قرارًا خاطئًا حتى لو كانت الصيغة صحيحة."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["The same calculation on two sheets","One calculation and a link"],
  ["Colours with no meaning","Blue input, black formula, green link"],
  ["Mixed units","One unit across the model"],
  ["Years in both columns and rows","One time direction"],
  ["No check cell","A mandatory check"]]},
 {"type":"p","t":"Remember that formatting is part of accuracy: a figure with no unit, or thousands in one place and millions in another, produces a wrong decision even where the formula is right."}]})

dump('cf4-02', CR_AR, CR_EN, "أفضل ممارسات النمذجة: البنية والتنسيق والألوان", "ترتيب الأوراق، وشيفرة الألوان، ومنع تكرار الحساب",
 "Modeling best practice: structure, formatting and colour code", "Sheet order, the colour code, and never duplicating a calculation",
 [{"t":"البنية","kids":["افتراضات","بيانات","حسابات","مخرجات"]},{"t":"التنسيق","kids":["ألوان","وحدات","اتجاه زمني"]},{"t":"التحكم","kids":["تحقق","حماية","مراجعة"]}],
 [{"t":"Structure","kids":["Assumptions","Data","Calculations","Outputs"]},{"t":"Formatting","kids":["Colours","Units","Time direction"]},{"t":"Control","kids":["Checks","Protection","Review"]}],
 S,
 [{"q":"ترتيب الأوراق المنطقي يبدأ بـ:","opts":["الافتراضات","المخرجات","الرسوم","الملخص"],"a":0,"why":"الافتراضات أولًا."},
  {"q":"لون الإدخال في النماذج:","opts":["أزرق","أسود","أخضر","أحمر"],"a":0,"why":"شيفرة الألوان."},
  {"q":"لون الربط بين الأوراق:","opts":["أخضر","أزرق","أسود","أصفر"],"a":0,"why":"الربط أخضر."},
  {"q":"إيراد ٢٬٠٠٠٬٠٠٠ وتكلفة ٦٠٪ تعني هامشًا إجماليًا:","opts":["٨٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٦٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"٤٠٪ من ٢ مليون."},
  {"q":"EBITDA في المثال:","opts":["٣٠٠٬٠٠٠","٨٠٠٬٠٠٠","٢٠٠٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"٨٠٠ − ٥٠٠."},
  {"q":"صافي الدخل في المثال:","opts":["١١٦٬٢٥٠","١٥٠٬٠٠٠","١٠٠٬٠٠٠","١٢٥٬٠٠٠"],"a":0,"why":"١٥٠ − ٣٣٬٧٥٠."},
  {"q":"تكرار الحساب في ورقتين:","opts":["مصدر تناقض","مطلوب","محايد","يزيد الدقة"],"a":0,"why":"حساب واحد وربط."},
  {"q":"خانة التحقق توضع:","opts":["أعلى الورقة","في نهاية الملف","خارج الملف","لا توضع"],"a":0,"why":"لتكشف الخطأ مبكرًا."}],
 [{"q":"The logical sheet order starts with:","opts":["Assumptions","Outputs","Charts","The summary"],"a":0,"why":"Assumptions first."},
  {"q":"The input colour in models is:","opts":["Blue","Black","Green","Red"],"a":0,"why":"The colour code."},
  {"q":"The colour for a cross-sheet link is:","opts":["Green","Blue","Black","Yellow"],"a":0,"why":"Links are green."},
  {"q":"Revenue of 2,000,000 at a 60% variable cost gives gross margin of:","opts":["800,000","1,200,000","600,000","1,000,000"],"a":0,"why":"40% of 2 million."},
  {"q":"EBITDA in the example is:","opts":["300,000","800,000","200,000","100,000"],"a":0,"why":"800 - 500."},
  {"q":"Net income in the example is:","opts":["116,250","150,000","100,000","125,000"],"a":0,"why":"150 - 33,750."},
  {"q":"Duplicating a calculation on two sheets is:","opts":["A source of inconsistency","Required","Neutral","More accurate"],"a":0,"why":"One calculation and a link."},
  {"q":"The check cell goes:","opts":["At the top of the sheet","At the end of the file","Outside the file","Nowhere"],"a":0,"why":"To catch the error early."}],
 SRC_AR % "أفضل ممارسات النمذجة: البنية والتنسيق والألوان", SRC_EN % "modeling best practice: structure, formatting and colour code")
