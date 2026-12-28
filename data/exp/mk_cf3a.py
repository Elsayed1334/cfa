# -*- coding: utf-8 -*-
import json, os
CH = [['الفكرة ببساطة','The idea'],['الالتزامات','The duties'],['مثال تطبيقي','Applied example'],['أخطاء شائعة','Common mistakes'],['أسئلة','Questions']]
def dump(slug, crumb_ar, crumb_en, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, secs, mcq_ar, mcq_en, src_ar, src_en, chips=None):
    d = {"slug":slug,"crumb_ar":crumb_ar,"crumb_en":crumb_en,"chips":chips or CH,"sections":secs,
         "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
         "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
         "source_ar":src_ar,"source_en":src_en}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), len(mcq_ar), len(mcq_en), len(secs))
SRC_AR = "منهج CFA Institute الرسمي — المستوى الثالث، %s. الشرح والأمثلة والأسئلة من تأليفنا، ولا ننقل نصوص المعهد ولا أسئلة امتحاناته. وأي رقم رسمي (رسوم، مواعيد، أوزان) يُقرأ من صفحة المعهد الرسمية: https://www.cfainstitute.org/programs/cfa-program"
SRC_EN = "Official CFA Institute curriculum, Level III, %s. Explanations, examples and questions are ours, with no Institute text or exam question reproduced. Any official figure (fees, dates, weights) is read from the Institute page: https://www.cfainstitute.org/programs/cfa-program"
CR_AR = "المستوى الثالث · إدارة المحافظ"; CR_EN = "Level III · Portfolio management"

# ---- cf3-01 ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"مدير المحفظة يتعامل بمال غيره، فمسؤوليته المهنية أوسع من مهارة الحساب: ولاء لمن ينتفع بالمال، وعناية بمستوى أمين، وإفصاح يمنع أي التباس."},
 {"type":"table","title":"ثلاثة التزامات أساسية","head":["الالتزام","المعنى"],"rows":[
  ["الولاء","مصلحة العميل قبل مصلحة المدير أو الشركة"],
  ["العناية","اجتهاد وخبرة بمستوى الشخص الحكيم في الظروف نفسها"],
  ["الإفصاح","كل ما يلزم لفهم الخدمة والتكلفة والتعارض"]]},
 {"type":"p","t":"ويُقاس الالتزام بالسلوك لا بالنية: تخصيص صفقة، أو ترتيب أولوية تنفيذ، أو إخفاء تكلفة، كلها مواضع يُختبر فيها الولاء قبل أي عائد."},
 {"type":"note","t":"قاعدة: لا يوجد «تعارض صغير». التعارض إما يُدار بإفصاح وإجراء، أو يُرفض. ومن يعمل بلا إفصاح يخالف الولاء حتى لو لم يتحقق له نفع."}],
 "en":[{"type":"p","t":"A portfolio manager handles other people's money, so the professional duty is wider than computational skill: loyalty to the beneficiary, the care of a prudent person, and disclosure that prevents misunderstanding."},
 {"type":"table","title":"Three core duties","head":["Duty","Meaning"],"rows":[
  ["Loyalty","The client's interest before the manager's or the firm's"],
  ["Care","Diligence and competence at the level of a prudent person in the same circumstances"],
  ["Disclosure","Everything needed to understand the service, the cost and any conflict"]]},
 {"type":"p","t":"The duty is measured by conduct rather than intention: trade allocation, execution priority, or a hidden cost are all places where loyalty is tested before any return is produced."},
 {"type":"note","t":"The rule: there is no \"small conflict\". A conflict is either managed with disclosure and a procedure, or declined. Acting without disclosure breaches loyalty even where no benefit was gained."}]})

S.append({"h_ar":"الالتزامات","h_en":"The duties","ar":[
 {"type":"p","t":"في إدارة المحافظ تظهر الالتزامات في مواضع محددة، وأشهرها تخصيص الصفقات وتوزيعها، والتعامل العادل بين العملاء، وترتيب الأولوية عند تجمع الطلبات."},
 {"type":"table","title":"الموضع والإجراء","head":["الموضع","الإجراء الصحيح"],"rows":[
  ["تجميع الطلبات","سياسة مكتوبة وتوزيع عادل بسعر موحد"],
  ["الاكتتابات","تخصيص نسبي لا انتقائي"],
  ["أتعاب الأداء","إفصاح عن الأساس والفترة"],
  ["عرض الأداء","بيانات كاملة وقابلة للمقارنة"],
  ["هدايا من الوسطاء","سياسة وقيمة وإفصاح"]]},
 {"type":"p","t":"والتعامل العادل لا يعني معاملة متطابقة: العميل الذي وضع قيودًا أو أهدافًا مختلفة يُعامل بما يناسب ملفه، لكن لا يُعطى معلومات أو تنفيذًا أفضل بلا سبب معلن."},
 {"type":"note","t":"وسؤال يتكرر: هل يجوز تقديم عميل على آخر في التنفيذ؟ يجوز إذا كان ترتيبًا معلنًا ومبنيًا على معيار (حجم، قيد استثماري)، لا على العلاقة الشخصية."}],
 "en":[{"type":"p","t":"In portfolio management the duties appear in specific places, most notably the allocation of trades, fair dealing between clients, and priority when orders are aggregated."},
 {"type":"table","title":"The situation and the procedure","head":["Situation","Correct procedure"],"rows":[
  ["Order aggregation","A written policy and fair allocation at a uniform price"],
  ["Initial public offerings","Pro rata allocation, never selective"],
  ["Performance fees","Disclosure of the basis and the period"],
  ["Performance presentation","Complete and comparable data"],
  ["Broker gifts","A policy, a value limit and disclosure"]]},
 {"type":"p","t":"Fair dealing does not mean identical treatment: a client with different constraints or objectives is served according to that mandate, but is not given better information or execution without a disclosed reason."},
 {"type":"note","t":"A recurring question: may one client be given priority in execution? Yes, where the order is disclosed and based on a criterion (size, investment constraint) rather than a personal relationship."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"مدير جمع طلبات ثلاثة عملاء في أمر واحد بقيمة ٣٬٠٠٠٬٠٠٠ سهم، ثم نُفذ الأمر على ثلاث دفعات بأسعار ١٠٫٠٠ و١٠٫٢٠ و١٠٫٤٠."},
 {"type":"calc","title":"التوزيع العادل","lines":[
  ["إجمالي الكمية","٣٬٠٠٠٬٠٠٠ سهم"],
  ["الأسعار المنفذة","١٠٫٠٠ و١٠٫٢٠ و١٠٫٤٠"],
  ["المتوسط المرجح","١٠٫٢٠"],
  ["التوزيع","كل عميل بمتوسط السعر لا بسعر الدفعة التي نالها"],
  ["السبب","السعر ليس اختيارًا للمدير"]]},
 {"type":"p","t":"ولو خُصص العميل الأول بدفعة السعر الأقل ١٠٫٠٠ والثالث بالأعلى ١٠٫٤٠، لكان الفرق على ١٬٠٠٠٬٠٠٠ سهم ٤٠٠٬٠٠٠ لصالح الأول بلا سبب معلن."},
 {"type":"calc","title":"حجم الظلم المحتمل","lines":[
  ["فرق السعر بين الدفعتين","٠٫٤٠"],
  ["الكمية","١٬٠٠٠٬٠٠٠ سهم"],
  ["أثر التخصيص","٤٠٠٬٠٠٠"],
  ["الحكم","تخصيص غير عادل بلا معيار معلن"],
  ["الإجراء","سياسة توزيع بمتوسط السعر وتوثيق"]]},
 {"type":"note","t":"القراءة: المشكلة لم تكن في السعر بل في التخصيص. ومن يوثق السياسة قبل التنفيذ يحمي العميل ويحمي نفسه."}],
 "en":[{"type":"p","t":"A manager aggregated orders from three clients into one order for 3,000,000 shares, executed in three tranches at 10.00, 10.20 and 10.40."},
 {"type":"calc","title":"Fair allocation","lines":[
  ["Total quantity","3,000,000 shares"],
  ["Execution prices","10.00, 10.20 and 10.40"],
  ["Weighted average","10.20"],
  ["The allocation","Each client at the average, not at the tranche they happened to receive"],
  ["The reason","The price is not the manager's to choose"]]},
 {"type":"p","t":"Had the first client been given the 10.00 tranche and the third the 10.40 tranche, the difference on 1,000,000 shares would be 400,000 in favour of the first with no disclosed reason."},
 {"type":"calc","title":"The size of the potential harm","lines":[
  ["Price difference between tranches","0.40"],
  ["Quantity","1,000,000 shares"],
  ["Effect of the allocation","400,000"],
  ["Judgement","An unfair allocation with no disclosed criterion"],
  ["The remedy","An average price allocation policy, documented"]]},
 {"type":"note","t":"The reading: the problem was not the price but the allocation. Documenting the policy before execution protects both the client and the manager."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["الإفصاح وحده يكفي لكل تعارض","بعض التعارضات تُرفض لا تُفصح"],
  ["التعامل العادل يعني التطابق","يعني الإنصاف بحسب الملف"],
  ["أتعاب الأداء بلا تفصيل","الأساس والفترة والمقارنة إلزامية"],
  ["عرض أداء بأفضل السنوات","العرض الكامل والمقارن"],
  ["الهدية الصغيرة لا تُحسب","سياسة وقيمة وإفصاح"]]},
 {"type":"p","t":"واحفظ التسلسل: عرّف التعارض، أبلغ، احصل على موافقة حيث تلزم، ووثّق. الإفصاح ليس نهاية الإجراء بل بدايته."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Disclosure alone cures every conflict","Some conflicts are declined, not disclosed"],
  ["Fair dealing means identical treatment","It means fairness according to the mandate"],
  ["A performance fee with no detail","The basis, the period and the comparison are required"],
  ["Presenting the best years only","A complete and comparable presentation"],
  ["A small gift does not count","A policy, a value limit and disclosure"]]},
 {"type":"p","t":"Learn the sequence: identify the conflict, disclose it, obtain consent where required, and document. Disclosure starts the process rather than ending it."}]})

dump('cf3-01', CR_AR, CR_EN, "الأخلاقيات في إدارة المحافظ", "الولاء والعناية والإفصاح، وتخصيص الصفقات، وعرض الأداء",
 "Ethics in portfolio management", "Loyalty, care and disclosure, trade allocation, and performance presentation",
 [{"t":"الالتزامات","kids":["ولاء","عناية","إفصاح"]},{"t":"المواضع","kids":["تخصيص","أولوية","أتعاب","هدايا"]},{"t":"الاختبار","kids":["تعارض","إفصاح","توثيق"]}],
 [{"t":"Duties","kids":["Loyalty","Care","Disclosure"]},{"t":"Situations","kids":["Allocation","Priority","Fees","Gifts"]},{"t":"The test","kids":["Conflict","Disclosure","Documentation"]}],
 S,
 [{"q":"التزام الولاء يعني:","opts":["مصلحة العميل قبل المدير والشركة","مصلحة الشركة أولًا","مصلحة المدير","لا التزام"],"a":0,"why":"العميل أولًا."},
  {"q":"معيار العناية يُقاس بـ:","opts":["الشخص الحكيم في الظروف نفسها","أعلى عائد","عدد العملاء","حجم الأصول"],"a":0,"why":"معيار أمين."},
  {"q":"تجميع الطلبات يستلزم:","opts":["سياسة مكتوبة وتوزيع بمتوسط السعر","توزيعًا انتقائيًا","لا سياسة","توزيعًا بالأقدمية فقط"],"a":0,"why":"عدالة التوزيع."},
  {"q":"متوسط ثلاث دفعات ١٠٫٠٠ و١٠٫٢٠ و١٠٫٤٠ بالتساوي:","opts":["١٠٫٢٠","١٠٫٠٠","١٠٫٤٠","١٠٫٣٠"],"a":0,"why":"المتوسط."},
  {"q":"تخصيص الدفعة الأرخص لعميل بلا معيار:","opts":["غير عادل","عادل","مسموح","واجب"],"a":0,"why":"لا معيار معلن."},
  {"q":"التعامل العادل يعني:","opts":["الإنصاف بحسب ملف كل عميل","المعاملة المتطابقة","الأفضلية للأكبر","لا شيء"],"a":0,"why":"الإنصاف لا التطابق."},
  {"q":"تعارض المصالح:","opts":["يُدار بإفصاح وإجراء أو يُرفض","يُفصح عنه فقط دائمًا","يُهمل","سرّي"],"a":0,"why":"إدارة أو رفض."},
  {"q":"عرض الأداء يجب أن يكون:","opts":["كاملًا وقابلًا للمقارنة","أفضل السنوات","بلا تكلفة","بلا فترة"],"a":0,"why":"الكمال والمقارنة."}],
 [{"q":"The duty of loyalty means:","opts":["The client's interest before the manager and the firm","The firm's interest first","The manager's interest","No duty"],"a":0,"why":"Client first."},
  {"q":"The standard of care is measured against:","opts":["A prudent person in the same circumstances","The highest return","The number of clients","Assets under management"],"a":0,"why":"A fiduciary standard."},
  {"q":"Aggregating orders requires:","opts":["A written policy and allocation at the average price","Selective allocation","No policy","Allocation by seniority only"],"a":0,"why":"Fair allocation."},
  {"q":"The average of three equal tranches at 10.00, 10.20 and 10.40 is:","opts":["10.20","10.00","10.40","10.30"],"a":0,"why":"The average."},
  {"q":"Giving the cheapest tranche to one client with no criterion is:","opts":["Unfair","Fair","Permitted","Required"],"a":0,"why":"No disclosed criterion."},
  {"q":"Fair dealing means:","opts":["Fairness according to each mandate","Identical treatment","Priority to the largest client","Nothing"],"a":0,"why":"Fairness, not sameness."},
  {"q":"A conflict of interest:","opts":["Is managed with disclosure and a procedure, or declined","Is always cured by disclosure","Is ignored","Is confidential"],"a":0,"why":"Manage or decline."},
  {"q":"Performance presentation must be:","opts":["Complete and comparable","The best years only","Free of costs","Without a period"],"a":0,"why":"Completeness and comparability."}],
 SRC_AR % "الأخلاقيات في إدارة المحافظ", SRC_EN % "ethics in portfolio management")

# ---- cf3-02 ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"تخصيص الأصول هو القرار الذي يحدد الوزن طويل الأجل لكل فئة، وهو أكبر محدد لخطر المحفظة وعائدها المتوقع. والتكتيكي تعديل مؤقت حول هذه الأوزان لا تغيير لها."},
 {"type":"table","title":"استراتيجي وتكتيكي","head":["الوجه","الاستراتيجي","التكتيكي"],"rows":[
  ["الأفق","طويل الأجل","قصير ومحدود"],
  ["الأساس","ملف العميل وأهدافه","تقييم نسبي للسوق"],
  ["الحدود","أوزان مستهدفة","انحرافات مسموحة"],
  ["الخطر","يحدد هيكل الخطر","محدود بالانحراف"]]},
 {"type":"note","t":"قاعدة: التكتيكي بلا حدود انحراف يتحول إلى مقامرة، والاستراتيجي بلا مراجعة يتحول إلى عادة. الاثنان يحتاجان سياسة مكتوبة."}],
 "en":[{"type":"p","t":"Asset allocation is the decision that sets the long-run weight of each asset class, and it is the largest determinant of a portfolio's risk and expected return. Tactical moves are temporary deviations around those weights, not changes to them."},
 {"type":"table","title":"Strategic and tactical","head":["Aspect","Strategic","Tactical"],"rows":[
  ["Horizon","Long run","Short and bounded"],
  ["Basis","The client's mandate and objectives","Relative valuation of markets"],
  ["Limits","Target weights","Permitted deviations"],
  ["Risk","Sets the risk structure","Bounded by the deviation"]]},
 {"type":"note","t":"The rule: tactical calls with no deviation limits become speculation, and a strategic mix never reviewed becomes habit. Both need a written policy."}]})

S.append({"h_ar":"الالتزامات","h_en":"The constraints","ar":[
 {"type":"p","t":"ملف السياسة الاستثمارية يحمل هدف العائد ودرجة تحمل الخطر، مع خمسة قيود تُفحص قبل أي وزن: السيولة، والأفق الزمني، والضرائب، والقانون، والظروف الخاصة."},
 {"type":"table","title":"القيود الخمسة","head":["القيد","أثره على التخصيص"],"rows":[
  ["السيولة","نقد أو أصول سريعة التحويل"],
  ["الأفق الزمني","أسهم أكثر لأفق طويل"],
  ["الضرائب","تفضيل الأصول المؤجلة الضريبة"],
  ["القانون والتنظيم","حدود إلزامية على فئات"],
  ["ظروف خاصة","استثناءات أخلاقية أو وظيفية"]]},
 {"type":"p","t":"وبعد القيود يأتي بناء الأوزان: تحسين متوسط التباين يحتاج تقديرات عائد وخطر وارتباط، وهو حساس جدًا لخطأ التقدير. لذلك تُستخدم قيود على الأوزان لتفادي محافظ متطرفة."},
 {"type":"note","t":"وسؤال متكرر: هل يصلح تحسين متوسط التباين وحده؟ نادرًا، لأنه يعطي أوزانًا متطرفة عند أخطاء صغيرة في التقديرات. القيود على الوزن والدوران جزء من الحل لا استثناء منه."}],
 "en":[{"type":"p","t":"The investment policy statement carries the return objective and risk tolerance, with five constraints tested before any weight: liquidity, time horizon, tax, legal and regulatory, and unique circumstances."},
 {"type":"table","title":"The five constraints","head":["Constraint","Effect on allocation"],"rows":[
  ["Liquidity","Cash or readily realisable assets"],
  ["Time horizon","More equity for a longer horizon"],
  ["Tax","Preference for tax-deferred assets"],
  ["Legal and regulatory","Binding limits on classes"],
  ["Unique circumstances","Ethical or employment restrictions"]]},
 {"type":"p","t":"After the constraints come the weights: mean-variance optimisation needs return, risk and correlation estimates, and is highly sensitive to estimation error. Weight constraints are therefore used to avoid extreme portfolios."},
 {"type":"note","t":"A recurring question: is mean-variance optimisation enough on its own? Rarely, because small estimation errors produce extreme weights. Weight and turnover constraints are part of the solution, not an exception to it."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"محفظة مستهدفة: ٦٠٪ أسهم بعائد متوقع ٨٪، و٣٠٪ سندات بعائد ٣٪، و١٠٪ نقد بعائد ١٪."},
 {"type":"calc","title":"العائد المتوقع للمحفظة","lines":[
  ["الأسهم ٦٠٪ × ٨٪","٤٫٨٠٪"],
  ["السندات ٣٠٪ × ٣٪","٠٫٩٠٪"],
  ["النقد ١٠٪ × ١٪","٠٫١٠٪"],
  ["الإجمالي","٥٫٨٠٪"],
  ["تحقق","مجموع الأوزان ١٠٠٪"]]},
 {"type":"p","t":"ولو قرر المدير تكتيكيًا رفع الأسهم إلى ٧٠٪ وتخفيض النقد إلى صفر، مع حد انحراف ١٠ نقاط، فإن هذا داخل الحد."},
 {"type":"calc","title":"أثر القرار التكتيكي","lines":[
  ["الوزن الجديد للأسهم","٧٠٪ بدل ٦٠٪"],
  ["العائد المتوقع الجديد = ٠٫٧ × ٨ + ٠٫٣ × ٣","٦٫٥٠٪"],
  ["الفرق عن الاستراتيجي","٠٫٧٠٪ سنويًا"],
  ["الخطر الإضافي","يرتفع بانحراف الأسهم"],
  ["الحد المسموح","١٠ نقاط — القرار داخل الحد"]]},
 {"type":"note","t":"القراءة: ٠٫٧٠٪ عائد إضافي متوقع مقابل خطر أعلى. القرار مقبول لأنه داخل حدود السياسة، ولو تجاوزها لكان تغييرًا في الاستراتيجية لا تعديلًا تكتيكيًا."}],
 "en":[{"type":"p","t":"A target portfolio: 60% equity with an expected return of 8%, 30% bonds at 3%, and 10% cash at 1%."},
 {"type":"calc","title":"The portfolio's expected return","lines":[
  ["Equity 60% x 8%","4.80%"],
  ["Bonds 30% x 3%","0.90%"],
  ["Cash 10% x 1%","0.10%"],
  ["Total","5.80%"],
  ["Check","The weights sum to 100%"]]},
 {"type":"p","t":"Suppose the manager tactically raises equity to 70% and cuts cash to zero, with a permitted deviation of 10 percentage points. The move is within the limit."},
 {"type":"calc","title":"The effect of the tactical call","lines":[
  ["The new equity weight","70% instead of 60%"],
  ["New expected return = 0.7 x 8 + 0.3 x 3","6.50%"],
  ["Difference from strategic","0.70% a year"],
  ["The added risk","Rises with equity volatility"],
  ["The permitted limit","10 points, so the call is inside it"]]},
 {"type":"note","t":"The reading: 0.70% more expected return against higher risk. The call is acceptable because it is inside the policy limits; beyond them it would be a change of strategy, not a tactical move."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["التخصيص الاستراتيجي يُراجع كل شهر","يُراجع عند تغير الهدف لا العاطفة"],
  ["التكتيكي بلا حدود","حدود انحراف مكتوبة"],
  ["التحسين يعطي أوزانًا دقيقة","حساس لخطأ التقدير"],
  ["السيولة قيد ثانوي","قيد أساسي قد يغيّر التخصيص"],
  ["الأفق الزمني واحد لكل الأهداف","قد يكون متعددًا داخل ملف واحد"]]},
 {"type":"p","t":"واحفظ الترتيب: أهداف وقيود، ثم أوزان مستهدفة، ثم انحرافات مسموحة، ثم إعادة توازن. أي قفز فوق خطوة ينتج محفظة لا تشبه العميل."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["The strategic mix is reviewed monthly","Reviewed when objectives change, not on emotion"],
  ["Tactical calls with no limits","Written deviation limits"],
  ["Optimisation gives precise weights","It is sensitive to estimation error"],
  ["Liquidity is a secondary constraint","A primary constraint that can change the allocation"],
  ["One horizon covers every objective","A single mandate may carry several"]]},
 {"type":"p","t":"Learn the order: objectives and constraints, then target weights, then permitted deviations, then rebalancing. Skipping a step produces a portfolio that does not resemble the client."}]})

dump('cf3-02', CR_AR, CR_EN, "تخصيص الأصول والأطر الاستراتيجية", "ملف السياسة، والقيود الخمسة، والاستراتيجي مقابل التكتيكي",
 "Asset allocation and strategic frameworks", "The policy statement, the five constraints, and strategic versus tactical",
 [{"t":"الخطوات","kids":["أهداف","قيود","أوزان","انحرافات"]},{"t":"القيود","kids":["سيولة","أفق","ضرائب","قانون","خاصة"]},{"t":"الأنواع","kids":["استراتيجي","تكتيكي"]}],
 [{"t":"Steps","kids":["Objectives","Constraints","Weights","Deviations"]},{"t":"Constraints","kids":["Liquidity","Horizon","Tax","Legal","Unique"]},{"t":"Types","kids":["Strategic","Tactical"]}],
 S,
 [{"q":"التخصيص الاستراتيجي يحدد:","opts":["الأوزان طويلة الأجل","أسعار السوق","الأتعاب","السيولة اليومية"],"a":0,"why":"الأوزان المستهدفة."},
  {"q":"التكتيكي يعني:","opts":["انحرافًا مؤقتًا داخل حدود","تغيير الأوزان نهائيًا","إلغاء السياسة","زيادة الأتعاب"],"a":0,"why":"انحراف محدود."},
  {"q":"٦٠٪ × ٨٪ + ٣٠٪ × ٣٪ + ١٠٪ × ١٪ يساوي:","opts":["٥٫٨٠٪","٦٫٠٠٪","٥٫٠٠٪","٤٫٨٠٪"],"a":0,"why":"مجموع المرجحات."},
  {"q":"رفع الأسهم إلى ٧٠٪ وإلغاء النقد يعطي:","opts":["٦٫٥٠٪","٥٫٨٠٪","٧٫٠٠٪","٦٫٠٠٪"],"a":0,"why":"٠٫٧ × ٨ + ٠٫٣ × ٣."},
  {"q":"حد الانحراف في المثال:","opts":["١٠ نقاط","٥ نقاط","بلا حد","٢٠ نقطة"],"a":0,"why":"حسب المثال."},
  {"q":"القيود الخمسة تشمل:","opts":["السيولة والأفق والضرائب والقانون والظروف الخاصة","الأتعاب فقط","العائد فقط","الخطر فقط"],"a":0,"why":"خمسة قيود."},
  {"q":"تحسين متوسط التباين حساس لـ:","opts":["خطأ التقدير","الأتعاب","عدد العملاء","العملة فقط"],"a":0,"why":"تقديرات العائد والخطر."},
  {"q":"السيولة قيد:","opts":["أساسي قد يغيّر التخصيص","ثانوي","شكلي","غير مطلوب"],"a":0,"why":"قد يحد الأوزان."}],
 [{"q":"Strategic allocation sets:","opts":["Long-run weights","Market prices","Fees","Daily liquidity"],"a":0,"why":"Target weights."},
  {"q":"Tactical means:","opts":["A temporary deviation within limits","A permanent change of weights","Abandoning the policy","Raising fees"],"a":0,"why":"A bounded deviation."},
  {"q":"60% x 8% + 30% x 3% + 10% x 1% equals:","opts":["5.80%","6.00%","5.00%","4.80%"],"a":0,"why":"The weighted sum."},
  {"q":"Raising equity to 70% and cutting cash gives:","opts":["6.50%","5.80%","7.00%","6.00%"],"a":0,"why":"0.7 x 8 + 0.3 x 3."},
  {"q":"The deviation limit in the example is:","opts":["10 points","5 points","No limit","20 points"],"a":0,"why":"As stated."},
  {"q":"The five constraints include:","opts":["Liquidity, horizon, tax, legal and unique circumstances","Fees only","Return only","Risk only"],"a":0,"why":"Five constraints."},
  {"q":"Mean-variance optimisation is sensitive to:","opts":["Estimation error","Fees","Client count","Currency only"],"a":0,"why":"Return and risk estimates."},
  {"q":"Liquidity is:","opts":["A primary constraint that can change the allocation","Secondary","Formal","Not required"],"a":0,"why":"It can bind the weights."}],
 SRC_AR % "تخصيص الأصول والأطر الاستراتيجية", SRC_EN % "asset allocation and strategic frameworks")

# ---- cf3-03 ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"بناء المحفظة هو الانتقال من الأوزان المستهدفة إلى مراكز فعلية: أي أوراق، وبأي حجم، وبأي سرعة، وبأي تكلفة. والتنفيذ جزء من العائد لا عمل إداري بعده."},
 {"type":"table","title":"قرارات البناء","head":["القرار","أثره"],"rows":[
  ["عدد المراكز","تركيز أعلى يعني خطرًا خاصًا أعلى"],
  ["حجم المركز","حدود الوزن تحمي من خطأ واحد"],
  ["سرعة التنفيذ","أسرع يعني تكلفة أعلى"],
  ["إعادة التوازن","حدود انحراف تُحدد متى"],
  ["السيولة","مركز كبير في سهم رقيق يحرك السعر"]]},
 {"type":"note","t":"قاعدة: تكلفة التنفيذ عائد سالب مؤكد مقابل عائد متوقع غير مؤكد. من يتجاهلها في التقدير يبالغ في صافي العائد دائمًا."}],
 "en":[{"type":"p","t":"Portfolio construction is the move from target weights to actual positions: which securities, in what size, at what speed and at what cost. Implementation is part of the return rather than administrative work after it."},
 {"type":"table","title":"Construction decisions","head":["Decision","Effect"],"rows":[
  ["Number of holdings","More concentration means more specific risk"],
  ["Position size","Weight limits protect against one error"],
  ["Execution speed","Faster means higher cost"],
  ["Rebalancing","Deviation bands decide when"],
  ["Liquidity","A large position in a thin stock moves the price"]]},
 {"type":"note","t":"The rule: implementation cost is a certain negative return against an uncertain expected return. Ignoring it in the estimate always overstates net return."}]})

S.append({"h_ar":"الالتزامات","h_en":"The constraints","ar":[
 {"type":"p","t":"أشهر مقياس لتكلفة التنفيذ هو فجوة التنفيذ: الفرق بين سعر القرار وسعر التنفيذ الفعلي، وتشمل فرق السعر والتأثير السعري والعمولة وفرصة فائتة."},
 {"type":"table","title":"مكونات الفجوة","head":["المكوّن","المعنى"],"rows":[
  ["فرق السعر","بين سعر القرار والتنفيذ"],
  ["التأثير السعري","أثر الأمر على السعر"],
  ["العمولة","تكلفة الوسيط"],
  ["الفرصة الفائتة","أوامر لم تُنفذ وسعرها تحرك"]]},
 {"type":"p","t":"وإعادة التوازن تُدار بحدود لا بتوقيت عاطفي: إما حدود انحراف تُفعّل عند تجاوزها، أو تقويم دوري. والحدود أرخص لأنها تتحرك عند الحاجة فقط."},
 {"type":"note","t":"وسؤال متكرر: هل إعادة التوازن تزيد العائد؟ ليست كذلك دائمًا، لكنها تعيد المحفظة إلى مستوى الخطر الذي وافق عليه العميل، وهذا سبب كافٍ."}],
 "en":[{"type":"p","t":"The most common measure of implementation cost is implementation shortfall: the difference between the decision price and the executed price, covering spread, market impact, commission and opportunity cost."},
 {"type":"table","title":"The components","head":["Component","Meaning"],"rows":[
  ["Spread","Between the decision price and execution"],
  ["Market impact","The order's effect on the price"],
  ["Commission","The broker's charge"],
  ["Opportunity cost","Unfilled orders whose price moved"]]},
 {"type":"p","t":"Rebalancing is managed by bands rather than emotional timing: either deviation bands that trigger when breached, or a calendar review. Bands are cheaper because they act only when needed."},
 {"type":"note","t":"A recurring question: does rebalancing raise return? Not always, but it returns the portfolio to the risk level the client agreed to, and that is reason enough."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"مدير يريد شراء ٥٠٠٬٠٠٠ سهم، سعر القرار ٢٠٫٠٠، ونُفذ ٤٠٠٬٠٠٠ سهم بمتوسط ٢٠٫١٥، ولم يُنفذ ١٠٠٬٠٠٠ سهم وارتفع السعر إلى ٢٠٫٦٠."},
 {"type":"calc","title":"فجوة التنفيذ","lines":[
  ["سعر القرار","٢٠٫٠٠"],
  ["المنفذ ٤٠٠٬٠٠٠ × ٢٠٫١٥","تكلفة ٦٠٬٠٠٠"],
  ["غير المنفذ ١٠٠٬٠٠٠ × (٢٠٫٦٠ − ٢٠٫٠٠)","تكلفة ٦٠٬٠٠٠"],
  ["إجمالي التكلفة","١٢٠٬٠٠٠"],
  ["نسبتها إلى قيمة الأمر = ١٢٠ ÷ ١٠٬٠٠٠٬٠٠٠","١٫٢٪"]]},
 {"type":"p","t":"والقيمة الكلية للأمر ٥٠٠٬٠٠٠ × ٢٠٫٠٠ = ١٠٬٠٠٠٬٠٠٠، فالتكلفة ١٫٢٪ من قيمة القرار."},
 {"type":"calc","title":"القراءة","lines":[
  ["تكلفة التنفيذ الجزئي","٠٫٦٪"],
  ["تكلفة الفرصة الفائتة","٠٫٦٪"],
  ["المجموع","١٫٢٪"],
  ["الأثر على عائد متوقع ٨٪","ينخفض إلى ٦٫٨٪ في السنة الأولى"],
  ["الإجراء","تقسيم الأمر أو تقليل الحجم"]]},
 {"type":"note","t":"القراءة: نصف التكلفة جاء من عدم التنفيذ لا من السعر. من يقيس التنفيذ بالسعر وحده يفوّت نصف المشكلة."}],
 "en":[{"type":"p","t":"A manager wants to buy 500,000 shares with a decision price of 20.00. Of these, 400,000 execute at an average of 20.15, and 100,000 go unfilled while the price rises to 20.60."},
 {"type":"calc","title":"Implementation shortfall","lines":[
  ["Decision price","20.00"],
  ["Executed 400,000 x 20.15","A cost of 60,000"],
  ["Unfilled 100,000 x (20.60 - 20.00)","A cost of 60,000"],
  ["Total cost","120,000"],
  ["As a share of order value = 120 / 10,000,000","1.2%"]]},
 {"type":"p","t":"The total order value is 500,000 x 20.00 = 10,000,000, so the cost is 1.2% of the decision value."},
 {"type":"calc","title":"Reading it","lines":[
  ["Cost of partial execution","0.6%"],
  ["Opportunity cost","0.6%"],
  ["Total","1.2%"],
  ["Effect on an expected 8% return","Falls to 6.8% in the first year"],
  ["The response","Slice the order or reduce its size"]]},
 {"type":"note","t":"The reading: half the cost came from not executing rather than from the price. Measuring implementation by price alone misses half the problem."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["تكلفة التنفيذ خارج حساب العائد","تُخصم من العائد المتوقع"],
  ["إعادة التوازن بالتوقيت العاطفي","حدود انحراف أو تقويم"],
  ["التركيز يزيد العائد دائمًا","يزيد الخطر الخاص"],
  ["السيولة مسألة تداول فقط","تحدد حجم المركز"],
  ["الفرصة الفائتة ليست تكلفة","جزء من فجوة التنفيذ"]]},
 {"type":"p","t":"واحفظ أن البناء الجيد يُقاس بثلاثة: هل الأوزان في حدود السياسة؟ هل التكلفة مقاسة؟ هل الخطر الناتج هو الخطر الذي وافق عليه العميل؟"}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Implementation cost is outside the return calculation","It is deducted from expected return"],
  ["Rebalancing on emotional timing","Deviation bands or a calendar"],
  ["Concentration always raises return","It raises specific risk"],
  ["Liquidity is only a trading matter","It sets the position size"],
  ["Opportunity cost is not a cost","It is part of implementation shortfall"]]},
 {"type":"p","t":"Remember that good construction is measured by three things: are the weights within policy, is the cost measured, and is the resulting risk the risk the client agreed to?"}]})

dump('cf3-03', CR_AR, CR_EN, "بناء المحفظة وتنفيذ القرار", "التركيز والحجم والسيولة، وفجوة التنفيذ، وإعادة التوازن",
 "Portfolio construction and implementation", "Concentration, size and liquidity, implementation shortfall, and rebalancing",
 [{"t":"القرارات","kids":["عدد المراكز","الحجم","السرعة","إعادة توازن"]},{"t":"التكلفة","kids":["فرق سعر","تأثير سعري","عمولة","فرصة فائتة"]},{"t":"الحدود","kids":["وزن","سيولة","دوران"]}],
 [{"t":"Decisions","kids":["Holdings","Size","Speed","Rebalancing"]},{"t":"Cost","kids":["Spread","Impact","Commission","Opportunity"]},{"t":"Limits","kids":["Weight","Liquidity","Turnover"]}],
 S,
 [{"q":"بناء المحفظة يعني:","opts":["الانتقال من الأوزان إلى مراكز فعلية","تحديد الأهداف فقط","قياس الأداء","إعداد التقارير"],"a":0,"why":"المراكز الفعلية."},
  {"q":"فجوة التنفيذ تقيس:","opts":["الفرق بين سعر القرار وسعر التنفيذ","الأتعاب","العائد السنوي","الخطر"],"a":0,"why":"تكلفة التنفيذ."},
  {"q":"تكلفة ٦٠٬٠٠٠ + ٦٠٬٠٠٠ على أمر قيمته ١٠٬٠٠٠٬٠٠٠ تعني:","opts":["١٫٢٪","٠٫٦٪","٢٪","١٢٪"],"a":0,"why":"١٢٠ ÷ ١٠ آلاف ألف."},
  {"q":"الفرصة الفائتة:","opts":["جزء من تكلفة التنفيذ","ليست تكلفة","إيراد","عمولة"],"a":0,"why":"جزء من الفجوة."},
  {"q":"إعادة التوازن الأرخص:","opts":["بحدود انحراف","كل يوم","بالتوقيت العاطفي","بلا سياسة"],"a":0,"why":"تتحرك عند الحاجة."},
  {"q":"التركيز الزائد يزيد:","opts":["الخطر الخاص","العائد المؤكد","السيولة","الأتعاب"],"a":0,"why":"خطر الورقة الواحدة."},
  {"q":"مركز كبير في سهم رقيق:","opts":["يحرك السعر ويُكلف أكثر","لا أثر","يقلل التكلفة","يزيد السيولة"],"a":0,"why":"التأثير السعري."},
  {"q":"تكلفة التنفيذ في التقدير:","opts":["تُخصم من العائد المتوقع","تُضاف","تُهمل","تؤجل"],"a":0,"why":"عائد سالب مؤكد."}],
 [{"q":"Portfolio construction means:","opts":["Moving from weights to actual positions","Only setting objectives","Measuring performance","Preparing reports"],"a":0,"why":"Actual positions."},
  {"q":"Implementation shortfall measures:","opts":["The gap between decision price and execution price","Fees","Annual return","Risk"],"a":0,"why":"Implementation cost."},
  {"q":"Costs of 60,000 plus 60,000 on an order worth 10,000,000 are:","opts":["1.2%","0.6%","2%","12%"],"a":0,"why":"120 / 10,000,000."},
  {"q":"Opportunity cost is:","opts":["Part of implementation cost","Not a cost","Revenue","A commission"],"a":0,"why":"Part of the shortfall."},
  {"q":"The cheaper rebalancing approach:","opts":["Deviation bands","Daily","Emotional timing","No policy"],"a":0,"why":"It acts when needed."},
  {"q":"Excess concentration raises:","opts":["Specific risk","Certain return","Liquidity","Fees"],"a":0,"why":"Single security risk."},
  {"q":"A large position in a thin stock:","opts":["Moves the price and costs more","Has no effect","Lowers cost","Raises liquidity"],"a":0,"why":"Market impact."},
  {"q":"Implementation cost in an estimate:","opts":["Is deducted from expected return","Is added","Is ignored","Is deferred"],"a":0,"why":"A certain negative return."}],
 SRC_AR % "بناء المحفظة وتنفيذ القرار", SRC_EN % "portfolio construction and implementation")
