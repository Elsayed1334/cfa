# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار الأول يضع الأساس: المحلل المهني يعرف القانون ويطيعه، ويحافظ على استقلاله وموضوعيته، ولا يحرّف، ولا يسلك سلوكًا يضر بسمعة المهنة. وفروعه الأربعة تقع في منطقة واحدة: ما يفعله الشخص قبل أن يظهر التعارض، لا كيف يبرره بعده."},
  {"type":"table","title":"الفروع الأربعة","head":["الفرع","جوهره"],"rows":[
   ["أ — معرفة القانون","الالتزام بالقانون واللوائح والمدونة، والأشد منها"],
   ["ب — الاستقلال والموضوعية","عدم قبول ما يضعف الحكم المهني"],
   ["ج — عدم التحريف","صدق في الخدمات والمؤهلات والأداء والمصادر"],
   ["د — سوء السلوك","عدم الإخلال بالأمانة أو بسمعة المهنة"]]},
  {"type":"note","t":"قاعدة: المعيار لا يسأل هل كنت تعلم فقط، بل هل كان ينبغي أن تعلم. الجهل الناتج عن إهمال لا يُعدّ عذرًا، ولهذا صار الفحص الواجب جزءًا من الالتزام."}],
 "en":[
  {"type":"p","t":"Standard I lays the foundation: a professional knows the law and follows it, keeps independence and objectivity, does not misrepresent, and does not conduct themselves in a way that damages the profession's reputation. Its four subsections sit in one zone, what a person does before a conflict appears, not how they justify it afterwards."},
  {"type":"table","title":"The four subsections","head":["Subsection","Its core"],"rows":[
   ["A, knowledge of the law","Comply with law, regulation and the code, the stricter of them"],
   ["B, independence and objectivity","Accept nothing that weakens professional judgment"],
   ["C, misrepresentation","Honesty about services, qualifications, performance and sources"],
   ["D, misconduct","No breach of honesty or of the profession's reputation"]]},
  {"type":"note","t":"The rule: the standard does not only ask whether you knew but whether you should have known. Ignorance produced by neglect is no defence, which is why due diligence is part of the duty."}]})

S.append({
 "h_ar":"معرفة القانون والاستقلال","h_en":"Law and independence",
 "ar":[
  {"type":"table","title":"أ — معرفة القانون","head":["الموقف","ما يطلبه المعيار"],"rows":[
   ["تعارض قانون محلي مع المدونة","يُطبَّق الأشد"],
   ["مخالفة يرتكبها زميل أو صاحب العمل","الانفصال عنها وعدم المساعدة فيها"],
   ["إبلاغ عن مخالفة","إلى المشرف أو قسم الالتزام، ثم السلطات إن لزم"],
   ["قانون أجنبي أشد من المحلي","يُطبَّق الأشد إن كانت المعاملة عابرة للحدود"],
   ["شك في وجود مخالفة","الاستشارة قبل التصرف"]]},
  {"type":"table","title":"ب — الاستقلال والموضوعية","head":["الموقف","الحكم"],"rows":[
   ["هدية صغيرة من مُصدر في حدود اللياقة","لا تخالف عادةً"],
   ["رحلة مدفوعة من مُصدر يغطيه المحلل","تخالف: تُضعف الموضوعية أو تبدو كذلك"],
   ["أتعاب إضافية مقابل تغطية إيجابية","تخالف"],
   ["تخصيص أسهم اكتتاب للمحلل","تخالف إن كان يمثل ضغطًا"],
   ["بحث يدفع ثمنه المُصدر","يُفصح عنه ويُفصل عن قرار التوصية"]]},
  {"type":"p","t":"والاختبار العملي في الاستقلال ليس «هل أثّرت الهدية فيّ؟» بل «هل يبدو أنها أثّرت؟». فالمعيار يحمي الثقة لا النية فقط، والانطباع عند العميل جزء من الحكم المهني."},
  {"type":"note","t":"إجراء وقائي: سياسة مكتوبة لحدود الهدايا والضيافة، وسجل لكل ما يُقبل، وفصل بين من يبيع البحث ومن يكتبه، ومراجعة تضارب المصالح سنويًا."}],
 "en":[
  {"type":"table","title":"A, knowledge of the law","head":["Situation","What the standard requires"],"rows":[
   ["Local law conflicts with the code","The stricter applies"],
   ["A colleague or employer breaks the rules","Dissociate and do not assist"],
   ["Reporting a violation","To a supervisor or compliance, then authorities if needed"],
   ["Foreign law stricter than local","The stricter applies in a cross-border transaction"],
   ["Uncertainty about a violation","Seek advice before acting"]]},
  {"type":"table","title":"B, independence and objectivity","head":["Situation","The finding"],"rows":[
   ["A modest gift from an issuer","Usually no violation"],
   ["A trip paid for by a covered issuer","A violation: it weakens, or appears to weaken, objectivity"],
   ["Extra pay for favourable coverage","A violation"],
   ["An IPO allocation to the analyst","A violation where it exerts pressure"],
   ["Issuer-paid research","Disclosed and separated from the recommendation"]]},
  {"type":"p","t":"The practical test in independence is not whether the gift influenced you but whether it appears to have. The standard protects trust rather than intention alone, and the client's impression is part of professional judgment."},
  {"type":"note","t":"A preventive procedure: a written policy on gifts and hospitality, a record of everything accepted, a separation between those who sell research and those who write it, and an annual conflicts review."}]})

S.append({
 "h_ar":"عدم التحريف وسوء السلوك","h_en":"Misrepresentation and misconduct",
 "ar":[
  {"type":"table","title":"ج — صور التحريف","head":["الصورة","المثال"],"rows":[
   ["تحريف المؤهلات","ادعاء شهادة أو خبرة غير حقيقية"],
   ["تحريف الخدمات","وصف قدرات لا تُقدَّم فعلًا"],
   ["تحريف الأداء","عرض نتائج مختارة أو محاكاة كأنها فعلية"],
   ["ضمان العائد","وعد بنتيجة لا يمكن ضمانها"],
   ["الانتحال","نقل عمل الغير بلا إسناد"],
   ["تحريف المصدر","نقل رقم أو اقتباس خارج سياقه"]]},
  {"type":"p","t":"والانتحال ليس فقط نسخ نص: استخدام نموذج أو جدول أو فكرة تحليلية لشخص آخر بلا إسناد يُعدّ انتحالًا. والاستثناء هو المعلومات العامة الشائعة والحقائق المعروفة التي لا تحتاج إسنادًا."},
  {"type":"table","title":"د — سوء السلوك","head":["الموقف","الحكم"],"rows":[
   ["إخلال مهني بأمانة العميل","مخالفة"],
   ["سلوك شخصي يضر بسمعة المهنة","قد يكون مخالفة"],
   ["سلوك شخصي لا علاقة له بالمهنة","لا يخضع عادةً"],
   ["تضليل جهة تنظيمية","مخالفة جسيمة"],
   ["إخفاء خطأ ارتكبته","مخالفة، والإفصاح يخفف"]]},
  {"type":"note","t":"قاعدة الإفصاح: الخطأ الذي تُفصح عنه خطأ مهني، والخطأ الذي تخفيه مخالفة أخلاقية. ولهذا يكون التصحيح الفوري جزءًا من الالتزام لا تسامحًا."}],
 "en":[
  {"type":"table","title":"C, forms of misrepresentation","head":["Form","Example"],"rows":[
   ["Misstating qualifications","Claiming a credential or experience that is not real"],
   ["Misstating services","Describing capabilities not actually delivered"],
   ["Misstating performance","Showing selected results or backtests as if they were actual"],
   ["Guaranteeing a return","Promising an outcome that cannot be promised"],
   ["Plagiarism","Using another's work without attribution"],
   ["Distorting a source","Moving a number or a quotation out of context"]]},
  {"type":"p","t":"Plagiarism is not only copying text: using another person's model, table or analytical idea without attribution is plagiarism too. The exception is common public information and well-known facts that need no citation."},
  {"type":"table","title":"D, misconduct","head":["Situation","The finding"],"rows":[
   ["A professional breach of honesty to a client","A violation"],
   ["Personal conduct that damages the profession","May be a violation"],
   ["Personal conduct unrelated to the profession","Usually outside the standard"],
   ["Misleading a regulator","A serious violation"],
   ["Concealing an error you made","A violation, while disclosure mitigates"]]},
  {"type":"note","t":"A disclosure rule: an error you disclose is a professional error, and an error you hide is an ethical violation. Immediate correction is part of the duty, not a favour."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الفرع","الحكم"],"rows":[
   ["محلل يستخدم تقريرًا داخليًا لم ينشره ويسميه «رأي السوق»","ج","مخالفة: تحريف مصدر"],
   ["شركة تدفع تكاليف سفر محلل إلى مؤتمر","ب","مخالفة إن لم تُفصح ولم تُحدّد"],
   ["مرشح يكتب «CFA» بعد اسمه قبل اجتياز المستويات","ج","مخالفة"],
   ["موظف يرى زميلًا يخالف قاعدة ويبلغ الالتزام","أ","سلوك صحيح"],
   ["محلل ينشر نتائج محاكاة بوصفها أداءً فعليًا","ج","مخالفة"],
   ["محلل يقبل هدية رمزية بسيطة في نهاية العام","ب","لا مخالفة عادةً"],
   ["مدير يخفي خسارة في تقرير شهري","د","مخالفة"],
   ["محلل ينسخ جدولًا من تقرير آخر بلا إسناد","ج","انتحال"]]},
  {"type":"calc","title":"اختبار قبل النشر","lines":[
   ["هل كل رقم منسوب إلى مصدره؟","إن لا فالإسناد ناقص"],
   ["هل النتائج حقيقية لا محاكاة؟","إن محاكاة فالإفصاح إلزامي"],
   ["هل توجد مصلحة مالية في التوصية؟","إن نعم فالإفصاح"],
   ["هل يستطيع العميل إعادة بناء الحساب؟","إن لا فالعرض غير كافٍ"]]},
  {"type":"note","t":"لاحظ أن معظم المخالفات في المعيار الأول قابلة للمنع بإجراء واحد: سياسة إفصاح مكتوبة قبل النشر. ومن يعمل بلا سياسة يعتمد على ذاكرته في مواجهة ضغط الموعد النهائي، وهذا مقام خطر."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","Subsection","The finding"],"rows":[
   ["An analyst uses an unpublished internal report and calls it the market's view","C","A violation: distortion of a source"],
   ["A firm pays an analyst's travel to a conference","B","A violation where it is undisclosed and unconstrained"],
   ["A candidate writes CFA after their name before passing the levels","C","A violation"],
   ["An employee sees a colleague break a rule and tells compliance","A","Correct conduct"],
   ["An analyst publishes backtested results as actual performance","C","A violation"],
   ["An analyst accepts a small seasonal gift","B","Usually no violation"],
   ["A manager hides a loss in a monthly report","D","A violation"],
   ["An analyst copies a table from another report without attribution","C","Plagiarism"]]},
  {"type":"calc","title":"A test before publishing","lines":[
   ["Is every number attributed to its source?","if not, attribution is incomplete"],
   ["Are the results actual rather than simulated?","if simulated, disclosure is mandatory"],
   ["Is there a financial interest in the recommendation?","if so, disclose"],
   ["Could the client rebuild the calculation?","if not, the presentation is insufficient"]]},
  {"type":"note","t":"Note that most Standard I violations are preventable with one procedure: a written disclosure policy before publication. Working without one relies on memory against a deadline, which is a risky position."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار الأول: معرفة القانون، الاستقلال، عدم التحريف، سوء السلوك.","الأشد يُطبَّق عند التعارض.","الانفصال عن المخالفة وعدم المساعدة فيها واجب.","«كان ينبغي أن يعلم» جزء من المعيار.","الهدية تخالف إن أثّرت أو بدت مؤثرة.","الرحلة والضيافة من المُصدر تحتاج إفصاحًا وحدودًا.","الانتحال يشمل الأفكار والنماذج لا النص فقط.","المعلومات العامة والحقائق المعروفة لا تحتاج إسنادًا.","عرض المحاكاة كأداء فعلي تحريف.","ضمان العائد تحريف.","سوء السلوك يشمل ما يضر بسمعة المهنة.","الإفصاح عن الخطأ يخفف، وإخفاؤه يضاعف."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","القانون والأشد والإبلاغ"],
   ["ب","الهدايا والضغط والبحث المدفوع"],
   ["ج","المؤهلات والأداء والمصادر والانتحال"],
   ["د","الأمانة والسمعة"]]}],
 "en":[
  {"type":"ul","items":["Standard I: knowledge of the law, independence, no misrepresentation, no misconduct.","The stricter rule applies on conflict.","Dissociating from a violation and not assisting it is a duty.","Should have known is part of the standard.","A gift violates where it influences or appears to.","Issuer-paid travel and hospitality need disclosure and limits.","Plagiarism covers ideas and models, not only text.","Common public information and well-known facts need no citation.","Presenting a simulation as actual performance is misrepresentation.","Guaranteeing a return is misrepresentation.","Misconduct includes conduct that damages the profession's reputation.","Disclosing an error mitigates; hiding it multiplies."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Law, the stricter rule, reporting"],
   ["B","Gifts, pressure, paid research"],
   ["C","Qualifications, performance, sources, plagiarism"],
   ["D","Honesty and reputation"]]}]})

AR = {
 "title":"دليل المعيار الأول: المهنية",
 "sub":"المستوى الثاني · الأخلاق — معرفة القانون والأشد، والاستقلال والموضوعية والهدايا والبحث المدفوع، وعدم التحريف والانتحال، وسوء السلوك، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"معرفة القانون","kids":["الأشد","الانفصال","الإبلاغ","كان ينبغي أن يعلم"]},
  {"t":"الاستقلال","kids":["الهدايا","الضيافة","البحث المدفوع","التخصيصات"]},
  {"t":"عدم التحريف","kids":["المؤهلات","الأداء","المصادر","الانتحال"]},
  {"t":"سوء السلوك","kids":["الأمانة","السمعة","الإفصاح عن الخطأ"]}],
 "mcq":[
  {"q":"عند تعارض القانون المحلي مع المدونة:","opts":["الأشد يُطبَّق","المحلي دائمًا","المدونة دائمًا","لا قاعدة"],"a":0,"why":"قاعدة الأشد."},
  {"q":"رؤية مخالفة من زميل تُوجب:","opts":["الانفصال وعدم المساعدة والإبلاغ","الصمت","الاستقالة فورًا","الاكتفاء بالنصيحة"],"a":0,"why":"المعيار الأول أ."},
  {"q":"«كان ينبغي أن يعلم» تعني:","opts":["الإهمال لا يُعدّ عذرًا","الجهل عذر","المسؤولية على المشرف فقط","لا مسؤولية"],"a":0,"why":"الفحص الواجب."},
  {"q":"هدية كبيرة من مُصدر يغطيه المحلل:","opts":["تخالف الاستقلال","مباحة","مطلوبة","لا علاقة"],"a":0,"why":"المعيار الأول ب."},
  {"q":"رحلة مدفوعة من المُصدر:","opts":["تخالف إن لم تُفصح ولم تُحدّد","مباحة دائمًا","ممنوعة دائمًا","لا تخص المحلل"],"a":0,"why":"تضعف الموضوعية أو تبدو كذلك."},
  {"q":"البحث المدفوع من المُصدر:","opts":["يُفصح عنه ويُفصل عن التوصية","ممنوع دائمًا","مباح بلا إفصاح","لا يخضع للمعايير"],"a":0,"why":"الإفصاح شرط."},
  {"q":"عرض نتائج محاكاة كأداء فعلي:","opts":["تحريف","مقبول","مطلوب","لا علاقة"],"a":0,"why":"المعيار الأول ج."},
  {"q":"الانتحال يشمل:","opts":["الأفكار والنماذج لا النص فقط","النص فقط","الأرقام فقط","لا شيء"],"a":0,"why":"الإسناد مطلوب للفكرة أيضًا."},
  {"q":"الحقائق المعروفة والمعلومات العامة:","opts":["لا تحتاج إسنادًا","تحتاج دائمًا","ممنوعة","انتحال"],"a":0,"why":"استثناء الإسناد."},
  {"q":"ضمان عائد محدد:","opts":["تحريف","مقبول إن كان واقعيًا","مطلوب","لا علاقة"],"a":0,"why":"لا يمكن ضمانه."},
  {"q":"سلوك شخصي يضر بسمعة المهنة:","opts":["قد يكون مخالفة للمعيار الأول د","لا يخضع","مباح","مخالفة للمعيار الثالث"],"a":0,"why":"سوء السلوك."},
  {"q":"إخفاء خطأ ارتكبته:","opts":["مخالفة، والإفصاح يخفف","لا شيء","مباح","مطلوب"],"a":0,"why":"الأمانة أولًا."}]}

EN = {
 "title":"Guidance for Standard I: professionalism",
 "sub":"Level II · Ethics — knowledge of the law and the stricter rule, independence and objectivity, gifts and issuer-paid research, misrepresentation and plagiarism, and misconduct, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Knowledge of the law","kids":["The stricter rule","Dissociation","Reporting","Should have known"]},
  {"t":"Independence","kids":["Gifts","Hospitality","Paid research","Allocations"]},
  {"t":"Misrepresentation","kids":["Qualifications","Performance","Sources","Plagiarism"]},
  {"t":"Misconduct","kids":["Honesty","Reputation","Disclosing an error"]}],
 "mcq":[
  {"q":"Where local law conflicts with the code:","opts":["The stricter applies","Local law always","The code always","No rule"],"a":0,"why":"The stricter rule."},
  {"q":"Seeing a colleague's violation requires:","opts":["Dissociating, not assisting and reporting","Silence","Resigning at once","Only advice"],"a":0,"why":"Standard I A."},
  {"q":"Should have known means:","opts":["Neglect is no defence","Ignorance excuses","Only the supervisor is liable","No liability"],"a":0,"why":"Due diligence."},
  {"q":"A large gift from a covered issuer:","opts":["Violates independence","Is permitted","Is required","Is unrelated"],"a":0,"why":"Standard I B."},
  {"q":"An issuer-paid trip:","opts":["Violates where undisclosed and unconstrained","Is always permitted","Is always banned","Does not concern the analyst"],"a":0,"why":"It weakens or appears to weaken objectivity."},
  {"q":"Issuer-paid research:","opts":["Is disclosed and separated from the recommendation","Is always banned","Is allowed without disclosure","Is outside the standards"],"a":0,"why":"Disclosure is the condition."},
  {"q":"Presenting backtested results as actual:","opts":["Misrepresentation","Acceptable","Required","Unrelated"],"a":0,"why":"Standard I C."},
  {"q":"Plagiarism covers:","opts":["Ideas and models, not only text","Only text","Only numbers","Nothing"],"a":0,"why":"Attribution is required for the idea too."},
  {"q":"Well-known facts and public information:","opts":["Need no citation","Always need one","Are banned","Are plagiarism"],"a":0,"why":"The exception to attribution."},
  {"q":"Guaranteeing a specific return:","opts":["Misrepresentation","Acceptable if realistic","Required","Unrelated"],"a":0,"why":"It cannot be guaranteed."},
  {"q":"Personal conduct that damages the profession:","opts":["May violate Standard I D","Is outside the standards","Is permitted","Violates Standard III"],"a":0,"why":"Misconduct."},
  {"q":"Concealing an error you made:","opts":["Is a violation, while disclosure mitigates","Is nothing","Is permitted","Is required"],"a":0,"why":"Honesty first."}]}

out = {
 "slug":"cf2-44",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["القانون والاستقلال","Law and independence"],["التحريف وسوء السلوك","Misrepresentation"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-44.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
