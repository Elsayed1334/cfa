# -*- coding: utf-8 -*-
import json, os
CH = [['الفكرة ببساطة','The idea'],['الأدوات','The tools'],['مثال تطبيقي','Applied example'],['أخطاء شائعة','Common mistakes'],['أسئلة','Questions']]
def dump(slug, crumb_ar, crumb_en, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, secs, mcq_ar, mcq_en, src_ar, src_en, chips=None):
    d = {"slug":slug,"crumb_ar":crumb_ar,"crumb_en":crumb_en,"chips":chips or CH,"sections":secs,
         "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
         "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
         "source_ar":src_ar,"source_en":src_en}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), len(mcq_ar), len(mcq_en), len(secs))
SRC_AR = "منهج CFA Institute الرسمي — المستوى الثالث، %s. الشرح والأمثلة والأسئلة من تأليفنا، ولا ننقل نصوص المعهد ولا أسئلة امتحاناته. وأي رقم رسمي يُقرأ من مصدره الرسمي وقت الحاجة."
SRC_EN = "Official CFA Institute curriculum, Level III, %s. Explanations, examples and questions are ours, with no Institute text or exam question reproduced. Any official figure is read from its official source when needed."
CR_AR = "المستوى الثالث · إدارة المحافظ"; CR_EN = "Level III · Portfolio management"

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"إدارة ثروة فرد أو أسرة تختلف عن إدارة محفظة مؤسسة في أمر واحد حاسم: العميل إنسان له عمر وأسرة وأهداف غير مالية. فالمحفظة تُبنى للأهداف لا للمقارنة بالسوق."},
 {"type":"table","title":"ما يميز الفرد","head":["العنصر","أثره"],"rows":[
  ["رأس المال البشري","قيمة دخله المستقبلي وأثرها على قدرة تحمل الخطر"],
  ["الأفق المتعدد","أهداف قصيرة وطويلة في ملف واحد"],
  ["الضرائب","قرار بيع أو تأجيل له أثر كبير"],
  ["الملكية الخاصة","نشاط عائلي غير سائل"],
  ["الأسرة","تعليم وأبناء ووصية"]]},
 {"type":"note","t":"قاعدة: الشاب الذي دخله مستقر يملك رأس مال بشري كبير، فيستطيع تحمل خطر أعلى في محفظته المالية. والمتقاعد العكس. الخطر يُقاس على الثروة الكلية لا على المحفظة وحدها."}],
 "en":[{"type":"p","t":"Managing the wealth of a person or family differs from managing an institutional portfolio in one decisive way: the client is a human being with a lifespan, a family and non-financial goals. The portfolio is built for the goals rather than for a comparison with the market."},
 {"type":"table","title":"What is distinctive","head":["Element","Effect"],"rows":[
  ["Human capital","The value of future income and its effect on risk tolerance"],
  ["Multiple horizons","Short and long objectives in one mandate"],
  ["Taxes","A decision to sell or defer matters greatly"],
  ["Private ownership","An illiquid family business"],
  ["Family","Education, children and inheritance"]]},
 {"type":"note","t":"The rule: a young person with stable income holds large human capital and can bear more risk in the financial portfolio. A retiree is the opposite. Risk is measured on total wealth, not on the portfolio alone."}]})

S.append({"h_ar":"الأدوات","h_en":"The tools","ar":[
 {"type":"p","t":"الإطار العملي هو التخطيط بالأهداف: لكل هدف مبلغ وتاريخ وأولوية، ولكل هدف محفظة فرعية بدرجة خطر تناسب أفقه. ثم تُجمع الأهداف في تخصيص واحد متسق."},
 {"type":"table","title":"أدوات الأسرة","head":["الأداة","الوظيفة"],"rows":[
  ["محفظة لكل هدف","خطر يناسب الأفق"],
  ["التأمين","حماية الدخل والأصول"],
  ["الوصية والائتمان","تنظيم الانتقال وتخفيف الضريبة"],
  ["الوقف العائلي","استمرار الملكية والحكم"],
  ["الاستبعاد الأخلاقي","توافق مع قيم الأسرة"]]},
 {"type":"p","t":"والملكية الخاصة تُقيَّم بحذر: قيمتها الدفترية لا تساوي قيمتها السوقية، وقد تكون غير قابلة للبيع لسنوات. ولهذا تُخفَّض أو تُستبعد من السيولة المتاحة."},
 {"type":"note","t":"وسؤال متكرر: هل تُحسب الملكية الخاصة ضمن تخصيص الأسهم؟ نعم في الثروة الكلية، لكن مع خصم للسيولة وقيود على المخاطرة، وإلا بدت المحفظة أكثر تنويعًا مما هي."}],
 "en":[{"type":"p","t":"The practical framework is goals-based planning: each goal has an amount, a date and a priority, and each goal has a sub-portfolio with risk suited to its horizon. The goals are then combined into one consistent allocation."},
 {"type":"table","title":"Family tools","head":["Tool","Function"],"rows":[
  ["A portfolio per goal","Risk matched to the horizon"],
  ["Insurance","Protection of income and assets"],
  ["Will and trusts","Organising transfer and easing tax"],
  ["A family foundation","Continuity of ownership and governance"],
  ["Ethical exclusions","Alignment with family values"]]},
 {"type":"p","t":"Private ownership is valued cautiously: its book value is not its market value, and it may be unsellable for years. It is therefore discounted or excluded from available liquidity."},
 {"type":"note","t":"A recurring question: is private ownership counted within the equity allocation? Yes in total wealth, but with a liquidity discount and risk limits, otherwise the portfolio looks more diversified than it is."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"عميل يحتاج ١٬٠٠٠٬٠٠٠ بعد ١٠ سنوات لتعليم أبنائه، وعائد متوقع ٥٪ سنويًا."},
 {"type":"calc","title":"المبلغ المطلوب اليوم","lines":[
  ["المبلغ المستهدف","١٬٠٠٠٬٠٠٠"],
  ["المدة","١٠ سنوات"],
  ["معامل الخصم عند ٥٪","٠٫٦١٣٩"],
  ["القيمة الحالية = ١٬٠٠٠٬٠٠٠ × ٠٫٦١٣٩","٦١٣٬٩١٣"],
  ["المعنى","هذا ما يجب تخصيصه اليوم لهذا الهدف"]]},
 {"type":"p","t":"ولو أضاف العميل هدفًا ثانيًا: ٥٠٠٬٠٠٠ بعد ٥ سنوات، فالقيمة الحالية ٥٠٠٬٠٠٠ × ٠٫٧٨٣٥ = ٣٩١٬٧٦٣."},
 {"type":"calc","title":"مجموع الأهداف","lines":[
  ["هدف التعليم","٦١٣٬٩١٣"],
  ["هدف آخر بعد ٥ سنوات","٣٩١٬٧٦٣"],
  ["الإجمالي المطلوب اليوم","١٬٠٠٥٬٦٧٦"],
  ["من ثروة ١٬٥٠٠٬٠٠٠","يبقى ٤٩٤٬٣٢٤ للمرونة"],
  ["القرار","تخصيص الأهداف أولًا ثم بناء الباقي"]]},
 {"type":"note","t":"القراءة: الأهداف استهلكت ثلثي الثروة تقريبًا، والباقي هو المساحة الحرة للمخاطرة. من يبدأ بتخصيص الأصول قبل حساب الأهداف يبني محفظة لا تعرف ماذا تخدم."}],
 "en":[{"type":"p","t":"A client needs 1,000,000 in 10 years for children's education, with an expected return of 5% a year."},
 {"type":"calc","title":"The amount needed today","lines":[
  ["Target amount","1,000,000"],
  ["The period","10 years"],
  ["Discount factor at 5%","0.6139"],
  ["Present value = 1,000,000 x 0.6139","613,913"],
  ["Meaning","What must be set aside today for this goal"]]},
 {"type":"p","t":"If the client adds a second goal of 500,000 in 5 years, the present value is 500,000 x 0.7835 = 391,763."},
 {"type":"calc","title":"Total goals","lines":[
  ["The education goal","613,913"],
  ["The second goal in 5 years","391,763"],
  ["Total needed today","1,005,676"],
  ["Out of wealth of 1,500,000","494,324 remains as flexibility"],
  ["The decision","Fund the goals first, then build the rest"]]},
 {"type":"note","t":"The reading: the goals consume about two thirds of the wealth, and the remainder is the free space for risk. Starting with an asset allocation before computing the goals builds a portfolio that does not know what it serves."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["الخطر يُقاس على المحفظة فقط","على الثروة الكلية مع رأس المال البشري"],
  ["الملكية الخاصة سائلة","غير سائلة وتُخصم"],
  ["هدف واحد لكل الثروة","أهداف متعددة بأفق مختلف"],
  ["الضرائب تفصيل بعدي","تحدد قرار البيع"],
  ["الاستبعاد الأخلاقي رفاهية","قيد حقيقي في الملف"]]},
 {"type":"p","t":"واحفظ الترتيب: أهداف ← مبالغ وتواريخ ← محفظة لكل هدف ← تخصيص متسق ← مراجعة عند تغير الحياة لا عند تغير السوق."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Risk is measured on the portfolio only","On total wealth including human capital"],
  ["Private ownership is liquid","It is illiquid and discounted"],
  ["One goal for the whole wealth","Several goals with different horizons"],
  ["Tax is a detail afterwards","It drives the selling decision"],
  ["Ethical exclusions are a luxury","A real constraint in the mandate"]]},
 {"type":"p","t":"Learn the order: goals, then amounts and dates, then a portfolio per goal, then one consistent allocation, then review when life changes rather than when the market does."}]})

dump('cf3-06', CR_AR, CR_EN, "الثروة الخاصة والخطط العائلية", "رأس المال البشري، والتخطيط بالأهداف، والضرائب والملكية الخاصة",
 "Private wealth and family planning", "Human capital, goals-based planning, tax and private ownership",
 [{"t":"الملف","kids":["رأس مال بشري","أفق","ضرائب","أسرة"]},{"t":"الأدوات","kids":["محفظة لكل هدف","تأمين","وصية","وقف"]},{"t":"القيود","kids":["سيولة","ملكية خاصة","قيم"]}],
 [{"t":"The mandate","kids":["Human capital","Horizon","Tax","Family"]},{"t":"Tools","kids":["Portfolio per goal","Insurance","Will","Foundation"]},{"t":"Constraints","kids":["Liquidity","Private ownership","Values"]}],
 S,
 [{"q":"رأس المال البشري يعني:","opts":["قيمة الدخل المستقبلي","الأصول السائلة","الملكية الخاصة","الضرائب"],"a":0,"why":"الدخل المستقبلي."},
  {"q":"شاب بدخل مستقر يستطيع:","opts":["تحمل خطر أعلى في محفظته","خطرًا أقل","لا مخاطرة","لا استثمار"],"a":0,"why":"رأس مال بشري كبير."},
  {"q":"١٬٠٠٠٬٠٠٠ بعد ١٠ سنوات بـ ٥٪ تعني قيمة حالية:","opts":["٦١٣٬٩١٣","٧٨٣٬٥٠٠","١٬٦٢٨٬٨٩٥","٥٠٠٬٠٠٠"],"a":0,"why":"الخصم ١٠ سنوات."},
  {"q":"٥٠٠٬٠٠٠ بعد ٥ سنوات بـ ٥٪ تعني:","opts":["٣٩١٬٧٦٣","٦١٣٬٩١٣","٤٧٦٬١٩٠","٣٧٨٬٠٠٠"],"a":0,"why":"الخصم ٥ سنوات."},
  {"q":"الملكية الخاصة في التخصيص:","opts":["تُحسب بخصم سيولة","تُحسب بالقيمة السوقية","تُهمل","تُحسب نقدًا"],"a":0,"why":"غير سائلة."},
  {"q":"التخطيط بالأهداف يبدأ بـ:","opts":["تحديد الأهداف ومبالغها وتواريخها","اختيار الأسهم","قياس المعيار","تحديد الأتعاب"],"a":0,"why":"الأهداف أولًا."},
  {"q":"الاستبعاد الأخلاقي:","opts":["قيد في الملف","رفاهية","ممنوع","تفصيل شكلي"],"a":0,"why":"قيد حقيقي."},
  {"q":"المراجعة تحدث عند:","opts":["تغير الحياة والأهداف","تغير السوق اليومي","كل أسبوع","لا تحدث"],"a":0,"why":"تغير الظروف."}],
 [{"q":"Human capital means:","opts":["The value of future income","Liquid assets","Private ownership","Taxes"],"a":0,"why":"Future income."},
  {"q":"A young person with stable income can:","opts":["Bear more risk in the financial portfolio","Bear less risk","Bear no risk","Not invest"],"a":0,"why":"Large human capital."},
  {"q":"1,000,000 in 10 years at 5% has a present value of:","opts":["613,913","783,500","1,628,895","500,000"],"a":0,"why":"A ten year discount."},
  {"q":"500,000 in 5 years at 5% has a present value of:","opts":["391,763","613,913","476,190","378,000"],"a":0,"why":"A five year discount."},
  {"q":"Private ownership in the allocation:","opts":["Is counted with a liquidity discount","At market value","Is ignored","Is counted as cash"],"a":0,"why":"It is illiquid."},
  {"q":"Goals-based planning starts with:","opts":["Defining goals, amounts and dates","Choosing securities","Measuring the benchmark","Setting fees"],"a":0,"why":"Goals first."},
  {"q":"An ethical exclusion is:","opts":["A constraint in the mandate","A luxury","Prohibited","A formality"],"a":0,"why":"A real constraint."},
  {"q":"The review happens when:","opts":["Life and objectives change","The market moves daily","Every week","Never"],"a":0,"why":"A change in circumstances."}],
 SRC_AR % "الثروة الخاصة والخطط العائلية", SRC_EN % "private wealth and family planning")

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"المستثمر المؤسسي ليس شخصًا: هو صندوق معاشات أو جامعة أو شركة تأمين أو بنك. وملفه يُكتب باللوائح والالتزامات لا بالمشاعر، وهدفه تغطية التزامات محددة في تواريخ محددة."},
 {"type":"table","title":"أربعة أنواع وهمومها","head":["النوع","الهم الأساسي"],"rows":[
  ["معاشات مكافأة محددة","مطابقة الأصول للالتزامات"],
  ["معاشات اشتراك محدد","اختيارات المشاركين والتعليم"],
  ["أوقاف وجامعات","الاستدامة وقاعدة الإنفاق"],
  ["شركات تأمين","مطابقة المدة والسيولة"],
  ["بنوك","السيولة وتنظيم رأس المال"]]},
 {"type":"note","t":"قاعدة: المؤسسة التي التزاماتها طويلة تستطيع تحمل تقلب أعلى، والمؤسسة التي التزاماتها قصيرة لا تستطيع. الأفق هنا مشتق من الالتزام لا من العمر."}],
 "en":[{"type":"p","t":"An institutional investor is not a person: it is a pension fund, a university, an insurer or a bank. Its mandate is written in regulations and liabilities rather than feelings, and its objective is to cover defined obligations on defined dates."},
 {"type":"table","title":"Four types and their concerns","head":["Type","Core concern"],"rows":[
  ["Defined benefit pensions","Matching assets to liabilities"],
  ["Defined contribution pensions","Participant choices and education"],
  ["Endowments and universities","Sustainability and the spending rule"],
  ["Insurers","Duration matching and liquidity"],
  ["Banks","Liquidity and capital regulation"]]},
 {"type":"note","t":"The rule: an institution with long dated liabilities can bear higher volatility, and one with short liabilities cannot. The horizon here derives from the liability rather than from age."}]})

S.append({"h_ar":"الأدوات","h_en":"The tools","ar":[
 {"type":"p","t":"العائد المطلوب في الوقف يُبنى من ثلاثة أجزاء: نسبة الإنفاق، والتضخم، والتكاليف. ومجموعها هو الحد الأدنى للعائد الذي يحفظ القيمة الحقيقية على المدى الطويل."},
 {"type":"table","title":"حسابات تُسأل","head":["الحساب","المعادلة"],"rows":[
  ["العائد المطلوب للوقف","إنفاق + تضخم + تكاليف"],
  ["الفائض أو العجز","قيمة الأصول − القيمة الحالية للالتزامات"],
  ["نسبة التغطية","الأصول ÷ الالتزامات"],
  ["مطابقة المدة","مدة الأصول مقابل مدة الالتزامات"]]},
 {"type":"p","t":"وفي معاشات المكافأة المحددة، الخطر الحقيقي هو فجوة التمويل: أن تنقص الأصول عن القيمة الحالية للالتزامات. ولهذا يُستخدم مزيج من السندات طويلة الأجل وأدوات مطابقة."},
 {"type":"note","t":"وسؤال متكرر: هل رفع نسبة الأسهم يحل العجز؟ قد يزيد العائد المتوقع لكنه يزيد احتمال أن يتسع العجز في سنة سيئة. القرار يعتمد على قدرة الراعي على تغطية العجز."}],
 "en":[{"type":"p","t":"The required return of an endowment is built from three parts: the spending rate, inflation and costs. Their sum is the minimum return that preserves real value over the long run."},
 {"type":"table","title":"Computations examined","head":["Computation","Formula"],"rows":[
  ["Endowment required return","Spending + inflation + costs"],
  ["Surplus or deficit","Asset value less the present value of liabilities"],
  ["Funding ratio","Assets / liabilities"],
  ["Duration matching","Asset duration against liability duration"]]},
 {"type":"p","t":"In defined benefit pensions the real risk is the funding gap: assets falling short of the present value of liabilities. A mix of long bonds and matching instruments is therefore used."},
 {"type":"note","t":"A recurring question: does raising the equity weight cure a deficit? It may raise expected return but raises the chance the deficit widens in a bad year. The decision depends on the sponsor's ability to cover it."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"وقف قيمته ٥٠٠٬٠٠٠٬٠٠٠، سياسته إنفاق ٤٫٥٪، وتضخم متوقع ٢٫٥٪، وتكاليف ٠٫٥٪."},
 {"type":"calc","title":"العائد المطلوب","lines":[
  ["الإنفاق","٤٫٥٪"],
  ["التضخم","٢٫٥٪"],
  ["التكاليف","٠٫٥٪"],
  ["العائد المطلوب","٧٫٥٪"],
  ["مبلغ الإنفاق السنوي = ٤٫٥٪ × ٥٠٠٬٠٠٠٬٠٠٠","٢٢٬٥٠٠٬٠٠٠"]]},
 {"type":"p","t":"وفي معاش: أصول ٨٠٠٬٠٠٠٬٠٠٠ والقيمة الحالية للالتزامات ١٬٠٠٠٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"فجوة التمويل","lines":[
  ["الأصول","٨٠٠٬٠٠٠٬٠٠٠"],
  ["الالتزامات","١٬٠٠٠٬٠٠٠٬٠٠٠"],
  ["العجز","٢٠٠٬٠٠٠٬٠٠٠"],
  ["نسبة التغطية = ٨٠٠ ÷ ١٠٠٠","٨٠٪"],
  ["القراءة","كل ١٠٠ من الالتزام يقابلها ٨٠ من الأصول"]]},
 {"type":"note","t":"القراءة: ٧٫٥٪ عائد مطلوب للوقف و٨٠٪ تغطية للمعاش. الرقمان يحددان سياسة مختلفة تمامًا: الأول يبحث عن نمو مستدام، والثاني عن سد فجوة بلا مخاطرة إضافية."}],
 "en":[{"type":"p","t":"An endowment of 500,000,000 with a spending policy of 4.5%, expected inflation of 2.5% and costs of 0.5%."},
 {"type":"calc","title":"The required return","lines":[
  ["Spending","4.5%"],
  ["Inflation","2.5%"],
  ["Costs","0.5%"],
  ["Required return","7.5%"],
  ["Annual spending = 4.5% x 500,000,000","22,500,000"]]},
 {"type":"p","t":"And in a pension: assets of 800,000,000 against a present value of liabilities of 1,000,000,000."},
 {"type":"calc","title":"The funding gap","lines":[
  ["Assets","800,000,000"],
  ["Liabilities","1,000,000,000"],
  ["The deficit","200,000,000"],
  ["Funding ratio = 800 / 1,000","80%"],
  ["The reading","Every 100 of liability is covered by 80 of assets"]]},
 {"type":"note","t":"The reading: 7.5% required return for the endowment and 80% coverage for the pension. The two figures imply completely different policies: one seeks sustainable growth, the other must close a gap without added risk."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["الوقف يحتاج عائدًا يساوي الإنفاق","يساوي الإنفاق والتضخم والتكاليف"],
  ["نسبة التغطية ١٠٠٪ تعني فائضًا كبيرًا","تعني تغطية تامة فقط"],
  ["رفع الأسهم يحل العجز دائمًا","يزيد احتمال اتساعه"],
  ["المعاش الاشتراكي يحمل خطر الاستثمار على الراعي","على المشارك"],
  ["البنوك كالمؤسسات الأخرى","مقيدة بتنظيم سيولة ورأس مال"]]},
 {"type":"p","t":"واحفظ أن ملف المؤسسة يُشتق من التزامها: مدة الالتزام تحدد الأفق، وحجمه يحدد السيولة، وطبيعته تحدد الأدوات المسموحة."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["An endowment needs a return equal to spending","Equal to spending, inflation and costs"],
  ["A 100% funding ratio means a large surplus","It means full coverage only"],
  ["Raising equity always cures a deficit","It raises the chance it widens"],
  ["In a DC plan the sponsor bears investment risk","The participant does"],
  ["Banks are like other institutions","They are bound by liquidity and capital regulation"]]},
 {"type":"p","t":"Remember that an institution's mandate derives from its liability: the duration sets the horizon, the size sets the liquidity, and the nature sets the permitted instruments."}]})

dump('cf3-07', CR_AR, CR_EN, "المستثمر المؤسسي والصناديق", "المعاشات والأوقاف والتأمين والبنوك، والعائد المطلوب وفجوة التمويل",
 "Institutional investors and funds", "Pensions, endowments, insurers and banks; required return and the funding gap",
 [{"t":"الأنواع","kids":["معاش مكافأة","معاش اشتراك","وقف","تأمين","بنك"]},{"t":"الحسابات","kids":["عائد مطلوب","فجوة","تغطية","مدة"]},{"t":"القيود","kids":["سيولة","تنظيم","التزام"]}],
 [{"t":"Types","kids":["DB pension","DC pension","Endowment","Insurer","Bank"]},{"t":"Computations","kids":["Required return","Gap","Coverage","Duration"]},{"t":"Constraints","kids":["Liquidity","Regulation","Liability"]}],
 S,
 [{"q":"العائد المطلوب للوقف يساوي:","opts":["الإنفاق + التضخم + التكاليف","الإنفاق فقط","التضخم فقط","المعيار"],"a":0,"why":"ثلاثة أجزاء."},
  {"q":"٤٫٥ + ٢٫٥ + ٠٫٥ يساوي:","opts":["٧٫٥٪","٦٫٥٪","٥٪","٨٪"],"a":0,"why":"المجموع."},
  {"q":"٤٫٥٪ من ٥٠٠٬٠٠٠٬٠٠٠ يساوي:","opts":["٢٢٬٥٠٠٬٠٠٠","٢٥٬٠٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠","٤٥٬٠٠٠٬٠٠٠"],"a":0,"why":"نسبة الإنفاق."},
  {"q":"أصول ٨٠٠٬٠٠٠٬٠٠٠ والتزامات ١٬٠٠٠٬٠٠٠٬٠٠٠ تعني تغطية:","opts":["٨٠٪","١٢٠٪","٢٠٪","٨٪"],"a":0,"why":"٨٠٠ ÷ ١٠٠٠."},
  {"q":"في معاش الاشتراك المحدد يتحمل خطر الاستثمار:","opts":["المشارك","الراعي","البنك","الجهة الرقابية"],"a":0,"why":"المشارك."},
  {"q":"رفع وزن الأسهم لسد العجز:","opts":["يزيد احتمال اتساع العجز","يلغيه","لا أثر","ممنوع"],"a":0,"why":"خطر أعلى."},
  {"q":"مدة الالتزام تحدد:","opts":["أفق الاستثمار","الأتعاب","العملة","الجهة"],"a":0,"why":"الأفق."},
  {"q":"البنك مقيد بـ:","opts":["تنظيم السيولة ورأس المال","لا قيود","الأهداف فقط","المعيار"],"a":0,"why":"تنظيم."}],
 [{"q":"An endowment's required return equals:","opts":["Spending + inflation + costs","Spending only","Inflation only","The benchmark"],"a":0,"why":"Three parts."},
  {"q":"4.5 + 2.5 + 0.5 equals:","opts":["7.5%","6.5%","5%","8%"],"a":0,"why":"The sum."},
  {"q":"4.5% of 500,000,000 is:","opts":["22,500,000","25,000,000","20,000,000","45,000,000"],"a":0,"why":"The spending rate."},
  {"q":"Assets of 800,000,000 against liabilities of 1,000,000,000 give coverage of:","opts":["80%","120%","20%","8%"],"a":0,"why":"800 / 1,000."},
  {"q":"In a DC plan investment risk is borne by:","opts":["The participant","The sponsor","The bank","The regulator"],"a":0,"why":"The participant."},
  {"q":"Raising the equity weight to close a deficit:","opts":["Raises the chance the deficit widens","Eliminates it","Has no effect","Is prohibited"],"a":0,"why":"More risk."},
  {"q":"Liability duration sets:","opts":["The investment horizon","The fee","The currency","The regulator"],"a":0,"why":"The horizon."},
  {"q":"A bank is bound by:","opts":["Liquidity and capital regulation","No constraints","Objectives only","The benchmark"],"a":0,"why":"Regulation."}],
 SRC_AR % "المستثمر المؤسسي والصناديق", SRC_EN % "institutional investors and funds")

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الحالة المتكاملة تختبر ما لا تختبره الأسئلة المنفصلة: هل تستطيع أن تنتقل من حقائق العميل إلى توصية مكتوبة يمكن الدفاع عنها؟ والمسار واحد دائمًا: حقائق، قيود، تخصيص، تنفيذ، متابعة."},
 {"type":"table","title":"خمس خطوات","head":["الخطوة","المخرج"],"rows":[
  ["الحقائق","أهداف وقيود وأفق وسيولة وضرائب"],
  ["التشخيص","ما المشكلة فعلًا؟ عائد أم خطر أم سيولة"],
  ["التوصية","تخصيص وأدوات بحدود واضحة"],
  ["التنفيذ","تكلفة وتوقيت ومسار"],
  ["المتابعة","معايير مراجعة وإعادة توازن"]]},
 {"type":"note","t":"قاعدة: التوصية التي لا تذكر ما قد يجعلها خاطئة ليست توصية مهنية. كل توصية تحمل شرط إبطالها."}],
 "en":[{"type":"p","t":"An integrated case tests what separate questions cannot: can you move from the client's facts to a written recommendation you can defend? The path is always the same: facts, constraints, allocation, implementation, monitoring."},
 {"type":"table","title":"Five steps","head":["Step","Output"],"rows":[
  ["The facts","Objectives, constraints, horizon, liquidity, tax"],
  ["The diagnosis","What is the real problem: return, risk or liquidity"],
  ["The recommendation","An allocation and instruments with explicit limits"],
  ["Implementation","Cost, timing and route"],
  ["Monitoring","Review criteria and rebalancing"]]},
 {"type":"note","t":"The rule: a recommendation that does not state what would make it wrong is not a professional recommendation. Every one carries its invalidation condition."}]})

S.append({"h_ar":"الأدوات","h_en":"The tools","ar":[
 {"type":"p","t":"في الحالة المتكاملة تُطلب منك أرقام قليلة وترتيب واضح. وأكثر ما يُفقد فيه الدرجات هو القفز إلى التخصيص قبل تشخيص المشكلة."},
 {"type":"table","title":"أين تُفقد الدرجات","head":["الخطأ","الأثر"],"rows":[
  ["تخصيص قبل الأهداف","محفظة لا تخدم العميل"],
  ["تجاهل السيولة","بيع اضطراري في وقت سيئ"],
  ["توصية بلا شرط إبطال","توصية غير قابلة للدفاع"],
  ["إهمال التكلفة","عائد صافٍ مبالغ فيه"],
  ["متابعة بلا معيار","لا يعرف أحد هل نجحت"]]},
 {"type":"p","t":"والتشخيص هو أصعب خطوة: عميل يقول «أريد عائدًا أعلى» وقد تكون مشكلته أنه لا يحتمل الخطر الذي يطلبه، أو أن سيولته غير كافية. الحل حينها ليس زيادة الأسهم."},
 {"type":"note","t":"وسؤال متكرر: هل تُقبل توصية بمخالفة السياسة لتحقيق هدف العميل؟ لا، بل يُعاد التفاوض على السياسة أولًا، لأن مخالفتها بصمت تُلغي قيمتها كلها."}],
 "en":[{"type":"p","t":"An integrated case asks for few numbers and a clear order. What loses most marks is jumping to an allocation before diagnosing the problem."},
 {"type":"table","title":"Where marks are lost","head":["Error","Effect"],"rows":[
  ["An allocation before the objectives","A portfolio that does not serve the client"],
  ["Ignoring liquidity","A forced sale at a bad time"],
  ["A recommendation with no invalidation condition","A recommendation that cannot be defended"],
  ["Ignoring cost","An overstated net return"],
  ["Monitoring with no criterion","Nobody knows whether it worked"]]},
 {"type":"p","t":"Diagnosis is the hardest step: a client asks for a higher return when the real problem is that they cannot bear the risk it requires, or that their liquidity is insufficient. The answer then is not more equity."},
 {"type":"note","t":"A recurring question: is a recommendation that breaches the policy acceptable to meet the client's objective? No; the policy is renegotiated first, because breaching it quietly destroys its whole value."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"عميل ٥٨ سنة، ثروة ٤٬٠٠٠٬٠٠٠، يحتاج ٢٠٠٬٠٠٠ سنويًا للإنفاق من السنة القادمة، ويطلب «عائدًا ١٢٪». وهدفه الثانوي الحفاظ على رأس المال الحقيقي."},
 {"type":"calc","title":"تشخيص الطلب","lines":[
  ["الإنفاق السنوي المطلوب","٢٠٠٬٠٠٠"],
  ["نسبته إلى الثروة = ٢٠٠ ÷ ٤٬٠٠٠","٥٪"],
  ["التضخم المفترض","٢٫٥٪"],
  ["العائد المطلوب الحقيقي","٧٫٥٪ قبل التكاليف"],
  ["طلب العميل ١٢٪","أعلى من الحاجة ومعه خطر أعلى"]]},
 {"type":"p","t":"فالتشخيص: العميل لا يحتاج ١٢٪، بل يحتاج ٧٫٥٪ بثبات. وطلب الـ١٢٪ يزيد احتمال أن يبيع في قاع السوق عند أول انخفاض حاد."},
 {"type":"calc","title":"التوصية","lines":[
  ["احتياطي سيولة ٣ سنوات = ٢٠٠٬٠٠٠ × ٣","٦٠٠٬٠٠٠ نقد وأجل قصير"],
  ["المتبقي ٣٬٤٠٠٬٠٠٠","محفظة نمو متوازن"],
  ["العائد المستهدف","٧٫٥٪ إلى ٨٪"],
  ["شرط الإبطال","إن تجاوز الإنفاق ٦٪ من الثروة يُعاد التخطيط"],
  ["المتابعة","مراجعة سنوية وحدود إعادة توازن"]]},
 {"type":"note","t":"القراءة: ٦٠٠٬٠٠٠ احتياطي سيولة يحمي من البيع الاضطراري، و٧٫٥٪ كافية. التوصية لم تُلبِّ طلب العميل حرفيًا لكنها لبت حاجته، وهذا هو عمل المستشار."}],
 "en":[{"type":"p","t":"A 58 year old client with wealth of 4,000,000 needs 200,000 a year of spending from next year and asks for a \"12% return\". The secondary objective is preserving real capital."},
 {"type":"calc","title":"Diagnosing the request","lines":[
  ["Required annual spending","200,000"],
  ["As a share of wealth = 200 / 4,000","5%"],
  ["Assumed inflation","2.5%"],
  ["Required real return","7.5% before costs"],
  ["The client's 12% request","Above the need, with more risk"]]},
 {"type":"p","t":"The diagnosis: the client does not need 12%, but 7.5% delivered steadily. Asking for 12% raises the chance of selling at the bottom in the first sharp fall."},
 {"type":"calc","title":"The recommendation","lines":[
  ["A liquidity reserve of three years = 200,000 x 3","600,000 in cash and short maturities"],
  ["The remaining 3,400,000","A balanced growth portfolio"],
  ["Target return","7.5% to 8%"],
  ["The invalidation condition","If spending exceeds 6% of wealth, the plan is redone"],
  ["Monitoring","An annual review and rebalancing bands"]]},
 {"type":"note","t":"The reading: a 600,000 liquidity reserve protects against forced selling, and 7.5% is sufficient. The recommendation did not meet the client's literal request but met the need, and that is the adviser's work."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["تنفيذ الطلب حرفيًا","تشخيص الحاجة أولًا"],
  ["توصية بلا شرط إبطال","كل توصية تحمل شرطها"],
  ["إغفال احتياطي السيولة","السيولة تحمي من البيع الاضطراري"],
  ["مخالفة السياسة بصمت","إعادة التفاوض عليها"],
  ["متابعة بلا معيار","معيار مراجعة مكتوب"]]},
 {"type":"p","t":"واحفظ أن الحالة المتكاملة تُقاس بالترتيب والاتساق: هل الأرقام تخدم الأهداف؟ هل التوصية تخدم التشخيص؟ هل المتابعة تخدم التوصية؟ أي انقطاع في السلسلة يُفقد الدرجة."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Executing the request literally","Diagnose the need first"],
  ["A recommendation with no invalidation condition","Every one carries its condition"],
  ["Omitting a liquidity reserve","Liquidity protects against forced selling"],
  ["Breaching the policy quietly","Renegotiate it"],
  ["Monitoring with no criterion","A written review criterion"]]},
 {"type":"p","t":"Remember that an integrated case is judged on order and consistency: do the numbers serve the objectives, does the recommendation serve the diagnosis, and does the monitoring serve the recommendation? A break anywhere in the chain loses marks."}]})

dump('cf3-08', CR_AR, CR_EN, "حالات متكاملة: من التحليل إلى التوصية", "التشخيص، والتوصية القابلة للدفاع، وشرط الإبطال",
 "Integrated cases: from analysis to recommendation", "Diagnosis, a defensible recommendation, and the invalidation condition",
 [{"t":"الخطوات","kids":["حقائق","تشخيص","توصية","تنفيذ","متابعة"]},{"t":"التشخيص","kids":["عائد","خطر","سيولة"]},{"t":"الدفاع","kids":["أرقام","شرط إبطال","معيار"]}],
 [{"t":"Steps","kids":["Facts","Diagnosis","Recommendation","Implementation","Monitoring"]},{"t":"Diagnosis","kids":["Return","Risk","Liquidity"]},{"t":"Defence","kids":["Numbers","Invalidation","Criterion"]}],
 S,
 [{"q":"أول خطوة في الحالة المتكاملة:","opts":["الحقائق والقيود","التخصيص","التنفيذ","المتابعة"],"a":0,"why":"الحقائق أولًا."},
  {"q":"٢٠٠٬٠٠٠ إنفاق من ثروة ٤٬٠٠٠٬٠٠٠ يعني:","opts":["٥٪","٢٪","١٠٪","٧٫٥٪"],"a":0,"why":"٢٠٠ ÷ ٤٠٠٠."},
  {"q":"العائد المطلوب مع تضخم ٢٫٥٪ وإنفاق ٥٪:","opts":["٧٫٥٪","٥٪","٢٫٥٪","١٢٪"],"a":0,"why":"المجموع."},
  {"q":"احتياطي ٣ سنوات إنفاق ٢٠٠٬٠٠٠ يساوي:","opts":["٦٠٠٬٠٠٠","٢٠٠٬٠٠٠","٣٠٠٬٠٠٠","٩٠٠٬٠٠٠"],"a":0,"why":"٣ × ٢٠٠ ألف."},
  {"q":"طلب العميل ١٢٪ مع حاجة ٧٫٥٪ يعني:","opts":["خطرًا أعلى من الحاجة","حاجة أعلى","لا فرق","سيولة أعلى"],"a":0,"why":"تشخيص."},
  {"q":"التوصية بلا شرط إبطال:","opts":["غير قابلة للدفاع","مقبولة","مطلوبة","أفضل"],"a":0,"why":"يجب بيان ما يبطلها."},
  {"q":"مخالفة السياسة بصمت:","opts":["تُلغي قيمة السياسة","مقبولة","واجبة","لا أثر"],"a":0,"why":"إعادة التفاوض أولًا."},
  {"q":"المتابعة تحتاج:","opts":["معيارًا مكتوبًا","لا معيار","رأيًا شخصيًا","توقيتًا عشوائيًا"],"a":0,"why":"معيار مراجعة."}],
 [{"q":"The first step in an integrated case is:","opts":["The facts and constraints","The allocation","Implementation","Monitoring"],"a":0,"why":"Facts first."},
  {"q":"Spending of 200,000 from wealth of 4,000,000 is:","opts":["5%","2%","10%","7.5%"],"a":0,"why":"200 / 4,000."},
  {"q":"The required return with 2.5% inflation and 5% spending is:","opts":["7.5%","5%","2.5%","12%"],"a":0,"why":"The sum."},
  {"q":"A three year reserve on spending of 200,000 is:","opts":["600,000","200,000","300,000","900,000"],"a":0,"why":"3 x 200 thousand."},
  {"q":"A client request for 12% against a need of 7.5% means:","opts":["More risk than the need requires","A greater need","No difference","More liquidity"],"a":0,"why":"The diagnosis."},
  {"q":"A recommendation with no invalidation condition is:","opts":["Not defensible","Acceptable","Required","Better"],"a":0,"why":"State what would break it."},
  {"q":"Breaching the policy quietly:","opts":["Destroys the policy's value","Is acceptable","Is required","Has no effect"],"a":0,"why":"Renegotiate first."},
  {"q":"Monitoring requires:","opts":["A written criterion","No criterion","A personal view","Arbitrary timing"],"a":0,"why":"A review criterion."}],
 SRC_AR % "حالات متكاملة: من التحليل إلى التوصية", SRC_EN % "integrated cases: from analysis to recommendation")
