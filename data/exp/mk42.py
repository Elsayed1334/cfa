# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"الاختبار الخلفي هو تشغيل استراتيجية على بيانات تاريخية لمعرفة كيف كانت ستؤدي. وغرضه ليس إثبات أنها ستربح، بل اختبار فرضية: هل الإشارة التي بنيت عليها تعمل بعد التكاليف، وفي فترات مختلفة، ومع افتراضات واقعية؟"},
  {"type":"p","t":"والخطر الأكبر أن يعطي الاختبار نتيجة جميلة بلا معنى. فمن يجرّب مئة قاعدة على البيانات نفسها سيجد واحدة تبدو رائعة بالحظ وحده، وهذا هو تحسين الماضي لا اكتشاف المستقبل."},
  {"type":"table","title":"ما يجب أن يجيب عنه الاختبار","head":["السؤال","لماذا"],"rows":[
   ["هل الإشارة متاحة قبل التنفيذ؟","تجنب استخدام معلومة المستقبل"],
   ["هل التكاليف محسوبة؟","الاستراتيجية قد تختفي بعد العمولة والفرق"],
   ["هل الفترة كافية ومتنوعة؟","النتيجة في سوق صاعد فقط ليست نتيجة"],
   ["هل النتيجة تتكرر خارج العينة؟","الاختبار الحقيقي"],
   ["هل الفرضية مبنية على سبب؟","بلا سبب لا ثقة"]]},
  {"type":"note","t":"قاعدة: نتيجة اختبار خلفي بلا سبب اقتصادي ليست دليلًا بل فرضية تحتاج اختبارًا خارج العينة. والاختبار خارج العينة هو الحد الفاصل بين البحث والتلفيق."}],
 "en":[
  {"type":"p","t":"A backtest runs a strategy on historical data to see how it would have performed. Its purpose is not to prove it will make money but to test a hypothesis: does the signal it rests on work after costs, across periods, and under realistic assumptions?"},
  {"type":"p","t":"The larger risk is a beautiful result with no meaning. Someone who tries a hundred rules on the same data will find one that looks excellent by luck alone, and that is optimizing the past rather than discovering the future."},
  {"type":"table","title":"What the test must answer","head":["Question","Why"],"rows":[
   ["Was the signal available before execution?","To avoid using future information"],
   ["Are costs counted?","The strategy may vanish after commission and spread"],
   ["Is the period long and varied?","A result in a bull market only is not a result"],
   ["Does it repeat out of sample?","The real test"],
   ["Does the hypothesis have a reason?","Without a reason there is no confidence"]]},
  {"type":"note","t":"The rule: a backtest with no economic reason is not evidence but a hypothesis awaiting an out-of-sample test. That test is the line between research and fabrication."}]})

S.append({
 "h_ar":"الخطوات","h_en":"The steps",
 "ar":[
  {"type":"calc","title":"تسلسل سليم","lines":[
   ["١. فرضية مكتوبة قبل التجربة","سبب اقتصادي أو سلوكي"],
   ["٢. بيانات نظيفة بلا تسرب زمني","تواريخ الإفصاح لا تواريخ الفترة"],
   ["٣. قواعد تنفيذ واضحة","سعر التنفيذ والتأخير والسيولة"],
   ["٤. تكاليف واقعية","عمولة وفرق سعر وأثر سوق"],
   ["٥. تقسيم العينة","داخل وخارج العينة وفترات فرعية"],
   ["٦. اختبارات قوة","تغيير الافتراضات قليلًا"],
   ["٧. توثيق كل التجارب","لا سيما الفاشلة"]]},
  {"type":"p","t":"والتوثيق الكامل لكل التجارب ليس بيروقراطية: من جرّب عشرين نسخة ووثّق واحدة ناجحة لا يستطيع أن يعرف إن كانت النجاح حظًا. والاختبار الجيد يُظهر عدد المحاولات لا النتيجة وحدها."},
  {"type":"p","t":"أما الاختبار خارج العينة فيكون بفصل فترة لم تُستخدم في بناء الاستراتيجية، أو بسوق آخر، أو بأصول أخرى. ومن استخدم كل البيانات في البناء لا يملك عينة خارجية، ونتيجته غير قابلة للتحقق."},
  {"type":"note","t":"قاعدة الانضباط: إن احتجت إلى تعديل القاعدة بعد رؤية النتيجة، فقد انتهت صلاحية العينة. التعديل يستهلك البيانات، ومن يعيد التعديل مرارًا يعيد الاختبار على بيانات مستهلكة."}],
 "en":[
  {"type":"calc","title":"A sound sequence","lines":[
   ["1. A written hypothesis before the run","an economic or behavioural reason"],
   ["2. Clean data with no time leak","disclosure dates, not period dates"],
   ["3. Explicit execution rules","price, delay and liquidity"],
   ["4. Realistic costs","commission, spread and market impact"],
   ["5. Sample splitting","in-sample, out-of-sample and sub-periods"],
   ["6. Robustness tests","small changes in assumptions"],
   ["7. A record of every trial","including the failures"]]},
  {"type":"p","t":"A full record of every trial is not bureaucracy: someone who tried twenty versions and documented one success cannot tell whether that success was luck. A good test reports the number of attempts, not just the result."},
  {"type":"p","t":"An out-of-sample test holds back a period not used in building the strategy, or uses another market or other assets. Someone who used all the data in construction has no out-of-sample sample left, and the result cannot be verified."},
  {"type":"note","t":"A discipline rule: if the rule needed a change after seeing the result, the sample is spent. Each change consumes data, and repeated changes re-test on exhausted data."}]})

S.append({
 "h_ar":"المقاييس والرسوم","h_en":"Metrics and visuals",
 "ar":[
  {"type":"table","title":"ما يُقرأ في الاختبار","head":["المقياس","ما يكشفه"],"rows":[
   ["العائد السنوي","الحجم، لكن بلا مخاطرة"],
   ["الانحراف وشارب","العائد لكل وحدة مخاطرة"],
   ["أقصى تراجع","ألم المسار، وأهم من العائد للعميل"],
   ["نسبة الصفقات الرابحة","الاعتمادية النفسية لا الربحية"],
   ["معدل الدوران","التكاليف الحقيقية"],
   ["منحنى العائد التراكمي","هل النجاح من فترة واحدة أم موزع"]]},
  {"type":"calc","title":"مثال على الحساب","lines":[
   ["عائد شهري متوسط ٠٫٨٪ وانحراف ٣٫٥٪","—"],
   ["شارب سنوي = (٠٫٨ ÷ ٣٫٥) × √١٢","٠٫٧٩٢"],
   ["بعد تكاليف ٠٫١٪ شهريًا: (٠٫٧ ÷ ٣٫٥) × √١٢","٠٫٦٩٣"],
   ["الفرق من التكاليف وحدها","٠٫١٠ نقطة"]]},
  {"type":"p","t":"والرسوم لا تقل أهمية: منحنى تراكمي يقفز في شهر واحد ثم يثبت يعني أن النتيجة من حدث لا من استراتيجية، ومنحنى يصعد بخط مستقيم بلا تراجع تقريبًا إشارة إلى تسرب زمني في البيانات لا إلى مهارة خارقة."},
  {"type":"note","t":"قاعدة القراءة: ابدأ من أقصى تراجع ومعدل الدوران قبل العائد. استراتيجية بعائد ١٥٪ وتراجع ٤٠٪ ليست أفضل من عائد ٩٪ وتراجع ٨٪ لمن لا يتحمل الألم."}],
 "en":[
  {"type":"table","title":"What the test shows","head":["Measure","What it reveals"],"rows":[
   ["Annual return","Size, with no view of risk"],
   ["Volatility and Sharpe","Return per unit of risk"],
   ["Maximum drawdown","The pain of the path, which matters more to a client"],
   ["The hit rate","Psychological reliability, not profitability"],
   ["Turnover","The real cost"],
   ["The cumulative curve","Whether success came from one period or is spread"]]},
  {"type":"calc","title":"A worked calculation","lines":[
   ["A mean monthly return of 0.8% and 3.5% volatility","-"],
   ["Annual Sharpe = (0.8 / 3.5) x the root of 12","0.792"],
   ["After 0.1% monthly costs, (0.7 / 3.5) x the root of 12","0.693"],
   ["The gap from costs alone","0.10"]]},
  {"type":"p","t":"The visuals matter as much: a cumulative curve that jumps in one month and then flattens means the result came from an event, not a strategy, and one that rises in a straight line with almost no drawdown points to a data leak rather than extraordinary skill."},
  {"type":"note","t":"A reading rule: start from the maximum drawdown and turnover before the return. A 15% return with a 40% drawdown is not better than 9% with 8% for someone who cannot bear the pain."}]})

S.append({
 "h_ar":"مشكلات الاختبار","h_en":"What goes wrong",
 "ar":[
  {"type":"table","title":"المشكلات الشائعة","head":["المشكلة","الأثر"],"rows":[
   ["تسرب المعلومة","استخدام بيانات لم تكن متاحة وقت القرار"],
   ["تحيز البقاء","اختيار أصول أو صناديق نجت فقط"],
   ["تحسين مفرط","قاعدة مفصّلة على الماضي"],
   ["تنقيب البيانات","تجربة كثيرة حتى تظهر نتيجة"],
   ["تجاهل التكاليف","نتيجة تختفي في التنفيذ"],
   ["فترة غير ممثلة","نجاح في سوق واحد فقط"]]},
  {"type":"p","t":"والتنقيب في البيانات هو الأخطر لأنه لا يظهر في النتيجة: من جرّب ألف استراتيجية سيجد بعضها بشارب مرتفع بالحظ، ثم يعرض واحدة منها كأنها اكتشاف. والحل الوحيد هو الإفصاح عن عدد المحاولات، وتعديل الدلالة الإحصائية بحسب العدد."},
  {"type":"calc","title":"أثر عدد المحاولات","lines":[
   ["محاولة واحدة بشارب ٠٫٨","نتيجة قابلة للتفسير"],
   ["مئة محاولة وأفضلها ٠٫٨","متوقع بالحظ لا بالاكتشاف"],
   ["كلما زاد العدد ارتفع الحد المطلوب للدلالة","—"],
   ["الإفصاح عن العدد شرط لا نهاية"]]},
  {"type":"note","t":"قاعدة التحقق: اختبر الاستراتيجية على سوق آخر أو أصل آخر قبل تصديقها. إن عملت في مكان لم تُبنَ فيه، فهي فرضية قوية؛ وإن فشلت، فهي قاعدة مفصّلة على تاريخ بعينه."}],
 "en":[
  {"type":"table","title":"The common problems","head":["Problem","Effect"],"rows":[
   ["Look-ahead bias","Using data unavailable at the decision moment"],
   ["Survivorship bias","Selecting only the assets or funds that survived"],
   ["Overfitting","A rule tailored to the past"],
   ["Data snooping","Trying many versions until one works"],
   ["Ignoring costs","A result that disappears in execution"],
   ["An unrepresentative period","Success in one market only"]]},
  {"type":"p","t":"Data snooping is the most dangerous because it leaves no trace in the result: someone who tried a thousand strategies will find some with a high Sharpe by luck and then present one as a discovery. The only remedy is disclosing the number of attempts and adjusting statistical significance for it."},
  {"type":"calc","title":"The effect of the number of trials","lines":[
   ["One attempt with a Sharpe of 0.8","a result open to interpretation"],
   ["A hundred attempts with a best of 0.8","expected from luck, not discovery"],
   ["As the count rises the threshold for significance rises","-"],
   ["Disclosing the count is a condition, not an epilogue","-"]]},
  {"type":"note","t":"A verification rule: test the strategy in another market or on another asset before believing it. If it works somewhere it was not built, it is a strong hypothesis; if it fails, it is a rule fitted to one history."}]})

S.append({
 "h_ar":"المحاكاة والسيناريو","h_en":"Simulation and scenarios",
 "ar":[
  {"type":"table","title":"مقارنة","head":["الطريقة","الأساس","الحد"],"rows":[
   ["محاكاة تاريخية","إعادة تشغيل أحداث فعلية على محفظة اليوم","محدودة بما حدث فعلًا"],
   ["مونت كارلو","توليد مسارات من توزيع مفترض","حساسة للتوزيع والارتباط"],
   ["سيناريو تاريخي","صدمة محددة من الماضي","لا تعطي احتمالات"],
   ["اختبارات قصوى","سيناريوهات مفترضة قاسية","تعتمد على الخيال المنظم"]]},
  {"type":"p","t":"والسيناريو التاريخي مفيد لأنه لا يفترض توزيعًا: يعيد تشغيل يوم أو شهر بعينه على المحفظة الحالية. لكنه لا يعطي احتمالًا، ولا يضمن أن الحدث القادم يشبه الحدث الماضي، ولهذا يُستخدم مع المحاكاة لا بدلًا منها."},
  {"type":"p","t":"ومونت كارلو تجيب على أسئلة لا يجيبها التاريخ: ماذا لو استمر التراجع ثلاث سنوات؟ ماذا لو تغيّر الارتباط؟ ويجب أن تُدار بتوزيع وارتباط معقولين، وإلا أنتجت أرقامًا دقيقة بلا معنى."},
  {"type":"note","t":"قاعدة الاستخدام: التاريخ يعطي الواقعية، والمحاكاة تعطي المرونة، والسيناريو يعطي الوضوح. ومن يستخدم واحدة فقط يرى جزءًا من المخاطرة."}],
 "en":[
  {"type":"table","title":"The comparison","head":["Method","Basis","The limit"],"rows":[
   ["Historical simulation","Replaying actual events on today's portfolio","Limited to what actually happened"],
   ["Monte Carlo","Generating paths from an assumed distribution","Sensitive to the distribution and correlation"],
   ["A historical scenario","A specific shock from the past","Gives no probabilities"],
   ["Stress tests","Severe hypothetical scenarios","Depend on organized imagination"]]},
  {"type":"p","t":"A historical scenario is useful because it assumes no distribution: it replays one day or month on the current portfolio. But it gives no probability, and it does not ensure the next event resembles the last, so it is used with simulation rather than instead of it."},
  {"type":"p","t":"Monte Carlo answers questions history cannot: what if a drawdown lasts three years, or correlations change? It must be run with a sensible distribution and correlation, otherwise it produces precise numbers with no meaning."},
  {"type":"note","t":"A use rule: history gives realism, simulation gives flexibility and a scenario gives clarity. Using only one shows part of the risk."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"استراتيجية على ١٢٠ شهرًا: عائد شهري متوسط ٠٫٨٪، انحراف ٣٫٥٪، تكلفة ٠٫١٪ شهريًا، أقصى تراجع ١٨٪، ونسبة صفقات رابحة ٥٨٪، ودوران ٤٠٪ شهريًا."},
  {"type":"calc","title":"قبل التكاليف","lines":[
   ["العائد السنوي التقريبي = ٠٫٨ × ١٢","٩٫٦٪"],
   ["شارب = (٠٫٨ ÷ ٣٫٥) × √١٢","٠٫٧٩٢"],
   ["أقصى تراجع","١٨٪"],
   ["نسبة التراجع إلى العائد","١٫٨٨"]]},
  {"type":"calc","title":"بعد التكاليف","lines":[
   ["العائد الصافي الشهري = ٠٫٨ − ٠٫١","٠٫٧٪"],
   ["العائد السنوي التقريبي","٨٫٤٪"],
   ["شارب = (٠٫٧ ÷ ٣٫٥) × √١٢","٠٫٦٩٣"],
   ["فقد من التكاليف","١٫٢ نقطة سنويًا"]]},
  {"type":"calc","title":"اختبار القوة","lines":[
   ["تأخير التنفيذ يومًا واحدًا","يخفض العائد ٠٫٢٪ سنويًا في هذا المثال"],
   ["مضاعفة التكلفة","شارب ٠٫٥٩"],
   ["استبعاد أفضل ٥ أشهر من ١٢٠","يختبر الاعتماد على فترة واحدة"],
   ["ثبات النتيجة بعد كل ذلك","دليل أقوى من أي رقم واحد"]]},
  {"type":"note","t":"الخلاصة العملية: استراتيجية بشارب ٠٫٧٩ قبل التكاليف و٠٫٦٩ بعدها تبقى معقولة، لكنها لا تصبح مقبولة إلا إذا صمدت لتأخير التنفيذ ومضاعفة التكلفة واستبعاد أفضل خمسة أشهر. الاختبار ليس رقمًا بل سلسلة اختبارات."}],
 "en":[
  {"type":"p","t":"A strategy over 120 months: a mean monthly return of 0.8%, 3.5% volatility, 0.1% monthly cost, an 18% maximum drawdown, a 58% hit rate and 40% monthly turnover."},
  {"type":"calc","title":"Before costs","lines":[
   ["Approximate annual return, 0.8 x 12","9.6%"],
   ["Sharpe, (0.8 / 3.5) x the root of 12","0.792"],
   ["Maximum drawdown","18%"],
   ["The drawdown to return ratio","1.88"]]},
  {"type":"calc","title":"After costs","lines":[
   ["Net monthly return, 0.8 - 0.1","0.7%"],
   ["Approximate annual return","8.4%"],
   ["Sharpe, (0.7 / 3.5) x the root of 12","0.693"],
   ["Lost to costs","1.2 points a year"]]},
  {"type":"calc","title":"Robustness tests","lines":[
   ["A one-day execution delay","lowers the return 0.2% a year in this case"],
   ["Doubling the cost","a Sharpe of 0.59"],
   ["Removing the best five months of 120","tests reliance on one period"],
   ["The result holding through all of that","stronger evidence than any single number"]]},
  {"type":"note","t":"The practical conclusion: a strategy at a 0.79 Sharpe before costs and 0.69 after is reasonable, but it only becomes acceptable if it survives an execution delay, doubled costs and the removal of its best five months. The test is not a number but a series of tests."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الاختبار الخلفي يختبر فرضية لا يثبت ربحًا.","الفرضية تُكتب قبل التجربة.","تسرب المعلومة أخطر من ضعف النتيجة.","التكاليف تُحسب دائمًا: عمولة وفرق سعر وأثر سوق.","العينة تُقسم إلى داخل وخارج.","كل تجربة تُوثَّق بما فيها الفاشلة.","تنقيب البيانات يرفع الدلالة المطلوبة مع عدد المحاولات.","أقصى تراجع أهم من العائد لتحمل العميل.","منحنى يقفز في شهر واحد إشارة إلى حدث لا استراتيجية.","منحنى بلا تراجع تقريبًا إشارة إلى تسرب بيانات.","السيناريو التاريخي لا يعطي احتمالًا.","المحاكاة والتاريخ والسيناريو تُستخدم معًا."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["العائد الشهري","٠٫٨٪"],
   ["شارب قبل التكاليف","٠٫٧٩٢"],
   ["شارب بعد التكاليف","٠٫٦٩٣"],
   ["أقصى تراجع","١٨٪"],
   ["نسبة الصفقات الرابحة","٥٨٪"],
   ["الدوران الشهري","٤٠٪"]]}],
 "en":[
  {"type":"ul","items":["A backtest tests a hypothesis; it does not prove a profit.","The hypothesis is written before the run.","A data leak is worse than a weak result.","Costs always count: commission, spread and market impact.","The sample is split into in-sample and out-of-sample.","Every trial is recorded, including failures.","Data snooping raises the significance threshold with the number of trials.","Maximum drawdown matters more than return for a client's tolerance.","A curve that jumps in one month points to an event, not a strategy.","A curve with almost no drawdown points to a data leak.","A historical scenario gives no probability.","Simulation, history and scenarios are used together."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The monthly return","0.8%"],
   ["Sharpe before costs","0.792"],
   ["Sharpe after costs","0.693"],
   ["Maximum drawdown","18%"],
   ["The hit rate","58%"],
   ["Monthly turnover","40%"]]}]})

AR = {
 "title":"الاختبار الخلفي والمحاكاة",
 "sub":"المستوى الثاني · بناء المحفظة — غرض الاختبار وخطواته، والمقاييس والرسوم، ومشكلات التسرب والبقاء والتنقيب، والمحاكاة والسيناريو، بمثال رقمي كامل.",
 "tree":[
  {"t":"الغرض","kids":["فرضية","تكاليف","عينة","تكرار"]},
  {"t":"الخطوات","kids":["بيانات نظيفة","تنفيذ","تقسيم العينة","توثيق"]},
  {"t":"المقاييس","kids":["شارب","أقصى تراجع","نسبة الصفقات","الدوران"]},
  {"t":"المشكلات","kids":["تسرب","بقاء","تحسين مفرط","تنقيب"]},
  {"t":"المحاكاة","kids":["تاريخية","مونت كارلو","سيناريو","اختبارات قصوى"]}],
 "mcq":[
  {"q":"الاختبار الخلفي يثبت:","opts":["أن الفرضية تستحق اختبارًا خارج العينة","أن الاستراتيجية ستربح","أن التكاليف صفر","أن المخاطرة منخفضة"],"a":0,"why":"ليس إثبات ربح."},
  {"q":"تسرب المعلومة يعني:","opts":["استخدام بيانات لم تكن متاحة وقت القرار","خطأ في الأرقام","تكلفة زائدة","فترة قصيرة"],"a":0,"why":"أخطر مشكلة."},
  {"q":"شارب سنوي من شهري:","opts":["(المتوسط ÷ الانحراف) × √١٢","المتوسط × ١٢","الانحراف × ١٢","المتوسط ÷ ١٢"],"a":0,"why":"التحويل السنوي."},
  {"q":"عائد ٠٫٨ وانحراف ٣٫٥ شهريًا:","opts":["شارب ٠٫٧٩٢","شارب ٠٫٢٣","شارب ١٫٥","شارب ٠٫٥"],"a":0,"why":"(٠٫٨÷٣٫٥)×٣٫٤٦."},
  {"q":"بعد تكلفة ٠٫١٪ شهريًا:","opts":["شارب ٠٫٦٩٣","شارب ٠٫٧٩٢","لا تغيير","شارب ٠٫٩"],"a":0,"why":"٠٫٧÷٣٫٥×√١٢."},
  {"q":"تحيز البقاء يعني:","opts":["اختيار ما نجا فقط","خطأ في التكاليف","فترة قصيرة","تسرب بيانات"],"a":0,"why":"يرفع النتيجة كذبًا."},
  {"q":"تنقيب البيانات:","opts":["يرفع الدلالة المطلوبة مع عدد المحاولات","لا أثر له","يحسن النتيجة","يلغي التكاليف"],"a":0,"why":"الحل الإفصاح عن العدد."},
  {"q":"أقصى تراجع يقيس:","opts":["ألم المسار","العائد","الدوران","التكاليف"],"a":0,"why":"أهم من العائد للعميل."},
  {"q":"منحنى بلا تراجع تقريبًا يشير إلى:","opts":["تسرب بيانات","مهارة خارقة","سوق هابط","تكاليف منخفضة"],"a":0,"why":"شك في البيانات."},
  {"q":"السيناريو التاريخي:","opts":["لا يعطي احتمالًا","يعطي احتمالًا دقيقًا","لا يحتاج بيانات","يساوي مونت كارلو"],"a":0,"why":"إعادة تشغيل حدث."},
  {"q":"مونت كارلو تجيب على:","opts":["أسئلة لا يجيبها التاريخ","ما حدث فعلًا","التكاليف","نسبة الصفقات"],"a":0,"why":"مرونة السيناريوهات."},
  {"q":"تعديل القاعدة بعد رؤية النتيجة:","opts":["يستهلك العينة","لا أثر له","يحسن الدلالة","مطلوب دائمًا"],"a":0,"why":"العينة تُستهلك."}]}

EN = {
 "title":"Backtesting and simulation",
 "sub":"Level II · Portfolio construction — the purpose and steps of a backtest, the metrics and visuals, look-ahead, survivorship and snooping problems, simulation and scenarios, with a full worked example.",
 "tree":[
  {"t":"Purpose","kids":["A hypothesis","Costs","The sample","Repetition"]},
  {"t":"Steps","kids":["Clean data","Execution","Sample splitting","Documentation"]},
  {"t":"Metrics","kids":["Sharpe","Maximum drawdown","The hit rate","Turnover"]},
  {"t":"Problems","kids":["Look-ahead","Survivorship","Overfitting","Snooping"]},
  {"t":"Simulation","kids":["Historical","Monte Carlo","Scenario","Stress tests"]}],
 "mcq":[
  {"q":"A backtest proves:","opts":["That the hypothesis deserves an out-of-sample test","That the strategy will profit","That costs are zero","That risk is low"],"a":0,"why":"Not a profit proof."},
  {"q":"Look-ahead bias means:","opts":["Using data unavailable at the decision moment","An arithmetic error","Excess cost","A short period"],"a":0,"why":"The most dangerous problem."},
  {"q":"Annualising a monthly Sharpe:","opts":["(mean / volatility) x the root of 12","Mean x 12","Volatility x 12","Mean / 12"],"a":0,"why":"The annualisation."},
  {"q":"A monthly return of 0.8 and 3.5 volatility:","opts":["A Sharpe of 0.792","A Sharpe of 0.23","A Sharpe of 1.5","A Sharpe of 0.5"],"a":0,"why":"(0.8 / 3.5) x 3.46."},
  {"q":"After a 0.1% monthly cost:","opts":["A Sharpe of 0.693","A Sharpe of 0.792","No change","A Sharpe of 0.9"],"a":0,"why":"0.7 / 3.5 x the root of 12."},
  {"q":"Survivorship bias means:","opts":["Selecting only what survived","A cost error","A short period","A data leak"],"a":0,"why":"It inflates the result falsely."},
  {"q":"Data snooping:","opts":["Raises the significance threshold with the number of trials","Has no effect","Improves the result","Removes costs"],"a":0,"why":"Disclosure of the count is the remedy."},
  {"q":"Maximum drawdown measures:","opts":["The pain of the path","Return","Turnover","Costs"],"a":0,"why":"It matters more than return to a client."},
  {"q":"A curve with almost no drawdown points to:","opts":["A data leak","Extraordinary skill","A falling market","Low costs"],"a":0,"why":"A reason to doubt the data."},
  {"q":"A historical scenario:","opts":["Gives no probability","Gives a precise probability","Needs no data","Equals Monte Carlo"],"a":0,"why":"It replays an event."},
  {"q":"Monte Carlo answers:","opts":["Questions history cannot","What actually happened","Costs","The hit rate"],"a":0,"why":"Its flexibility."},
  {"q":"Changing the rule after seeing the result:","opts":["Spends the sample","Has no effect","Improves significance","Is always required"],"a":0,"why":"The sample gets consumed."}]}

out = {
 "slug":"cf2-42",
 "crumb_ar":"المستوى الثاني · بناء المحفظة",
 "crumb_en":"Level II · Portfolio construction",
 "chips":[["الفكرة ببساطة","The idea"],["الخطوات","The steps"],["المقاييس","Metrics"],["المشكلات","Problems"],["المحاكاة","Simulation"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-42.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
