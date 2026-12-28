# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"السند بخيار مدمج هو سند عادي زائد أو ناقص خيار. السند القابل للاستدعاء = سند عادي − خيار الاستدعاء الذي يملكه المُصدر، والسند القابل للطرح = سند عادي + خيار الطرح الذي يملكه حامل السند. ولهذا لا يحتاج التقييم معادلة جديدة، بل تقييم السند العادي ثم تعديله بقيمة الخيار."},
  {"type":"p","t":"والخيار هنا لا يُتداول منفصلًا، ولهذا لا يمكن قراءة قيمته من السوق مباشرة: تُستخرج من الشجرة أو المحاكاة، أو من فرق السبريد. ومن هنا جاءت فكرة العائد المعدَّل بالخيار (OAS) التي تفصل سبريد الائتمان عن تكلفة الخيار."},
  {"type":"table","title":"العلاقات","head":["السند","العلاقة","من يملك الخيار"],"rows":[
   ["قابل للاستدعاء","القيمة = العادي − قيمة خيار الاستدعاء","المُصدر"],
   ["قابل للطرح","القيمة = العادي + قيمة خيار الطرح","الحامل"],
   ["قابل للتحويل","القيمة = العادي + قيمة خيار التحويل","الحامل"]]},
  {"type":"note","t":"القاعدة: الخيار في يد المُصدر يخفض قيمة السند، والخيار في يد الحامل يرفعها. كل ما يلي في هذه الصفحة نتيجة لهذه الجملة."}],
 "en":[
  {"type":"p","t":"A bond with an embedded option is a plain bond plus or minus an option. A callable bond equals a straight bond minus the call option the issuer owns, and a putable bond equals a straight bond plus the put option the holder owns. Valuation therefore needs no new formula: value the straight bond, then adjust for the option's value."},
  {"type":"p","t":"The option is not traded separately, so its value cannot be read from the market directly: it comes from a tree or a simulation, or from a spread difference. That is where the option-adjusted spread comes from, separating credit spread from the cost of the option."},
  {"type":"table","title":"The relationships","head":["Bond","Relationship","Who owns the option"],"rows":[
   ["Callable","Value = straight - the call option's value","The issuer"],
   ["Putable","Value = straight + the put option's value","The holder"],
   ["Convertible","Value = straight + the conversion option's value","The holder"]]},
  {"type":"note","t":"The rule: an option held by the issuer lowers the bond's value and an option held by the holder raises it. Everything else on this page follows from that sentence."}]})

S.append({
 "h_ar":"التقييم على الشجرة","h_en":"Valuing on a tree",
 "ar":[
  {"type":"p","t":"في كل عقدة نحسب أولًا قيمة السند لو لم يُمارَس الخيار، ثم نطبّق شرط الخيار: في السند القابل للاستدعاء تُقارن القيمة بسعر الاستدعاء ويُؤخذ الأقل (لأن المُصدر يستدعي إن كان الاستدعاء أرخص له)، وفي القابل للطرح يُؤخذ الأكبر."},
  {"type":"calc","title":"القواعد","lines":[
   ["القابل للاستدعاء: V(عقدة) = الأقل بين (القيمة المحسوبة، سعر الاستدعاء)","—"],
   ["القابل للطرح: V(عقدة) = الأكبر بين (القيمة المحسوبة، سعر الطرح)","—"],
   ["ثم الاستقراء العكسي كما في السند العادي","—"],
   ["قيمة الخيار = قيمة السند العادي − قيمة القابل للاستدعاء","أو + للقابل للطرح"]]},
  {"type":"p","t":"والشرط يُطبَّق في تواريخ الاستدعاء أو الطرح فقط، لا في كل عقدة. وتفصيل مهم: الاستدعاء قد يكون بسعر اسمي أو بسعر يساوي الاسمي زائد علاوة، والعلاوة تتناقص مع الوقت عادةً، وهذا يغيّر النتيجة."},
  {"type":"note","t":"لا تُطبِّق شرط الخيار على القيمة النهائية فقط: الترتيب هو حساب القيمة ثم مقارنتها بسعر الممارسة في العقدة نفسها، ثم الانتقال للعقدة السابقة. عكس الترتيب يعطي قيمة خاطئة بلا أن يظهر خطأ في الحساب."}],
 "en":[
  {"type":"p","t":"At each node, first compute the bond's value as if the option were not exercised, then apply the option condition: for a callable bond, compare that value with the call price and take the lower, since the issuer calls when calling is cheaper for it; for a putable bond, take the higher."},
  {"type":"calc","title":"The rules","lines":[
   ["Callable: V(node) = the lower of the computed value and the call price","-"],
   ["Putable: V(node) = the higher of the computed value and the put price","-"],
   ["Then backward induction as for a plain bond","-"],
   ["Option value = straight value - callable value","or plus, for a putable"]]},
  {"type":"p","t":"The condition applies only on the call or put dates, not at every node. One detail matters: the call may be at par or at par plus a premium, and the premium usually steps down over time, which changes the result."},
  {"type":"note","t":"Do not apply the option condition to the final value alone: the order is to compute the value, compare it with the exercise price at that same node, then move to the previous node. Reversing the order gives a wrong value with no visible arithmetic error."}]})

S.append({
 "h_ar":"التقلب والعائد المعدَّل بالخيار","h_en":"Volatility and the OAS",
 "ar":[
  {"type":"p","t":"التقلب هو ما يعطي الخيار قيمته. فارتفاع تقلب أسعار الفائدة يرفع احتمال أن يكون الاستدعاء مفيدًا للمُصدر، فيرتفع سعر الخيار وينخفض سعر السند القابل للاستدعاء. والعكس في القابل للطرح: التقلب الأعلى يرفع قيمة الخيار للحامل فيرتفع سعره."},
  {"type":"calc","title":"العائد المعدَّل بالخيار","lines":[
   ["OAS = سبريد Z − تكلفة الخيار","للتعريف"],
   ["القابل للاستدعاء: الحامل بائع للخيار ← OAS أقل من سبريد Z","—"],
   ["القابل للطرح: الحامل مشترٍ للخيار ← OAS أعلى من سبريد Z","—"],
   ["OAS يقيس سبريد الائتمان بعد استبعاد أثر الخيار","للمقارنة بين سندات مختلفة الخيارات"]]},
  {"type":"p","t":"ولهذا لا تُقارن سبريدات Z بين سند قابل للاستدعاء وسند عادي: الأول يحمل تكلفة خيار تُخفي جزءًا من سبريد الائتمان. المقارنة العادلة تكون بـOAS، لأنها تفصل ما يُدفع مقابل الائتمان عمّا يُدفع مقابل الخيار."},
  {"type":"p","t":"والعلاقة بين التقلب وOAS عكسية في السند القابل للاستدعاء: تقلب أعلى يعني تكلفة خيار أعلى، وبسعر سوق ثابت يعني OAS أقل. فإذا ارتفع التقلب في السوق ولم يتغير السعر، فالسبريد الحقيقي المدفوع مقابل الائتمان انخفض."},
  {"type":"note","t":"احفظ الجملة بهذا الشكل: OAS هو السبريد الذي يجعل قيمة السند مساوية لسعره بعد إزالة أثر الخيار. وهو الأداة الصحيحة لمقارنة سندات تختلف في خياراتها وفي تقلبها."}],
 "en":[
  {"type":"p","t":"Volatility is what gives the option its value. Higher interest rate volatility raises the chance that calling pays the issuer, so the option is worth more and the callable bond is worth less. The reverse holds for a putable: higher volatility raises the holder's option and so the bond's price."},
  {"type":"calc","title":"The option-adjusted spread","lines":[
   ["OAS = the Z-spread - the option cost","by definition"],
   ["Callable: the holder is short the option, so OAS is below the Z-spread","-"],
   ["Putable: the holder is long the option, so OAS is above the Z-spread","-"],
   ["OAS measures credit spread after removing the option's effect","for comparing bonds with different options"]]},
  {"type":"p","t":"This is why Z-spreads are not compared across a callable and a straight bond: the callable carries an option cost that hides part of its credit spread. The fair comparison is on OAS, which separates what is paid for credit from what is paid for the option."},
  {"type":"p","t":"Volatility and the callable's OAS move in opposite directions: more volatility means a costlier option, which at an unchanged market price means a lower OAS. If volatility rises and the price does not move, the true spread paid for credit has fallen."},
  {"type":"note","t":"Keep the sentence in this form: OAS is the spread that makes the bond's model value equal its price once the option's effect is removed. It is the right tool for comparing bonds whose options and volatility differ."}]})

S.append({
 "h_ar":"المدة والتحدب","h_en":"Duration and convexity",
 "ar":[
  {"type":"p","t":"المدة الفعلية للسند بخيار أقل من المدة الفعلية للسند العادي، لأن الخيار يقطع جزءًا من الحركة السعرية: الاستدعاء يمنع الصعود، والطرح يمنع الهبوط. ولذلك تُقاس الحساسية أحيانًا بمدد من جهة واحدة، أو بمدد نقاط رئيسية، لتظهر عدم التماثل."},
  {"type":"table","title":"السلوك السعري","head":["السند","المدة الفعلية","التحدب"],"rows":[
   ["عادي","الأعلى","موجب"],
   ["قابل للاستدعاء","أقل، وتنخفض أكثر عند انخفاض الأسعار","سلبي قرب سعر الاستدعاء"],
   ["قابل للطرح","أقل، وتنخفض أكثر عند ارتفاع الأسعار","موجب، وأقوى عند سعر الطرح"]]},
  {"type":"p","t":"التحدب السلبي في القابل للاستدعاء يعني أن المكسب من انخفاض الأسعار محدود بينما الخسارة من ارتفاعها غير محدودة نسبيًا. وهذا هو سبب العائد الأعلى الذي يطلبه المستثمر مقابل قبول هذا الشكل من العائد."},
  {"type":"p","t":"وفي السندات القابلة للتحويل تُقاس المدة بطريقة مختلفة: للورقة سعر أرضي (قيمة السند العادي) وسقف علوي (قيمة التحويل)، فتكون حساسيتها للأسعار الفائدة عالية عندما يكون السهم ضعيفًا ومنخفضة عندما يكون السهم قويًا لأن السعر يتبع السهم."}],
 "en":[
  {"type":"p","t":"A bond with an option has a lower effective duration than the straight bond, because the option cuts off part of the price move: a call caps the upside and a put floors the downside. Sensitivity is therefore sometimes measured with one-sided durations, or with key rate durations, so the asymmetry shows."},
  {"type":"table","title":"Price behaviour","head":["Bond","Effective duration","Convexity"],"rows":[
   ["Straight","Highest","Positive"],
   ["Callable","Lower, and lower still when rates fall","Negative near the call price"],
   ["Putable","Lower, and lower still when rates rise","Positive, stronger at the put price"]]},
  {"type":"p","t":"Negative convexity in a callable means the gain from falling rates is limited while the loss from rising rates is comparatively open. That is the reason for the higher yield investors demand for accepting this return shape."},
  {"type":"p","t":"Convertibles are measured differently: the note has a price floor in its straight value and a ceiling in its conversion value, so its sensitivity to interest rates is high when the stock is weak and low when the stock is strong, since the price then follows the share."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"سند أجل سنتين، كوبون ٦٪، اسمي ١٠٠، قابل للاستدعاء بالسعر الاسمي في نهاية السنة الأولى. الشجرة: r₀ = ٤٪، r₁u = ٧٪، r₁d = ٥٪."},
  {"type":"calc","title":"السند العادي","lines":[
   ["عقدة الصعود: ١٠٦ ÷ ١٫٠٧","٩٩٫٠٦٥"],
   ["عقدة الهبوط: ١٠٦ ÷ ١٫٠٥","١٠٠٫٩٥٢"],
   ["الجذر: [٠٫٥ × ١٠٥٫٠٦٥ + ٠٫٥ × ١٠٦٫٩٥٢] ÷ ١٫٠٤","١٠١٫٩٣٢"]]},
  {"type":"calc","title":"السند القابل للاستدعاء","lines":[
   ["عقدة الصعود: ٩٩٫٠٦٥ أقل من ١٠٠ ← لا استدعاء","٩٩٫٠٦٥"],
   ["عقدة الهبوط: ١٠٠٫٩٥٢ أعلى من ١٠٠ ← استدعاء","١٠٠٫٠٠٠"],
   ["الجذر: [٠٫٥ × (٩٩٫٠٦٥ + ٦) + ٠٫٥ × (١٠٠ + ٦)] ÷ ١٫٠٤","١٠١٫٤٧٤"],
   ["قيمة خيار الاستدعاء = ١٠١٫٩٣٢ − ١٠١٫٤٧٤","٠٫٤٥٨"]]},
  {"type":"calc","title":"المدة الفعلية بإزاحة ١٠ نقاط أساس","lines":[
   ["عند +١٠ نقاط: الجذر","١٠١٫٣٣١"],
   ["عند −١٠ نقاط: الجذر","١٠١٫٦١٦"],
   ["المدة = (١٠١٫٦١٦ − ١٠١٫٣٣١) ÷ (٢ × ١٠١٫٤٧٤ × ٠٫٠٠١)","١٫٤٠"],
   ["المدة الفعلية للسند العادي بالأسلوب نفسه","١٫٨٥"]]},
  {"type":"calc","title":"السبريد المعدَّل","lines":[
   ["سبريد Z للسند القابل للاستدعاء","٦٠ نقطة"],
   ["تكلفة الخيار","٢٥ نقطة"],
   ["OAS = ٦٠ − ٢٥","٣٥ نقطة"],
   ["لو كان السند قابلًا للطرح بالسبريد نفسه","OAS = ٦٠ + ٢٥ = ٨٥ نقطة"]]},
  {"type":"note","t":"لاحظ الرقمين معًا: المدة انخفضت من ١٫٨٥ إلى ١٫٤٠ لأن الاستدعاء قطع جزءًا من الحركة، والسبريد المعدَّل ٣٥ نقطة هو ما يُقارن به سند آخر، لا ٦٠ نقطة."}],
 "en":[
  {"type":"p","t":"A two-year bond, 6% coupon, par 100, callable at par at the end of year one. The tree: r0 = 4%, r1u = 7%, r1d = 5%."},
  {"type":"calc","title":"The straight bond","lines":[
   ["The up node: 106 / 1.07","99.065"],
   ["The down node: 106 / 1.05","100.952"],
   ["The root: [0.5 x 105.065 + 0.5 x 106.952] / 1.04","101.932"]]},
  {"type":"calc","title":"The callable bond","lines":[
   ["The up node: 99.065 is below 100, so no call","99.065"],
   ["The down node: 100.952 is above 100, so it is called","100.000"],
   ["The root: [0.5 x (99.065 + 6) + 0.5 x (100 + 6)] / 1.04","101.474"],
   ["The call option value, 101.932 - 101.474","0.458"]]},
  {"type":"calc","title":"Effective duration on a 10 basis point shift","lines":[
   ["At +10 basis points, the root","101.331"],
   ["At -10 basis points, the root","101.616"],
   ["Duration = (101.616 - 101.331) / (2 x 101.474 x 0.001)","1.40"],
   ["The straight bond's effective duration, same method","1.85"]]},
  {"type":"calc","title":"The adjusted spread","lines":[
   ["The callable bond's Z-spread","60 basis points"],
   ["The option cost","25 basis points"],
   ["OAS = 60 - 25","35 basis points"],
   ["If the bond were putable at the same Z-spread","OAS = 60 + 25 = 85 basis points"]]},
  {"type":"note","t":"Note the two numbers together: duration fell from 1.85 to 1.40 because the call cut off part of the price move, and 35 basis points is what gets compared with another bond, not 60."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["قابل للاستدعاء = عادي − خيار الاستدعاء. قابل للطرح = عادي + خيار الطرح.","في كل عقدة: احسب ثم قارن بسعر الممارسة وخذ الأقل للاستدعاء والأكبر للطرح.","ارتفاع التقلب يخفض القابل للاستدعاء ويرفع القابل للطرح.","OAS = سبريد Z − تكلفة الخيار.","OAS للقابل للاستدعاء أقل من سبريد Z، وللقابل للطرح أعلى.","المدة الفعلية للسند بخيار أقل من العادي.","القابل للاستدعاء تحدب سلبي قرب سعر الاستدعاء.","مدد جهة واحدة ومدد نقاط رئيسية تُظهر عدم التماثل.","قيمة التحويل = سعر السهم × نسبة التحويل.","سعر التحويل = الاسمي ÷ نسبة التحويل.","علاوة التحويل = سعر السند ÷ قيمة التحويل − ١.","السند العائم المسقَّف أقل قيمة من العائم العادي، والمُغطّى بأرضية أعلى."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["قيمة السند العادي","١٠١٫٩٣٢"],
   ["قيمة القابل للاستدعاء","١٠١٫٤٧٤"],
   ["قيمة خيار الاستدعاء","٠٫٤٥٨"],
   ["المدة الفعلية للقابل للاستدعاء","١٫٤٠"],
   ["المدة الفعلية للعادي","١٫٨٥"],
   ["OAS للقابل للاستدعاء","٣٥ نقطة أساس"]]}],
 "en":[
  {"type":"ul","items":["Callable = straight - the call option. Putable = straight + the put option.","At each node: compute, compare with the exercise price, take the lower for a call and the higher for a put.","Higher volatility lowers a callable and raises a putable.","OAS = the Z-spread - the option cost.","A callable's OAS is below its Z-spread and a putable's is above.","Effective duration is lower than the straight bond's.","A callable has negative convexity near the call price.","One-sided durations and key rate durations show the asymmetry.","Conversion value = share price x conversion ratio.","Conversion price = par / conversion ratio.","Conversion premium = bond price / conversion value - 1.","A capped floater is worth less than a plain floater, and a floored one more."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Straight bond value","101.932"],
   ["Callable bond value","101.474"],
   ["Call option value","0.458"],
   ["Callable effective duration","1.40"],
   ["Straight effective duration","1.85"],
   ["Callable OAS","35 basis points"]]}]})

AR = {
 "title":"تقييم السندات ذات الخيارات المدمجة",
 "sub":"المستوى الثاني · الدخل الثابت — السند القابل للاستدعاء والطرح، والتقييم على الشجرة، وأثر التقلب، والعائد المعدَّل بالخيار، والمدة والتحدب، والسندات القابلة للتحويل، بمثال رقمي كامل.",
 "tree":[
  {"t":"العلاقات","kids":["قابل للاستدعاء","قابل للطرح","قابل للتحويل","من يملك الخيار"]},
  {"t":"التقييم","kids":["شرط الخيار في العقدة","الاستقراء العكسي","سعر الممارسة","قيمة الخيار"]},
  {"t":"التقلب","kids":["قيمة الخيار","OAS","سبريد Z","المقارنة العادلة"]},
  {"t":"المخاطر","kids":["المدة الفعلية","التحدب","مدد جهة واحدة","مدد نقاط رئيسية"]},
  {"t":"التحويل","kids":["نسبة التحويل","قيمة التحويل","السعر الأرضي","العلاوة"]}],
 "mcq":[
  {"q":"السند القابل للاستدعاء يساوي:","opts":["عادي + خيار","عادي − خيار الاستدعاء","خيار فقط","عادي بلا تعديل"],"a":1,"why":"المُصدر يملك الخيار."},
  {"q":"في عقدة الاستدعاء نأخذ:","opts":["الأعلى","الأقل بين القيمة وسعر الاستدعاء","المتوسط","القيمة المحسوبة دائمًا"],"a":1,"why":"يُستدعى إن كان أرخص للمُصدر."},
  {"q":"قيمة خيار الاستدعاء في المثال:","opts":["٠٫٤٥٨","١٫٠","٢٥","٦٠"],"a":0,"why":"١٠١٫٩٣٢ − ١٠١٫٤٧٤."},
  {"q":"ارتفاع التقلب:","opts":["يرفع القابل للاستدعاء","يخفض القابل للاستدعاء ويرفع القابل للطرح","يخفض الاثنين","لا أثر"],"a":1,"why":"قيمة الخيار ترتفع."},
  {"q":"OAS =","opts":["سبريد Z + تكلفة الخيار","سبريد Z − تكلفة الخيار","سبريد Z دائمًا","سبريد المقايضة"],"a":1,"why":"التعريف."},
  {"q":"OAS للقابل للاستدعاء:","opts":["أعلى من سبريد Z","أقل من سبريد Z","مساوٍ له","صفر"],"a":1,"why":"الحامل بائع للخيار."},
  {"q":"سبريد Z ٦٠ وتكلفة الخيار ٢٥. OAS:","opts":["٨٥","٣٥","٦٠","٢٥"],"a":1,"why":"٦٠ − ٢٥."},
  {"q":"المدة الفعلية للقابل للاستدعاء مقابل العادي:","opts":["أعلى","أقل","مساوية","دائمًا صفر"],"a":1,"why":"الخيار يقطع جزءًا من الحركة."},
  {"q":"تحدب السند القابل للاستدعاء قرب سعر الاستدعاء:","opts":["موجب","سلبي","صفر تمامًا","لا معنى له"],"a":1,"why":"السقف يحدّ المكسب."},
  {"q":"قيمة التحويل =","opts":["سعر السهم × نسبة التحويل","الاسمي ÷ نسبة التحويل","سعر السند × النسبة","الاسمي × النسبة"],"a":0,"why":"قيمة الأسهم المستلمة."},
  {"q":"سعر التحويل =","opts":["الاسمي ÷ نسبة التحويل","نسبة التحويل × السهم","قيمة التحويل − السند","السند ÷ السهم"],"a":0,"why":"السعر المدفوع للسهم."},
  {"q":"السند العائم المُغطّى بأرضية:","opts":["أقل من العائم العادي","أعلى من العائم العادي","مساوٍ له","بلا قيمة"],"a":1,"why":"الأرضية تحمي الحامل."}]}

EN = {
 "title":"Valuation and analysis of bonds with embedded options",
 "sub":"Level II · Fixed income — callable and putable bonds, valuation on a tree, the effect of volatility, the option-adjusted spread, duration and convexity, and convertibles, with a full worked example.",
 "tree":[
  {"t":"Relationships","kids":["Callable","Putable","Convertible","Who owns the option"]},
  {"t":"Valuation","kids":["The option condition","Backward induction","Exercise price","Option value"]},
  {"t":"Volatility","kids":["Option value","OAS","Z-spread","Fair comparison"]},
  {"t":"Risk","kids":["Effective duration","Convexity","One-sided durations","Key rate durations"]},
  {"t":"Conversion","kids":["Conversion ratio","Conversion value","The floor","The premium"]}],
 "mcq":[
  {"q":"A callable bond equals:","opts":["Straight + an option","Straight - the call option","The option alone","Straight with no adjustment"],"a":1,"why":"The issuer owns the option."},
  {"q":"At a call node we take:","opts":["The higher value","The lower of the value and the call price","The average","The computed value always"],"a":1,"why":"It is called when that is cheaper for the issuer."},
  {"q":"The call option value in the example:","opts":["0.458","1.0","25","60"],"a":0,"why":"101.932 - 101.474."},
  {"q":"Higher volatility:","opts":["Raises a callable","Lowers a callable and raises a putable","Lowers both","Has no effect"],"a":1,"why":"The option is worth more."},
  {"q":"OAS equals:","opts":["The Z-spread + the option cost","The Z-spread - the option cost","The Z-spread always","The swap spread"],"a":1,"why":"The definition."},
  {"q":"A callable's OAS is:","opts":["Above its Z-spread","Below its Z-spread","Equal to it","Zero"],"a":1,"why":"The holder is short the option."},
  {"q":"A Z-spread of 60 and an option cost of 25. The OAS:","opts":["85","35","60","25"],"a":1,"why":"60 - 25."},
  {"q":"Callable effective duration against the straight bond:","opts":["Higher","Lower","Equal","Always zero"],"a":1,"why":"The option cuts off part of the move."},
  {"q":"A callable's convexity near the call price is:","opts":["Positive","Negative","Exactly zero","Meaningless"],"a":1,"why":"The cap limits the gain."},
  {"q":"Conversion value equals:","opts":["Share price x conversion ratio","Par / conversion ratio","Bond price x the ratio","Par x the ratio"],"a":0,"why":"The value of the shares received."},
  {"q":"Conversion price equals:","opts":["Par / conversion ratio","The ratio x the share price","Conversion value - the bond","Bond / share"],"a":0,"why":"The price paid per share."},
  {"q":"A floored floater compared with a plain floater is worth:","opts":["Less","More","The same","Nothing"],"a":1,"why":"The floor protects the holder."}]}

out = {
 "slug":"cf2-28",
 "crumb_ar":"المستوى الثاني · الدخل الثابت",
 "crumb_en":"Level II · Fixed income",
 "chips":[["الفكرة ببساطة","The idea"],["التقييم على الشجرة","On a tree"],["التقلب وOAS","Volatility and OAS"],["المدة والتحدب","Duration"],["مثال كامل","Full example"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-28.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
