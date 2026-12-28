# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار الرابع ينقل الالتزام من العميل إلى جهة العمل: الموظف يعمل لمصلحة صاحب العمل، ويُفصح عن أي منفعة إضافية، ويشرف على من يعملون تحته. والولاء هنا ليس طاعة عمياء بل التزام بالقواعد وبمصلحة الجهة، ويقف عند حد المخالفة."},
  {"type":"table","title":"الفروع الثلاثة","head":["الفرع","جوهره"],"rows":[
   ["أ — الولاء","العمل لمصلحة صاحب العمل وعدم الإضرار به"],
   ["ب — ترتيبات الأجر الإضافي","إفصاح مسبق وموافقة مكتوبة"],
   ["ج — مسؤولية المشرفين","إجراءات تمنع المخالفة وتكشفها"]]},
  {"type":"note","t":"قاعدة: الولاء لا يجعل الموظف شريكًا في المخالفة. إن طُلب منه ما يخالف القانون أو المدونة، فالالتزام الأعلى يتقدم، والانفصال والإبلاغ هو المسار الصحيح لا الطاعة."}],
 "en":[
  {"type":"p","t":"Standard IV moves the duty from the client to the employer: an employee works for the employer's interest, discloses any additional benefit, and supervises those below. Loyalty here is not blind obedience but commitment to the rules and to the firm's interest, and it stops at a violation."},
  {"type":"table","title":"The three subsections","head":["Subsection","Its core"],"rows":[
   ["A, loyalty","Work for the employer's interest and do not harm it"],
   ["B, additional compensation","Prior disclosure and written consent"],
   ["C, supervisory responsibility","Procedures that prevent and detect violations"]]},
  {"type":"note","t":"The rule: loyalty does not make an employee a partner in a violation. Where asked to do what breaks the law or the code, the higher duty comes first, and dissociating and reporting is the right path rather than obedience."}]})

S.append({
 "h_ar":"الولاء والانتقال","h_en":"Loyalty and leaving",
 "ar":[
  {"type":"table","title":"ما يطلبه الفرع أ","head":["الموقف","القاعدة"],"rows":[
   ["العمل بعد ساعات في نشاط منافس","يحتاج إذنًا من صاحب العمل"],
   ["أخذ قاعدة عملاء أو ملفات","ممنوع: ملكها للجهة"],
   ["التواصل مع عملاء للانتقال قبل الاستقالة","ممنوع: إضرار بصاحب العمل"],
   ["استخدام مهاراتك الشخصية بعد ترك العمل","مسموح: المهارة ليست ملكًا للجهة"],
   ["التبليغ عن مخالفة داخلية","مسموح ومحمي"],
   ["الاستقالة بإشعار متفق عليه","سلوك صحيح"]]},
  {"type":"p","t":"والفرق بين المهارة والملكية هو الحد الفاصل: ما تعلّمته من خبرة يبقى معك، وما بنيته بأموال الجهة ووقتها وبياناتها يبقى لها. ولهذا يكون أخذ قائمة العملاء أو نموذج داخلي أو بيانات تاريخية مخالفةً، بينما يكون استخدام خبرتك في التحليل مسموحًا."},
  {"type":"p","t":"والتحضير للانتقال مشروع في حدوده: تجهيز السيرة والتفاوض مع جهة جديدة مسموح، أما دعوة العملاء للانتقال قبل الاستقالة فإضرار بصاحب العمل الحالي، ولو لم يُوقَّع عقد يمنع المنافسة."},
  {"type":"note","t":"قاعدة الإشعار: احترم مدة الإشعار والقيود التعاقدية، وأبلغ بالانتقال في وقته. من يخفي الانتقال حتى اللحظة الأخيرة يخلق شكًا في ولائه ويضعف موقفه في كل ما بعده."}],
 "en":[
  {"type":"table","title":"What subsection A requires","head":["Situation","The rule"],"rows":[
   ["Evening work in a competing business","Needs the employer's permission"],
   ["Taking a client list or files","Not allowed: they belong to the firm"],
   ["Approaching clients about moving before resigning","Not allowed: it harms the employer"],
   ["Using your own skills after leaving","Permitted: a skill is not the firm's property"],
   ["Reporting an internal violation","Permitted and protected"],
   ["Resigning with the agreed notice","Correct conduct"]]},
  {"type":"p","t":"The line between skill and property is the dividing point: what you learned from experience stays with you, and what you built with the firm's money, time and data stays with it. Taking a client list, an internal model or historical data is therefore a violation, while using your analytical experience is not."},
  {"type":"p","t":"Preparing to move is legitimate within limits: updating a CV and negotiating with a new employer is permitted, while inviting clients to follow before resigning harms the current employer, even without a non-compete clause."},
  {"type":"note","t":"A notice rule: respect the notice period and contractual limits, and announce the move in its time. Concealing it until the last moment creates doubt about loyalty and weakens your position in everything after."}]})

S.append({
 "h_ar":"الأجر الإضافي والإشراف","h_en":"Additional pay and supervision",
 "ar":[
  {"type":"table","title":"ب — الأجر الإضافي","head":["الموقف","القاعدة"],"rows":[
   ["مكافأة من عميل على خدمة","إفصاح وموافقة مكتوبة مسبقة"],
   ["عضو مجلس إدارة في شركة","إفصاح عن الطبيعة والمبلغ"],
   ["عمل استشاري خارجي","موافقة مكتوبة قبل البدء"],
   ["أتعاب إحالة","إفصاح للعميل وصاحب العمل"],
   ["هدية من مُصدر","تُعالج بالمعيار الأول ب أيضًا"]]},
  {"type":"table","title":"ج — الإشراف","head":["الموقف","القاعدة"],"rows":[
   ["مشرف يعلم بمخالفة محتملة","يتصرف فورًا ويمنع استمرارها"],
   ["غياب نظام التزام","مسؤولية على المشرف"],
   ["تفويض بلا متابعة","لا يعفي من المسؤولية"],
   ["إجراءات مكتوبة وتدريب","دليل على الإشراف السليم"],
   ["مخالفة موظف تحت الإشراف","تستدعي تحقيقًا لا تجاهلًا"]]},
  {"type":"p","t":"ومسؤولية المشرف لا تُقاس بالعلم فقط بل بوجود نظام معقول: سياسة مكتوبة، وتدريب، ومراجعة، وقناة إبلاغ. المشرف الذي يقول «لم أعلم» بلا نظام يخالف المعيار لأنه لم يبنِ ما يجعل العلم ممكنًا."},
  {"type":"note","t":"قاعدة الإشراف: التصرف المطلوب عند العلم هو المنع والتصعيد، لا التغطية. ومن يستر على مخالفة صغيرة يصنع مخالفة أكبر لنفسه."}],
 "en":[
  {"type":"table","title":"B, additional compensation","head":["Situation","The rule"],"rows":[
   ["A bonus from a client for a service","Prior disclosure and written consent"],
   ["A board seat at a company","Disclose the nature and the amount"],
   ["Outside consulting","Written consent before starting"],
   ["Referral fees","Disclosed to the client and the employer"],
   ["A gift from an issuer","Also handled under Standard I B"]]},
  {"type":"table","title":"C, supervision","head":["Situation","The rule"],"rows":[
   ["A supervisor learns of a possible violation","Act at once and stop it continuing"],
   ["No compliance system in place","The supervisor is responsible"],
   ["Delegation without follow-up","Does not remove responsibility"],
   ["Written procedures and training","Evidence of sound supervision"],
   ["A subordinate's violation","Calls for an investigation, not neglect"]]},
  {"type":"p","t":"Supervisory responsibility is measured not by knowledge alone but by whether a reasonable system exists: a written policy, training, review and a reporting channel. A supervisor who says I did not know with no system in place violates the standard, because they built nothing that made knowing possible."},
  {"type":"note","t":"A supervision rule: the required act on learning of a violation is to stop it and escalate, not to cover it. Someone who hides a small violation creates a larger one for themselves."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["محلل يجهّز عرضًا لعميل في شركة منافسة أثناء العمل","أ","مخالفة"],
   ["موظف يأخذ ملفاته التحليلية التي بناها في العمل","أ","مخالفة: ملك الجهة"],
   ["مشرف يبلغ الالتزام عن شك في مخالفة","ج","سلوك صحيح"],
   ["محلل يقبل أتعاب استشارة من عميل بلا إبلاغ","ب","مخالفة"],
   ["موظف يستخدم مهارته التحليلية في وظيفة جديدة","أ","مسموح"],
   ["مشرف يفوض المهام ولا يراجع أبدًا","ج","مخالفة إشراف"],
   ["إفصاح عن عضو مجلس إدارة بأجر","ب","سلوك صحيح عند الإفصاح"],
   ["التبليغ عن مخالفة قانونية داخلية","أ","مسموح ومحمي"]]},
  {"type":"calc","title":"قائمة تحقق قبل قبول منفعة","lines":[
   ["هل تعلم جهة عملك؟","إن لا فالإفصاح مطلوب"],
   ["هل المنفعة نقدية أم عينية؟","كلتاهما تُفصح"],
   ["هل تتعارض مع واجبك؟","إن نعم فالرفض"],
   ["هل لديك موافقة مكتوبة؟","شرط للبدء"]]},
  {"type":"note","t":"لاحظ أن أغلب مخالفات المعيار الرابع تُمنع بورقة واحدة: إفصاح مكتوب قبل العمل. ومن يؤجل الإفصاح إلى ما بعد القبول يحوّل فرصة مشروعة إلى مخالفة."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["An analyst prepares a pitch for a client at a competitor while employed","A","A violation"],
   ["An employee takes the analytical files they built at work","A","A violation: they belong to the firm"],
   ["A supervisor tells compliance of a suspected violation","C","Correct conduct"],
   ["An analyst accepts consulting fees from a client without informing anyone","B","A violation"],
   ["An employee uses analytical skill in a new job","A","Permitted"],
   ["A supervisor delegates and never reviews","C","A supervisory violation"],
   ["Disclosing a paid board seat","B","Correct conduct with disclosure"],
   ["Reporting an internal legal violation","A","Permitted and protected"]]},
  {"type":"calc","title":"A checklist before accepting a benefit","lines":[
   ["Does your employer know?","if not, disclosure is required"],
   ["Is it cash or in kind?","both are disclosed"],
   ["Does it conflict with your duty?","if so, decline"],
   ["Do you have written consent?","a condition before starting"]]},
  {"type":"note","t":"Note that most Standard IV violations are prevented by one page: written disclosure before the work. Delaying disclosure until after acceptance turns a legitimate opportunity into a violation."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار الرابع: ولاء، أجر إضافي، إشراف.","الولاء لا يشمل الطاعة في المخالفة.","المهارة تبقى معك، وبيانات الجهة ونماذجها تبقى لها.","قاعدة العملاء ليست ملكًا للموظف.","التواصل مع العملاء قبل الاستقالة إضرار بصاحب العمل.","احترام مدة الإشعار جزء من الولاء.","الأجر الإضافي يحتاج إفصاحًا وموافقة مكتوبة مسبقة.","أتعاب الإحالة تُفصح للعميل وللجهة.","مسؤولية المشرف تُقاس بوجود نظام لا بالعلم وحده.","عند العلم بمخالفة: منع وتصعيد لا تغطية.","التفويض لا يعفي من المسؤولية.","الإبلاغ عن مخالفة مسموح ومحمي."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","ملكية البيانات والانتقال والإشعار"],
   ["ب","إفصاح مكتوب مسبق"],
   ["ج","نظام وتدريب ومنع وتصعيد"]]}],
 "en":[
  {"type":"ul","items":["Standard IV: loyalty, additional compensation, supervision.","Loyalty does not include obedience to a violation.","Skill stays with you; the firm's data and models stay with it.","A client list is not the employee's property.","Approaching clients before resigning harms the employer.","Respecting the notice period is part of loyalty.","Additional compensation needs prior disclosure and written consent.","Referral fees are disclosed to the client and the firm.","Supervision is measured by the system, not by knowledge alone.","On learning of a violation: stop it and escalate, never cover it.","Delegation does not remove responsibility.","Reporting a violation is permitted and protected."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Data ownership, moving on, notice"],
   ["B","Prior written disclosure"],
   ["C","System, training, prevention, escalation"]]}]})

AR = {
 "title":"دليل المعيار الرابع: الواجبات تجاه صاحب العمل",
 "sub":"المستوى الثاني · الأخلاق — الولاء وحدود الملكية والانتقال، والأجر الإضافي والموافقة المكتوبة، ومسؤولية المشرفين ونظام الالتزام، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"الولاء","kids":["ملكية البيانات","النشاط المنافس","الإشعار","الإبلاغ"]},
  {"t":"الأجر","kids":["إفصاح","موافقة مكتوبة","مجلس إدارة","أتعاب إحالة"]},
  {"t":"الإشراف","kids":["نظام","تدريب","مراجعة","تصعيد"]}],
 "mcq":[
  {"q":"المعيار الرابع يشمل:","opts":["الولاء والأجر الإضافي والإشراف","العميل فقط","السوق فقط","اللقب"],"a":0,"why":"ثلاثة فروع."},
  {"q":"الولاء تجاه صاحب العمل:","opts":["لا يشمل الطاعة في المخالفة","يشمل كل ما يُطلب","يسبق القانون","لا حد له"],"a":0,"why":"الالتزام الأعلى يتقدم."},
  {"q":"قاعدة العملاء:","opts":["ملك لصاحب العمل","ملك للموظف","مباحة للطرفين","لا تخص المعايير"],"a":0,"why":"لا تُنقل."},
  {"q":"المهارة الشخصية بعد ترك العمل:","opts":["تبقى مع الموظف","تعود للجهة","محظورة","تحريف"],"a":0,"why":"المهارة ليست ملكًا."},
  {"q":"التواصل مع العملاء قبل الاستقالة:","opts":["مخالفة","مباح","مطلوب","لا علاقة"],"a":0,"why":"إضرار بصاحب العمل."},
  {"q":"أتعاب استشارة من عميل:","opts":["إفصاح وموافقة مكتوبة مسبقة","مباحة","ممنوعة دائمًا","لا تخص المعايير"],"a":0,"why":"الفرع ب."},
  {"q":"أتعاب الإحالة:","opts":["تُفصح للعميل وللجهة","سرية","ممنوعة","لا تُحسب"],"a":0,"why":"الإفصاح شرط."},
  {"q":"مسؤولية المشرف تُقاس بـ:","opts":["وجود نظام معقول","العلم فقط","عدد الموظفين","النتائج المالية"],"a":0,"why":"النظام هو الدليل."},
  {"q":"عند العلم بمخالفة محتملة:","opts":["منع وتصعيد","تجاهل","تغطية","انتظار"],"a":0,"why":"الفرع ج."},
  {"q":"التفويض بلا متابعة:","opts":["لا يعفي من المسؤولية","يعفي","ينقل المسؤولية","ممنوع"],"a":0,"why":"المسؤولية تبقى."},
  {"q":"الإبلاغ عن مخالفة قانونية:","opts":["مسموح ومحمي","مخالفة","ممنوع","تحريف"],"a":0,"why":"الالتزام الأعلى."},
  {"q":"مدة الإشعار عند الانتقال:","opts":["تُحترم كجزء من الولاء","لا معنى لها","تُلغى","تُختصر دائمًا"],"a":0,"why":"الالتزام التعاقدي."}]}

EN = {
 "title":"Guidance for Standard IV: duties to employers",
 "sub":"Level II · Ethics — loyalty and the limits of ownership and moving on, additional compensation and written consent, and supervisory responsibility and the compliance system, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Loyalty","kids":["Data ownership","Competing work","Notice","Reporting"]},
  {"t":"Compensation","kids":["Disclosure","Written consent","Board seats","Referral fees"]},
  {"t":"Supervision","kids":["A system","Training","Review","Escalation"]}],
 "mcq":[
  {"q":"Standard IV covers:","opts":["Loyalty, additional compensation and supervision","The client only","The market only","The designation"],"a":0,"why":"Three subsections."},
  {"q":"Loyalty to the employer:","opts":["Does not include obedience to a violation","Covers everything asked","Comes before the law","Has no limit"],"a":0,"why":"The higher duty comes first."},
  {"q":"A client list is:","opts":["The employer's property","The employee's","Open to both","Outside the standards"],"a":0,"why":"It is not carried away."},
  {"q":"Personal skill after leaving:","opts":["Stays with the employee","Returns to the firm","Is banned","Is misrepresentation"],"a":0,"why":"A skill is not property."},
  {"q":"Approaching clients before resigning:","opts":["A violation","Permitted","Required","Unrelated"],"a":0,"why":"It harms the employer."},
  {"q":"Consulting fees from a client:","opts":["Prior disclosure and written consent","Permitted","Always banned","Outside the standards"],"a":0,"why":"Subsection B."},
  {"q":"Referral fees:","opts":["Are disclosed to the client and the firm","Stay confidential","Are banned","Are not counted"],"a":0,"why":"Disclosure is the condition."},
  {"q":"Supervisory responsibility is measured by:","opts":["A reasonable system","Knowledge alone","Headcount","Financial results"],"a":0,"why":"The system is the evidence."},
  {"q":"On learning of a possible violation:","opts":["Stop it and escalate","Ignore it","Cover it","Wait"],"a":0,"why":"Subsection C."},
  {"q":"Delegation without follow-up:","opts":["Does not remove responsibility","Removes it","Transfers it","Is banned"],"a":0,"why":"Responsibility stays."},
  {"q":"Reporting a legal violation:","opts":["Is permitted and protected","Is a violation","Is banned","Is misrepresentation"],"a":0,"why":"The higher duty."},
  {"q":"The notice period on leaving:","opts":["Is respected as part of loyalty","Is meaningless","Is cancelled","Is always shortened"],"a":0,"why":"A contractual duty."}]}

out = {
 "slug":"cf2-47",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["الولاء والانتقال","Loyalty"],["الأجر والإشراف","Pay and supervision"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-47.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
