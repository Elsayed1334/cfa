# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار الثالث يضع العميل في مركز العلاقة: المحلل والمحفظة يعملان لمصلحة العميل لا لمصلحتهما ولا لمصلحة صاحب العمل عند التعارض. والفروع الخمسة تحمي هذا المركز من خمس جهات: التفضيل، والملاءمة، والعرض، والسرية، والإهمال."},
  {"type":"table","title":"الفروع الخمسة","head":["الفرع","جوهره"],"rows":[
   ["أ — الولاء والعناية","مصلحة العميل أولًا، وبعناية الوصي الأمين"],
   ["ب — العدالة في المعاملة","لا تفضيل بلا سياسة معلنة"],
   ["ج — الملاءمة","التوصية تناسب أهداف العميل وقيوده"],
   ["د — عرض الأداء","عادل ودقيق وكامل وفي وقته"],
   ["هـ — حفظ السرية","معلومات العميل لا تُفشى إلا باستثناء معروف"]]},
  {"type":"note","t":"قاعدة: الولاء ليس شعورًا بل إجراء. من يضع سياسة تخصيص مكتوبة ويحدّث ملف العميل ويوثّق التوصية يمارس الولاء فعليًا، ومن يعتمد على نيته الطيبة لا يملك دليلًا."}],
 "en":[
  {"type":"p","t":"Standard III puts the client at the centre of the relationship: the analyst and the portfolio manager work for the client's interest, not their own and not the employer's where the two conflict. The five subsections protect that centre from five directions: favouritism, suitability, presentation, confidentiality and neglect."},
  {"type":"table","title":"The five subsections","head":["Subsection","Its core"],"rows":[
   ["A, loyalty and care","The client's interest first, with the care of a fiduciary"],
   ["B, fair dealing","No preference without a disclosed policy"],
   ["C, suitability","A recommendation that fits the client's objectives and constraints"],
   ["D, performance presentation","Fair, accurate, complete and timely"],
   ["E, confidentiality","Client information is not disclosed beyond known exceptions"]]},
  {"type":"note","t":"The rule: loyalty is a procedure rather than a feeling. Someone who writes an allocation policy, updates the client file and documents the recommendation practices loyalty; someone who relies on good intentions has no evidence of it."}]})

S.append({
 "h_ar":"الولاء والعناية","h_en":"Loyalty and care",
 "ar":[
  {"type":"table","title":"ما يطلبه الفرع أ","head":["الموقف","القاعدة"],"rows":[
   ["تعارض مصلحة العميل مع مصلحة الشركة","مصلحة العميل أولًا"],
   ["أتعاب مقابل توجيه الأوامر لوسيط معين","يجب أن تعود بمنفعة على العميل"],
   ["التصويت في الجمعيات","لصالح العميل لا لصالح الإدارة"],
   ["اختيار وسيط","بمعيار أفضل تنفيذ للعميل"],
   ["إدارة محفظة بوصاية","عناية الوصي الأمين لا عناية الوكيل"]]},
  {"type":"p","t":"والولاء يشمل ما لا يظهر في الفاتورة: ترتيب التنفيذ، وجودة البحث، واختيار الوسيط، والتصويت على قرارات الشركات. كلها قرارات تُتخذ لصالح العميل، وأي منفعة شخصية فيها تُفصح وتُبرَّر."},
  {"type":"note","t":"قاعدة التوجيه: الأوامر تُوجَّه مقابل خدمة تنفع العميل (بحث، تنفيذ، تسوية)، لا مقابل رحلات أو مؤتمرات أو مصاريف إدارية للشركة. والمنفعة القريبة للشركة لا تبرر خصمًا على العميل."}],
 "en":[
  {"type":"table","title":"What subsection A requires","head":["Situation","The rule"],"rows":[
   ["The client's interest conflicts with the firm's","The client's interest comes first"],
   ["Fees for directing orders to a particular broker","They must benefit the client"],
   ["Voting at shareholder meetings","For the client's interest, not management's"],
   ["Choosing a broker","By the criterion of best execution for the client"],
   ["Managing under a fiduciary mandate","The care of a trustee rather than an agent"]]},
  {"type":"p","t":"Loyalty covers what does not appear on an invoice: the order of execution, the quality of research, the choice of broker and voting on corporate actions. All are decisions taken for the client, and any personal benefit within them is disclosed and justified."},
  {"type":"note","t":"A direction rule: orders are directed for a service that benefits the client, research, execution or settlement, not for travel, conferences or the firm's administrative costs. The firm's nearby benefit does not justify a cost to the client."}]})

S.append({
 "h_ar":"العدالة والملاءمة","h_en":"Fair dealing and suitability",
 "ar":[
  {"type":"table","title":"ب — العدالة في المعاملة","head":["الموقف","القاعدة"],"rows":[
   ["تخصيص إصدار جديد","سياسة مكتوبة ومعلنة، وتوزيع عادل"],
   ["أوامر متعددة في وقت واحد","تجميع ثم توزيع تناسبي"],
   ["عملاء بمستويات خدمة مختلفة","مباح إن كان معلنًا"],
   ["توصية لعملاء متتابعين","نشر متزامن أو مبرر"],
   ["معلومة عن تغيير توصية","لا تُعطى لمفضّل قبل غيره"]]},
  {"type":"table","title":"ج — الملاءمة","head":["الموقف","القاعدة"],"rows":[
   ["بناء محفظة لعميل","ملف استثماري يحدد الأهداف والقيود"],
   ["توصية لعميل لا تعرف ظروفه","تحقق قبل التوصية"],
   ["أمر غير مطلوب من العميل","يُنفَّذ مع تنبيه إن كان غير ملائم"],
   ["تغيّر ظروف العميل","تحديث الملف دوريًا"],
   ["منتج معقد","فهم العميل له ولفت الانتباه لمخاطره"]]},
  {"type":"p","t":"والملاءمة ليست تصنيفًا للمنتج بل مطابقة بين منتج وشخص: نفس المنتج ملائم لعميل وغير ملائم لآخر. ولهذا يبدأ الحكم من ملف العميل — الأفق، وتحمل المخاطرة، والسيولة، والقيود القانونية والضريبية — لا من خصائص المنتج وحدها."},
  {"type":"note","t":"قاعدة التخصيص: إن لم توجد سياسة مكتوبة قبل الصفقة، فالتخصيص العادل غير قابل للإثبات. والسياسة المكتوبة بعد الشكوى ليست سياسة بل تبريرًا."}],
 "en":[
  {"type":"table","title":"B, fair dealing","head":["Situation","The rule"],"rows":[
   ["Allocating a new issue","A written, disclosed policy and fair distribution"],
   ["Several orders at once","Batch, then allocate pro rata"],
   ["Clients at different service levels","Permitted where disclosed"],
   ["A recommendation to successive clients","Simultaneous dissemination or a justification"],
   ["News of a rating change","Not given to a favoured client first"]]},
  {"type":"table","title":"C, suitability","head":["Situation","The rule"],"rows":[
   ["Building a portfolio for a client","An investment policy statement setting objectives and constraints"],
   ["Recommending to a client whose circumstances you do not know","Find out before recommending"],
   ["An unsolicited client order","Execute it, warning where it is unsuitable"],
   ["A change in the client's circumstances","Update the file periodically"],
   ["A complex product","Confirm the client understands it and its risks"]]},
  {"type":"p","t":"Suitability is not a product classification but a match between a product and a person: the same product suits one client and not another. The judgment therefore starts from the client's file, horizon, risk tolerance, liquidity and legal and tax constraints, not from the product's features alone."},
  {"type":"note","t":"An allocation rule: where no written policy existed before the trade, fair allocation cannot be proven. A policy written after a complaint is a justification, not a policy."}]})

S.append({
 "h_ar":"عرض الأداء والسرية","h_en":"Performance and confidentiality",
 "ar":[
  {"type":"table","title":"د — عرض الأداء","head":["الموقف","القاعدة"],"rows":[
   ["عرض نتائج سنة جيدة فقط","انتقاء مضلل"],
   ["إغفال الرسوم","عرض غير كامل"],
   ["مقارنة بمؤشر غير مناسب","مضللة"],
   ["نتائج محاكاة","تُعلَن محاكاة صراحةً"],
   ["عرض فردي لمدير","لا يمثل أداء الشركة"],
   ["معايير GIPS","التزام طوعي يعزز المصداقية"]]},
  {"type":"table","title":"هـ — حفظ السرية","head":["الاستثناء","الحد"],"rows":[
   ["إذن العميل","بعد الإذن صراحةً"],
   ["التزام قانوني أو أمر قضائي","بما يطلبه القانون فقط"],
   ["نشاط غير قانوني","الإبلاغ حسب الأصول"],
   ["حق صاحب العمل في معرفة نشاط العملاء","بحدود الرقابة الداخلية"],
   ["استخدام بيانات العميل في بحث","لا بلا إذن أو تجميع"]]},
  {"type":"p","t":"والسرية لا تنتهي بانتهاء العلاقة: تستمر بعد إغلاق الحساب وبعد ترك الوظيفة. ومن ينقل قاعدة عملاء معه إلى شركة جديدة ينقل سرًا لا علاقة."},
  {"type":"note","t":"قاعدة الاختبار في السرية: اسأل هل يعلم العميل؟ إن لم يعلم، فالإفصاح يحتاج سببًا قانونيًا أو مهنيًا لا مجاملة أو فضولًا."}],
 "en":[
  {"type":"table","title":"D, performance presentation","head":["Situation","The rule"],"rows":[
   ["Showing only a good year","Misleading selection"],
   ["Omitting fees","An incomplete presentation"],
   ["Comparing with an unsuitable benchmark","Misleading"],
   ["Simulated results","Stated plainly as simulated"],
   ["A manager's own record","Not the firm's performance"],
   ["GIPS standards","A voluntary commitment that supports credibility"]]},
  {"type":"table","title":"E, confidentiality","head":["Exception","The limit"],"rows":[
   ["Client permission","After explicit permission"],
   ["A legal requirement or court order","Only what the law requires"],
   ["Illegal activity","Reported through proper channels"],
   ["The employer's right to know client activity","Within internal controls"],
   ["Using client data in research","Not without permission or aggregation"]]},
  {"type":"p","t":"Confidentiality does not end with the relationship: it continues after an account closes and after leaving a job. Someone who carries a client list to a new firm carries a secret, not a relationship."},
  {"type":"note","t":"The test in confidentiality: does the client know? If not, disclosure needs a legal or professional reason, not courtesy or curiosity."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["توزيع إصدار جديد على أكبر العملاء أولًا بلا سياسة","ب","مخالفة"],
   ["توصية بمنتج عالي المخاطرة لعميل قريب التقاعد بلا دراسة","ج","مخالفة"],
   ["عرض أداء ٥ سنوات مع إخفاء سنة خاسرة","د","مخالفة"],
   ["ذكر قاعدة عملاء لصديق في شركة أخرى","هـ","مخالفة"],
   ["الإبلاغ عن نشاط غير قانوني للعميل حسب الأصول","هـ","مسموح"],
   ["توجيه الأوامر مقابل بحث ينفع العميل","أ","مسموح إن أفصح"],
   ["تجميع الأوامر ثم توزيعها تناسبيًا","ب","سلوك صحيح"],
   ["تحديث ملف العميل بعد تغيّر ظروفه","ج","سلوك صحيح"]]},
  {"type":"calc","title":"قائمة تحقق قبل التوصية","lines":[
   ["هل أعرف أهداف العميل وأفقه؟","إن لا فلا توصية"],
   ["هل أعرف قدرته على تحمل الخسارة؟","—"],
   ["هل المنتج مفهوم له؟","—"],
   ["هل يوجد تضارب يجب الإفصاح عنه؟","—"]]},
  {"type":"note","t":"لاحظ أن أغلب مخالفات المعيار الثالث إجرائية: سياسة غائبة، أو ملف قديم، أو عرض منقوص. ومعالجتها بتوثيق بسيط لا بموهبة."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["Allocating a new issue to the largest clients first with no policy","B","A violation"],
   ["Recommending a high-risk product to a client near retirement without analysis","C","A violation"],
   ["Showing five years of performance while hiding a losing year","D","A violation"],
   ["Mentioning a client list to a friend at another firm","E","A violation"],
   ["Reporting a client's illegal activity through proper channels","E","Permitted"],
   ["Directing orders for research that benefits the client","A","Permitted with disclosure"],
   ["Batching orders and allocating pro rata","B","Correct conduct"],
   ["Updating the client file after a change in circumstances","C","Correct conduct"]]},
  {"type":"calc","title":"A checklist before recommending","lines":[
   ["Do I know the client's objectives and horizon?","if not, no recommendation"],
   ["Do I know the capacity to bear loss?","-"],
   ["Is the product understandable to them?","-"],
   ["Is there a conflict to disclose?","-"]]},
  {"type":"note","t":"Note that most Standard III violations are procedural: a missing policy, an old file, an incomplete presentation. They are cured by simple documentation rather than by talent."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار الثالث: ولاء، عدالة، ملاءمة، عرض أداء، سرية.","الولاء يعني مصلحة العميل قبل الشركة عند التعارض.","توجيه الأوامر يجب أن ينفع العميل.","التصويت في الجمعيات لصالح العميل.","العدالة تحتاج سياسة تخصيص مكتوبة قبل الصفقة.","مستويات خدمة مختلفة مسموحة إن كانت معلنة.","الملاءمة مطابقة منتج بشخص لا تصنيف منتج.","الأمر غير المطلوب يُنفَّذ مع تنبيه إن كان غير ملائم.","عرض الأداء عادل ودقيق وكامل ولا ينتقي.","السرية تستمر بعد انتهاء العلاقة.","استثناءات السرية: إذن، قانون، نشاط غير قانوني.","التوثيق هو دليل الالتزام لا النية."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","مصلحة العميل والتوجيه والتصويت"],
   ["ب","سياسة التخصيص والتجميع"],
   ["ج","الملف والملاءمة والأمر غير المطلوب"],
   ["د","الانتقاء والرسوم والمؤشر"],
   ["هـ","الإذن والقانون والاستمرار"]]}],
 "en":[
  {"type":"ul","items":["Standard III: loyalty, fair dealing, suitability, performance, confidentiality.","Loyalty means the client's interest before the firm's on conflict.","Directed brokerage must benefit the client.","Voting follows the client's interest.","Fair dealing needs a written allocation policy before the trade.","Different service levels are permitted where disclosed.","Suitability matches a product to a person, not a product to a label.","An unsolicited order is executed with a warning where unsuitable.","Performance is fair, accurate, complete and not cherry-picked.","Confidentiality continues after the relationship ends.","Exceptions: permission, law, illegal activity.","Documentation is the evidence of duty, not intention."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","The client's interest, direction, voting"],
   ["B","Allocation policy, batching"],
   ["C","The file, suitability, unsolicited orders"],
   ["D","Selection, fees, the benchmark"],
   ["E","Permission, law, continuity"]]}]})

AR = {
 "title":"دليل المعيار الثالث: الواجبات تجاه العملاء",
 "sub":"المستوى الثاني · الأخلاق — الولاء والعناية وتوجيه الأوامر، والعدالة في المعاملة وسياسة التخصيص، والملاءمة والملف الاستثماري، وعرض الأداء وحفظ السرية، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"الولاء","kids":["مصلحة العميل","توجيه الأوامر","التصويت","أفضل تنفيذ"]},
  {"t":"العدالة","kids":["سياسة التخصيص","التجميع","مستويات الخدمة"]},
  {"t":"الملاءمة","kids":["الملف الاستثماري","الأفق","تحمل المخاطرة","الأمر غير المطلوب"]},
  {"t":"العرض والسرية","kids":["الانتقاء","الرسوم","الاستثناءات","الاستمرار"]}],
 "mcq":[
  {"q":"تعارض مصلحة العميل مع الشركة:","opts":["العميل أولًا","الشركة أولًا","الإفصاح فقط","التصويت"],"a":0,"why":"الولاء."},
  {"q":"توجيه الأوامر مقابل خدمة:","opts":["يجب أن تنفع العميل","تنفع الشركة أولًا","ممنوع دائمًا","لا يخضع"],"a":0,"why":"الفرع أ."},
  {"q":"العدالة في المعاملة تتطلب:","opts":["سياسة تخصيص مكتوبة ومعلنة","موافقة أكبر عميل","لا سياسة","توزيعًا عشوائيًا"],"a":0,"why":"الفرع ب."},
  {"q":"تجميع الأوامر ثم التوزيع التناسبي:","opts":["سلوك صحيح","مخالفة","ممنوع","تحريف"],"a":0,"why":"عدالة قابلة للإثبات."},
  {"q":"الملاءمة تعني:","opts":["مطابقة منتج بظروف شخص","تصنيف المنتج","مقارنة العوائد","اختيار المؤشر"],"a":0,"why":"الفرع ج."},
  {"q":"أمر غير مطلوب من العميل وغير ملائم:","opts":["يُنفَّذ مع تنبيه","يُرفض دائمًا","يُنفَّذ بصمت","يُبلَّغ الجهة التنظيمية"],"a":0,"why":"حق العميل في القرار."},
  {"q":"عرض سنة جيدة فقط:","opts":["انتقاء مضلل","مقبول","مطلوب","لا علاقة"],"a":0,"why":"الفرع د."},
  {"q":"إغفال الرسوم في عرض الأداء:","opts":["عرض غير كامل","مقبول","مطلوب","لا يؤثر"],"a":0,"why":"الفرع د."},
  {"q":"السرية بعد انتهاء العلاقة:","opts":["تستمر","تنتهي","تنتهي بعد سنة","تصبح عامة"],"a":0,"why":"الفرع هـ."},
  {"q":"الإبلاغ عن نشاط غير قانوني للعميل:","opts":["مسموح حسب الأصول","ممنوع","مخالفة","تحريف"],"a":0,"why":"استثناء معروف."},
  {"q":"مستويات خدمة مختلفة بين العملاء:","opts":["مباحة إن كانت معلنة","ممنوعة","مخالفة دائمًا","لا علاقة"],"a":0,"why":"الإفصاح شرط."},
  {"q":"دليل الالتزام في المعيار الثالث:","opts":["التوثيق","النية","السمعة","حجم الأصول"],"a":0,"why":"الإجراء يثبت الالتزام."}]}

EN = {
 "title":"Guidance for Standard III: duties to clients",
 "sub":"Level II · Ethics — loyalty and care and directed brokerage, fair dealing and allocation policy, suitability and the investment policy statement, performance presentation and confidentiality, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Loyalty","kids":["The client's interest","Directed brokerage","Voting","Best execution"]},
  {"t":"Fair dealing","kids":["Allocation policy","Batching","Service levels"]},
  {"t":"Suitability","kids":["The policy statement","Horizon","Risk tolerance","Unsolicited orders"]},
  {"t":"Presentation and confidentiality","kids":["Selection","Fees","Exceptions","Continuity"]}],
 "mcq":[
  {"q":"Where the client's interest conflicts with the firm's:","opts":["The client comes first","The firm comes first","Disclosure alone","A vote"],"a":0,"why":"Loyalty."},
  {"q":"Directing orders for a service:","opts":["Must benefit the client","Benefits the firm first","Is always banned","Is outside the standard"],"a":0,"why":"Subsection A."},
  {"q":"Fair dealing requires:","opts":["A written, disclosed allocation policy","The largest client's consent","No policy","Random allocation"],"a":0,"why":"Subsection B."},
  {"q":"Batching orders and allocating pro rata is:","opts":["Correct conduct","A violation","Banned","Misrepresentation"],"a":0,"why":"Provable fairness."},
  {"q":"Suitability means:","opts":["Matching a product to a person's circumstances","Classifying the product","Comparing returns","Choosing a benchmark"],"a":0,"why":"Subsection C."},
  {"q":"An unsolicited, unsuitable client order:","opts":["Is executed with a warning","Is always refused","Is executed silently","Is reported to the regulator"],"a":0,"why":"The client decides."},
  {"q":"Showing only a good year:","opts":["Misleading selection","Acceptable","Required","Unrelated"],"a":0,"why":"Subsection D."},
  {"q":"Omitting fees from performance:","opts":["An incomplete presentation","Acceptable","Required","No effect"],"a":0,"why":"Subsection D."},
  {"q":"Confidentiality after the relationship ends:","opts":["Continues","Ends","Ends after a year","Becomes public"],"a":0,"why":"Subsection E."},
  {"q":"Reporting a client's illegal activity:","opts":["Permitted through proper channels","Banned","A violation","Misrepresentation"],"a":0,"why":"A known exception."},
  {"q":"Different service levels across clients:","opts":["Permitted where disclosed","Banned","Always a violation","Unrelated"],"a":0,"why":"Disclosure is the condition."},
  {"q":"The evidence of duty under Standard III is:","opts":["Documentation","Intention","Reputation","Assets under management"],"a":0,"why":"Procedure proves duty."}]}

out = {
 "slug":"cf2-46",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["الولاء والعناية","Loyalty"],["العدالة والملاءمة","Fair dealing"],["العرض والسرية","Presentation"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-46.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
