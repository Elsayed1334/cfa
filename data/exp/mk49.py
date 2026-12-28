# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"تضارب المصالح ليس خطأً في نفسه، وإخفاؤه هو الخطأ. المحلل قد يملك سهمًا يغطيه، والشركة قد تبيع لعملائها منتجًا تربح منه أكثر، والوسيط قد يتلقى أتعاب إحالة. المعيار السادس لا يطلب الكمال بل الشفافية والترتيب: أبلغ، ثم قدّم مصلحة العميل، ثم اكشف أتعاب الإحالة."},
  {"type":"table","title":"الفروع الثلاثة","head":["الفرع","جوهره"],"rows":[
   ["أ — الإفصاح عن التضارب","إبلاغ الجهة والعميل قبل الخدمة أو معها"],
   ["ب — أولوية المعاملات","العميل ثم الجهة ثم الحساب الشخصي"],
   ["ج — أتعاب الإحالة","إفصاح عن طبيعتها وقيمتها للطرفين"]]},
  {"type":"note","t":"قاعدة: الإفصاح يجب أن يكون واضحًا وفي وقته ومفهومًا، لا مدفونًا في هامش. الإفصاح الذي لا يفهمه العميل ليس إفصاحًا بل حماية شكلية للشركة."}],
 "en":[
  {"type":"p","t":"A conflict of interest is not a fault in itself, and concealing it is the fault. An analyst may own shares in a company they cover, a firm may sell a product that pays it more, and a broker may receive a referral fee. Standard VI does not demand perfection but transparency and order: disclose, then put the client's interest first, then disclose referral fees."},
  {"type":"table","title":"The three subsections","head":["Subsection","Its core"],"rows":[
   ["A, disclosure of conflicts","Informing the firm and the client before or with the service"],
   ["B, priority of transactions","Client, then firm, then the personal account"],
   ["C, referral fees","Disclosing their nature and value to both sides"]]},
  {"type":"note","t":"The rule: disclosure must be clear, timely and understandable, not buried in a footnote. A disclosure the client does not understand is not disclosure but formal protection for the firm."}]})

S.append({
 "h_ar":"الإفصاح عن التضارب","h_en":"Disclosure of conflicts",
 "ar":[
  {"type":"table","title":"أمثلة على التضارب","head":["التضارب","كيف يُدار"],"rows":[
   ["المحلل يملك أسهمًا في شركة يغطيها","إفصاح للجهة والعميل، وقيود على التداول"],
   ["الشركة تُدير طرحًا لشركة يغطيها البحث","فصل الأقسام وحظر التغطية في الفترة"],
   ["مكافأة مرتبطة ببيع منتج معين","إفصاح عن طريقة الأجر"],
   ["عضو مجلس إدارة في شركة يغطيها","إفصاح وقد حظر أو قيود"],
   ["مصلحة في وسيط يُوجَّه إليه","إفصاح وتبرير المنفعة للعميل"],
   ["ملكية الشركة في صندوق تبيعه","إفصاح عن الملكية"]]},
  {"type":"p","t":"والتضارب على مستويين: تضارب شخصي (حساب المحلل، ملكيته، عضوياته) وتضارب مؤسسي (علاقات الشركة بالبنك الاستثماري، أو بصناعة المنتج، أو بأتعاب التوزيع). والمستوى المؤسسي أخطر لأنه لا يراه العميل إلا إذا أُبلغ به صراحةً."},
  {"type":"p","t":"والتوقيت جزء من الإفصاح: يجب أن يصل قبل القرار لا بعده. الإفصاح في التقرير السنوي بعد أن اشترى العميل المنتج لا يصحح شيئًا، لأن القرار اتُّخذ على أساس ناقص."},
  {"type":"note","t":"قاعدة الترتيب: إن تعذّر إدارة التضارب بالإفصاح والفصل، فالامتناع هو الحل. لا يوجد تضارب يُدار بالصمت، ولا تضارب تُبرّره النية الحسنة."}],
 "en":[
  {"type":"table","title":"Examples of conflicts","head":["The conflict","How it is managed"],"rows":[
   ["An analyst owns shares in a covered company","Disclosure to the firm and client, with trading restrictions"],
   ["The firm runs an offering for a covered company","Information barriers and a blackout on coverage"],
   ["Pay tied to selling a particular product","Disclosure of the compensation method"],
   ["A board seat at a covered company","Disclosure, and a ban or restrictions"],
   ["An interest in a broker receiving the orders","Disclosure and a justification of the benefit to the client"],
   ["The firm owns a fund it sells","Disclosure of the ownership"]]},
  {"type":"p","t":"Conflicts exist at two levels: personal, the analyst's account, holdings and directorships, and institutional, the firm's relationships with an investment bank, a product manufacturer or a distribution fee. The institutional level is more dangerous because the client sees it only if told plainly."},
  {"type":"p","t":"Timing is part of disclosure: it must arrive before the decision, not after. Disclosure in an annual report once the client has bought the product corrects nothing, because the decision was taken on incomplete grounds."},
  {"type":"note","t":"An ordering rule: where a conflict cannot be managed by disclosure and separation, abstaining is the answer. No conflict is managed by silence, and none is justified by good intentions."}]})

S.append({
 "h_ar":"أولوية المعاملات وأتعاب الإحالة","h_en":"Priority and referral fees",
 "ar":[
  {"type":"table","title":"ب — أولوية المعاملات","head":["الموقف","القاعدة"],"rows":[
   ["تداول شخصي قبل تنفيذ أمر العميل","ممنوع: استباق (front running)"],
   ["تخصيص إصدار جديد للحساب الشخصي","ممنوع عادةً"],
   ["حساب أفراد الأسرة","يُعامل كحساب شخصي"],
   ["طلب موافقة مسبقة قبل التداول","إجراء وقائي معتاد"],
   ["فترات حظر حول التوصيات","إجراء وقائي"],
   ["الترتيب الصحيح","العميل ثم الجهة ثم الشخصي"]]},
  {"type":"table","title":"ج — أتعاب الإحالة","head":["الموقف","القاعدة"],"rows":[
   ["أتعاب مقابل إحالة عميل","إفصاح للعميل والجهة"],
   ["طبيعتها وقيمتها","تُذكر لا تُخفى"],
   ["أتعاب متكررة","إفصاح مستمر لا مرة واحدة"],
   ["إحالة إلى وسيط تملكه الشركة","إفصاح إضافي"],
   ["عدم الإفصاح","مخالفة"]]},
  {"type":"p","t":"والاستباق ليس فقط التداول قبل العميل في الورقة نفسها، بل استخدام المعلومة عن أمر كبير قادم للتداول أو لتغيير السعر. ولهذا تُبنى الجدران الداخلية والرقابة على الأوامر، لا الاعتماد على انضباط الأفراد."},
  {"type":"note","t":"قاعدة الأولوية: اسأل دائمًا «لمن هذا الأمر أولًا؟» — العميل، ثم صاحب العمل، ثم أنت. وأي ترتيب آخر يُعدّ استغلالًا للموقع لا ميزة مشروعة."}],
 "en":[
  {"type":"table","title":"B, priority of transactions","head":["Situation","The rule"],"rows":[
   ["Trading personally before executing a client order","Not allowed: front running"],
   ["Allocating a new issue to the personal account","Usually not allowed"],
   ["A family member's account","Treated as a personal account"],
   ["Pre-clearance before trading","A customary preventive step"],
   ["Blackout periods around recommendations","A preventive step"],
   ["The correct order","Client, then firm, then personal"]]},
  {"type":"table","title":"C, referral fees","head":["Situation","The rule"],"rows":[
   ["A fee for referring a client","Disclosed to the client and the firm"],
   ["Its nature and value","Stated, not hidden"],
   ["Recurring fees","Disclosed continuously, not once"],
   ["A referral to a broker the firm owns","Additional disclosure"],
   ["Failing to disclose","A violation"]]},
  {"type":"p","t":"Front running is not only trading ahead of a client in the same security but using knowledge of a large order to trade or to move the price. That is why internal barriers and order surveillance are built rather than relying on individual discipline."},
  {"type":"note","t":"A priority rule: always ask whose order this is first, the client, the employer or you. Any other order is an exploitation of position rather than a legitimate edge."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["محلل يشتري سهمًا يغطيه بلا إفصاح","أ","مخالفة"],
   ["إفصاح في تقرير البحث عن ملكية المحلل","أ","سلوك صحيح"],
   ["مدير ينفذ أمره الشخصي قبل أمر عميل كبير","ب","مخالفة استباق"],
   ["تخصيص إصدار جديد للحساب الشخصي","ب","مخالفة"],
   ["وسيط يتلقى أتعاب إحالة بلا إفصاح","ج","مخالفة"],
   ["إفصاح عن أتعاب الإحالة للعميل والجهة","ج","سلوك صحيح"],
   ["فترة حظر حول تغيير التوصية","ب","سلوك صحيح"],
   ["إخفاء أن الشركة تملك الصندوق الذي تبيعه","أ","مخالفة"]]},
  {"type":"calc","title":"قائمة تحقق قبل التداول الشخصي","lines":[
   ["هل يوجد أمر عميل معلّق؟","إن نعم فلا تداول"],
   ["هل أنا في فترة حظر؟","—"],
   ["هل حصلت على موافقة مسبقة؟","—"],
   ["هل التداول مبلغ عنه؟","—"]]},
  {"type":"note","t":"لاحظ أن الإفصاح وحده لا يكفي في الاستباق: حتى لو أفصحت بأنك تتداول، فأنت لم تحصل على حق الأسبقية على العميل. الإفصاح يعالج التضارب ولا يعالج الاستغلال."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["An analyst buys a covered stock without disclosure","A","A violation"],
   ["Disclosing the analyst's holding in the research report","A","Correct conduct"],
   ["A manager executes a personal order before a large client order","B","A front-running violation"],
   ["Allocating a new issue to a personal account","B","A violation"],
   ["A broker receives referral fees without disclosure","C","A violation"],
   ["Disclosing referral fees to the client and the firm","C","Correct conduct"],
   ["A blackout around a change of recommendation","B","Correct conduct"],
   ["Concealing that the firm owns the fund it sells","A","A violation"]]},
  {"type":"calc","title":"A checklist before personal trading","lines":[
   ["Is a client order pending?","if so, do not trade"],
   ["Am I in a blackout?","-"],
   ["Do I have prior clearance?","-"],
   ["Is the trade reported?","-"]]},
  {"type":"note","t":"Note that disclosure alone does not cure front running: even disclosed, it gives you no right to precedence over the client. Disclosure addresses a conflict, it does not license an exploitation."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار السادس: إفصاح، أولوية، أتعاب إحالة.","التضارب ليس مخالفة، وإخفاؤه مخالفة.","الإفصاح قبل القرار لا بعده.","الإفصاح واضح ومفهوم لا مدفون.","تضارب شخصي وتضارب مؤسسي، والثاني أخطر.","الترتيب: العميل ثم الجهة ثم الشخصي.","الاستباق مخالفة ولو أُفصح عنه.","حساب الأسرة يُعامل كحساب شخصي.","الموافقة المسبقة وفترات الحظر إجراءات وقائية.","أتعاب الإحالة تُفصح للطرفين بطبيعتها وقيمتها.","الأتعاب المتكررة تحتاج إفصاحًا مستمرًا.","عند تعذّر الإدارة: الامتناع."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","الإفصاح والتوقيت والوضوح"],
   ["ب","الأسبقية والحظر والموافقة"],
   ["ج","الطبيعة والقيمة والاستمرار"]]}],
 "en":[
  {"type":"ul","items":["Standard VI: disclosure, priority, referral fees.","A conflict is not a violation; concealing it is.","Disclosure comes before the decision, not after.","Disclosure is clear and understandable, not buried.","Personal and institutional conflicts, the second more dangerous.","The order: client, firm, personal.","Front running is a violation even if disclosed.","A family account is treated as personal.","Pre-clearance and blackouts are preventive steps.","Referral fees are disclosed to both sides in nature and value.","Recurring fees need continuous disclosure.","Where a conflict cannot be managed, abstain."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Disclosure, timing, clarity"],
   ["B","Precedence, blackout, clearance"],
   ["C","Nature, value, continuity"]]}]})

AR = {
 "title":"دليل المعيار السادس: تضارب المصالح",
 "sub":"المستوى الثاني · الأخلاق — الإفصاح عن التضارب الشخصي والمؤسسي وتوقيته، وأولوية المعاملات والاستباق، وأتعاب الإحالة، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"الإفصاح","kids":["شخصي","مؤسسي","التوقيت","الوضوح"]},
  {"t":"الأولوية","kids":["العميل","الجهة","الشخصي","الحظر"]},
  {"t":"الإحالة","kids":["الطبيعة","القيمة","الاستمرار"]}],
 "mcq":[
  {"q":"التضارب في نفسه:","opts":["ليس مخالفة، والإخفاء مخالفة","مخالفة دائمًا","مباح دائمًا","لا يخضع"],"a":0,"why":"الإفصاح هو الحل."},
  {"q":"الإفصاح يجب أن يكون:","opts":["قبل القرار وواضحًا","بعد القرار","في الهامش","سريًا"],"a":0,"why":"التوقيت والوضوح."},
  {"q":"التضارب المؤسسي:","opts":["أخطر لأنه لا يراه العميل","أقل خطرًا","لا وجود له","لا يُفصح عنه"],"a":0,"why":"يحتاج إفصاحًا صريحًا."},
  {"q":"ترتيب الأولوية:","opts":["العميل ثم الجهة ثم الشخصي","الشخصي أولًا","الجهة أولًا","لا ترتيب"],"a":0,"why":"قاعدة المعيار."},
  {"q":"التداول قبل أمر العميل:","opts":["استباق ومخالفة","مباح","مطلوب","لا علاقة"],"a":0,"why":"الفرع ب."},
  {"q":"الإفصاح عن الاستباق:","opts":["لا يجعله مباحًا","يجعله مباحًا","مطلوب","يكفي"],"a":0,"why":"الإفصاح لا يمنح أسبقية."},
  {"q":"حساب أفراد الأسرة:","opts":["يُعامل كحساب شخصي","مستقل تمامًا","لا يخضع","للعميل"],"a":0,"why":"لتجنب التحايل."},
  {"q":"فترة الحظر حول التوصيات:","opts":["إجراء وقائي معتاد","مخالفة","غير ضرورية","للعملاء فقط"],"a":0,"why":"تمنع الاستباق."},
  {"q":"أتعاب الإحالة تُفصح:","opts":["للعميل والجهة","للجهة فقط","للعميل فقط","لا تُفصح"],"a":0,"why":"الفرع ج."},
  {"q":"الأتعاب المتكررة:","opts":["إفصاح مستمر","إفصاح مرة واحدة","لا إفصاح","سرية"],"a":0,"why":"تتجدد الحاجة للإفصاح."},
  {"q":"عند تعذّر إدارة التضارب:","opts":["الامتناع","الصمت","الإفصاح وحده","تفويض الغير"],"a":0,"why":"القرار الآمن."},
  {"q":"ملكية الشركة في صندوق تبيعه:","opts":["تُفصح","تبقى سرية","غير مهمة","ممنوعة فقط"],"a":0,"why":"تضارب مؤسسي."}]}

EN = {
 "title":"Guidance for Standard VI: conflicts of interest",
 "sub":"Level II · Ethics — disclosing personal and institutional conflicts and its timing, the priority of transactions and front running, and referral fees, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Disclosure","kids":["Personal","Institutional","Timing","Clarity"]},
  {"t":"Priority","kids":["Client","Firm","Personal","Blackout"]},
  {"t":"Referrals","kids":["Nature","Value","Continuity"]}],
 "mcq":[
  {"q":"A conflict in itself:","opts":["Is not a violation, and concealing it is","Is always a violation","Is always permitted","Is outside the standards"],"a":0,"why":"Disclosure is the remedy."},
  {"q":"Disclosure must be:","opts":["Before the decision and clear","After the decision","In a footnote","Confidential"],"a":0,"why":"Timing and clarity."},
  {"q":"An institutional conflict:","opts":["Is more dangerous because the client does not see it","Is less dangerous","Does not exist","Is not disclosed"],"a":0,"why":"It needs explicit disclosure."},
  {"q":"The order of priority:","opts":["Client, then firm, then personal","Personal first","The firm first","No order"],"a":0,"why":"The standard's rule."},
  {"q":"Trading before a client order:","opts":["Is front running and a violation","Is permitted","Is required","Is unrelated"],"a":0,"why":"Subsection B."},
  {"q":"Disclosing front running:","opts":["Does not make it permissible","Makes it permissible","Is required","Suffices"],"a":0,"why":"Disclosure grants no precedence."},
  {"q":"A family member's account:","opts":["Is treated as personal","Is fully separate","Is outside the standards","Belongs to the client"],"a":0,"why":"To prevent circumvention."},
  {"q":"A blackout around recommendations:","opts":["Is a customary preventive step","Is a violation","Is unnecessary","Applies to clients only"],"a":0,"why":"It prevents front running."},
  {"q":"Referral fees are disclosed:","opts":["To the client and the firm","To the firm only","To the client only","Not at all"],"a":0,"why":"Subsection C."},
  {"q":"Recurring fees:","opts":["Need continuous disclosure","Need one disclosure","Need none","Stay confidential"],"a":0,"why":"The need renews."},
  {"q":"Where a conflict cannot be managed:","opts":["Abstain","Stay silent","Disclose alone","Delegate"],"a":0,"why":"The safe course."},
  {"q":"The firm's ownership of a fund it sells:","opts":["Is disclosed","Stays confidential","Is irrelevant","Is only banned"],"a":0,"why":"An institutional conflict."}]}

out = {
 "slug":"cf2-49",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["الإفصاح","Disclosure"],["الأولوية والإحالة","Priority"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-49.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
