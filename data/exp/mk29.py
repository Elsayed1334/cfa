# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"تحليل الائتمان يجيب على سؤال واحد: ما الخسارة المتوقعة، وما مقدار العائد الذي يعوّض عنها؟ والخسارة المتوقعة = احتمال التعثر × الخسارة عند التعثر، والخسارة عند التعثر = ١ − نسبة الاسترداد. فإذا كان احتمال التعثر ٣٪ في السنة ونسبة الاسترداد ٤٠٪، فالخسارة المتوقعة ١٫٨٪ سنويًا، والسبريد العادل يقاربها."},
  {"type":"p","t":"وما لا تعوّضه الخسارة المتوقعة هو الخسارة غير المتوقعة: تقلبها. ولذلك تُطلب علاوة إضافية عن المخاطرة، وتُقاس بأسوأ السيناريوهات لا بالمتوسط. والسبريد في السوق يجمع الثلاثة: خسارة متوقعة، وعلاوة مخاطرة، وسيولة."},
  {"type":"note","t":"القاعدة: السبريد ليس مقياسًا للاحتمال وحده. سبريد ٣٠٠ نقطة مع استرداد ٤٠٪ يعني احتمال تعثر ضمني ٥٪ سنويًا، وإن كان السبريد يحتوي علاوة مخاطرة فسيكون الاحتمال الحقيقي أقل."}],
 "en":[
  {"type":"p","t":"Credit analysis answers one question: what is the expected loss, and how much yield compensates for it? Expected loss = probability of default x loss given default, and loss given default = 1 - the recovery rate. With a 3% annual default probability and 40% recovery, expected loss is 1.8% a year, and a fair spread is close to that."},
  {"type":"p","t":"What expected loss does not cover is unexpected loss, its volatility. That calls for an extra risk premium, measured on bad scenarios rather than the average. A market spread carries all three: expected loss, a risk premium, and liquidity."},
  {"type":"note","t":"The rule: a spread is not a pure probability. A 300 basis point spread at 40% recovery implies a 5% annual default probability, and where the spread contains a risk premium the true probability is lower."}]})

S.append({
 "h_ar":"النموذجان","h_en":"The two model families",
 "ar":[
  {"type":"table","title":"البنيوي مقابل المُختزَل","head":["الوجه","النموذج البنيوي","النموذج المُختزَل"],"rows":[
   ["المدخل الأساسي","قيمة أصول الشركة مقابل ديونها","شدة التعثر (hazard rate) من السوق"],
   ["متى يتعثر المُصدر","عندما تنخفض قيمة الأصول عن حد معيّن","بحدث خارجي غير متوقع بمعدل ثابت أو متغير"],
   ["مصدر المعلومات","قوائم مالية وتقلب الأصول","أسعار السندات والمقايضات"],
   ["الميزة","يربط الائتمان بالسهم والرفع","يتسق مع أسعار السوق ويصلح لكل مُصدر"],
   ["العيب","يحتاج بيانات عن قيمة الأصول","لا يشرح أسباب التعثر"]]},
  {"type":"p","t":"النموذج البنيوي (ميرتون) يعامل حقوق الملكية كخيار شراء على أصول الشركة: المساهمون يأخذون ما يزيد على الدين، فيصبح التعثر هو أن تنخفض قيمة الأصول تحت قيمة الدين عند الاستحقاق. ولهذا يزيد احتمال التعثر مع الرفع وتقلب الأصول، ويقل مع طول الأجل."},
  {"type":"p","t":"والنموذج المُختزَل يأخذ التعثر كحدث مفاجئ بمعدل شدة، ويستخرج هذا المعدل من سبريد السوق. وهو الأكثر استخدامًا في التسعير اليومي وإدارة المخاطر، لأن مدخلاته متاحة لكل مُصدر ولأنه يتسق مع الأسعار المرصودة."},
  {"type":"note","t":"الاختبار العملي: النموذج البنيوي يفسّر، والنموذج المُختزَل يسعّر. من يسأل «لماذا هذا السبريد؟» يحتاج الأول، ومن يسأل «كم قيمة الخطر في هذا السند؟» يحتاج الثاني."}],
 "en":[
  {"type":"table","title":"Structural against reduced-form","head":["Face","Structural model","Reduced-form model"],"rows":[
   ["Core input","The firm's asset value against its debt","A default intensity (hazard rate) from the market"],
   ["When default happens","When asset value falls below a threshold","An exogenous event at a fixed or varying rate"],
   ["Information source","Financial statements and asset volatility","Bond and swap prices"],
   ["Strength","Links credit to equity and leverage","Consistent with market prices and available for any issuer"],
   ["Weakness","Needs data on asset value","Does not explain why default happens"]]},
  {"type":"p","t":"The structural (Merton) model treats equity as a call option on the firm's assets: shareholders take what exceeds the debt, so default is asset value falling below the debt at maturity. Default probability therefore rises with leverage and asset volatility and falls with a longer horizon."},
  {"type":"p","t":"The reduced-form model treats default as a sudden event at an intensity, and backs that intensity out of the market spread. It dominates daily pricing and risk management, because its inputs exist for any issuer and it stays consistent with observed prices."},
  {"type":"note","t":"A practical test: the structural model explains and the reduced-form model prices. Someone asking why the spread is what it is needs the first; someone asking what the risk is worth needs the second."}]})

S.append({
 "h_ar":"المعادلات","h_en":"The equations",
 "ar":[
  {"type":"calc","title":"الخسارة المتوقعة","lines":[
   ["الخسارة عند التعثر = ١ − نسبة الاسترداد","LGD"],
   ["الخسارة المتوقعة = احتمال التعثر × الخسارة عند التعثر","EL"],
   ["السبريد التقريبي = احتمال التعثر × الخسارة عند التعثر","بإهمال العلاوات"],
   ["شدة التعثر = السبريد ÷ (١ − نسبة الاسترداد)","λ"]]},
  {"type":"calc","title":"الاحتمال التراكمي والتقييم","lines":[
   ["احتمال البقاء = e^(−λ × t)","—"],
   ["احتمال التعثر التراكمي = ١ − e^(−λ × t)","—"],
   ["تعديل القيمة الائتمانية = مجموع (احتمال التعثر × الخسارة × معامل الخصم)","CVA"],
   ["تقدير سريع: CVA ≈ السبريد × المدة","—"]]},
  {"type":"p","t":"والعلاقة الأخيرة هي الأكثر نفعًا في التحليل السريع: تعديل القيمة الائتمانية يساوي تقريبًا السبريد مضروبًا في المدة. فسند بسبريد ٣٠٠ نقطة ومدة ٢٫٨ يحتاج خصمًا يقارب ٨٫٣٪ من قيمته الاسمية لتسعيره كخالٍ من المخاطر."},
  {"type":"note","t":"نسبة الاسترداد ليست ثابتة: تعتمد على الترتيب (مضمون أو غير مضمون) وعلى الضمانات وعلى jurisdiction الإفلاس. ولهذا يُقرأ سعر السند المضمون مقابل غير المضمون لنفس المُصدر كدليل على الاسترداد المتوقع."}],
 "en":[
  {"type":"calc","title":"Expected loss","lines":[
   ["Loss given default = 1 - the recovery rate","LGD"],
   ["Expected loss = probability of default x loss given default","EL"],
   ["Approximate spread = probability of default x loss given default","ignoring premia"],
   ["Default intensity = spread / (1 - recovery rate)","lambda"]]},
  {"type":"calc","title":"Cumulative probability and valuation","lines":[
   ["Survival probability = e^(-lambda x t)","-"],
   ["Cumulative default probability = 1 - e^(-lambda x t)","-"],
   ["Credit valuation adjustment = the sum of (default probability x loss x discount factor)","CVA"],
   ["A quick estimate: CVA is about the spread x duration","-"]]},
  {"type":"p","t":"The last relation is the most useful in quick analysis: the credit valuation adjustment is roughly the spread times duration. A bond with a 300 basis point spread and a duration of 2.8 needs a haircut near 8.3% of par to be priced as risk-free."},
  {"type":"note","t":"The recovery rate is not fixed: it depends on seniority, on collateral, and on the insolvency regime. That is why secured and unsecured bonds of the same issuer are read against each other as evidence of expected recovery."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"سند أجل ٣ سنوات، سبريد ٣٠٠ نقطة أساس، نسبة استرداد ٤٠٪، ومنحنى خالٍ من المخاطر مسطح عند ٤٪."},
  {"type":"calc","title":"من السبريد إلى الاحتمال","lines":[
   ["شدة التعثر = ٣٪ ÷ (١ − ٠٫٤)","٥٫٠٠٠٪"],
   ["الخسارة المتوقعة سنويًا = ٥٪ × ٦٠٪","٣٫٠٠٪"],
   ["احتمال التعثر التراكمي ٣ سنوات = ١ − e^(−٠٫٠٥ × ٣)","١٣٫٩٣٪"],
   ["احتمال البقاء ٣ سنوات","٨٦٫٠٧٪"]]},
  {"type":"calc","title":"تعديل القيمة الائتمانية","lines":[
   ["معاملات الخصم ٤٪: ٠٫٩٦١٥ و٠٫٩٢٤٦ و٠٫٨٨٩٠","مجموعها ٢٫٧٧٥١"],
   ["CVA = ٣٪ × ٢٫٧٧٥١","٨٫٣٣٪ من الاسمي"],
   ["تقدير سريع: السبريد × المدة = ٣٪ × ٢٫٧٧٥","٨٫٣٣٪"],
   ["القيمة العادلة لسند اسميه ١٠٠ وسعره ١٠٠ بلا مخاطر","٩١٫٦٧"]]},
  {"type":"calc","title":"أثر تغيّر الاسترداد","lines":[
   ["لو كانت نسبة الاسترداد ٢٠٪ ← λ = ٣٪ ÷ ٠٫٨","٣٫٧٥٪"],
   ["الخسارة المتوقعة = ٣٫٧٥٪ × ٨٠٪","٣٫٠٠٪"],
   ["الاستنتاج: السبريد نفسه يعطي خسارة متوقعة واحدة","الاسترداد يغيّر الاحتمال لا الخسارة"]]},
  {"type":"note","t":"لاحظ الحساب الأخير: عند سبريد ثابت، انخفاض الاسترداد يرفع الاحتمال الضمني ويترك الخسارة المتوقعة كما هي. ومن يقرأ السبريد كاحتمال تعثر فقط يخطئ في الاتجاه عندما تكون الضمانات ضعيفة."}],
 "en":[
  {"type":"p","t":"A three-year bond, a 300 basis point spread, a 40% recovery rate, and a flat risk-free curve at 4%."},
  {"type":"calc","title":"From spread to probability","lines":[
   ["Default intensity = 3% / (1 - 0.4)","5.000%"],
   ["Expected loss per year = 5% x 60%","3.00%"],
   ["Three-year cumulative default probability = 1 - e^(-0.05 x 3)","13.93%"],
   ["Three-year survival probability","86.07%"]]},
  {"type":"calc","title":"The credit valuation adjustment","lines":[
   ["Discount factors at 4%: 0.9615, 0.9246 and 0.8890","a sum of 2.7751"],
   ["CVA = 3% x 2.7751","8.33% of par"],
   ["Quick estimate: spread x duration = 3% x 2.775","8.33%"],
   ["The fair value of a par 100 bond priced risk-free","91.67"]]},
  {"type":"calc","title":"Changing the recovery","lines":[
   ["At 20% recovery, lambda = 3% / 0.8","3.75%"],
   ["Expected loss = 3.75% x 80%","3.00%"],
   ["The conclusion: one spread gives one expected loss","recovery moves the probability, not the loss"]]},
  {"type":"note","t":"Note the last calculation: at a fixed spread, a lower recovery raises the implied probability and leaves expected loss unchanged. Reading a spread as a default probability alone goes wrong in the direction that matters when collateral is weak."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الخسارة عند التعثر = ١ − نسبة الاسترداد.","الخسارة المتوقعة = احتمال التعثر × الخسارة عند التعثر.","شدة التعثر = السبريد ÷ (١ − نسبة الاسترداد).","احتمال البقاء = e^(−λ t)، والتعثر التراكمي = ١ − e^(−λ t).","CVA ≈ السبريد × المدة.","السبريد يجمع خسارة متوقعة وعلاوة مخاطرة وسيولة.","النموذج البنيوي: حقوق الملكية خيار على الأصول، والتعثر انخفاض الأصول عن الدين.","النموذج المُختزَل: شدة تعثر من السوق، ويُستخدم للتسعير اليومي.","الاسترداد يعتمد على الترتيب والضمانات ونظام الإفلاس.","سبريد ثابت مع استرداد أقل = احتمال أعلى وخسارة متوقعة واحدة.","الخسارة غير المتوقعة هي ما تطلبه علاوة المخاطرة."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["السبريد","٣٠٠ نقطة أساس"],
   ["نسبة الاسترداد","٤٠٪"],
   ["شدة التعثر","٥٫٠٠٠٪"],
   ["الخسارة المتوقعة سنويًا","٣٫٠٠٪"],
   ["التعثر التراكمي ٣ سنوات","١٣٫٩٣٪"],
   ["CVA","٨٫٣٣٪ من الاسمي"]]}],
 "en":[
  {"type":"ul","items":["Loss given default = 1 - the recovery rate.","Expected loss = default probability x loss given default.","Default intensity = spread / (1 - recovery rate).","Survival = e^(-lambda t), and cumulative default = 1 - e^(-lambda t).","CVA is about the spread x duration.","A spread combines expected loss, a risk premium and liquidity.","Structural: equity is a call on assets, and default is assets falling below debt.","Reduced-form: a market-implied intensity, used for daily pricing.","Recovery depends on seniority, collateral and the insolvency regime.","A fixed spread with a lower recovery means a higher probability and the same expected loss.","Unexpected loss is what the risk premium pays for."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The spread","300 basis points"],
   ["The recovery rate","40%"],
   ["Default intensity","5.000%"],
   ["Expected loss per year","3.00%"],
   ["Three-year cumulative default","13.93%"],
   ["CVA","8.33% of par"]]}]})

AR = {
 "title":"نماذج تحليل الائتمان",
 "sub":"المستوى الثاني · الدخل الثابت — الخسارة المتوقعة والاحتمال الضمني، والنموذج البنيوي مقابل المُختزَل، وشدة التعثر وتعديل القيمة الائتمانية، بمثال رقمي كامل.",
 "tree":[
  {"t":"المفاهيم","kids":["احتمال التعثر","الخسارة عند التعثر","الاسترداد","علاوة المخاطرة"]},
  {"t":"النماذج","kids":["بنيوي (ميرتون)","مُختزَل","شدة التعثر","مقارنة"]},
  {"t":"الحساب","kids":["الخسارة المتوقعة","الاحتمال التراكمي","CVA","السبريد × المدة"]},
  {"t":"القراءة","kids":["الترتيب والضمانات","السيولة","الإفلاس","حدود السبريد"]}],
 "mcq":[
  {"q":"الخسارة المتوقعة =","opts":["احتمال التعثر × (١ − الاسترداد)","السبريد × المدة","الاسترداد × السبريد","احتمال التعثر ÷ الاسترداد"],"a":0,"why":"التعريف."},
  {"q":"سبريد ٣٠٠ نقطة واسترداد ٤٠٪. شدة التعثر:","opts":["٣٫٠٠٪","٥٫٠٠٪","١٫٨٠٪","٧٫٥٠٪"],"a":1,"why":"٣٪ ÷ ٠٫٦."},
  {"q":"نفس المثال: الخسارة المتوقعة سنويًا:","opts":["٣٪","٥٪","١٫٢٪","٦٪"],"a":0,"why":"٥٪ × ٦٠٪."},
  {"q":"احتمال التعثر التراكمي ٣ سنوات عند λ=٥٪:","opts":["١٥٪","١٣٫٩٣٪","٥٪","١٤٫٢٦٪"],"a":1,"why":"١ − e^(−٠٫١٥)."},
  {"q":"CVA ≈","opts":["السبريد × المدة","الاسترداد × المدة","الاحتمال ÷ المدة","المدة ÷ السبريد"],"a":0,"why":"تقدير سريع."},
  {"q":"في النموذج البنيوي، حقوق الملكية:","opts":["خيار شراء على الأصول","دين مضمون","بلا علاقة بالأصول","خيار بيع"],"a":0,"why":"المساهمون يأخذون ما يزيد على الدين."},
  {"q":"النموذج المُختزَل يستخرج شدة التعثر من:","opts":["قيمة الأصول","سبريد السوق","القوائم المالية","التصنيف فقط"],"a":1,"why":"مدخلاته أسعار السوق."},
  {"q":"زيادة الرفع في النموذج البنيوي:","opts":["ترفع احتمال التعثر","تخفضه","لا أثر لها","تمنع التعثر"],"a":0,"why":"الأصول أقرب إلى حد الدين."},
  {"q":"سبريد ثابت مع استرداد أقل يعني:","opts":["احتمالًا أعلى وخسارة متوقعة واحدة","احتمالًا أقل","خسارة أعلى","لا تغيير"],"a":0,"why":"λ يرتفع ليبقى الناتج ثابتًا."},
  {"q":"السبريد يحتوي:","opts":["خسارة متوقعة فقط","خسارة متوقعة وعلاوة مخاطرة وسيولة","احتمال تعثر فقط","لا شيء من ذلك"],"a":1,"why":"ثلاثة مكونات."},
  {"q":"نسبة الاسترداد تعتمد على:","opts":["الترتيب والضمانات ونظام الإفلاس","السبريد وحده","مدة السند وحدها","التصنيف وحده"],"a":0,"why":"عوامل قانونية وضمانية."},
  {"q":"الخسارة غير المتوقعة تعوّضها:","opts":["نسبة الاسترداد","علاوة المخاطرة","المدة","السيولة وحدها"],"a":1,"why":"تقلب الخسارة."}]}

EN = {
 "title":"Credit analysis models",
 "sub":"Level II · Fixed income — expected loss and implied probability, structural against reduced-form models, default intensity and the credit valuation adjustment, with a full worked example.",
 "tree":[
  {"t":"Concepts","kids":["Default probability","Loss given default","Recovery","Risk premium"]},
  {"t":"Models","kids":["Structural (Merton)","Reduced-form","Intensity","Comparison"]},
  {"t":"The arithmetic","kids":["Expected loss","Cumulative probability","CVA","Spread x duration"]},
  {"t":"Reading it","kids":["Seniority and collateral","Liquidity","Insolvency","Limits of the spread"]}],
 "mcq":[
  {"q":"Expected loss equals:","opts":["Default probability x (1 - recovery)","Spread x duration","Recovery x spread","Default probability / recovery"],"a":0,"why":"The definition."},
  {"q":"A 300 basis point spread and 40% recovery. The intensity:","opts":["3.00%","5.00%","1.80%","7.50%"],"a":1,"why":"3% / 0.6."},
  {"q":"In the same case, annual expected loss:","opts":["3%","5%","1.2%","6%"],"a":0,"why":"5% x 60%."},
  {"q":"The three-year cumulative default at lambda of 5%:","opts":["15%","13.93%","5%","14.26%"],"a":1,"why":"1 - e^(-0.15)."},
  {"q":"CVA is about:","opts":["The spread x duration","Recovery x duration","Probability / duration","Duration / spread"],"a":0,"why":"The quick estimate."},
  {"q":"In the structural model, equity is:","opts":["A call on the assets","Secured debt","Unrelated to assets","A put"],"a":0,"why":"Shareholders take what exceeds the debt."},
  {"q":"The reduced-form model backs the intensity out of:","opts":["Asset value","The market spread","Financial statements","The rating alone"],"a":1,"why":"Its inputs are market prices."},
  {"q":"Higher leverage in the structural model:","opts":["Raises the default probability","Lowers it","Has no effect","Prevents default"],"a":0,"why":"Assets sit closer to the debt threshold."},
  {"q":"A fixed spread with a lower recovery means:","opts":["A higher probability and the same expected loss","A lower probability","A higher loss","No change"],"a":0,"why":"Lambda rises to keep the product fixed."},
  {"q":"A spread contains:","opts":["Expected loss only","Expected loss, a risk premium and liquidity","Only a default probability","None of these"],"a":1,"why":"Three components."},
  {"q":"The recovery rate depends on:","opts":["Seniority, collateral and the insolvency regime","The spread alone","Maturity alone","The rating alone"],"a":0,"why":"Legal and collateral factors."},
  {"q":"Unexpected loss is compensated by:","opts":["The recovery rate","A risk premium","Duration","Liquidity alone"],"a":1,"why":"The volatility of the loss."}]}

out = {
 "slug":"cf2-29",
 "crumb_ar":"المستوى الثاني · الدخل الثابت",
 "crumb_en":"Level II · Fixed income",
 "chips":[["الفكرة ببساطة","The idea"],["النموذجان","The two models"],["المعادلات","The equations"],["مثال كامل","Full example"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-29.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
