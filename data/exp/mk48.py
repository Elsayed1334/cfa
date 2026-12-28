# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار الخامس يحمي جودة العمل نفسه: أن يكون التحليل مبنيًا على أساس معقول، وأن يكون التواصل مع العميل صادقًا وكاملًا، وأن تبقى السجلات التي تثبت ما فعلته ولماذا. فالرأي بلا أساس تخمين، والرأي بلا توثيق غير قابل للتحقق."},
  {"type":"table","title":"الفروع الثلاثة","head":["الفرع","جوهره"],"rows":[
   ["أ — الاجتهاد والأساس المعقول","عملية بحثية كافية قبل التوصية"],
   ["ب — التواصل","إبلاغ العميل بالجوهر والمخاطر والقيود"],
   ["ج — حفظ السجلات","أدلة تدعم التحليل والتوصية"]]},
  {"type":"note","t":"قاعدة: الأساس المعقول يُقاس بالعملية لا بالنتيجة. توصية صحيحة بحظ بلا عملية ليست التزامًا، وتوصية خاطئة بعد عملية سليمة قد تكون ملتزمة. المعيار يحكم على الطريقة."}],
 "en":[
  {"type":"p","t":"Standard V protects the quality of the work itself: analysis built on a reasonable basis, communication with the client that is honest and complete, and records that show what you did and why. An opinion without a basis is a guess, and an opinion without a record cannot be verified."},
  {"type":"table","title":"The three subsections","head":["Subsection","Its core"],"rows":[
   ["A, diligence and a reasonable basis","Enough research before the recommendation"],
   ["B, communication","Telling the client the substance, risks and limits"],
   ["C, record retention","Evidence supporting the analysis and the recommendation"]]},
  {"type":"note","t":"The rule: a reasonable basis is measured by the process rather than the outcome. A lucky correct call with no process is not compliance, and a wrong call after sound work may be. The standard judges the method."}]})

S.append({
 "h_ar":"الاجتهاد والأساس المعقول","h_en":"Diligence and a reasonable basis",
 "ar":[
  {"type":"table","title":"ما يطلبه الفرع أ","head":["الموقف","القاعدة"],"rows":[
   ["استخدام بحث من طرف ثالث","مراجعته وفهم افتراضاته لا نسخه"],
   ["نموذج كمي جاهز","فهم افتراضاته وحدوده والإفصاح عنها"],
   ["توصية جماعية","يجوز إبقاء رأي مخالف مع تسجيله"],
   ["توصية بناء على محادثة واحدة","غير كافية"],
   ["منتج معقد","اختبار سيناريوهات وضغط"],
   ["تغطية شركة جديدة","زيارة وفهم للنموذج والقطاع"]]},
  {"type":"p","t":"والقاعدة العملية: قبل التوصية يجب أن تستطيع الإجابة على ثلاثة أسئلة — ما الفرضية التي أقوم عليها، وما الذي يبطلها، وما الذي فعلته للتحقق منها. من لا يستطيع الإجابة لا يملك أساسًا معقولًا ولو كان واثقًا."},
  {"type":"p","t":"وبحث الطرف الثالث ليس عيبًا بل خطر إسناد: من يستخدمه مسؤول عن تقييمه. والسؤال ليس «هل التقرير مشهور؟» بل «هل افتراضاته سليمة وقابلة للتطبيق على الحالة التي أدرسها؟»."},
  {"type":"note","t":"قاعدة النموذج: كل نموذج يعطي رقمًا واثقًا، والثقة ليست دليلًا. اختبار النموذج بتغيير افتراض واحد ومعرفة مقدار تحرك النتيجة هو ما يفرق بين نموذج مفهوم ونموذج مستعار."}],
 "en":[
  {"type":"table","title":"What subsection A requires","head":["Situation","The rule"],"rows":[
   ["Using third-party research","Review it and understand its assumptions rather than copying it"],
   ["A ready-made quantitative model","Understand its assumptions and limits and disclose them"],
   ["A house recommendation","A dissenting view may be kept, with the record"],
   ["A recommendation from one conversation","Not sufficient"],
   ["A complex product","Scenario and stress testing"],
   ["Initiating coverage of a company","A visit and an understanding of the model and the sector"]]},
  {"type":"p","t":"The working rule: before a recommendation you should be able to answer three questions, what is the thesis, what would break it, and what did you do to test it. Someone who cannot answer has no reasonable basis even when confident."},
  {"type":"p","t":"Third-party research is not a fault but an attribution risk: whoever uses it is responsible for judging it. The question is not whether the report is well known but whether its assumptions are sound and applicable to the case at hand."},
  {"type":"note","t":"A model rule: every model produces a confident number, and confidence is not evidence. Testing the model by changing one assumption and seeing how far the answer moves is what separates an understood model from a borrowed one."}]})

S.append({
 "h_ar":"التواصل والسجلات","h_en":"Communication and records",
 "ar":[
  {"type":"table","title":"ب — التواصل","head":["الموقف","القاعدة"],"rows":[
   ["تقرير يخلط الرأي بالحقيقة","تمييز واضح بينهما"],
   ["توقعات بلا ذكر مخاطر","غير كافٍ"],
   ["تغيير توصية","إبلاغ العملاء المتأثرين"],
   ["منهج تحليل خاص","يُشرح جوهره لا تفاصيله السرية"],
   ["قيود التوصية","تُذكر صراحةً"],
   ["تقرير طويل معقد","يُبسَّط دون إخفاء الجوهر"]]},
  {"type":"table","title":"ج — حفظ السجلات","head":["الموقف","القاعدة"],"rows":[
   ["سجلات التحليل","تبقى ملكًا للجهة لا للفرد"],
   ["مدة الاحتفاظ","بحسب السياسة والقانون المحلي"],
   ["توصية شفهية","تُوثَّق كتابةً"],
   ["تعديل نموذج","يُحفظ الإصدار السابق"],
   ["سجلات ما بعد ترك العمل","تبقى مع الجهة"]]},
  {"type":"p","t":"والتواصل الجيد لا يعني الإفصاح عن كل تفصيل تقني، بل الإفصاح عمّا يحتاجه العميل ليتخذ قرارًا: الفكرة، والمخاطر، والقيود، والافتراضات الحساسة. أما إخفاء الجوهر بحجة السرية فهو تحريف لا حماية."},
  {"type":"note","t":"قاعدة التوثيق: إن لم يكن القرار موثقًا فلا وجود له عند المراجعة. والمراجعة لا تحكم على نيتك بل على ما تستطيع إثباته بورقة أو ملف."}],
 "en":[
  {"type":"table","title":"B, communication","head":["Situation","The rule"],"rows":[
   ["A report mixing opinion with fact","A clear distinction between them"],
   ["Projections with no mention of risk","Insufficient"],
   ["A changed recommendation","Inform the affected clients"],
   ["A proprietary method","Explain its substance, not its confidential detail"],
   ["Limits of the recommendation","Stated explicitly"],
   ["A long, complex report","Simplified without hiding the substance"]]},
  {"type":"table","title":"C, record retention","head":["Situation","The rule"],"rows":[
   ["Analysis records","Remain the firm's property rather than the individual's"],
   ["The retention period","Per policy and local law"],
   ["A verbal recommendation","Documented in writing"],
   ["A model revision","The earlier version is kept"],
   ["Records after leaving a job","They stay with the firm"]]},
  {"type":"p","t":"Good communication does not mean disclosing every technical detail but what the client needs to decide: the thesis, the risks, the limits and the sensitive assumptions. Hiding the substance under confidentiality is misrepresentation, not protection."},
  {"type":"note","t":"A documentation rule: a decision that is not documented does not exist in a review. The review judges not your intention but what a file or a page can prove."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["توصية بناء على تقرير طرف ثالث بلا مراجعة","أ","مخالفة"],
   ["نموذج مستعار بلا فهم افتراضاته","أ","مخالفة"],
   ["تقرير يذكر التوقعات بلا مخاطر","ب","مخالفة"],
   ["تغيير توصية من شراء إلى بيع بلا إبلاغ","ب","مخالفة"],
   ["حذف السجلات بعد ترك العمل","ج","مخالفة"],
   ["إبقاء رأي مخالف مسجلًا في ملف التوصية","أ","سلوك صحيح"],
   ["شرح منهج التحليل دون كشف تفاصيل مملوكة","ب","سلوك صحيح"],
   ["توصية شفهية موثقة لاحقًا","ج","سلوك صحيح"]]},
  {"type":"calc","title":"قائمة تحقق قبل نشر توصية","lines":[
   ["هل قرأت المصادر بنفسي؟","لا اعتماد على السمعة"],
   ["هل اختبرت الافتراض الحساس؟","—"],
   ["هل ذكرت المخاطر والقيود؟","—"],
   ["هل حفظت النموذج وإصداره؟","—"]]},
  {"type":"note","t":"لاحظ أن مخالفات المعيار الخامس تظهر في المراجعة لا في الأداء: ملف ناقص، أو تقرير يخفي مخاطرة، أو توصية لا يعرف صاحبها سببها. ولهذا تكون الوقاية توثيقًا لا ذكاءً."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["A recommendation from third-party research with no review","A","A violation"],
   ["A borrowed model whose assumptions are not understood","A","A violation"],
   ["A report giving projections with no risks","B","A violation"],
   ["Changing a recommendation from buy to sell without telling clients","B","A violation"],
   ["Deleting records after leaving the firm","C","A violation"],
   ["Keeping a dissenting view in the recommendation file","A","Correct conduct"],
   ["Explaining the method without revealing proprietary detail","B","Correct conduct"],
   ["A verbal recommendation documented afterwards","C","Correct conduct"]]},
  {"type":"calc","title":"A checklist before publishing","lines":[
   ["Did I read the sources myself?","no reliance on reputation"],
   ["Did I test the sensitive assumption?","-"],
   ["Did I state the risks and limits?","-"],
   ["Did I keep the model and its version?","-"]]},
  {"type":"note","t":"Note that Standard V violations show up in a review rather than in performance: an incomplete file, a report hiding a risk, or a recommendation whose author does not know why. Prevention is documentation rather than cleverness."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار الخامس: اجتهاد وأساس معقول، تواصل، سجلات.","الأساس المعقول يُقاس بالعملية لا بالنتيجة.","بحث الطرف الثالث يحتاج مراجعة وفهم افتراضات.","النموذج يحتاج فهم افتراضاته وحدوده.","الرأي المخالف يجوز إبقاؤه مع تسجيله.","التواصل يميز الحقيقة من الرأي.","المخاطر والقيود تُذكر صراحةً.","تغيير التوصية يُبلَّغ للعملاء المتأثرين.","المنهج يُشرح جوهره دون كشف التفاصيل المملوكة.","السجلات ملك الجهة لا الفرد.","مدة الاحتفاظ بحسب السياسة والقانون المحلي.","المراجعة تحكم على ما تستطيع إثباته."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","العملية والافتراضات والاختبار"],
   ["ب","الحقيقة والمخاطر والقيود"],
   ["ج","الملكية والمدة والإصدارات"]]}],
 "en":[
  {"type":"ul","items":["Standard V: diligence and a reasonable basis, communication, records.","A reasonable basis is measured by the process, not the outcome.","Third-party research needs review and an understanding of its assumptions.","A model needs its assumptions and limits understood.","A dissenting view may be kept, with the record.","Communication separates fact from opinion.","Risks and limits are stated explicitly.","A changed recommendation is communicated to affected clients.","The method is explained in substance without disclosing proprietary detail.","Records belong to the firm, not the individual.","The retention period follows policy and local law.","A review judges what can be proven."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Process, assumptions, testing"],
   ["B","Fact, risks, limits"],
   ["C","Ownership, period, versions"]]}]})

AR = {
 "title":"دليل المعيار الخامس: التحليل والتوصيات والإجراءات",
 "sub":"المستوى الثاني · الأخلاق — الاجتهاد والأساس المعقول وبحث الطرف الثالث والنماذج، والتواصل مع العملاء وتمييز الحقيقة من الرأي، وحفظ السجلات وملكيتها، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"الاجتهاد","kids":["العملية","الافتراضات","الاختبار","بحث الطرف الثالث"]},
  {"t":"التواصل","kids":["الحقيقة والرأي","المخاطر","القيود","التغيير"]},
  {"t":"السجلات","kids":["الملكية","المدة","الإصدارات"]}],
 "mcq":[
  {"q":"الأساس المعقول يُقاس بـ:","opts":["العملية لا النتيجة","النتيجة","الشهرة","الثقة"],"a":0,"why":"المعيار يحكم على الطريقة."},
  {"q":"بحث طرف ثالث:","opts":["يحتاج مراجعة وفهم افتراضات","يُنسخ","ممنوع","لا مسؤولية"],"a":0,"why":"المستخدم مسؤول عن تقييمه."},
  {"q":"النموذج الكمي:","opts":["يجب فهم افتراضاته وحدوده","يُستخدم كما هو","لا يحتاج اختبارًا","سرّي دائمًا"],"a":0,"why":"الفرع أ."},
  {"q":"الرأي المخالف في توصية جماعية:","opts":["يجوز إبقاؤه مع تسجيله","يُحذف","مخالفة","يُنشر وحده"],"a":0,"why":"التوثيق يحمي."},
  {"q":"تقرير يخلط الرأي بالحقيقة:","opts":["مخالفة للتواصل","مقبول","مطلوب","لا علاقة"],"a":0,"why":"الفرع ب."},
  {"q":"توقعات بلا ذكر مخاطر:","opts":["غير كافية","مقبولة","مطلوبة","تحريف دائمًا"],"a":0,"why":"المخاطر جزء من الرسالة."},
  {"q":"تغيير التوصية:","opts":["يُبلَّغ للعملاء المتأثرين","سرّي","لا يلزم","يُنشر بعد شهر"],"a":0,"why":"الفرع ب."},
  {"q":"المنهج الخاص:","opts":["يُشرح جوهره لا تفاصيله","يُخفى كله","يُنشر كله","لا يُذكر"],"a":0,"why":"الجوهر حق العميل."},
  {"q":"السجلات ملك:","opts":["الجهة","الفرد","العميل","المنظم"],"a":0,"why":"الفرع ج."},
  {"q":"مدة الاحتفاظ:","opts":["بحسب السياسة والقانون","سنة واحدة دائمًا","لا حد","حتى الاستقالة"],"a":0,"why":"سياسة وقانون محلي."},
  {"q":"توصية شفهية:","opts":["تُوثَّق كتابةً","لا تُوثَّق","ممنوعة","تحريف"],"a":0,"why":"الفرع ج."},
  {"q":"المراجعة تحكم على:","opts":["ما تستطيع إثباته","النية","السمعة","العائد"],"a":0,"why":"التوثيق هو الدليل."}]}

EN = {
 "title":"Guidance for Standard V: investment analysis, recommendations and actions",
 "sub":"Level II · Ethics — diligence and a reasonable basis, third-party research and models, communication with clients and separating fact from opinion, and record retention and ownership, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Diligence","kids":["Process","Assumptions","Testing","Third-party research"]},
  {"t":"Communication","kids":["Fact and opinion","Risks","Limits","Change"]},
  {"t":"Records","kids":["Ownership","Period","Versions"]}],
 "mcq":[
  {"q":"A reasonable basis is measured by:","opts":["The process, not the outcome","The outcome","Reputation","Confidence"],"a":0,"why":"The standard judges the method."},
  {"q":"Third-party research:","opts":["Needs review and an understanding of its assumptions","Is copied","Is banned","Carries no responsibility"],"a":0,"why":"The user is responsible for judging it."},
  {"q":"A quantitative model:","opts":["Needs its assumptions and limits understood","Is used as is","Needs no testing","Is always confidential"],"a":0,"why":"Subsection A."},
  {"q":"A dissenting view in a house recommendation:","opts":["May be kept, with the record","Is deleted","Is a violation","Is published alone"],"a":0,"why":"Documentation protects."},
  {"q":"A report mixing opinion with fact:","opts":["Violates the communication duty","Is acceptable","Is required","Is unrelated"],"a":0,"why":"Subsection B."},
  {"q":"Projections with no mention of risk:","opts":["Are insufficient","Are acceptable","Are required","Are always misrepresentation"],"a":0,"why":"Risk is part of the message."},
  {"q":"A changed recommendation:","opts":["Is communicated to affected clients","Stays confidential","Need not be","Is published a month later"],"a":0,"why":"Subsection B."},
  {"q":"A proprietary method:","opts":["Its substance is explained, not its detail","Is hidden entirely","Is published entirely","Is not mentioned"],"a":0,"why":"The substance belongs to the client."},
  {"q":"Records belong to:","opts":["The firm","The individual","The client","The regulator"],"a":0,"why":"Subsection C."},
  {"q":"The retention period:","opts":["Follows policy and law","Is one year always","Has no limit","Ends at resignation"],"a":0,"why":"Policy and local law."},
  {"q":"A verbal recommendation:","opts":["Is documented in writing","Is not documented","Is banned","Is misrepresentation"],"a":0,"why":"Subsection C."},
  {"q":"A review judges:","opts":["What can be proven","Intention","Reputation","Return"],"a":0,"why":"Documentation is the evidence."}]}

out = {
 "slug":"cf2-48",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["الاجتهاد","Diligence"],["التواصل والسجلات","Communication"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-48.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
