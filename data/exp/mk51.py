# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"هذه القراءة لا تضيف معيارًا جديدًا بل تطلب تطبيق المعايير السبعة على مواقف مركّبة، وتقييم سياسات وإجراءات جهة عمل. والسؤال يتغير من «ما القاعدة؟» إلى «هل هذا السلوك أو هذه السياسة تتفق مع القاعدة، وما الذي يجعلها تتفق؟»."},
  {"type":"calc","title":"منهج التحليل في أربع خطوات","lines":[
   ["١. حدد الوقائع المادية فقط","ما فعله الشخص ومتى"],
   ["٢. حدد المعيار والفرع","المهنية؟ العميل؟ التضارب؟"],
   ["٣. طبّق: هل يوجد إفصاح؟ موافقة؟ إضرار؟","—"],
   ["٤. اقترح الإجراء الوقائي","سياسة أو فصل أو توثيق"]]},
  {"type":"note","t":"قاعدة: في الأسئلة المركّبة، ابدأ من الوقائع لا من الشعور. الحكم الأخلاقي ليس رأيًا في الشخص بل نتيجة تطبيق قاعدة على وقائع محددة."}],
 "en":[
  {"type":"p","t":"This reading adds no new standard but asks for the seven to be applied to composite situations and for a firm's policies and procedures to be evaluated. The question shifts from what the rule is to whether this conduct or policy agrees with it, and what would make it agree."},
  {"type":"calc","title":"A four-step method","lines":[
   ["1. Identify the material facts only","who did what, and when"],
   ["2. Identify the standard and subsection","professionalism? the client? a conflict?"],
   ["3. Apply it: is there disclosure, consent, or harm?","-"],
   ["4. Recommend a preventive step","a policy, a separation or documentation"]]},
  {"type":"note","t":"The rule: in composite questions start from the facts, not from a feeling. An ethical judgment is not an opinion about a person but the result of applying a rule to specific facts."}]})

S.append({
 "h_ar":"حالات مركّبة","h_en":"Composite cases",
 "ar":[
  {"type":"table","title":"الحالة الأولى: بحث وتداول","head":["العنصر","الوقائع"],"rows":[
   ["الوقائع","محلل يغطي قطاعًا، ويكتب تقريرًا سلبيًا، ويبيع أسهمه قبل النشر"],
   ["المعيار","الأول (ب) والثالث (أ) والسادس (ب)"],
   ["الحكم","مخالفة: تعارض بين التوصية والمركز، وأسبقية غير مشروعة"],
   ["الوقاية","فترة حظر، وإفصاح عن المركز، وموافقة مسبقة"]]},
  {"type":"table","title":"الحالة الثانية: سياسة تخصيص","head":["العنصر","الوقائع"],"rows":[
   ["الوقائع","شركة تخصص إصدارات جديدة للعملاء الكبار بلا سياسة مكتوبة"],
   ["المعيار","الثالث (ب)"],
   ["الحكم","مخالفة: غياب سياسة عادلة معلنة"],
   ["الوقاية","سياسة مكتوبة وتوزيع تناسبي وسجل تخصيص"]]},
  {"type":"table","title":"الحالة الثالثة: إفصاح منقوص","head":["العنصر","الوقائع"],"rows":[
   ["الوقائع","تقرير يعرض أداءً مختارًا بلا رسوم ولا ذكر للمخاطر"],
   ["المعيار","الثالث (د) والخامس (ب)"],
   ["الحكم","مخالفة: عرض مضلل وغير كامل"],
   ["الوقاية","قالب عرض موحد يذكر الرسوم والفترة والمخاطر"]]},
  {"type":"table","title":"الحالة الرابعة: تضارب مؤسسي","head":["العنصر","الوقائع"],"rows":[
   ["الوقائع","شركة تبيع صندوقًا تملكه وتذكر أنه «الأفضل لفئته» بلا إفصاح"],
   ["المعيار","السادس (أ)"],
   ["الحكم","مخالفة: إخفاء تضارب مؤسسي"],
   ["الوقاية","إفصاح بارز قبل البيع وتوثيق المقارنة"]]},
  {"type":"note","t":"لاحظ النمط في الحالات الأربع: الوقائع واحدة من نوعها، والحكم يتبع المعيار مباشرة، والوقاية إجرائية. أسئلة المستوى الثاني تُبنى على هذا النمط نفسه."}],
 "en":[
  {"type":"table","title":"Case one: research and trading","head":["Element","The facts"],"rows":[
   ["Facts","An analyst covers a sector, writes a negative report, and sells their shares before publication"],
   ["Standards","I B, III A and VI B"],
   ["Finding","A violation: a conflict between the recommendation and the position, and improper precedence"],
   ["Prevention","A blackout, disclosure of the position, and prior clearance"]]},
  {"type":"table","title":"Case two: an allocation policy","head":["Element","The facts"],"rows":[
   ["Facts","A firm allocates new issues to large clients with no written policy"],
   ["Standard","III B"],
   ["Finding","A violation: no fair, disclosed policy"],
   ["Prevention","A written policy, pro rata allocation and an allocation record"]]},
  {"type":"table","title":"Case three: an incomplete disclosure","head":["Element","The facts"],"rows":[
   ["Facts","A report shows selected performance with no fees and no mention of risk"],
   ["Standards","III D and V B"],
   ["Finding","A violation: a misleading and incomplete presentation"],
   ["Prevention","A standard presentation template stating fees, period and risk"]]},
  {"type":"table","title":"Case four: an institutional conflict","head":["Element","The facts"],"rows":[
   ["Facts","A firm sells a fund it owns and calls it the best in its class with no disclosure"],
   ["Standard","VI A"],
   ["Finding","A violation: a concealed institutional conflict"],
   ["Prevention","Prominent disclosure before the sale, and a documented comparison"]]},
  {"type":"note","t":"Note the pattern in all four: the facts are of one kind, the finding follows the standard directly, and prevention is procedural. Level II questions are built on exactly this pattern."}]})

S.append({
 "h_ar":"تقييم السياسات","h_en":"Evaluating policies",
 "ar":[
  {"type":"table","title":"اختبار السياسة","head":["السؤال","إن كانت الإجابة لا"],"rows":[
   ["هل مكتوبة ومتاحة؟","لا يمكن إثبات الالتزام"],
   ["هل تُعلَن للعميل قبل الخدمة؟","الإفصاح متأخر"],
   ["هل تُطبَّق بالتساوي؟","عدالة غير قابلة للإثبات"],
   ["هل لها سجل ومراجعة؟","لا يمكن كشف المخالفة"],
   ["هل تُحدَّث عند تغيّر النشاط؟","ثغرة في التغطية"]]},
  {"type":"p","t":"والسياسة الجيدة لا تُقاس بطولها بل بقابليتها للتنفيذ: من المسؤول، وما الإجراء عند المخالفة، وكيف يُوثَّق القرار. سياسة بلا مسؤول وبلا سجل ليست سياسة بل نصًا."},
  {"type":"p","t":"وأسئلة المستوى الثاني تطلب أحيانًا اختيار الإجراء الأنسب من بين ثلاثة. القاعدة أن تختار الإجراء الذي يمنع المخالفة قبل وقوعها لا الذي يعالجها بعدها، وأن تختار الإفصاح المسبق لا التبرير اللاحق."},
  {"type":"note","t":"قاعدة الاختيار: الإجراء الوقائي يتقدم على الإجراء التصحيحي، والإفصاح المسبق يتقدم على الإفصاح اللاحق، والتوثيق يتقدم على التذكير الشفهي."}],
 "en":[
  {"type":"table","title":"Testing a policy","head":["Question","If the answer is no"],"rows":[
   ["Is it written and available?","compliance cannot be proven"],
   ["Is it disclosed to the client before the service?","disclosure is late"],
   ["Is it applied equally?","fairness cannot be proven"],
   ["Is there a record and a review?","a violation cannot be detected"],
   ["Is it updated when the business changes?","a coverage gap"]]},
  {"type":"p","t":"A good policy is measured not by its length but by whether it can be executed: who is responsible, what happens on a breach, and how the decision is recorded. A policy with no owner and no record is text rather than policy."},
  {"type":"p","t":"Level II questions sometimes ask for the best of three procedures. The rule is to choose the step that prevents the violation rather than one that treats it, and prior disclosure rather than later justification."},
  {"type":"note","t":"A selection rule: prevention before correction, prior disclosure before later disclosure, and documentation before verbal reminding."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["القراءة لا تضيف معيارًا بل تطلب تطبيق السبعة.","ابدأ من الوقائع ثم حدد المعيار والفرع.","تداول المحلل قبل نشر توصيته يخالف ثلاثة معايير.","التخصيص بلا سياسة مكتوبة مخالفة.","عرض الأداء المنقوص يخالف الثالث (د) والخامس (ب).","إخفاء التضارب المؤسسي مخالفة للسادس (أ).","السياسة تُقاس بالتنفيذ لا بالطول.","الإجراء الوقائي يتقدم على التصحيحي.","الإفصاح المسبق يتقدم على اللاحق.","التوثيق يتقدم على التذكير الشفهي.","عند التعارض: الأشد يُطبَّق.","الحكم الأخلاقي نتيجة تطبيق قاعدة على وقائع."]},
  {"type":"table","title":"خريطة سريعة","head":["السؤال","ما تبحث عنه"],"rows":[
   ["ما الوقائع؟","الفعل والوقت والعلم"],
   ["ما المعيار؟","الرقم والفرع"],
   ["هل وُجد إفصاح؟","مسبق وواضح"],
   ["ما الوقاية؟","سياسة وسجل ومراجعة"]]}],
 "en":[
  {"type":"ul","items":["The reading adds no standard but asks for the seven to be applied.","Start from the facts, then name the standard and subsection.","An analyst trading before publishing a recommendation breaches three standards.","Allocation with no written policy is a violation.","Incomplete performance presentation breaches III D and V B.","Concealing an institutional conflict breaches VI A.","A policy is measured by execution, not length.","Prevention comes before correction.","Prior disclosure comes before later disclosure.","Documentation comes before verbal reminding.","On conflict, the stricter rule applies.","An ethical finding is a rule applied to facts."]},
  {"type":"table","title":"A quick map","head":["Question","What you look for"],"rows":[
   ["What are the facts?","The act, the time and the knowledge"],
   ["Which standard?","Number and subsection"],
   ["Was there disclosure?","Prior and clear"],
   ["What prevents it?","A policy, a record, a review"]]}]})

AR = {
 "title":"تطبيق المدونة والمعايير في المستوى الثاني",
 "sub":"المستوى الثاني · الأخلاق — منهج تحليل من أربع خطوات، وأربع حالات مركّبة تُطبَّق عليها المعايير، وتقييم سياسات الجهة، مع خريطة للحفظ. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"المنهج","kids":["الوقائع","المعيار","التطبيق","الوقاية"]},
  {"t":"الحالات","kids":["بحث وتداول","تخصيص","عرض أداء","تضارب مؤسسي"]},
  {"t":"السياسات","kids":["الكتابة","الإعلان","السجل","التحديث"]}],
 "mcq":[
  {"q":"القراءة الحادية والخمسون:","opts":["تطبيق المعايير على حالات","معيار جديد","تاريخ المعهد","حسابات"],"a":0,"why":"تطبيق لا إضافة."},
  {"q":"الخطوة الأولى في التحليل:","opts":["تحديد الوقائع","اختيار العقوبة","قراءة السياسة","سؤال العميل"],"a":0,"why":"من الوقائع تبدأ."},
  {"q":"محلل يبيع أسهمه قبل نشر تقرير سلبي:","opts":["يخالف الأول والثالث والسادس","لا يخالف","يخالف السابع فقط","مباح"],"a":0,"why":""},
  {"q":"تخصيص إصدارات بلا سياسة مكتوبة:","opts":["مخالفة للثالث (ب)","مباح","مخالفة للسابع","لا علاقة"],"a":0,"why":""},
  {"q":"عرض أداء منقوص:","opts":["الثالث (د) والخامس (ب)","الأول فقط","لا مخالفة","السادس"],"a":0,"why":""},
  {"q":"إخفاء أن الشركة تملك الصندوق:","opts":["السادس (أ)","الثاني","الرابع","لا مخالفة"],"a":0,"why":""},
  {"q":"السياسة تُقاس بـ:","opts":["قابلية التنفيذ","الطول","عدد الصفحات","اللغة"],"a":0,"why":""},
  {"q":"عند اختيار إجراء:","opts":["الوقائي قبل التصحيحي","التصحيحي أولًا","الأرخص","الأسرع"],"a":0,"why":""},
  {"q":"الإفصاح:","opts":["مسبق أفضل من لاحق","لاحق أفضل","لا فرق","غير مطلوب"],"a":0,"why":""},
  {"q":"عند تعارض القواعد:","opts":["الأشد يُطبَّق","الأسهل","الأحدث","المحلي"],"a":0,"why":""},
  {"q":"الحكم الأخلاقي:","opts":["تطبيق قاعدة على وقائع","رأي في الشخص","انطباع","تقدير السمعة"],"a":0,"why":""},
  {"q":"التوثيق مقارنةً بالتذكير الشفهي:","opts":["يتقدم عليه","متساوٍ","أقل أهمية","غير لازم"],"a":0,"why":""}]}

EN = {
 "title":"Application of the code and standards: Level II",
 "sub":"Level II · Ethics — a four-step method, four composite cases with the standards applied, evaluating a firm's policies, and a memory map. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"The method","kids":["Facts","The standard","Application","Prevention"]},
  {"t":"Cases","kids":["Research and trading","Allocation","Performance","An institutional conflict"]},
  {"t":"Policies","kids":["Writing","Disclosure","Record","Update"]}],
 "mcq":[
  {"q":"Reading 51 is:","opts":["Applying the standards to situations","A new standard","Institute history","Arithmetic"],"a":0,"why":"Application, not addition."},
  {"q":"The first step in the analysis:","opts":["Identify the facts","Choose a sanction","Read the policy","Ask the client"],"a":0,"why":"Facts come first."},
  {"q":"An analyst selling before publishing a negative report:","opts":["Breaches I, III and VI","Breaches nothing","Breaches VII only","Is permitted"],"a":0,"why":"Position, precedence and conflict."},
  {"q":"Allocating issues with no written policy:","opts":["Breaches III B","Is permitted","Breaches VII","Is unrelated"],"a":0,"why":"Fair dealing."},
  {"q":"An incomplete performance presentation:","opts":["Breaches III D and V B","Breaches I only","Is no breach","Breaches VI"],"a":0,"why":"Presentation and communication."},
  {"q":"Concealing that the firm owns the fund:","opts":["Breaches VI A","Breaches II","Breaches IV","Is no breach"],"a":0,"why":"A conflict."},
  {"q":"A policy is measured by:","opts":["Whether it can be executed","Its length","Its page count","Its language"],"a":0,"why":"Execution."},
  {"q":"Choosing a procedure:","opts":["Prevention before correction","Correction first","The cheapest","The fastest"],"a":0,"why":"Prevention."},
  {"q":"Disclosure:","opts":["Prior is better than later","Later is better","Makes no difference","Is not required"],"a":0,"why":"Timing."},
  {"q":"Where rules conflict:","opts":["The stricter applies","The easier","The newer","Local law"],"a":0,"why":"The stricter rule."},
  {"q":"An ethical finding is:","opts":["A rule applied to facts","An opinion about a person","An impression","A reputation judgment"],"a":0,"why":"Application."},
  {"q":"Documentation compared with verbal reminding:","opts":["Comes before it","Is equal","Is less important","Is unnecessary"],"a":0,"why":"Evidence."}]}

out = {
 "slug":"cf2-51",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["حالات مركّبة","Cases"],["تقييم السياسات","Policies"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-51.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
