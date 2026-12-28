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

dump('cf4-22', CR_AR, CR_EN, "عرض النتائج على أصحاب القرار", "رسالة أولًا، ثم الأدلة، ثم التوصية بحدودها",
 "Presenting results to stakeholders", "The message first, then the evidence, then the recommendation with its limits",
 [{"t":"البنية","kids":["الرسالة","الأدلة","التوصية"]},{"t":"العرض","kids":["شريحة واحدة","مخطط واحد","رقم واحد"]},{"t":"الأسئلة","kids":["الحساسية","الافتراضات","المصدر"]}],
 [{"t":"Structure","kids":["Message","Evidence","Recommendation"]},{"t":"Delivery","kids":["One slide","One chart","One number"]},{"t":"Questions","kids":["Sensitivity","Assumptions","Source"]}],
 [{"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
  {"type":"p","t":"العرض ليس سردًا لما فعلته، بل جواب على سؤال القرار: ماذا نفعل؟ وبكم؟ وما الذي يقلب الجواب؟"},
  {"type":"table","title":"بنية العرض","head":["الشريحة","المحتوى"],"rows":[
   ["١","التوصية في سطر"],
   ["٢","ثلاثة أرقام تحملها"],
   ["٣","ما يقلبها (الحساسية)"],
   ["٤","الافتراضات والمصدر"]]},
  {"type":"note","t":"قاعدة: إن لم تستطع كتابة التوصية في سطر واحد بلا مقدمة، فأنت لم تحسم التحليل بعد."}],
  "en":[{"type":"p","t":"A presentation is not a story of what you did; it answers the decision question: what do we do, at what price, and what would flip the answer?"},
  {"type":"table","title":"Presentation structure","head":["Slide","Content"],"rows":[
   ["1","The recommendation in one line"],
   ["2","The three numbers that carry it"],
   ["3","What flips it (sensitivity)"],
   ["4","Assumptions and sources"]]},
  {"type":"note","t":"The rule: if you cannot write the recommendation in one line with no preamble, the analysis is not settled yet."}]},
  {"h_ar":"القواعد","h_en":"The rules","ar":[
   {"type":"p","t":"لكل جمهور مستوى: مجلس الإدارة يريد القرار والمخاطرة، والمدير المالي يريد الأرقام والافتراضات، والفريق التشغيلي يريد ما يتغير في عمله. نفس التحليل بثلاثة عروض."},
   {"type":"table","title":"الجمهور","head":["الجمهور","ما يهمه"],"rows":[
    ["مجلس الإدارة","القرار والحدود"],
    ["الإدارة المالية","الافتراضات والحساسية"],
    ["التشغيل","ما يُنفذ ومن يملكه"],
    ["المدقق","المصدر والتوافق"]]},
   {"type":"p","t":"وأفصح عن الحدود: رقم بلا مدى يبدو يقينًا، واليقين الكاذب أسوأ من الاعتراف بعدم اليقين. قل «١٤٫٥ للسهم، والمدى ١٢٫٩ إلى ١٧٫٨ حسب WACC»."},
   {"type":"note","t":"وسؤال متكرر: هل تُعرض الافتراضات في الملحق أم في المتن؟ في المتن إن كانت تحمل القرار، وفي الملحق إن كانت تفصيلية."}],
  "en":[{"type":"p","t":"Each audience has a level: the board wants the decision and the risk, the CFO wants the numbers and assumptions, the operating team wants what changes in their work. One analysis, three presentations."},
  {"type":"table","title":"The audience","head":["Audience","What matters"],"rows":[
   ["The board","The decision and its limits"],
   ["Finance leadership","Assumptions and sensitivity"],
   ["Operations","What is executed and who owns it"],
   ["The auditor","Source and consistency"]]},
  {"type":"p","t":"State the limits: a number with no range looks like certainty, and false certainty is worse than admitting uncertainty. Say \"14.5 a share, with a range of 12.9 to 17.8 depending on WACC\"."},
  {"type":"note","t":"A recurring question: do assumptions go in the appendix or the body? In the body when they carry the decision, in the appendix when they are detail."}]},
  {"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
   {"type":"p","t":"التوصية: «نوصي بالمضي في الاستحواذ حتى ١٤٫٥ للسهم؛ وفوق ١٧٫٨ يُهدم قيمة للمشتري»."},
   {"type":"calc","title":"من التحليل إلى الجملة","lines":[
    ["القيمة عند WACC ١١٪","١٤٫٥٢ للسهم"],
    ["القيمة عند WACC ١٠٪","١٧٫٨٢ للسهم"],
    ["سعر الطلب من البائع","١٦٫٠٠"],
    ["الفارق عن التقييم الأساسي","+١٫٤٨ (١٠٫٢٪)"],
    ["الحكم","داخل المدى، فوق الأساسي"]]},
   {"type":"p","t":"الرسالة هنا ليست «التقييم ١٤٫٥» بل «١٦ داخل المدى لكن فوق تقييمنا الأساسي، والقرار يعتمد على التآزر». وهذه جملة يستطيع المجلس أن يقرر عليها."},
   {"type":"note","t":"والقاعدة: كل رقم في العرض يجب أن يُطابق الملف المنشور، لأن أول سؤال بعد العرض سيكون «من أين جاء هذا الرقم؟»."}],
  "en":[{"type":"p","t":"The recommendation: \"we recommend proceeding with the acquisition up to 14.5 a share; above 17.8 it destroys value for the buyer\"."},
   {"type":"calc","title":"From the analysis to the sentence","lines":[
    ["The value at an 11% WACC","14.52 a share"],
    ["The value at a 10% WACC","17.82 a share"],
    ["The seller's asking price","16.00"],
    ["The gap to the base valuation","+1.48 (10.2%)"],
    ["The judgement","Inside the range, above the base case"]]},
   {"type":"p","t":"The message here is not \"the valuation is 14.5\" but \"16 is inside the range yet above our base case, and the decision rests on synergy\". That is a sentence a board can decide on."},
   {"type":"note","t":"The rule: every number in the presentation must match the published file, because the first question after it will be where the number came from."}]},
  {"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
   {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
    ["عرض بلا توصية","توصية في السطر الأول"],
    ["رقم بلا مدى","مدى وحساسية"],
    ["شريحة بعشر نقاط","نقطة واحدة لكل شريحة"],
    ["افتراض مخفي","افتراض معلن"],
    ["رقم لا يُطابق الملف","مطابقة كاملة"]]},
   {"type":"p","t":"وأخيرًا: العرض الجيد يجعل القرار أسهل، لا يجعلك تبدو أذكى. إن خرج الحاضرون وهم يعرفون ماذا يفعلون ومتى يتوقفون، فقد نجح العرض."}],
  "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
    ["A presentation with no recommendation","The recommendation on line one"],
    ["A number with no range","A range and a sensitivity"],
    ["A slide with ten points","One point a slide"],
    ["A hidden assumption","A stated assumption"],
    ["A number that does not match the file","Exact consistency"]]},
   {"type":"p","t":"Last: a good presentation makes the decision easier, not you look cleverer. If people leave knowing what to do and when to stop, it worked."}]}],
 [{"q":"الشريحة الأولى تحمل:","opts":["التوصية","المقدمة","الشكر","المنهج"],"a":0,"why":"القرار أولًا."},
  {"q":"الرقم بلا مدى يبدو:","opts":["يقينًا","خطأ","ناقصًا","قديمًا"],"a":0,"why":"اليقين الكاذب."},
  {"q":"١٧٫٨٢ − ١٤٫٥٢ يساوي:","opts":["٣٫٣٠","٢٫٤٠","٣٫٩٠","٢٫٨٠"],"a":0,"why":"فرق المدى."},
  {"q":"١٦٫٠٠ − ١٤٫٥٢ يساوي:","opts":["١٫٤٨","١٫٥٢","١٫٦٠","١٫٣٨"],"a":0,"why":"الفارق عن الأساسي."},
  {"q":"افتراض يحمل القرار يُعرض في:","opts":["المتن","الملحق","لا يُعرض","المراجع"],"a":0,"why":"يؤثر في القرار."},
  {"q":"مجلس الإدارة يريد أساسًا:","opts":["القرار والحدود","تفاصيل الحساب","الكود","المراجع"],"a":0,"why":"مستوى الجمهور."},
  {"q":"التوصية تُكتب في:","opts":["سطر واحد","ثلاث صفحات","الملحق","لا تُكتب"],"a":0,"why":"حسم التحليل."},
  {"q":"رقم في العرض لا يُطابق الملف:","opts":["خطأ جوهري","مقبول","تفصيل","تحسين"],"a":0,"why":"فقدان المصداقية."}],
 [{"q":"The first slide carries:","opts":["The recommendation","The introduction","Thanks","The method"],"a":0,"why":"The decision first."},
  {"q":"A number with no range looks:","opts":["Certain","Wrong","Incomplete","Old"],"a":0,"why":"False certainty."},
  {"q":"17.82 - 14.52 equals:","opts":["3.30","2.40","3.90","2.80"],"a":0,"why":"The range width."},
  {"q":"16.00 - 14.52 equals:","opts":["1.48","1.52","1.60","1.38"],"a":0,"why":"The gap to the base case."},
  {"q":"An assumption that carries the decision goes in:","opts":["The body","The appendix","Nothing","References"],"a":0,"why":"It affects the decision."},
  {"q":"A board mainly wants:","opts":["The decision and its limits","Calculation detail","The code","References"],"a":0,"why":"Audience level."},
  {"q":"A recommendation is written in:","opts":["One line","Three pages","The appendix","Nowhere"],"a":0,"why":"Settling the analysis."},
  {"q":"A number that does not match the file is:","opts":["A material error","Acceptable","Detail","An improvement"],"a":0,"why":"Loss of credibility."}],
 SRC_AR % "عرض النتائج على أصحاب القرار", SRC_EN % "presenting results to stakeholders")

dump('cf4-23', CR_AR, CR_EN, "حالة متكاملة: من البيانات إلى القرار", "بيانات، نموذج، تقييم، حساسية، توصية",
 "Integrated case: from data to decision", "Data, model, valuation, sensitivity, recommendation",
 [{"t":"السلسلة","kids":["البيانات","النموذج","التقييم","الحساسية","القرار"]},{"t":"الروابط","kids":["EBITDA","FCF","WACC","TV"]},{"t":"الحدود","kids":["افتراض","مدى","توقف"]}],
 [{"t":"The chain","kids":["Data","Model","Valuation","Sensitivity","Decision"]},{"t":"The links","kids":["EBITDA","FCF","WACC","TV"]},{"t":"Limits","kids":["Assumption","Range","Walk-away"]}],
 [{"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
  {"type":"p","t":"الحالة المتكاملة هي المسار كله في سلسلة واحدة: بيانات تُنظف، نموذج يبني التدفق، تقييم يعطي قيمة، حساسية تحدد المدى، وتوصية تحدد السعر الذي نتوقف عنده."},
  {"type":"table","title":"سلسلة القرار","head":["الخطوة","الناتج"],"rows":[
   ["البيانات","أرقام موثقة"],
   ["النموذج","FCF صافي"],
   ["التقييم","قيمة المنشأة"],
   ["الحساسية","مدى"],
   ["التوصية","سعر وتوقف"]]},
  {"type":"note","t":"وكل خطوة تحمل خطأها: خطأ في البيانات لا يُصلحه النموذج، وخطأ في الافتراض لا تُصلحه الحساسية، لكن الحساسية تُظهر حجمه."}],
  "en":[{"type":"p","t":"An integrated case is the whole path in one chain: data gets cleaned, a model builds the cash flow, a valuation gives a value, a sensitivity sets the range, and a recommendation sets the price at which we stop."},
  {"type":"table","title":"The decision chain","head":["Step","Output"],"rows":[
   ["Data","Documented numbers"],
   ["The model","Net FCF"],
   ["Valuation","Enterprise value"],
   ["Sensitivity","A range"],
   ["The recommendation","A price and a walk-away"]]},
  {"type":"note","t":"Each step carries its own error: no model fixes bad data, and no sensitivity fixes a bad assumption, though it does show its size."}]},
  {"h_ar":"القواعد","h_en":"The rules","ar":[
   {"type":"p","t":"ثبّت الأرقام الأساسية مرة واحدة في صفحة مدخلات، واربط كل شيت بها. النموذج المتكامل لا يحتوي رقمًا مكتوبًا يدويًا في معادلة."},
   {"type":"table","title":"ضوابط النموذج","head":["الضابط","الغرض"],"rows":[
    ["صفحة مدخلات","مصدر واحد"],
    ["فحص مجموع","لا أخطاء صامتة"],
    ["حساسية","مدى القرار"],
    ["سجل الإصدارات","تتبع التغيير"]]},
   {"type":"p","t":"وحدد سعر التوقف مسبقًا. التوصية بلا سعر توقف تتحول إلى مفاوضة بلا حد، وكل زيادة تُبرر بالتآزر حتى لا يبقى تآزر."},
   {"type":"note","t":"وقاعدة أخيرة: النموذج الجيد يُقرأ من غير صاحبه. إن احتاج شرحًا شفهيًا ليفهم، فهو ناقص التوثيق."}],
  "en":[{"type":"p","t":"Fix the key numbers once on an inputs sheet and link every other sheet to it. An integrated model has no number typed by hand inside a formula."},
  {"type":"table","title":"Model controls","head":["Control","Purpose"],"rows":[
   ["An inputs sheet","One source"],
   ["A sum check","No silent errors"],
   ["A sensitivity","The decision range"],
   ["A version log","Change tracking"]]},
  {"type":"p","t":"Set the walk-away price in advance. A recommendation with no walk-away becomes a negotiation with no limit, and every increase is justified by synergy until no synergy is left."},
  {"type":"note","t":"A last rule: a good model can be read by someone other than its author. If it needs a spoken explanation, its documentation is incomplete."}]},
  {"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
   {"type":"p","t":"FCF ثابت ١٬٢٠٠٬٠٠٠ لخمس سنوات، نمو دائم ٥٪، WACC ١١٪، دين ٣٬٠٠٠٬٠٠٠، نقد ٦٢٥٬٠٠٠، مليون سهم."},
   {"type":"calc","title":"من FCF إلى سعر السهم","lines":[
    ["القيمة الحالية للتدفق (معامل ٣٫٦٩٥٩)","٤٬٤٣٥٬٠٧٦"],
    ["القيمة النهائية = ١٬٢٠٠٬٠٠٠ × ١٫٠٥ ÷ ٠٫٠٦","٢١٬٠٠٠٬٠٠٠"],
    ["القيمة الحالية للقيمة النهائية","١٢٬٤٦٢٬٤٧٨"],
    ["قيمة المنشأة","١٦٬٨٩٧٬٥٥٤"],
    ["− الدين + النقد","١٤٬٥٢٢٬٥٥٤"],
    ["للسهم","١٤٫٥٢"]]},
   {"type":"p","t":"وحساسية WACC ١٠٪: قيمة المنشأة ٢٠٬١٩٦٬١٦١، والحقوق ١٧٬٨٢١٬١٦١، وللسهم ١٧٫٨٢. أي أن نقطة واحدة في WACC غيّرت السهم ٢٢٫٧٪."},
   {"type":"note","t":"القراءة: ١٤٫٥٢ أساسًا و١٧٫٨٢ عند WACC أقل. التوصية تُكتب بالمدى وبسعر توقف واضح، لا برقم واحد."}],
  "en":[{"type":"p","t":"A constant FCF of 1,200,000 for five years, perpetual growth of 5%, a WACC of 11%, debt of 3,000,000, cash of 625,000 and one million shares."},
   {"type":"calc","title":"From FCF to a share price","lines":[
    ["PV of the flow (factor 3.6959)","4,435,076"],
    ["Terminal value = 1,200,000 x 1.05 / 0.06","21,000,000"],
    ["PV of the terminal value","12,462,478"],
    ["Enterprise value","16,897,554"],
    ["- Debt + cash","14,522,554"],
    ["Per share","14.52"]]},
   {"type":"p","t":"At a 10% WACC the sensitivity gives an enterprise value of 20,196,161, equity of 17,821,161 and 17.82 a share. One point on the WACC moved the share by 22.7%."},
   {"type":"note","t":"The reading: 14.52 in the base case and 17.82 at a lower WACC. The recommendation is written as a range with an explicit walk-away, not as a single number."}]},
  {"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
   {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
    ["أرقام يدوية في المعادلات","مدخلات واحدة"],
    ["تقييم بلا حساسية","مدى معلن"],
    ["توصية بلا سعر توقف","حد مكتوب"],
    ["TV بلا فحص","مقارنة بمضاعف"],
    ["نموذج بلا توثيق","يُقرأ بلا صاحبه"]]},
   {"type":"p","t":"والحالة المتكاملة تُقاس بشيء واحد: هل يستطيع قارئ جديد أن يتتبع الطريق من المصدر إلى الرقم إلى القرار؟ إن نعم، فالنموذج مكتمل."}],
  "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
    ["Typed numbers inside formulas","A single inputs sheet"],
    ["A valuation with no sensitivity","A stated range"],
    ["A recommendation with no walk-away","A written limit"],
    ["A terminal value with no check","Compare with a multiple"],
    ["A model with no documentation","Readable without its author"]]},
   {"type":"p","t":"An integrated case is measured by one thing: can a new reader follow the path from source to number to decision? If yes, the model is complete."}]}],
 [{"q":"١٬٢٠٠٬٠٠٠ × ١٫٠٥ ÷ ٠٫٠٦ يساوي:","opts":["٢١٬٠٠٠٬٠٠٠","١٤٬٠٠٠٬٠٠٠","٢٥٬٢٠٠٬٠٠٠","١٨٬٠٠٠٬٠٠٠"],"a":0,"why":"القيمة النهائية."},
  {"q":"٤٬٤٣٥٬٠٧٦ + ١٢٬٤٦٢٬٤٧٨ يساوي:","opts":["١٦٬٨٩٧٬٥٥٤","١٦٬٨٩٧٬٠٠٠","١٧٬٨٩٧٬٥٥٤","١٥٬٨٩٧٬٥٥٤"],"a":0,"why":"قيمة المنشأة."},
  {"q":"١٦٬٨٩٧٬٥٥٤ − ٣٬٠٠٠٬٠٠٠ + ٦٢٥٬٠٠٠ يساوي:","opts":["١٤٬٥٢٢٬٥٥٤","١٤٬٢٧٢٬٥٥٤","١٣٬٨٩٧٬٥٥٤","١٩٬٨٩٧٬٥٥٤"],"a":0,"why":"قيمة الحقوق."},
  {"q":"١٤٬٥٢٢٬٥٥٤ ÷ ١٬٠٠٠٬٠٠٠ يساوي:","opts":["١٤٫٥٢","١٦٫٩٠","١٧٫٨٢","١٢٫٤٦"],"a":0,"why":"سعر السهم."},
  {"q":"WACC أقل يعني القيمة:","opts":["أعلى","أقل","ثابتة","صفرًا"],"a":0,"why":"خصم أقل."},
  {"q":"التوصية تحتاج:","opts":["سعر توقف","مدحًا","شريحة إضافية","لا شيء"],"a":0,"why":"حد مكتوب."},
  {"q":"مدخلات النموذج في:","opts":["صفحة واحدة","كل شيت","الملحق","لا مكان"],"a":0,"why":"مصدر واحد."},
  {"q":"الحساسية تُظهر:","opts":["حجم الخطأ","لا شيء","التكلفة","السيولة"],"a":0,"why":"مدى القرار."}],
 [{"q":"1,200,000 x 1.05 / 0.06 equals:","opts":["21,000,000","14,000,000","25,200,000","18,000,000"],"a":0,"why":"The terminal value."},
  {"q":"4,435,076 + 12,462,478 equals:","opts":["16,897,554","16,897,000","17,897,554","15,897,554"],"a":0,"why":"Enterprise value."},
  {"q":"16,897,554 - 3,000,000 + 625,000 equals:","opts":["14,522,554","14,272,554","13,897,554","19,897,554"],"a":0,"why":"Equity value."},
  {"q":"14,522,554 / 1,000,000 equals:","opts":["14.52","16.90","17.82","12.46"],"a":0,"why":"Price per share."},
  {"q":"A lower WACC means a value that is:","opts":["Higher","Lower","Fixed","Zero"],"a":0,"why":"Less discounting."},
  {"q":"A recommendation needs:","opts":["A walk-away price","Praise","Another slide","Nothing"],"a":0,"why":"A written limit."},
  {"q":"Model inputs belong in:","opts":["One sheet","Every sheet","The appendix","Nowhere"],"a":0,"why":"A single source."},
  {"q":"Sensitivity shows:","opts":["The size of the error","Nothing","The cost","Liquidity"],"a":0,"why":"The decision range."}],
 SRC_AR % "الحالة المتكاملة: من البيانات إلى القرار", SRC_EN % "the integrated case from data to decision")
