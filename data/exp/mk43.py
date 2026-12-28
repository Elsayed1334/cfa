# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعايير الأخلاقية في هذا المستوى ليست قائمة تُحفظ بل إطار قرار. المبدأ الحاكم أن السلوك المهني يُقاس بما يفعله الشخص عندما لا يراقبه أحد، وبما يفعله قبل أن يصبح الخطأ مشكلة، لا بعده."},
  {"type":"p","t":"والوثيقة الرسمية تتكون من طبقتين: مدونة أخلاقيات قصيرة عالية المبدأ، ومعايير سلوك مهني مفصّلة قابلة للتطبيق. المدونة تقول «لماذا»، والمعايير تقول «ماذا» و«كيف»، والمستوى الثاني يطلب تطبيقهما على حالات لا على تعريفات."},
  {"type":"table","title":"ما يُختبر فعليًا","head":["المستوى","ما يطلبه السؤال عادةً"],"rows":[
   ["المعرفة","ما الذي يقوله المعيار في هذه الحالة"],
   ["التطبيق","هل السلوك مخالف أم لا، ولماذا"],
   ["الوقاية","ما الإجراء الذي يمنع المخالفة قبل حدوثها"],
   ["الأولوية","أي التزامات تتقدم عند التعارض"]]},
  {"type":"note","t":"قاعدة الاختبار: السؤال لا يسأل «ما رأيك» بل «ما القاعدة، وكيف تُطبَّق هنا». والجواب الصحيح عادةً هو الأكثر التزامًا بالإفصاح وبالمصلحة طويلة الأجل، لا الأكثر ذكاءً في التحايل."},
  {"type":"note","t":"المصدر الرسمي: النص الكامل للمدونة والمعايير منشور على موقع معهد CFA: https://www.cfainstitute.org/standards/professionals/code-ethics-standards — والوصف في هذه الصفحة بصياغتنا لا نقلًا، ويُرجع إلى الوثيقة الرسمية عند أي خلاف في الصياغة أو التحديث."}],
 "en":[
  {"type":"p","t":"The ethical standards at this level are not a list to memorize but a decision framework. The governing principle is that professional conduct is measured by what a person does when nobody is watching, and by what they do before an error becomes a problem rather than after."},
  {"type":"p","t":"The official document has two layers: a short, principle-based code of ethics and detailed, applicable standards of professional conduct. The code says why, the standards say what and how, and Level II asks for their application to situations rather than their definitions."},
  {"type":"table","title":"What actually gets tested","head":["Level","What the question usually asks"],"rows":[
   ["Knowledge","What the standard says in this situation"],
   ["Application","Whether the conduct violates it, and why"],
   ["Prevention","Which procedure stops the violation before it happens"],
   ["Priority","Which duties come first where they conflict"]]},
  {"type":"note","t":"The exam rule: the question does not ask for your opinion but for the rule and how it applies here. The right answer is usually the one most committed to disclosure and to the long-term interest, not the cleverest workaround."},
  {"type":"note","t":"The official source: the full text of the code and standards is published by CFA Institute at https://www.cfainstitute.org/standards/professionals/code-ethics-standards. The description on this page is our own wording rather than a copy, and the official document governs where wording or an update differs."}]})

S.append({
 "h_ar":"برنامج السلوك المهني","h_en":"The conduct program",
 "ar":[
  {"type":"p","t":"البرنامج هو الجهة التي تُنفِّذ المدونة: يتلقى إفصاحات الأعضاء والمرشحين عن أنفسهم، ويستقبل الشكاوى والمعلومات من الجهات التنظيمية وأصحاب العمل والجمهور، ثم يفحصها ويقرر هل تُحال إلى مراجعة رسمية."},
  {"type":"calc","title":"مسار المعالجة","lines":[
   ["١. إفصاح ذاتي أو معلومات خارجية","نقطة البداية"],
   ["٢. موظفو البرنامج يجمعون المعلومات","فحص أولي"],
   ["٣. إشعار للمعني وطلب تفسير مكتوب","حق الرد"],
   ["٤. قرار: لا إجراء أو إحالة إلى لجنة المراجعة","—"],
   ["٥. جلسة مراجعة وقد تُدعى للشهادة","—"],
   ["٦. قرار وعقوبة إن ثبتت المخالفة","ثم حق الاستئناف"]]},
  {"type":"p","t":"والعقوبات تتصاعد بحسب الجسامة والتكرار: تنبيه أو تحذير غير معلن، ثم لوم معلن، ثم إيقاف، ثم إلغاء العضوية أو الحق في استخدام اللقب. والقائمة التفصيلية وإجراءات الاستئناف تُقرأ من صفحة البرنامج الرسمية لأنها تُحدَّث."},
  {"type":"note","t":"نقطة تُسأل كثيرًا: الإفصاح الذاتي واجب. من لا يفصح عن مخالفة أو عن تحقيق تنظيمي يضيف إلى المخالفة الأصلية مخالفة إضافية، وقد يكون الإفصاح نفسه هو ما يخفف العقوبة."}],
 "en":[
  {"type":"p","t":"The program is the body that enforces the code: it receives members' and candidates' self-disclosures, takes complaints and information from regulators, employers and the public, then examines them and decides whether to refer the matter to a formal review."},
  {"type":"calc","title":"The path","lines":[
   ["1. A self-disclosure or outside information","the starting point"],
   ["2. Program staff gather information","a preliminary review"],
   ["3. Notice to the person with a written explanation requested","the right of reply"],
   ["4. A decision: no action, or referral to a review panel","-"],
   ["5. A review session, where testimony may be heard","-"],
   ["6. A finding and a sanction where a violation is established","with a right of appeal"]]},
  {"type":"p","t":"Sanctions escalate with seriousness and repetition: a private caution or warning, then a public censure, then suspension, then revocation of membership or of the right to use the designation. The detailed list and the appeal process are read from the program's official page because they are updated."},
  {"type":"note","t":"A frequently tested point: self-disclosure is a duty. Failing to disclose a violation or a regulatory investigation adds a second violation to the first, and disclosure itself is often what mitigates the sanction."}]})

S.append({
 "h_ar":"المعايير السبعة","h_en":"The seven standards",
 "ar":[
  {"type":"table","title":"المعايير وفروعها","head":["المعيار","الفروع"],"rows":[
   ["الأول: المهنية","معرفة القانون، والاستقلال والموضوعية، وعدم التحريف، وسوء السلوك"],
   ["الثاني: سلامة أسواق المال","المعلومات الجوهرية غير العامة، والتلاعب بالسوق"],
   ["الثالث: الواجبات تجاه العملاء","الولاء والعناية، والعدالة في المعاملة، والملاءمة، وعرض الأداء، وحفظ السرية"],
   ["الرابع: الواجبات تجاه صاحب العمل","الولاء، والترتيبات الإضافية للأجر، ومسؤولية المشرفين"],
   ["الخامس: التحليل والتوصيات والإجراءات","الاجتهاد والأساس المعقول، والتواصل مع العملاء، وحفظ السجلات"],
   ["السادس: تضارب المصالح","الإفصاح عن التضارب، وأولوية المعاملات، وأتعاب الإحالة"],
   ["السابع: مسؤوليات العضو والمرشح","السلوك في برنامج CFA، والإشارة إلى المعهد واللقب والبرنامج"]]},
  {"type":"p","t":"والترتيب ليس عشوائيًا: يبدأ المعيار من الشخص (المهنية)، ثم من السوق (سلامة الأسواق)، ثم من العميل، ثم من صاحب العمل، ثم من العمل نفسه، ثم من التضارب، وأخيرًا من العلاقة بالمعهد واللقب. وعند التعارض، الالتزام تجاه العميل وسلامة السوق يتقدمان على مصلحة صاحب العمل."},
  {"type":"p","t":"ومن أهم ما يُسأل: هل القاعدة المحلية تسبق المدونة؟ الجواب أن الأشدّ يُطبَّق: إن كانت المدونة أشد التزمت بها، وإن كان القانون المحلي أشد التزمت به، ولا يجوز استخدام قانون محلي أقل صرامة كمبرر."},
  {"type":"note","t":"قاعدة الأولوية: عند الشك، اسأل «من الذي يعتمد على قراري؟» — العميل، والسوق، وصاحب العمل. والجواب الصحيح هو الذي لا يخدع أيًا منهم، ولو خالف مصلحة قريبة."}],
 "en":[
  {"type":"table","title":"The standards and their subsections","head":["Standard","Subsections"],"rows":[
   ["I Professionalism","Knowledge of the law, independence and objectivity, misrepresentation, misconduct"],
   ["II Integrity of capital markets","Material nonpublic information, market manipulation"],
   ["III Duties to clients","Loyalty and care, fair dealing, suitability, performance presentation, confidentiality"],
   ["IV Duties to employers","Loyalty, additional compensation arrangements, supervisory responsibility"],
   ["V Investment analysis and actions","Diligence and a reasonable basis, communication with clients, record retention"],
   ["VI Conflicts of interest","Disclosure of conflicts, priority of transactions, referral fees"],
   ["VII Responsibilities as a member or candidate","Conduct in the program, reference to the institute, the designation and the program"]]},
  {"type":"p","t":"The order is not arbitrary: it starts with the person, then the market, then the client, then the employer, then the work itself, then conflicts, and finally the relationship with the institute and the designation. Where they conflict, duties to the client and the integrity of the market come before the employer's interest."},
  {"type":"p","t":"One of the most tested points: does local law override the code? The stricter rule applies. Where the code is stricter you follow the code, and where local law is stricter you follow the law; a laxer local rule is never a justification."},
  {"type":"note","t":"A priority rule: when in doubt ask who relies on the decision, the client, the market and the employer. The right answer deceives none of them, even at the cost of a short-term interest."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"حالات شائعة","head":["الحالة","المعيار","الحكم"],"rows":[
   ["معلومات من اجتماع مجلس إدارة تُستخدم في التداول","الثاني أ","مخالفة: معلومات جوهرية غير عامة"],
   ["هدية كبيرة من مُصدر يغطيه المحلل","الأول ب","مخالفة إن أثّرت أو بدت مؤثرة في الموضوعية"],
   ["ترتيب العملاء بحسب حجم الحساب في التخصيص","الثالث ب","مخالفة إن لم يكن هناك سياسة تخصيص عادلة معلنة"],
   ["عرض أداء مختار بلا ذكر الرسوم","الثالث د","مخالفة: عرض مضلل"],
   ["عمل جانبي بأجر دون إبلاغ صاحب العمل","الرابع ب","مخالفة"],
   ["إغفال ذكر تضارب في تقرير بحثي","السادس أ","مخالفة"],
   ["مشاركة أسئلة الاختبار مع مرشح آخر","السابع أ","مخالفة جسيمة"],
   ["استخدام اللقب قبل استكمال المتطلبات","السابع ب","مخالفة: تحريف في الإشارة"]]},
  {"type":"p","t":"ولاحظ النمط: معظم المخالفات ليست كذبًا صريحًا بل إغفال أو ترتيب أو استخدام معلومة في غير موضعها. ولهذا يكون العلاج إجرائيًا: سياسات مكتوبة، وإفصاح مسبق، وسجل قرارات، وفصل بين من ينتج البحث ومن يبيعه."},
  {"type":"calc","title":"أسئلة القرار الأربعة","lines":[
   ["هل المعلومة عامة؟","إن لا فهي جوهرية محتملة"],
   ["هل يوجد تضارب؟","إن نعم فالإفصاح قبل العمل"],
   ["هل يعلم العميل وصاحب العمل؟","إن لا فالإفصاح مطلوب"],
   ["هل يتحمل الغير الخسارة؟","إن نعم فتوقف"]]},
  {"type":"note","t":"قاعدة الوقاية: الإجراء المكتوب يسبق الحالة. من ينتظر الحالة ليقرر يفقد الحماية، لأن القرار تحت الضغط يميل إلى المصلحة القريبة لا إلى القاعدة."}],
 "en":[
  {"type":"table","title":"Common situations","head":["Situation","Standard","The finding"],"rows":[
   ["Trading on information from a board meeting","II A","A violation: material nonpublic information"],
   ["A large gift from an issuer the analyst covers","I B","A violation where it affects, or appears to affect, objectivity"],
   ["Allocating by account size with no policy","III B","A violation where no fair, disclosed allocation policy exists"],
   ["Selected performance shown with no fees","III D","A violation: a misleading presentation"],
   ["Paid outside work without informing the employer","IV B","A violation"],
   ["Omitting a conflict from a research report","VI A","A violation"],
   ["Sharing exam questions with another candidate","VII A","A serious violation"],
   ["Using the designation before completing the requirements","VII B","A violation: a misrepresentation"]]},
  {"type":"p","t":"Note the pattern: most violations are not outright lies but an omission, an ordering, or the use of information out of place. The remedy is therefore procedural: written policies, prior disclosure, a record of decisions, and a separation between those who produce research and those who sell it."},
  {"type":"calc","title":"The four decision questions","lines":[
   ["Is the information public?","if not, it may be material and nonpublic"],
   ["Is there a conflict?","if so, disclose before acting"],
   ["Do the client and the employer know?","if not, disclosure is required"],
   ["Does someone else bear the loss?","if so, stop"]]},
  {"type":"note","t":"A prevention rule: the written procedure comes before the situation. Waiting for the situation to decide removes the protection, because a decision under pressure leans to the nearby interest rather than the rule."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المدونة مبدأ، والمعايير تطبيق، والمستوى الثاني يختبر التطبيق.","سبعة معايير واثنان وعشرون فرعًا.","الأشد يُطبَّق: مدونة أو قانون محلي.","الإفصاح الذاتي واجب، وعدم الإفصاح مخالفة إضافية.","العقوبات تتصاعد: تحذير، لوم معلن، إيقاف، إلغاء.","المعلومة الجوهرية غير العامة لا تُستخدم ولا تُنقل.","العدالة في المعاملة تعني سياسة تخصيص مكتوبة ومعلنة.","عرض الأداء يجب أن يكون عادلًا وكاملًا وشفافًا.","الاستقلال والموضوعية يُخدَشان بالهدايا والضغوط لا بالكذب فقط.","الأتعاب الإضافية وأتعاب الإحالة تحتاج إفصاحًا مسبقًا.","مسؤولية المشرف تتطلب إجراءات لا نوايا.","سلوك المرشح في البرنامج جزء من المعايير لا خارجه."]},
  {"type":"table","title":"خريطة سريعة","head":["المعيار","الكلمة المفتاحية"],"rows":[
   ["الأول","القانون والاستقلال والصدق"],
   ["الثاني","المعلومة والتلاعب"],
   ["الثالث","العميل والملاءمة والسرية"],
   ["الرابع","صاحب العمل والإشراف"],
   ["الخامس","الاجتهاد والتواصل والسجلات"],
   ["السادس","الإفصاح والأولوية"],
   ["السابع","اللقب والبرنامج"]]}],
 "en":[
  {"type":"ul","items":["The code is principle and the standards are application; Level II tests application.","Seven standards and twenty-two subsections.","The stricter rule applies, code or local law.","Self-disclosure is a duty, and failing to disclose is a second violation.","Sanctions escalate: a caution, a public censure, suspension, revocation.","Material nonpublic information is neither used nor passed on.","Fair dealing means a written, disclosed allocation policy.","Performance must be presented fairly, fully and transparently.","Independence and objectivity are compromised by gifts and pressure, not only by lies.","Additional compensation and referral fees require prior disclosure.","Supervisory responsibility needs procedures, not intentions.","A candidate's conduct in the program is inside the standards, not outside."]},
  {"type":"table","title":"A quick map","head":["Standard","The keyword"],"rows":[
   ["I","Law, independence, honesty"],
   ["II","Information and manipulation"],
   ["III","The client, suitability, confidentiality"],
   ["IV","The employer and supervision"],
   ["V","Diligence, communication, records"],
   ["VI","Disclosure and priority"],
   ["VII","The designation and the program"]]}]})

AR = {
 "title":"مدونة الأخلاقيات ومعايير السلوك المهني",
 "sub":"المستوى الثاني · الأخلاق والمعايير — بنية برنامج السلوك المهني، والمعايير السبعة وفروعها، وقاعدة الأشد، وحالات تطبيقية، وخريطة للحفظ. الوصف هنا بصياغتنا والنص الرسمي يُقرأ من وثيقة المعهد.",
 "tree":[
  {"t":"البرنامج","kids":["الإفصاح الذاتي","الفحص","المراجعة","العقوبات"]},
  {"t":"المعايير","kids":["المهنية","سلامة الأسواق","الواجبات تجاه العملاء","صاحب العمل","التحليل","التضارب","اللقب"]},
  {"t":"التطبيق","kids":["الأشد يُطبَّق","الإفصاح","الوقاية","الأولوية"]},
  {"t":"الحالات","kids":["معلومة داخلية","هدايا","تخصيص","عرض أداء"]}],
 "mcq":[
  {"q":"المستوى الثاني يختبر أساسًا:","opts":["تطبيق المعايير على حالات","حفظ نص المدونة","تاريخ المعهد","الحسابات المالية"],"a":0,"why":"تطبيق لا تعريف."},
  {"q":"عدد المعايير:","opts":["سبعة","خمسة","عشرة","ثلاثة"],"a":0,"why":"سبعة مع ٢٢ فرعًا."},
  {"q":"عند تعارض المدونة والقانون المحلي:","opts":["الأشد يُطبَّق","القانون المحلي دائمًا","المدونة دائمًا","لا قاعدة"],"a":0,"why":"الأشد هو القاعدة."},
  {"q":"المعلومة الجوهرية غير العامة:","opts":["لا تُستخدم ولا تُنقل","تُستخدم بحذر","تُنقل للعميل فقط","تُستخدم بعد التداول"],"a":0,"why":"المعيار الثاني."},
  {"q":"عدم الإفصاح عن مخالفة:","opts":["مخالفة إضافية","لا شيء","مباح","مطلوب أحيانًا"],"a":0,"why":"الإفصاح الذاتي واجب."},
  {"q":"العقوبات تتصاعد إلى:","opts":["إلغاء العضوية أو اللقب","غرامة مالية فقط","سجن","لا عقوبات"],"a":0,"why":"أقصى عقوبة الإلغاء."},
  {"q":"هدية كبيرة من مُصدر يغطيه المحلل تمس:","opts":["الاستقلال والموضوعية","السرية","حفظ السجلات","الملاءمة"],"a":0,"why":"المعيار الأول ب."},
  {"q":"تخصيص صفقات دون سياسة معلنة يخالف:","opts":["العدالة في المعاملة","السرية","الاجتهاد","اللقب"],"a":0,"why":"المعيار الثالث ب."},
  {"q":"عرض أداء بلا رسوم:","opts":["مضلل ومخالف","مقبول","مطلوب","لا علاقة"],"a":0,"why":"المعيار الثالث د."},
  {"q":"العمل الجانبي بأجر:","opts":["يحتاج إبلاغ صاحب العمل","مباح دائمًا","ممنوع دائمًا","لا علاقة بالمعايير"],"a":0,"why":"المعيار الرابع ب."},
  {"q":"مشاركة أسئلة الاختبار:","opts":["مخالفة جسيمة للمعيار السابع","مباحة للمرشحين","لا علاقة","مخالفة بسيطة"],"a":0,"why":"سلوك في البرنامج."},
  {"q":"استخدام اللقب قبل استكمال المتطلبات:","opts":["تحريف في الإشارة","مقبول","مطلوب","لا يخضع للمعايير"],"a":0,"why":"المعيار السابع ب."}]}

EN = {
 "title":"Code of ethics and standards of professional conduct",
 "sub":"Level II · Ethics and standards — the structure of the conduct program, the seven standards and their subsections, the stricter-rule principle, applied situations, and a memory map. The description here is our own wording; the official text is read from the institute's document.",
 "tree":[
  {"t":"The program","kids":["Self-disclosure","Review","Hearing","Sanctions"]},
  {"t":"The standards","kids":["Professionalism","Market integrity","Duties to clients","Employer","Analysis","Conflicts","The designation"]},
  {"t":"Application","kids":["The stricter rule","Disclosure","Prevention","Priority"]},
  {"t":"Situations","kids":["Inside information","Gifts","Allocation","Performance"]}],
 "mcq":[
  {"q":"Level II mainly tests:","opts":["Applying the standards to situations","Memorizing the code","The institute's history","Financial arithmetic"],"a":0,"why":"Application, not definition."},
  {"q":"The number of standards:","opts":["Seven","Five","Ten","Three"],"a":0,"why":"Seven with 22 subsections."},
  {"q":"Where the code and local law conflict:","opts":["The stricter applies","Local law always","The code always","No rule"],"a":0,"why":"The stricter rule."},
  {"q":"Material nonpublic information:","opts":["Is neither used nor passed on","Is used with care","Goes to the client only","Is used after trading"],"a":0,"why":"Standard II."},
  {"q":"Not disclosing a violation:","opts":["Is a second violation","Is nothing","Is permitted","Is sometimes required"],"a":0,"why":"Self-disclosure is a duty."},
  {"q":"Sanctions escalate to:","opts":["Revocation of membership or the designation","A fine only","Prison","No sanctions"],"a":0,"why":"Revocation is the maximum."},
  {"q":"A large gift from a covered issuer touches:","opts":["Independence and objectivity","Confidentiality","Record keeping","Suitability"],"a":0,"why":"Standard I B."},
  {"q":"Allocating trades with no disclosed policy violates:","opts":["Fair dealing","Confidentiality","Diligence","The designation"],"a":0,"why":"Standard III B."},
  {"q":"Performance shown without fees is:","opts":["Misleading and a violation","Acceptable","Required","Unrelated"],"a":0,"why":"Standard III D."},
  {"q":"Paid outside work:","opts":["Requires informing the employer","Is always permitted","Is always banned","Is outside the standards"],"a":0,"why":"Standard IV B."},
  {"q":"Sharing exam questions:","opts":["A serious violation of Standard VII","Permitted between candidates","Unrelated","A minor violation"],"a":0,"why":"Conduct in the program."},
  {"q":"Using the designation before completing the requirements:","opts":["A misrepresentation","Acceptable","Required","Outside the standards"],"a":0,"why":"Standard VII B."}]}

out = {
 "slug":"cf2-43",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["البرنامج","The program"],["المعايير السبعة","The standards"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-43.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
