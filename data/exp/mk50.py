# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار السابع يحمي قيمة اللقب نفسه: أن يكون من يحمله قد استحقه، وأن يُستخدم بدقة لا بمبالغة، وأن يكون سلوك المرشح في البرنامج نزيهًا. فاللقب ليس شهادة شخصية بل تعهد مهني، وكل استخدام مضلل له يخفض قيمته للجميع."},
  {"type":"table","title":"الفرعان","head":["الفرع","جوهره"],"rows":[
   ["أ — السلوك في البرنامج","نزاهة الاختبار وعدم مشاركة محتواه"],
   ["ب — الإشارة إلى المعهد واللقب والبرنامج","دقة في الوصف وعدم تضليل"]]},
  {"type":"note","t":"قاعدة: اللقب يُستخدم وصفًا لا ترويجًا. من يبالغ في وصف مؤهله يخالف المعيار ولو كان مؤهله حقيقيًا، لأن التحريف في الدرجة تحريف في الجوهر."}],
 "en":[
  {"type":"p","t":"Standard VII protects the value of the designation itself: that whoever holds it earned it, that it is used accurately rather than inflated, and that a candidate's conduct in the program is honest. The designation is not a personal certificate but a professional commitment, and every misleading use of it lowers its value for everyone."},
  {"type":"table","title":"The two subsections","head":["Subsection","Its core"],"rows":[
   ["A, conduct in the program","Exam integrity and not sharing its content"],
   ["B, reference to the institute and designation","Accurate description and no misleading claim"]]},
  {"type":"note","t":"The rule: the designation is used as a description, not as marketing. Someone who overstates a qualification violates the standard even when the qualification is real, because distortion in degree is distortion in substance."}]})

S.append({
 "h_ar":"السلوك في البرنامج","h_en":"Conduct in the program",
 "ar":[
  {"type":"table","title":"أ — ما يُخالف","head":["السلوك","الحكم"],"rows":[
   ["مشاركة أسئلة الاختبار أو محتواه","مخالفة جسيمة"],
   ["استخدام مواد غير مصرح بها في الاختبار","مخالفة"],
   ["الغش أو محاولة الغش","مخالفة"],
   ["تقديم معلومات غير صحيحة عن التسجيل","مخالفة"],
   ["التواطؤ مع مرشح آخر","مخالفة"],
   ["الإفصاح عن تفاصيل أسئلة بعد الاختبار","مخالفة"]]},
  {"type":"p","t":"والسبب في تشديد هذا الفرع أن نزاهة الاختبار شرط لمعنى اللقب: إن انتشرت الأسئلة صار اللقب يقيس القدرة على الوصول لا القدرة على الفهم. ولهذا تكون العقوبة عليه من أشد العقوبات، وقد تصل إلى إلغاء النتيجة ومنع التقدم للاختبارات."},
  {"type":"p","t":"ويُسأل أيضًا عن السلوك المرتبط: التوقيع على تعهد الالتزام، واحترام تعليمات القاعة، وعدم استخدام وقت الاختبار في غير ما خُصص له. كلها تفاصيل تبدو إجرائية لكنها جوهر المعيار."},
  {"type":"note","t":"قاعدة: كل ما لا يُسمح به صراحةً في تعليمات البرنامج يُعدّ مخالفة. لا تبحث عن ثغرة، فالثغرة نفسها دليل على نية تجاوز."}],
 "en":[
  {"type":"table","title":"A, what violates it","head":["Conduct","The finding"],"rows":[
   ["Sharing exam questions or content","A serious violation"],
   ["Using unauthorised materials in the exam","A violation"],
   ["Cheating or attempting to cheat","A violation"],
   ["Providing false registration information","A violation"],
   ["Colluding with another candidate","A violation"],
   ["Disclosing question detail afterwards","A violation"]]},
  {"type":"p","t":"The reason this subsection is strict is that exam integrity is a condition of what the designation means: if questions circulate, the designation measures access rather than understanding. Its sanction is therefore among the heaviest, and can reach cancellation of a result and a bar on sitting further exams."},
  {"type":"p","t":"Related conduct is also tested: signing the commitment, respecting the room's instructions, and not using exam time for anything but the exam. These look procedural and are the substance of the standard."},
  {"type":"note","t":"A rule: whatever the program's instructions do not expressly allow is a violation. Do not look for a gap, since the search for the gap is itself evidence of intent to cross."}]})

S.append({
 "h_ar":"الإشارة إلى اللقب","h_en":"Referring to the designation",
 "ar":[
  {"type":"table","title":"ب — الصياغة الصحيحة والمضللة","head":["الموقف","الحكم"],"rows":[
   ["«CFA» بعد الاسم بعد استلام الميثاق","صحيح"],
   ["«مرشح المستوى الثاني CFA» أثناء الدراسة","صحيح إن كان الوصف دقيقًا"],
   ["الإشارة إلى اللقب قبل استلامه","مضلل"],
   ["«أنا CFA» كاسم بدل وصف","غير مناسب: اللقب وصف لا اسم"],
   ["الإيحاء بتأييد المعهد لمنتج أو شركة","مضلل"],
   ["شركة تُوهم أن كل موظفيها حاملون للقب","مضلل"]]},
  {"type":"p","t":"والقاعدة اللغوية جزء من المعيار: اللقب يُستخدم صفةً تصف المؤهل، لا اسمًا يعرّف الشخص. والسبب أن الاستخدام الاسمي يوحي بأن اللقب رتبة أو عضوية دائمة لا شهادة مهنية بشروط."},
  {"type":"p","t":"والإشارة إلى المعهد أيضًا مقيدة: لا يجوز الإيحاء بأن المعهد يرعى منتجًا أو خدمة أو شركة، ولا استخدام شعاره بما يوحي بذلك. والشهادة على استكمال مستوى جزئي تُذكر بدقة ولا تُقدَّم كأنها اللقب."},
  {"type":"note","t":"قاعدة الاختبار: أي عبارة تُفهم منها أكثر مما هو صحيح تُعدّ مضللة، ولو كانت الكلمات صحيحة منفردة. المعيار يحكم على الانطباع الكلي لا على الحرف."}],
 "en":[
  {"type":"table","title":"B, correct and misleading wording","head":["Situation","The finding"],"rows":[
   ["CFA after the name once the charter is awarded","Correct"],
   ["A CFA Level II candidate while studying","Correct where the description is accurate"],
   ["Referring to the designation before it is awarded","Misleading"],
   ["I am a CFA, as a noun","Not appropriate: the designation describes, it does not name"],
   ["Implying the institute endorses a product or firm","Misleading"],
   ["A firm implying all its staff hold the charter","Misleading"]]},
  {"type":"p","t":"The grammar is part of the standard: the designation is used as an adjective describing a qualification rather than as a noun defining the person. The reason is that noun use implies a rank or permanent membership rather than a professional credential with conditions."},
  {"type":"p","t":"Reference to the institute is also restricted: it may not be implied that the institute sponsors a product, service or firm, and its marks may not be used to suggest that. Partial completion is described accurately and not presented as the designation."},
  {"type":"note","t":"A test rule: any phrase from which more is understood than is true is misleading, even where each word is accurate. The standard judges the overall impression rather than the letter."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["مرشح ينشر أسئلة الاختبار في مجموعة","أ","مخالفة جسيمة"],
   ["مرشح يكتب «CFA» بعد اسمه قبل الميثاق","ب","مضلل"],
   ["حامل ميثاق يكتب «محلل معتمد CFA»","ب","صحيح"],
   ["شركة تقول «فريقنا كله CFA» وفيهم مرشحون","ب","مضلل"],
   ["مرشح يستخدم آلة حاسبة غير مسموحة","أ","مخالفة"],
   ["الإشارة إلى اجتياز مستوى بدقة","ب","صحيح"],
   ["الإيحاء بأن المعهد يوصي بمنتج","ب","مضلل"],
   ["مرشح يوقّع التعهد ثم يخالفه","أ","مخالفة"]]},
  {"type":"calc","title":"قائمة تحقق قبل أي إشارة","lines":[
   ["هل أنا حامل للقب فعليًا؟","إن لا فلا استخدام"],
   ["هل الوصف دقيق وكامل؟","—"],
   ["هل يوحي بتأييد المعهد؟","إن نعم فاحذفه"],
   ["هل يمكن قراءته على أنه أكثر مما هو؟","إن نعم فأعد الصياغة"]]},
  {"type":"note","t":"ملاحظة مهمة: المعيار لا يمنعك من وصف مرحلتك الدراسية بدقة، بل يمنع الإيحاء بأنك تجاوزتها. الصدق في الوصف يحمي اللقب ويحميك."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["A candidate posts exam questions in a group","A","A serious violation"],
   ["A candidate writes CFA after their name before the charter","B","Misleading"],
   ["A charterholder writes CFA analyst","B","Correct"],
   ["A firm says its whole team is CFA while some are candidates","B","Misleading"],
   ["A candidate uses an unauthorised calculator","A","A violation"],
   ["Accurately noting that a level was passed","B","Correct"],
   ["Implying the institute recommends a product","B","Misleading"],
   ["A candidate signs the commitment and breaks it","A","A violation"]]},
  {"type":"calc","title":"A checklist before any reference","lines":[
   ["Do I actually hold the designation?","if not, no use"],
   ["Is the description accurate and complete?","-"],
   ["Does it imply institute endorsement?","if so, remove it"],
   ["Could it be read as more than it is?","if so, reword"]]},
  {"type":"note","t":"An important note: the standard does not stop you describing your stage of study accurately, it stops you implying you have passed it. Honesty in description protects the designation and protects you."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار السابع: سلوك في البرنامج، وإشارة إلى اللقب.","مشاركة محتوى الاختبار من أشد المخالفات.","كل ما لا تسمح به تعليمات البرنامج مخالفة.","اللقب صفة لا اسم.","الإشارة قبل استلام الميثاق مضللة.","وصف المرشح الصحيح: مرشح لمستوى محدد.","لا إيحاء بتأييد المعهد لأي منتج أو شركة.","الشركة لا تُوهم أن كل فريقها حاملون للقب.","اجتياز مستوى يُذكر بدقة لا كأنه اللقب.","المعيار يحكم على الانطباع الكلي.","التعهد الموقَّع جزء من الالتزام.","اللقب تعهد مهني لا رتبة شخصية."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","نزاهة الاختبار والتعليمات"],
   ["ب","الدقة وعدم الإيحاء"]]}],
 "en":[
  {"type":"ul","items":["Standard VII: conduct in the program and reference to the designation.","Sharing exam content is among the heaviest violations.","Whatever the program's instructions do not allow is a violation.","The designation is an adjective, not a noun.","Reference before the charter is awarded is misleading.","Correct candidate wording: a candidate for a named level.","No implication of institute endorsement of a product or firm.","A firm may not imply all its staff hold the charter.","Passing a level is stated accurately, not as the designation.","The standard judges the overall impression.","The signed commitment is part of the duty.","The designation is a professional commitment, not a personal rank."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Exam integrity and instructions"],
   ["B","Accuracy and no implication"]]}]})

AR = {
 "title":"دليل المعيار السابع: مسؤوليات العضو والمرشح",
 "sub":"المستوى الثاني · الأخلاق — السلوك في برنامج CFA ونزاهة الاختبار، والإشارة إلى المعهد واللقب والبرنامج بدقة، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"السلوك","kids":["نزاهة الاختبار","التعليمات","التعهد","العقوبات"]},
  {"t":"الإشارة","kids":["الميثاق","المرشح","الصفة","تأييد المعهد"]}],
 "mcq":[
  {"q":"مشاركة أسئلة الاختبار:","opts":["مخالفة جسيمة","مباحة بعد الاختبار","مخالفة بسيطة","لا علاقة"],"a":0,"why":"نزاهة البرنامج."},
  {"q":"ما لا تسمح به تعليمات البرنامج:","opts":["مخالفة","مباح","لا يخضع","مسموح بالاجتهاد"],"a":0,"why":"القاعدة الصريحة."},
  {"q":"«CFA» بعد الاسم:","opts":["بعد استلام الميثاق","قبل الميثاق","أثناء الدراسة","دائمًا"],"a":0,"why":"بعد الاستحقاق."},
  {"q":"اللقب يُستخدم:","opts":["صفة لا اسمًا","اسمًا","شعارًا","رتبة"],"a":0,"why":"الاستخدام الوصفي."},
  {"q":"«مرشح المستوى الثاني»:","opts":["وصف صحيح إن كان دقيقًا","مضلل دائمًا","ممنوع","يساوي اللقب"],"a":0,"why":"الدقة في الوصف."},
  {"q":"الإيحاء بتأييد المعهد لمنتج:","opts":["مضلل","مباح","مطلوب","لا علاقة"],"a":0,"why":"الفرع ب."},
  {"q":"شركة تُوهم أن كل فريقها حاملون للقب:","opts":["مضلل","مقبول","صحيح","لا يخص المعيار"],"a":0,"why":"الانطباع الكلي."},
  {"q":"اجتياز مستوى جزئي:","opts":["يُذكر بدقة","يُقدَّم كاللقب","يُخفى","لا قيمة له"],"a":0,"why":"لا مبالغة."},
  {"q":"استخدام مواد غير مصرح بها:","opts":["مخالفة","مباح","لا يخص المعيار","تحريف"],"a":0,"why":"الفرع أ."},
  {"q":"التعهد الموقَّع:","opts":["جزء من الالتزام","شكلي","لا قيمة له","اختياري"],"a":0,"why":"الالتزام بالبرنامج."},
  {"q":"المعيار يحكم على:","opts":["الانطباع الكلي","الحرف فقط","النية فقط","السمعة"],"a":0,"why":"المعنى المقروء."},
  {"q":"الإشارة إلى اللقب قبل استلامه:","opts":["مضللة","صحيحة","مباحة","لا تخص المعيار"],"a":0,"why":"تحريف في الدرجة."}]}

EN = {
 "title":"Guidance for Standard VII: responsibilities as a member or candidate",
 "sub":"Level II · Ethics — conduct in the CFA program and exam integrity, and accurate reference to the institute, the designation and the program, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Conduct","kids":["Exam integrity","Instructions","The commitment","Sanctions"]},
  {"t":"Reference","kids":["The charter","The candidate","As an adjective","Institute endorsement"]}],
 "mcq":[
  {"q":"Sharing exam questions:","opts":["Is a serious violation","Is permitted after the exam","Is a minor violation","Is unrelated"],"a":0,"why":"Program integrity."},
  {"q":"What the program's instructions do not allow:","opts":["Is a violation","Is permitted","Is outside the standards","Is a matter of judgment"],"a":0,"why":"The explicit rule."},
  {"q":"CFA after the name:","opts":["Once the charter is awarded","Before the charter","While studying","Always"],"a":0,"why":"After entitlement."},
  {"q":"The designation is used:","opts":["As an adjective, not a noun","As a noun","As a logo","As a rank"],"a":0,"why":"Descriptive use."},
  {"q":"A candidate for a named level:","opts":["Is a correct description where accurate","Is always misleading","Is banned","Equals the designation"],"a":0,"why":"Accuracy in description."},
  {"q":"Implying institute endorsement of a product:","opts":["Is misleading","Is permitted","Is required","Is unrelated"],"a":0,"why":"Subsection B."},
  {"q":"A firm implying all its staff hold the charter:","opts":["Is misleading","Is acceptable","Is accurate","Is outside the standard"],"a":0,"why":"The overall impression."},
  {"q":"Passing one level:","opts":["Is stated accurately","Is presented as the designation","Is hidden","Has no value"],"a":0,"why":"No overstatement."},
  {"q":"Using unauthorised materials:","opts":["Is a violation","Is permitted","Is outside the standard","Is misrepresentation"],"a":0,"why":"Subsection A."},
  {"q":"The signed commitment:","opts":["Is part of the duty","Is a formality","Has no value","Is optional"],"a":0,"why":"Commitment to the program."},
  {"q":"The standard judges:","opts":["The overall impression","The letter only","Intention only","Reputation"],"a":0,"why":"The meaning read."},
  {"q":"Referring to the designation before it is awarded:","opts":["Is misleading","Is correct","Is permitted","Is outside the standard"],"a":0,"why":"Distortion in degree."}]}

out = {
 "slug":"cf2-50",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["السلوك في البرنامج","Conduct"],["الإشارة إلى اللقب","Reference"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-50.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
