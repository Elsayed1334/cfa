# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"قيمة المعرضة للخطر (VaR) تجيب على سؤال واحد: ما أكبر خسارة يمكن أن تحدث في فترة محددة وبثقة محددة؟ فـ«VaR يومي ٩٥٪ يساوي ٢٠٠ ألف» يعني أن الخسارة تتجاوز هذا الرقم في يوم من كل عشرين يومًا تقريبًا."},
  {"type":"p","t":"وهي مقياس ناقص بطبيعته: لا تقول شيئًا عن حجم الخسارة بعد تجاوز الحد، ولا تفترض أن التوزيع طبيعي دائمًا. ولهذا تُستخدم مع مقاييس مكمّلة — الخسارة المتوقعة بعد الحد، والسيناريوهات، والحساسيات — لا بدلًا منها."},
  {"type":"table","title":"الحدود والاستخدام","head":["الوجه","الملاحظة"],"rows":[
   ["ما تقيسه","حد خسارة عند ثقة وفترة"],
   ["ما لا تقيسه","حجم الخسارة بعد الحد"],
   ["افتراضها","توزيع وسلوك تاريخي أو محاكاة"],
   ["صلاحيتها","تضعف في الأزمات حيث ترتفع الارتباطات"],
   ["استخدامها","حدود المخاطرة وتوزيع رأس المال والتقرير"]]},
  {"type":"note","t":"قاعدة: VaR ليست تنبؤًا بالخسارة القصوى، بل حدًا إحصائيًا. من يعتقد أنها تعطي أسوأ حالة ممكنة يبني حدودًا تنكسر في أول أزمة."}],
 "en":[
  {"type":"p","t":"Value at risk answers one question: what is the largest loss that can occur over a set period at a set confidence? A daily 95% VaR of 200,000 means the loss exceeds that figure about one day in twenty."},
  {"type":"p","t":"It is a partial measure by nature: it says nothing about the size of a loss beyond the threshold, and it does not assume the distribution is always normal. It is therefore used with complementary measures, the expected shortfall beyond the threshold, scenarios and sensitivities, rather than alone."},
  {"type":"table","title":"Limits and use","head":["Face","Note"],"rows":[
   ["What it measures","A loss threshold at a confidence and horizon"],
   ["What it does not","The size of the loss beyond it"],
   ["Its assumption","A distribution and historical behaviour or a simulation"],
   ["Its validity","Weaker in crises, where correlations rise"],
   ["Its use","Risk limits, capital allocation and reporting"]]},
  {"type":"note","t":"The rule: VaR is not a forecast of the worst loss but a statistical threshold. Treating it as the worst case builds limits that break in the first crisis."}]})

S.append({
 "h_ar":"الطرق الثلاث","h_en":"The three methods",
 "ar":[
  {"type":"table","title":"المقارنة","head":["الطريقة","كيف تعمل","القوة","الضعف"],"rows":[
   ["بارامترية","انحراف × معامل الثقة × قيمة المحفظة","سريعة وبسيطة","تفترض توزيعًا طبيعيًا وخطية"],
   ["محاكاة تاريخية","إعادة توزيع عوائد فعلية على المحفظة اليوم","لا تفترض توزيعًا","تعتمد على تاريخ قد لا يتكرر"],
   ["مونت كارلو","توليد آلاف المسارات من توزيع مفترض","مرنة للأدوات المعقدة","مكلفة وحساسة لافتراض التوزيع"]]},
  {"type":"calc","title":"المعادلة البارامترية","lines":[
   ["VaR = القيمة × الانحراف × معامل الثقة","—"],
   ["٩٥٪ ← ١٫٦٤٥ و٩٩٪ ← ٢٫٣٢٦","للتوزيع الطبيعي"],
   ["تحويل الأفق: انحراف يومي = سنوي ÷ √٢٥٢","—"],
   ["VaR يومي من سنوي = VaR سنوي ÷ √٢٥٢","بافتراض الاستقلال"]]},
  {"type":"p","t":"والاختيار بين الطرق يعتمد على الأدوات: محفظة أسهم وسندات بسيطة تكفيها البارامترية، ومحفظة خيارات تحتاج محاكاة لأن العائد غير خطي. والمحاكاة التاريخية تعطي صورة صادقة عن «ما حدث فعلًا» لكنها لا تعطي ما لم يحدث بعد."},
  {"type":"note","t":"تحذير عملي: الطريقة البارامترية تُقلل المخاطرة في الأدوات ذات الخيارات لأن العلاقة غير خطية. ومن يقيس محفظة خيارات بالبارامترية يقيس شيئًا آخر غير مخاطرته."}],
 "en":[
  {"type":"table","title":"The comparison","head":["Method","How it works","Strength","Weakness"],"rows":[
   ["Parametric","Volatility x the confidence factor x portfolio value","Fast and simple","Assumes a normal distribution and linearity"],
   ["Historical simulation","Re-applies actual past returns to today's portfolio","Assumes no distribution","Rests on a history that may not repeat"],
   ["Monte Carlo","Generates thousands of paths from an assumed distribution","Flexible for complex instruments","Costly and sensitive to the distribution assumed"]]},
  {"type":"calc","title":"The parametric equation","lines":[
   ["VaR = value x volatility x the confidence factor","-"],
   ["95% gives 1.645 and 99% gives 2.326","for a normal distribution"],
   ["Horizon scaling: daily volatility = annual / the root of 252","-"],
   ["Daily VaR from annual = annual VaR / the root of 252","assuming independence"]]},
  {"type":"p","t":"Choosing between them depends on the instruments: a simple equity and bond portfolio is served by the parametric method, and an option book needs simulation because its payoff is not linear. Historical simulation gives an honest picture of what actually happened but says nothing about what has not yet happened."},
  {"type":"note","t":"A practical warning: the parametric method understates risk in options because the relation is not linear. Measuring an option book parametrically measures something other than its risk."}]})

S.append({
 "h_ar":"المقاييس المكمّلة","h_en":"Complementary measures",
 "ar":[
  {"type":"calc","title":"الخسارة المتوقعة بعد الحد","lines":[
   ["الخسارة المتوقعة (ES) = متوسط الخسائر التي تتجاوز VaR","—"],
   ["تُعرف أيضًا بالخسارة المشروطة","CVaR"],
   ["ميزتها: متماسكة ولا تتجاهل ذيل التوزيع","—"],
   ["تُستخدم في التنظيم الرأسمالي الحديث","—"]]},
  {"type":"table","title":"مقاييس أخرى","head":["المقياس","ما يعطيه"],"rows":[
   ["الحساسية","تغيّر القيمة لتغيّر عامل واحد (مدة، دلتا، بيتا)"],
   ["السيناريو","خسارة في حدث محدد (هبوط ١٠٪ في يوم)"],
   ["الاختبارات القصوى","سيناريوهات تاريخية أو مفترضة قاسية"],
   ["VaR الحدّي","أثر زيادة صغيرة في مركز على VaR الكلي"],
   ["VaR المركّب","مساهمة كل مركز في VaR الكلي"]]},
  {"type":"p","t":"والفرق بين الحساسية والسيناريو مهم: الحساسية خطية وتصلح للتغيرات الصغيرة، والسيناريو يعطي صورة عن صدمة كبيرة قد تكون غير خطية. ومن يستخدم الحساسية وحدها يفترض أن العلاقة تبقى خطية في الأزمة، وهي لا تبقى."},
  {"type":"note","t":"قاعدة الاستخدام: VaR للتقرير والحدود اليومية، والسيناريو والاختبارات القصوى للقرار في الأزمات، والخسارة المتوقعة بعد الحد لمقارنة استراتيجيات تختلف في شكل الذيل."}],
 "en":[
  {"type":"calc","title":"The expected shortfall","lines":[
   ["ES = the average of the losses beyond VaR","-"],
   ["Also called conditional VaR","CVaR"],
   ["Its advantage: coherent, and it does not ignore the tail","-"],
   ["It is used in modern capital regulation","-"]]},
  {"type":"table","title":"Other measures","head":["Measure","What it gives"],"rows":[
   ["Sensitivity","The change in value for a change in one factor, duration, delta, beta"],
   ["Scenario","The loss in a specific event, a 10% fall in a day"],
   ["Stress tests","Severe historical or hypothetical scenarios"],
   ["Marginal VaR","The effect of a small addition to a position on total VaR"],
   ["Component VaR","Each position's contribution to total VaR"]]},
  {"type":"p","t":"The difference between sensitivity and scenario matters: sensitivity is linear and suits small changes, while a scenario shows a large shock that may be non-linear. Using sensitivity alone assumes the relation stays linear in a crisis, and it does not."},
  {"type":"note","t":"A use rule: VaR for reporting and daily limits, scenarios and stress tests for crisis decisions, and expected shortfall for comparing strategies whose tails differ."}]})

S.append({
 "h_ar":"القيود وتوزيع رأس المال","h_en":"Constraints and capital",
 "ar":[
  {"type":"table","title":"القيود","head":["القيد","المعنى"],"rows":[
   ["ميزانية المخاطرة","توزيع حد VaR على الوحدات أو المديرين"],
   ["حد المركز","أقصى وزن في ورقة أو قطاع"],
   ["حد السيناريو","أقصى خسارة في سيناريو محدد"],
   ["وقف الخسارة","إغلاق المركز عند خسارة محددة"],
   ["حد السيولة","أقصى مركز يمكن تصفيته في فترة معقولة"]]},
  {"type":"p","t":"وتوزيع رأس المال يعتمد على المقاييس نفسها: وحدة تُستهلك ميزانيتها من المخاطرة تُخفَّض، ووحدة تعطي عائدًا أعلى لكل وحدة مخاطرة تُزاد. وهذا يجعل المخاطرة موردًا يُدار كرأس المال، لا شيئًا يُقاس للتقرير فقط."},
  {"type":"table","title":"من يستخدم ماذا","head":["الجهة","المقياس الغالب"],"rows":[
   ["البنوك","رأس مال تنظيمي وVaR والخسارة المتوقعة بعد الحد"],
   ["مديرو الأصول","تتبع الخطأ وتحليل العوامل وميزانية المخاطرة"],
   ["صناديق التقاعد","الملاءة ومطابقة الالتزامات والسيناريوهات"],
   ["شركات التأمين","رأس المال الاقتصادي وسيناريوهات الكوارث"]]},
  {"type":"note","t":"تحذير: القيود التي تُبنى على VaR وحده تُخترق في الأزمات لأن الارتباطات ترتفع والتوزيع يتغير. القيد الجيد يجمع حدًا إحصائيًا مع حد سيناريو وحد سيولة."}],
 "en":[
  {"type":"table","title":"The constraints","head":["Constraint","Meaning"],"rows":[
   ["A risk budget","Allocating a VaR limit across units or managers"],
   ["A position limit","The maximum weight in a security or sector"],
   ["A scenario limit","The maximum loss in a set scenario"],
   ["A stop-loss","Closing a position at a set loss"],
   ["A liquidity limit","The largest position that can be cleared in a reasonable time"]]},
  {"type":"p","t":"Capital allocation rests on the same measures: a unit that consumes its risk budget is cut, and one that delivers more return per unit of risk is expanded. That turns risk into a managed resource like capital rather than something measured for a report."},
  {"type":"table","title":"Who uses what","head":["Institution","The main measure"],"rows":[
   ["Banks","Regulatory capital, VaR and expected shortfall"],
   ["Asset managers","Tracking error, factor analysis and risk budgeting"],
   ["Pension funds","Solvency, liability matching and scenarios"],
   ["Insurers","Economic capital and catastrophe scenarios"]]},
  {"type":"note","t":"A caution: limits built on VaR alone get breached in crises, because correlations rise and the distribution shifts. A sound limit combines a statistical threshold with a scenario limit and a liquidity limit."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"محفظة قيمتها ١٠ ملايين، انحرافها السنوي ١٥٪، وتوزيعها الطبيعي مفترض. نريد VaR يوميًا وسنويًا عند ٩٥٪ و٩٩٪، ثم الخسارة المتوقعة بعد الحد."},
  {"type":"calc","title":"الطريقة البارامترية","lines":[
   ["VaR سنوي ٩٥٪ = ١٠ ملايين × ١٫٦٤٥ × ٠٫١٥","٢٬٤٦٧٬٥٠٠"],
   ["VaR سنوي ٩٩٪ = ١٠ ملايين × ٢٫٣٢٦ × ٠٫١٥","٣٬٤٨٩٬٠٠٠"],
   ["انحراف يومي = ١٥٪ ÷ √٢٥٢","٠٫٩٤٥٪"],
   ["VaR يومي ٩٥٪ = ١٠ ملايين × ١٫٦٤٥ × ٠٫٠٠٩٤٥","١٥٥٬٤٠٠"]]},
  {"type":"calc","title":"الخسارة المتوقعة بعد الحد","lines":[
   ["للتوزيع الطبيعي عند ٩٥٪: ES ≈ ٢٫٠٦ × الانحراف","—"],
   ["ES يومي = ١٠ ملايين × ٢٫٠٦ × ٠٫٠٠٩٤٥","١٩٤٬٧٠٠"],
   ["الفرق عن VaR = ١٩٤٬٧٠٠ − ١٥٥٬٤٠٠","٣٩٬٣٠٠ في المتوسط بعد تجاوز الحد"]]},
  {"type":"calc","title":"مقارنة الطرق","lines":[
   ["محاكاة تاريخية: خامس أسوأ يوم من ٢٥٠ يومًا","١٨٠٬٠٠٠"],
   ["مونت كارلو بنفس الانحراف والتوزيع","≈ ١٥٥٬٠٠٠"],
   ["الفرق بين التاريخي والبارامتري","ذيل أعلى من الطبيعي"]]},
  {"type":"note","t":"لاحظ الفرق بين الطريقتين: المحاكاة التاريخية أعطت ١٨٠٬٠٠٠ مقابل ١٥٥٬٤٠٠ بارامتريًا، لأن التاريخ يحتوي أيامًا أسوأ من الطبيعي. وهذا ليس خطأً في أي منهما بل اختلاف في الافتراض: أحدهما يقيس ما حدث والآخر يقيس ما يفترضه النموذج."}],
 "en":[
  {"type":"p","t":"A portfolio worth 10 million with 15% annual volatility and an assumed normal distribution. We want daily and annual VaR at 95% and 99%, then the expected shortfall."},
  {"type":"calc","title":"The parametric method","lines":[
   ["Annual 95% VaR, 10 million x 1.645 x 0.15","2,467,500"],
   ["Annual 99% VaR, 10 million x 2.326 x 0.15","3,489,000"],
   ["Daily volatility, 15% / the root of 252","0.945%"],
   ["Daily 95% VaR, 10 million x 1.645 x 0.00945","155,400"]]},
  {"type":"calc","title":"The expected shortfall","lines":[
   ["For a normal distribution at 95%, ES is about 2.06 x volatility","-"],
   ["Daily ES, 10 million x 2.06 x 0.00945","194,700"],
   ["The gap to VaR, 194,700 - 155,400","39,300 on average beyond the threshold"]]},
  {"type":"calc","title":"Comparing the methods","lines":[
   ["Historical simulation: the fifth worst day in 250","180,000"],
   ["Monte Carlo at the same volatility and distribution","about 155,000"],
   ["The gap between historical and parametric","a tail fatter than normal"]]},
  {"type":"note","t":"Note the gap between the methods: historical simulation gives 180,000 against 155,400 parametrically, because history holds days worse than normal. Neither is wrong; they differ in assumption, one measuring what happened and the other what the model assumes."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["VaR = حد خسارة عند ثقة وأفق، لا أسوأ حالة.","البارامترية = القيمة × الانحراف × معامل الثقة.","٩٥٪ ← ١٫٦٤٥ و٩٩٪ ← ٢٫٣٢٦.","التحويل بين الآفاق بجذر الزمن.","المحاكاة التاريخية لا تفترض توزيعًا، لكنها تعتمد على تاريخ قد لا يتكرر.","مونت كارلو مرنة للأدوات غير الخطية ومكلفة وحساسة للتوزيع.","الخسارة المتوقعة بعد الحد (ES) تقيس الذيل وتُفضَّل للمقارنة.","الحساسية خطية والسيناريو يعطي صدمة قد تكون غير خطية.","VaR الحدّي والمركّب لتوزيع المخاطرة على المراكز.","القيود: ميزانية مخاطرة، حد مركز، حد سيناريو، وقف خسارة، حد سيولة.","البنوك تستخدم رأس مال تنظيمي وES، والمديرون تتبع الخطأ.","الارتباطات ترتفع في الأزمات فتضعف حدود VaR."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["VaR سنوي ٩٥٪","٢٬٤٦٧٬٥٠٠"],
   ["VaR سنوي ٩٩٪","٣٬٤٨٩٬٠٠٠"],
   ["VaR يومي ٩٥٪","١٥٥٬٤٠٠"],
   ["ES يومي","١٩٤٬٧٠٠"],
   ["محاكاة تاريخية","١٨٠٬٠٠٠"],
   ["الفارق عن البارامتري","٢٤٬٦٠٠"]]}],
 "en":[
  {"type":"ul","items":["VaR is a threshold at a confidence and horizon, not the worst case.","Parametric VaR = value x volatility x the confidence factor.","95% gives 1.645 and 99% gives 2.326.","Horizons scale with the root of time.","Historical simulation assumes no distribution but rests on a history that may not repeat.","Monte Carlo suits non-linear instruments and is costly and distribution-sensitive.","Expected shortfall measures the tail and is preferred for comparison.","Sensitivity is linear and a scenario gives a shock that may not be.","Marginal and component VaR allocate risk to positions.","Constraints: a risk budget, position limit, scenario limit, stop-loss, liquidity limit.","Banks use regulatory capital and ES, managers use tracking error.","Correlations rise in crises and weaken VaR limits."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Annual 95% VaR","2,467,500"],
   ["Annual 99% VaR","3,489,000"],
   ["Daily 95% VaR","155,400"],
   ["Daily ES","194,700"],
   ["Historical simulation","180,000"],
   ["The gap to the parametric figure","24,600"]]}]})

AR = {
 "title":"قياس وإدارة مخاطر السوق",
 "sub":"المستوى الثاني · بناء المحفظة — قيمة المعرضة للخطر وطرقها الثلاث، والخسارة المتوقعة بعد الحد والسيناريوهات، والقيود وتوزيع رأس المال، بمثال رقمي كامل.",
 "tree":[
  {"t":"VaR","kids":["التعريف","الثقة","الأفق","الحدود"]},
  {"t":"الطرق","kids":["بارامترية","محاكاة تاريخية","مونت كارلو","المقارنة"]},
  {"t":"المكمّلات","kids":["ES","الحساسية","السيناريو","الاختبارات القصوى"]},
  {"t":"الإدارة","kids":["ميزانية المخاطرة","حدود المراكز","وقف الخسارة","رأس المال"]}],
 "mcq":[
  {"q":"VaR تعني:","opts":["أكبر خسارة عند ثقة وأفق محددين","أسوأ خسارة ممكنة","الخسارة المتوسطة","العائد المتوقع"],"a":0,"why":"حد إحصائي لا أسوأ حالة."},
  {"q":"VaR بارامتري =","opts":["القيمة × الانحراف × معامل الثقة","القيمة ÷ الانحراف","الانحراف ÷ القيمة","العائد × المخاطرة"],"a":0,"why":"الصيغة."},
  {"q":"معامل ٩٥٪ للتوزيع الطبيعي:","opts":["١٫٦٤٥","٢٫٣٢٦","١","٣"],"a":0,"why":"القيمة القياسية."},
  {"q":"محفظة ١٠ ملايين وانحراف ١٥٪. VaR سنوي ٩٥٪:","opts":["٢٬٤٦٧٬٥٠٠","٣٬٤٨٩٬٠٠٠","١٬٥٠٠٬٠٠٠","٧٥٠٬٠٠٠"],"a":0,"why":"١٠×١٫٦٤٥×٠٫١٥."},
  {"q":"التحويل من سنوي إلى يومي:","opts":["القسمة على √٢٥٢","الضرب في ٢٥٢","القسمة على ١٢","لا تحويل"],"a":0,"why":"جذر الزمن."},
  {"q":"المحاكاة التاريخية:","opts":["لا تفترض توزيعًا","تفترض الطبيعي","لا تحتاج بيانات","أبطأ دائمًا"],"a":0,"why":"تعيد استخدام العوائد الفعلية."},
  {"q":"مونت كارلو مناسبة لـ:","opts":["الأدوات غير الخطية","السندات فقط","لا شيء","الأسهم فقط"],"a":0,"why":"الخيارات تحتاج محاكاة."},
  {"q":"الخسارة المتوقعة بعد الحد:","opts":["متوسط الخسائر بعد تجاوز VaR","أسوأ خسارة","VaR ÷ ٢","العائد الزائد"],"a":0,"why":"تقيس الذيل."},
  {"q":"الحساسية مقابل السيناريو:","opts":["الأولى خطية والثاني صدمة قد تكون غير خطية","متساويان","السيناريو خطي","لا فرق"],"a":0,"why":"فرق جوهري."},
  {"q":"VaR المركّب يعطي:","opts":["مساهمة كل مركز في VaR","أثر مركز جديد فقط","مخاطرة السوق","العائد"],"a":0,"why":"توزيع المخاطرة."},
  {"q":"حد السيناريو يقيس:","opts":["أقصى خسارة في سيناريو محدد","مخاطرة يومية","العائد","السيولة"],"a":0,"why":"قيد نوعي."},
  {"q":"حدود VaR وحدها:","opts":["تُخترق في الأزمات لارتفاع الارتباطات","لا تُخترق","تكفي دائمًا","تلغي المخاطرة"],"a":0,"why":"التوزيع يتغير."}]}

EN = {
 "title":"Measuring and managing market risk",
 "sub":"Level II · Portfolio construction — value at risk and its three methods, expected shortfall and scenarios, the constraints and capital allocation, with a full worked example.",
 "tree":[
  {"t":"VaR","kids":["The definition","Confidence","The horizon","Its limits"]},
  {"t":"Methods","kids":["Parametric","Historical simulation","Monte Carlo","Comparison"]},
  {"t":"Complements","kids":["ES","Sensitivity","Scenario","Stress tests"]},
  {"t":"Management","kids":["A risk budget","Position limits","Stop-loss","Capital"]}],
 "mcq":[
  {"q":"VaR means:","opts":["The largest loss at a set confidence and horizon","The worst possible loss","The average loss","The expected return"],"a":0,"why":"A statistical threshold, not the worst case."},
  {"q":"Parametric VaR equals:","opts":["Value x volatility x the confidence factor","Value / volatility","Volatility / value","Return x risk"],"a":0,"why":"The formula."},
  {"q":"The 95% factor for a normal distribution:","opts":["1.645","2.326","1","3"],"a":0,"why":"The standard value."},
  {"q":"A 10 million portfolio with 15% volatility. Annual 95% VaR:","opts":["2,467,500","3,489,000","1,500,000","750,000"],"a":0,"why":"10 x 1.645 x 0.15."},
  {"q":"Converting annual to daily:","opts":["Divide by the root of 252","Multiply by 252","Divide by 12","No conversion"],"a":0,"why":"The root of time."},
  {"q":"Historical simulation:","opts":["Assumes no distribution","Assumes normal","Needs no data","Is always slower"],"a":0,"why":"It reuses actual returns."},
  {"q":"Monte Carlo suits:","opts":["Non-linear instruments","Bonds only","Nothing","Equities only"],"a":0,"why":"Options need simulation."},
  {"q":"Expected shortfall is:","opts":["The average loss beyond VaR","The worst loss","VaR / 2","Excess return"],"a":0,"why":"It measures the tail."},
  {"q":"Sensitivity against a scenario:","opts":["The first is linear and the second may not be","They are equal","A scenario is linear","No difference"],"a":0,"why":"An essential difference."},
  {"q":"Component VaR gives:","opts":["Each position's contribution to VaR","Only a new position's effect","Market risk","Return"],"a":0,"why":"Allocating risk."},
  {"q":"A scenario limit measures:","opts":["The maximum loss in a set scenario","Daily risk","Return","Liquidity"],"a":0,"why":"A qualitative constraint."},
  {"q":"VaR limits alone:","opts":["Get breached in crises as correlations rise","Never break","Always suffice","Remove risk"],"a":0,"why":"The distribution shifts."}]}

out = {
 "slug":"cf2-41",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["الطرق الثلاث","The methods"],["المكمّلات","Complements"],["القيود","Constraints"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-41.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
