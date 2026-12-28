# -*- coding: utf-8 -*-
import json, os
CH = [['الفكرة ببساطة','The idea'],['القواعد','The rules'],['مثال تطبيقي','Applied example'],['أخطاء شائعة','Common mistakes'],['أسئلة','Questions']]
def dump(slug, crumb_ar, crumb_en, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, secs, mcq_ar, mcq_en, src_ar, src_en):
    d = {"slug":slug,"crumb_ar":crumb_ar,"crumb_en":crumb_en,"chips":CH,"sections":secs,
         "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
         "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
         "source_ar":src_ar,"source_en":src_en}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), len(mcq_ar), len(mcq_en), len(secs))
SRC_AR = "مسار FMVA لشهادة CFI — %s. الشرح والأمثلة والأسئلة من تأليفنا، ولا ننقل مواد CFI ولا أسئلتها، ولا ندّعي أننا نمنح شهادة CFI. تفاصيل المسار والرسوم تُقرأ من موقع CFI الرسمي: https://corporatefinanceinstitute.com/"
SRC_EN = "The CFI FMVA path - %s. Explanations, examples and questions are ours; we reproduce no CFI material or questions and we do not award the CFI certificate. Path details and fees are read from CFI's official site: https://corporatefinanceinstitute.com/"
CR_AR = "مسار FMVA · النمذجة المالية"; CR_EN = "FMVA path · Financial modeling"

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"توقع الإيراد ليس رقمًا تُختاره، بل محرك تُختبره: كمية × سعر، أو عدد عملاء × متوسط إنفاق، أو طاقة إنتاج × نسبة استخدام. المحرك يجعل التوقع قابلًا للنقاش."},
 {"type":"table","title":"ثلاثة أساليب","head":["الأسلوب","متى يُستخدم"],"rows":[
  ["نمو سنوي","شركة مستقرة بلا بيانات تفصيلية"],
  ["محركات","بيانات كمية وسعر متاحة"],
  ["حصة سوق","سوق محدد ومعروف الحجم"]]},
 {"type":"note","t":"قاعدة: أي توقع بلا قيد طاقة أو سوق هو أمنية. النموذج الذي يفترض نموًا ٣٠٪ لخمس سنوات بلا استثمار إضافي يخالف نفسه."}],
 "en":[{"type":"p","t":"A revenue forecast is not a number you choose but a driver you test: quantity x price, or customers x average spend, or capacity x utilisation. A driver makes the forecast discussable."},
 {"type":"table","title":"Three approaches","head":["Approach","When it is used"],"rows":[
  ["Annual growth","A stable company with no granular data"],
  ["Drivers","Volume and price data are available"],
  ["Market share","A defined market with a known size"]]},
 {"type":"note","t":"The rule: a forecast with no capacity or market constraint is a wish. A model assuming 30% growth for five years with no added investment contradicts itself."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"التكلفة تُفصل إلى متغيرة وثابتة، لأن سلوكها مختلف عند تغير الحجم. المتغيرة تتحرك مع الكمية، والثابتة تبقى في مدى معين ثم تقفز."},
 {"type":"table","title":"السلوك","head":["النوع","السلوك عند نمو الحجم"],"rows":[
  ["متغيرة","تزيد بنسبة الحجم"],
  ["ثابتة","تبقى حتى حد الطاقة"],
  ["مختلطة","جزء ثابت وجزء متغير"],
  ["مقفزة","ترتفع بخطوة عند إضافة طاقة"]]},
 {"type":"p","t":"والرفع التشغيلي نتيجة هذا الفصل: كلما زادت نسبة الثابتة، زاد أثر تغير الإيراد على الربح. وهذا يفسر لماذا تنهار أرباح بعض الشركات عند انخفاض بسيط في المبيعات."},
 {"type":"note","t":"وسؤال متكرر: هل يُفترض تحسن الهامش كل سنة؟ لا بلا سبب. تحسن الهامش يحتاج وفورات حجم أو تغيير مزيج أو انخفاض تكلفة، وإلا فهو تحسين على الورق."}],
 "en":[{"type":"p","t":"Cost is split into variable and fixed because they behave differently as volume changes. Variable cost moves with quantity, and fixed cost stays within a range and then steps up."},
 {"type":"table","title":"The behaviour","head":["Type","Behaviour as volume grows"],"rows":[
  ["Variable","Rises with volume"],
  ["Fixed","Stays until a capacity limit"],
  ["Mixed","A fixed part and a variable part"],
  ["Step","Rises in a step when capacity is added"]]},
 {"type":"p","t":"Operating leverage follows from that split: the higher the fixed share, the larger the effect of a change in revenue on profit. That explains why some companies' profits collapse on a small fall in sales."},
 {"type":"note","t":"A recurring question: is margin improvement assumed every year? Not without a cause. Improving the margin needs economies of scale, a mix change or a lower cost, otherwise it is improvement on paper."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"السنة الحالية: ٥٠٬٠٠٠ وحدة بسعر ٢٠٠، والتكلفة المتغيرة ٦٠٪، والتكاليف الثابتة ٢٬٢٠٠٬٠٠٠. الخطة: كمية +١٠٪ وسعر +٢٪."},
 {"type":"calc","title":"السنة القادمة","lines":[
  ["الكمية الجديدة = ٥٠٬٠٠٠ × ١٫١","٥٥٬٠٠٠ وحدة"],
  ["السعر الجديد = ٢٠٠ × ١٫٠٢","٢٠٤"],
  ["الإيراد = ٥٥٬٠٠٠ × ٢٠٤","١١٬٢٢٠٬٠٠٠"],
  ["التكلفة المتغيرة ٦٠٪","(٦٬٧٣٢٬٠٠٠)"],
  ["الهامش الإجمالي","٤٬٤٨٨٬٠٠٠"]]},
 {"type":"calc","title":"الربح والهامش","lines":[
  ["التكاليف الثابتة","(٢٬٢٠٠٬٠٠٠)"],
  ["EBITDA","٢٬٢٨٨٬٠٠٠"],
  ["هامش EBITDA = ٢٬٢٨٨ ÷ ١١٬٢٢٠","٢٠٫٤٪"],
  ["السنة الحالية: ٢٬٠٠٠٬٠٠٠ على ١٠٬٠٠٠٬٠٠٠","٢٠٪"],
  ["التحسن","من الرفع التشغيلي"]]},
 {"type":"note","t":"القراءة: الإيراد زاد ١٢٫٢٪ وEBITDA زاد ١٤٫٤٪ لأن التكاليف الثابتة لم تتغير. هذا هو الرفع التشغيلي، وهو يعمل في الاتجاهين عند انخفاض المبيعات."}],
 "en":[{"type":"p","t":"Current year: 50,000 units at 200, variable cost 60% and fixed costs 2,200,000. The plan: volume up 10% and price up 2%."},
 {"type":"calc","title":"Next year","lines":[
  ["New volume = 50,000 x 1.1","55,000 units"],
  ["New price = 200 x 1.02","204"],
  ["Revenue = 55,000 x 204","11,220,000"],
  ["Variable cost at 60%","(6,732,000)"],
  ["Gross margin","4,488,000"]]},
 {"type":"calc","title":"Profit and margin","lines":[
  ["Fixed costs","(2,200,000)"],
  ["EBITDA","2,288,000"],
  ["EBITDA margin = 2,288 / 11,220","20.4%"],
  ["Current year: 2,000,000 on 10,000,000","20%"],
  ["The improvement","From operating leverage"]]},
 {"type":"note","t":"The reading: revenue rose 12.2% and EBITDA 14.4% because fixed costs did not move. That is operating leverage, and it works both ways when sales fall."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["نمو بلا قيد طاقة","قيد طاقة وسوق"],
  ["تحسن هامش تلقائي","سبب محدد"],
  ["تكلفة كلها متغيرة","فصل متغيرة وثابتة"],
  ["إيراد بلا كمية وسعر","محرك واضح"],
  ["إهمال الرفع التشغيلي","أثره في الأرباح"]]},
 {"type":"p","t":"واحفظ أن التوقع الجيد يُقرأ من أسفل لأعلى: الكمية من الطاقة أو السوق، والسعر من القدرة التسعيرية، والتكلفة من سلوكها."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Growth with no capacity limit","A capacity and market constraint"],
  ["Automatic margin improvement","A specific cause"],
  ["All cost treated as variable","Split variable and fixed"],
  ["Revenue with no volume and price","A clear driver"],
  ["Operating leverage ignored","Its effect on profit"]]},
 {"type":"p","t":"Remember that a good forecast reads bottom up: volume from capacity or market, price from pricing power, and cost from its behaviour."}]})

dump('cf4-11', CR_AR, CR_EN, "توقع الإيرادات والتكاليف", "المحركات، وسلوك التكلفة، والرفع التشغيلي",
 "Forecasting revenue and costs", "Drivers, cost behaviour, and operating leverage",
 [{"t":"الأساليب","kids":["نمو","محركات","حصة سوق"]},{"t":"التكلفة","kids":["متغيرة","ثابتة","مختلطة","مقفزة"]},{"t":"الأثر","kids":["رفع تشغيلي","هامش","طاقة"]}],
 [{"t":"Approaches","kids":["Growth","Drivers","Market share"]},{"t":"Cost","kids":["Variable","Fixed","Mixed","Step"]},{"t":"Effect","kids":["Operating leverage","Margin","Capacity"]}],
 S,
 [{"q":"التوقع الجيد يبدأ من:","opts":["المحرك","النتيجة","الهامش","المضاعف"],"a":0,"why":"كمية × سعر."},
  {"q":"٥٠٬٠٠٠ × ١٫١ يساوي:","opts":["٥٥٬٠٠٠","٥٤٬٠٠٠","٦٠٬٠٠٠","٥٢٬٥٠٠"],"a":0,"why":"الكمية الجديدة."},
  {"q":"٢٠٠ × ١٫٠٢ يساوي:","opts":["٢٠٤","٢٠٢","٢١٠","٢٠٦"],"a":0,"why":"السعر الجديد."},
  {"q":"٥٥٬٠٠٠ × ٢٠٤ يساوي:","opts":["١١٬٢٢٠٬٠٠٠","١١٬٠٠٠٬٠٠٠","١٠٬٥٠٠٬٠٠٠","١٢٬٢٠٠٬٠٠٠"],"a":0,"why":"الإيراد."},
  {"q":"٤٠٪ من ١١٬٢٢٠٬٠٠٠ تساوي:","opts":["٤٬٤٨٨٬٠٠٠","٤٬٢٠٠٬٠٠٠","٤٬٦٠٠٬٠٠٠","٤٬٠٠٠٬٠٠٠"],"a":0,"why":"الهامش الإجمالي."},
  {"q":"٤٬٤٨٨٬٠٠٠ − ٢٬٢٠٠٬٠٠٠ يساوي:","opts":["٢٬٢٨٨٬٠٠٠","٢٬٠٠٠٬٠٠٠","٢٬٤٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠"],"a":0,"why":"EBITDA."},
  {"q":"الرفع التشغيلي يعني:","opts":["أثر أكبر للإيراد عند ثبات التكاليف","تكلفة متغيرة أعلى","هامش أقل","لا أثر"],"a":0,"why":"نسبة الثابتة."},
  {"q":"تحسن الهامش بلا سبب:","opts":["تحسين على الورق","مقبول","مطلوب","دقيق"],"a":0,"why":"يحتاج سببًا."}],
 [{"q":"A good forecast starts from:","opts":["The driver","The result","The margin","The multiple"],"a":0,"why":"Quantity x price."},
  {"q":"50,000 x 1.1 equals:","opts":["55,000","54,000","60,000","52,500"],"a":0,"why":"The new volume."},
  {"q":"200 x 1.02 equals:","opts":["204","202","210","206"],"a":0,"why":"The new price."},
  {"q":"55,000 x 204 equals:","opts":["11,220,000","11,000,000","10,500,000","12,200,000"],"a":0,"why":"Revenue."},
  {"q":"40% of 11,220,000 equals:","opts":["4,488,000","4,200,000","4,600,000","4,000,000"],"a":0,"why":"The gross margin."},
  {"q":"4,488,000 - 2,200,000 equals:","opts":["2,288,000","2,000,000","2,400,000","1,800,000"],"a":0,"why":"EBITDA."},
  {"q":"Operating leverage means:","opts":["A larger revenue effect when costs are fixed","Higher variable cost","A lower margin","No effect"],"a":0,"why":"The fixed share."},
  {"q":"Margin improvement with no cause is:","opts":["Improvement on paper","Acceptable","Required","Precise"],"a":0,"why":"It needs a cause."}],
 SRC_AR % "توقع الإيرادات والتكاليف", SRC_EN % "forecasting revenue and costs")

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"النمو يحتاج نقدًا: مخزون أكبر، ومدينين أكثر، وأصولًا جديدة. والنموذج الذي يتوقع نموًا بلا هذا الاستثمار يتوقع معجزة لا خطة."},
 {"type":"table","title":"ثلاثة روابط","head":["الرابط","المحرك"],"rows":[
  ["رأس المال العامل","أيام التحصيل والمخزون والسداد"],
  ["الإنفاق الرأسمالي","نسبة من الإيراد أو خطة مشروعات"],
  ["الإهلاك","نسبة من رصيد الأصول"]]},
 {"type":"note","t":"قاعدة: النمو بلا إنفاق رأسمالي ولا رأس مال عامل إضافي يفترض أن الشركة تنتج أكثر بنفس الأصول ونفس دورة التحصيل، وهذا يخالف الواقع في معظم القطاعات."}],
 "en":[{"type":"p","t":"Growth needs cash: more inventory, more receivables and new assets. A model that forecasts growth without that investment forecasts a miracle rather than a plan."},
 {"type":"table","title":"Three links","head":["Link","Driver"],"rows":[
  ["Working capital","Collection, inventory and payment days"],
  ["Capital expenditure","A share of revenue or a project plan"],
  ["Depreciation","A percentage of the asset balance"]]},
 {"type":"note","t":"The rule: growth with no capital expenditure and no extra working capital assumes the company produces more with the same assets and the same collection cycle, which contradicts reality in most sectors."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"رأس المال العامل يُبنى بالأيام، والأصول الثابتة بدورة، والإهلاك بنسبة من الرصيد. الروابط الثلاثة تجعل النموذج يتصرف كشركة لا كجدول."},
 {"type":"table","title":"الدورة الكاملة","head":["السطر","المعادلة"],"rows":[
  ["رصيد افتتاحي","من السنة السابقة"],
  ["إنفاق رأسمالي","من خطة أو نسبة"],
  ["إهلاك","الرصيد × المعدل"],
  ["رصيد ختامي","افتتاحي + إنفاق − إهلاك"],
  ["التغير في رأس المال العامل","الرصيد الجديد − القديم"]]},
 {"type":"p","t":"ويفرَّق بين إنفاق الصيانة وإنفاق النمو: الأول يحفظ الطاقة القائمة، والثاني يضيف طاقة. ومن يخلط بينهما لا يعرف هل النمو ممول أم مستهلك."},
 {"type":"note","t":"وسؤال متكرر: هل الإهلاك يُحسب على الرصيد الافتتاحي أم على المتوسط؟ على الافتتاحي أبسط وأقل إثارة للحلقية، وعلى المتوسط أدق إن كان الإنفاق موزعًا خلال السنة."}],
 "en":[{"type":"p","t":"Working capital is built in days, fixed assets as a roll-forward, and depreciation as a percentage of the balance. The three links make the model behave like a company rather than a table."},
 {"type":"table","title":"The full roll-forward","head":["Line","Formula"],"rows":[
  ["Opening balance","From the prior year"],
  ["Capital expenditure","From a plan or a percentage"],
  ["Depreciation","Balance x rate"],
  ["Closing balance","Opening + capex - depreciation"],
  ["The change in working capital","The new balance less the old"]]},
 {"type":"p","t":"Maintenance capex is separated from growth capex: the first preserves existing capacity and the second adds it. Mixing them leaves no way to know whether growth is funded or consumed."},
 {"type":"note","t":"A recurring question: is depreciation computed on the opening or the average balance? On the opening it is simpler and less circular; on the average it is more accurate where spending is spread through the year."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"أصول ثابتة افتتاحية ١٠٬٠٠٠٬٠٠٠، إنفاق رأسمالي ١٬٢٠٠٬٠٠٠، معدل الإهلاك ٥٪ من الرصيد الافتتاحي."},
 {"type":"calc","title":"دورة الأصول","lines":[
  ["الافتتاحي","١٠٬٠٠٠٬٠٠٠"],
  ["+ إنفاق رأسمالي","١٬٢٠٠٬٠٠٠"],
  ["− إهلاك ٥٪ × ١٠٬٠٠٠٬٠٠٠","(٥٠٠٬٠٠٠)"],
  ["الختامي","١٠٬٧٠٠٬٠٠٠"],
  ["إهلاك السنة التالية ٥٪ × ١٠٬٧٠٠٬٠٠٠","٥٣٥٬٠٠٠"]]},
 {"type":"p","t":"وفي رأس المال العامل: الإيراد ١١٬٢٢٠٬٠٠٠ بأيام تحصيل ٥٤٫٧٥ يومًا، والتكلفة ٦٬٧٣٢٬٠٠٠ بأيام مخزون ٧٣ يومًا وسداد ٥٤٫٧٥ يومًا."},
 {"type":"calc","title":"أرصدة رأس المال العامل","lines":[
  ["المدينون = ٥٤٫٧٥ ÷ ٣٦٥ × ١١٬٢٢٠٬٠٠٠","١٬٦٨٢٬٩٥٩"],
  ["المخزون = ٧٣ ÷ ٣٦٥ × ٦٬٧٣٢٬٠٠٠","١٬٣٤٦٬٤٠٠"],
  ["الدائنون = ٥٤٫٧٥ ÷ ٣٦٥ × ٦٬٧٣٢٬٠٠٠","١٬٠٠٩٬٨٠٠"],
  ["رأس المال العامل الصافي","١٬٠١٩٬٥٥٩"],
  ["التغير عن ٨٥٠٬٠٠٠","+١٦٩٬٥٥٩ نقدًا محتجزًا"]]},
 {"type":"note","t":"القراءة: النمو أضاف ١٦٩٬٥٥٩ إلى رأس المال العامل و١٬٢٠٠٬٠٠٠ إنفاقًا. النموذج الذي يتجاهل هذين الرقمين يبالغ في النقد المتاح دائمًا."}],
 "en":[{"type":"p","t":"Opening fixed assets 10,000,000, capital expenditure 1,200,000, and a depreciation rate of 5% of the opening balance."},
 {"type":"calc","title":"The asset roll-forward","lines":[
  ["Opening","10,000,000"],
  ["+ Capital expenditure","1,200,000"],
  ["- Depreciation at 5% x 10,000,000","(500,000)"],
  ["Closing","10,700,000"],
  ["Next year's depreciation at 5% x 10,700,000","535,000"]]},
 {"type":"p","t":"And in working capital: revenue 11,220,000 at 54.75 collection days, and cost 6,732,000 at 73 inventory days and 54.75 payment days."},
 {"type":"calc","title":"Working capital balances","lines":[
  ["Receivables = 54.75 / 365 x 11,220,000","1,682,959"],
  ["Inventory = 73 / 365 x 6,732,000","1,346,400"],
  ["Payables = 54.75 / 365 x 6,732,000","1,009,800"],
  ["Net working capital","1,019,559"],
  ["The change from 850,000","+169,559 of cash tied up"]]},
 {"type":"note","t":"The reading: growth added 169,559 to working capital and 1,200,000 of capital expenditure. A model that ignores both always overstates available cash."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["نمو بلا إنفاق","إنفاق ورأس مال عامل"],
  ["إهلاك بلا دورة أصول","دورة كاملة"],
  ["خلط صيانة ونمو","فصل النوعين"],
  ["رأس مال عامل بنسبة ثابتة","أيام"],
  ["تجاهل التغير في رأس المال العامل","يُخصم من النقد"]]},
 {"type":"p","t":"واحفظ أن النمو له فاتورة: إنفاق رأسمالي ورأس مال عامل. ومن لا يدفعها في النموذج يدفعها العميل في الواقع."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Growth with no spending","Capex and working capital"],
  ["Depreciation with no asset roll-forward","A full roll-forward"],
  ["Mixing maintenance and growth capex","Separate the two"],
  ["Working capital on a fixed percentage","Days"],
  ["Ignoring the change in working capital","Deduct it from cash"]]},
 {"type":"p","t":"Remember that growth has an invoice: capital expenditure and working capital. Whoever does not pay it in the model pays it in reality."}]})

dump('cf4-12', CR_AR, CR_EN, "رأس المال العامل والأصول الثابتة والإهلاك", "الأيام، ودورة الأصول، وفصل الصيانة عن النمو",
 "Working capital, capital assets and depreciation", "Days, the asset roll-forward, and separating maintenance from growth",
 [{"t":"الروابط","kids":["أيام","إنفاق","إهلاك"]},{"t":"الدورة","kids":["افتتاحي","إنفاق","إهلاك","ختامي"]},{"t":"الأنواع","kids":["صيانة","نمو","نقد محتجز"]}],
 [{"t":"Links","kids":["Days","Capex","Depreciation"]},{"t":"Roll-forward","kids":["Opening","Capex","Depreciation","Closing"]},{"t":"Kinds","kids":["Maintenance","Growth","Trapped cash"]}],
 S,
 [{"q":"النمو يحتاج:","opts":["إنفاقًا ورأس مال عامل","لا شيء","هامشًا أعلى فقط","سعرًا أعلى فقط"],"a":0,"why":"فاتورة النمو."},
  {"q":"١٠٬٠٠٠٬٠٠٠ + ١٬٢٠٠٬٠٠٠ − ٥٠٠٬٠٠٠ يساوي:","opts":["١٠٬٧٠٠٬٠٠٠","١١٬٢٠٠٬٠٠٠","١٠٬٥٠٠٬٠٠٠","٩٬٥٠٠٬٠٠٠"],"a":0,"why":"الرصيد الختامي."},
  {"q":"٥٪ من ١٠٬٧٠٠٬٠٠٠ تساوي:","opts":["٥٣٥٬٠٠٠","٥٠٠٬٠٠٠","٥٥٠٬٠٠٠","٤٥٠٬٠٠٠"],"a":0,"why":"إهلاك السنة التالية."},
  {"q":"المدينون بأيام ٥٤٫٧٥ على إيراد ١١٬٢٢٠٬٠٠٠:","opts":["١٬٦٨٢٬٩٥٩","١٬٥٠٠٬٠٠٠","١٬٣٤٦٬٤٠٠","١٬٠٠٩٬٨٠٠"],"a":0,"why":"أيام ÷ ٣٦٥ × الإيراد."},
  {"q":"المخزون بأيام ٧٣ على تكلفة ٦٬٧٣٢٬٠٠٠:","opts":["١٬٣٤٦٬٤٠٠","١٬٦٨٢٬٩٥٩","١٬٠٠٩٬٨٠٠","٩٠٠٬٠٠٠"],"a":0,"why":"أيام ÷ ٣٦٥ × التكلفة."},
  {"q":"إنفاق الصيانة يختلف عن إنفاق النمو في أنه:","opts":["يحفظ الطاقة القائمة","يضيف طاقة","لا يُسجل","يُصرف فورًا"],"a":0,"why":"وظيفة مختلفة."},
  {"q":"التغير في رأس المال العامل:","opts":["يُخصم من النقد المتاح","يُضاف","يُهمل","يُضاعف"],"a":0,"why":"نقد محتجز."},
  {"q":"الإهلاك على الرصيد الافتتاحي:","opts":["أبسط وأقل حلقية","أدق دائمًا","خطأ","ممنوع"],"a":0,"why":"اختيار عملي."}],
 [{"q":"Growth needs:","opts":["Capex and working capital","Nothing","A higher margin only","A higher price only"],"a":0,"why":"Growth has an invoice."},
  {"q":"10,000,000 + 1,200,000 - 500,000 equals:","opts":["10,700,000","11,200,000","10,500,000","9,500,000"],"a":0,"why":"The closing balance."},
  {"q":"5% of 10,700,000 equals:","opts":["535,000","500,000","550,000","450,000"],"a":0,"why":"Next year's depreciation."},
  {"q":"Receivables at 54.75 days on revenue of 11,220,000:","opts":["1,682,959","1,500,000","1,346,400","1,009,800"],"a":0,"why":"Days / 365 x revenue."},
  {"q":"Inventory at 73 days on cost of 6,732,000:","opts":["1,346,400","1,682,959","1,009,800","900,000"],"a":0,"why":"Days / 365 x cost."},
  {"q":"Maintenance capex differs from growth capex in that it:","opts":["Preserves existing capacity","Adds capacity","Is not recorded","Is expensed at once"],"a":0,"why":"A different function."},
  {"q":"The change in working capital:","opts":["Is deducted from available cash","Is added","Is ignored","Is doubled"],"a":0,"why":"Trapped cash."},
  {"q":"Depreciation on the opening balance is:","opts":["Simpler and less circular","Always more accurate","Wrong","Prohibited"],"a":0,"why":"A practical choice."}],
 SRC_AR % "رأس المال العامل والأصول الثابتة والإهلاك", SRC_EN % "working capital, capital assets and depreciation")

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الدين في النموذج جدول لا رقم: رصيد افتتاحي، سحب، سداد، فائدة، رصيد ختامي. والخطأ الشائع أن تُحسب الفائدة على الرصيد الافتتاحي بينما السحب حدث في منتصف السنة."},
 {"type":"table","title":"مكونات الجدول","head":["البند","المحرك"],"rows":[
  ["الافتتاحي","من السنة السابقة"],
  ["السحب","حسب خطة التمويل"],
  ["السداد","من التدفق النقدي الحر أو جدول"],
  ["الفائدة","الرصيد × السعر"],
  ["الختامي","افتتاحي + سحب − سداد"]]},
 {"type":"note","t":"قاعدة: كل سداد لا يظهر أثره في الفائدة يخالف نفسه. والنموذج الذي يسدد الدين ويحتفظ بالفائدة القديمة يبالغ في المصروف."}],
 "en":[{"type":"p","t":"Debt in a model is a schedule rather than a figure: opening balance, drawdown, repayment, interest, closing balance. The common error is computing interest on the opening balance when the drawdown happened mid-year."},
 {"type":"table","title":"The schedule components","head":["Line","Driver"],"rows":[
  ["Opening","From the prior year"],
  ["Drawdown","Per the funding plan"],
  ["Repayment","From free cash flow or a schedule"],
  ["Interest","Balance x rate"],
  ["Closing","Opening + drawdown - repayment"]]},
 {"type":"note","t":"The rule: every repayment whose effect is missing from interest contradicts itself. A model that repays debt and keeps the old interest overstates the expense."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"الفائدة على المتوسط أدق: (الافتتاحي + الختامي) ÷ ٢ × السعر. وهي تخلق حلقية لأن الختامي يعتمد على الفائدة التي تعتمد على الختامي، وتُحل بمفتاح تشغيل."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","الحل"],"rows":[
  ["فائدة على الافتتاحي","بلا حلقية وأقل دقة"],
  ["فائدة على المتوسط","حلقية تحتاج مفتاحًا"],
  ["سداد من التدفق الحر","يُحسب بعد الفائدة"],
  ["حد أدنى للنقد","يجعل السداد تلقائيًا"]]},
 {"type":"p","t":"والسداد من التدفق النقدي الحر (cash sweep) يعني أن كل نقد زائد بعد الحد الأدنى يذهب للسداد. وهو يقلل الدين تلقائيًا ويجعل النموذج يعكس سياسة الشركة."},
 {"type":"note","t":"وسؤال متكرر: لماذا يظهر خطأ الحلقية في بعض الملفات فقط؟ لأن إكسيل يحسب بالتكرار، وإذا لم يُفعّل أو كان عدد التكرارات قليلًا يبقى الرقم غير مستقر، والتحقق يكشف ذلك."}],
 "en":[{"type":"p","t":"Interest on the average is more accurate: (opening + closing) / 2 x rate. It creates circularity because the closing balance depends on interest, which depends on the closing balance, resolved with a switch."},
 {"type":"table","title":"Three cases","head":["Case","Solution"],"rows":[
  ["Interest on the opening","No circularity, less accuracy"],
  ["Interest on the average","Circularity needing a switch"],
  ["Repayment from free cash flow","Computed after interest"],
  ["A minimum cash floor","Makes repayment automatic"]]},
 {"type":"p","t":"Repayment from free cash flow (a cash sweep) means all cash above the floor goes to repayment. It reduces debt automatically and makes the model reflect company policy."},
 {"type":"note","t":"A recurring question: why does the circularity error appear in some files only? Because Excel calculates by iteration, and if it is not enabled or the iteration count is low the figure stays unstable, which a check cell reveals."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"دين افتتاحي ٣٬٠٠٠٬٠٠٠، سحب ٥٠٠٬٠٠٠ في منتصف السنة، سداد ٤٠٠٬٠٠٠ من التدفق الحر، والفائدة ٨٪ على المتوسط."},
 {"type":"calc","title":"جدول الدين","lines":[
  ["الافتتاحي","٣٬٠٠٠٬٠٠٠"],
  ["+ سحب","٥٠٠٬٠٠٠"],
  ["− سداد","(٤٠٠٬٠٠٠)"],
  ["الختامي","٣٬١٠٠٬٠٠٠"],
  ["المتوسط = (٣٬٠٠٠ + ٣٬١٠٠) ÷ ٢","٣٬٠٥٠٬٠٠٠"]]},
 {"type":"calc","title":"الفائدة وأثرها","lines":[
  ["الفائدة = ٣٬٠٥٠٬٠٠٠ × ٨٪","٢٤٤٬٠٠٠"],
  ["لو حُسبت على الافتتاحي ٣٬٠٠٠٬٠٠٠ × ٨٪","٢٤٠٬٠٠٠"],
  ["الفرق","٤٬٠٠٠"],
  ["أثره على صافي الدخل بعد الضريبة ٢٢٫٥٪","٣٬١٠٠ أقل"],
  ["الحكم","فرق صغير هنا لكنه يتسع مع الدين"]]},
 {"type":"note","t":"القراءة: ٤٬٠٠٠ فرق فائدة صغير في مثال بسيط، لكنه يتضاعف مع الدين الكبير والسحوبات المتعددة. الحلقية ليست ترفًا حسابيًا بل دقة."}],
 "en":[{"type":"p","t":"Opening debt 3,000,000, a drawdown of 500,000 mid-year, a repayment of 400,000 from free cash flow, and interest at 8% on the average."},
 {"type":"calc","title":"The debt schedule","lines":[
  ["Opening","3,000,000"],
  ["+ Drawdown","500,000"],
  ["- Repayment","(400,000)"],
  ["Closing","3,100,000"],
  ["Average = (3,000 + 3,100) / 2","3,050,000"]]},
 {"type":"calc","title":"Interest and its effect","lines":[
  ["Interest = 3,050,000 x 8%","244,000"],
  ["On the opening balance, 3,000,000 x 8%","240,000"],
  ["The difference","4,000"],
  ["Effect on net income at 22.5% tax","3,100 lower"],
  ["The judgement","Small here, but it widens with debt"]]},
 {"type":"note","t":"The reading: a 4,000 difference in interest in a simple example, but it multiplies with large debt and multiple drawdowns. Circularity is accuracy rather than a computational luxury."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["فائدة على الافتتاحي مع سحب نصفي","المتوسط أو مفتاح"],
  ["سداد بلا أثر في الفائدة","جدول متكامل"],
  ["حلقية بلا مفتاح","مفتاح موثق"],
  ["سداد قبل حساب الفائدة","بعدها"],
  ["نقد بلا حد أدنى","حد أدنى يحدد السداد"]]},
 {"type":"p","t":"واحفظ أن جدول الدين هو أكثر موضع تظهر فيه أخطاء النموذج: لأنه يربط قائمة الدخل بالميزانية بالتدفقات. أي خطأ فيه يظهر في ثلاث قوائم."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Interest on the opening with a mid-year drawdown","The average or a switch"],
  ["Repayment with no effect on interest","A complete schedule"],
  ["Circularity with no switch","A documented switch"],
  ["Repaying before computing interest","After it"],
  ["Cash with no floor","A floor that drives repayment"]]},
 {"type":"p","t":"Remember that the debt schedule is where model errors surface most: it links the income statement, the balance sheet and the cash flows. An error there appears in three statements."}]})

dump('cf4-13', CR_AR, CR_EN, "الدين والفائدة وحلقة القوائم", "جدول الدين، والفائدة على المتوسط، ومفتاح الحلقية",
 "Debt, interest and the circularity", "The debt schedule, interest on the average, and the circularity switch",
 [{"t":"الجدول","kids":["افتتاحي","سحب","سداد","فائدة","ختامي"]},{"t":"الحلقية","kids":["متوسط","مفتاح","تكرار"]},{"t":"السياسة","kids":["سداد من التدفق","حد نقدي أدنى"]}],
 [{"t":"Schedule","kids":["Opening","Drawdown","Repayment","Interest","Closing"]},{"t":"Circularity","kids":["Average","Switch","Iteration"]},{"t":"Policy","kids":["Cash sweep","Cash floor"]}],
 S,
 [{"q":"الدين في النموذج يُبنى كـ:","opts":["جدول","رقم واحد","نسبة","هامش"],"a":0,"why":"جدول متكامل."},
  {"q":"٣٬٠٠٠٬٠٠٠ + ٥٠٠٬٠٠٠ − ٤٠٠٬٠٠٠ يساوي:","opts":["٣٬١٠٠٬٠٠٠","٣٬٥٠٠٬٠٠٠","٢٬٩٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠"],"a":0,"why":"الرصيد الختامي."},
  {"q":"المتوسط بين ٣٬٠٠٠٬٠٠٠ و٣٬١٠٠٬٠٠٠ يساوي:","opts":["٣٬٠٥٠٬٠٠٠","٣٬٠٥٥٬٠٠٠","٣٬٠٠٠٬٠٠٠","٣٬١٠٠٬٠٠٠"],"a":0,"why":"المتوسط."},
  {"q":"٨٪ على ٣٬٠٥٠٬٠٠٠ تساوي:","opts":["٢٤٤٬٠٠٠","٢٤٠٬٠٠٠","٢٥٠٬٠٠٠","٢٠٠٬٠٠٠"],"a":0,"why":"الفائدة."},
  {"q":"الفائدة على المتوسط تخلق:","opts":["حلقية","خطأً دائمًا","إيرادًا","سيولة"],"a":0,"why":"الختامي يعتمد عليها."},
  {"q":"الحلقية تُحل بـ:","opts":["مفتاح تشغيل","حذف الفائدة","إلغاء الدين","لا تُحل"],"a":0,"why":"حل موثق."},
  {"q":"السداد من التدفق الحر يُحسب:","opts":["بعد الفائدة","قبلها","بلا ترتيب","لا يُحسب"],"a":0,"why":"الترتيب الصحيح."},
  {"q":"خطأ جدول الدين يظهر في:","opts":["ثلاث قوائم","قائمة واحدة","لا يظهر","الميزانية فقط"],"a":0,"why":"يربط الثلاث."}],
 [{"q":"Debt in a model is built as:","opts":["A schedule","One figure","A percentage","A margin"],"a":0,"why":"A full schedule."},
  {"q":"3,000,000 + 500,000 - 400,000 equals:","opts":["3,100,000","3,500,000","2,900,000","3,000,000"],"a":0,"why":"The closing balance."},
  {"q":"The average of 3,000,000 and 3,100,000 is:","opts":["3,050,000","3,055,000","3,000,000","3,100,000"],"a":0,"why":"The average."},
  {"q":"8% of 3,050,000 is:","opts":["244,000","240,000","250,000","200,000"],"a":0,"why":"Interest."},
  {"q":"Interest on the average creates:","opts":["Circularity","A permanent error","Revenue","Liquidity"],"a":0,"why":"Closing depends on it."},
  {"q":"Circularity is resolved with:","opts":["A switch","Deleting interest","Removing debt","It cannot be"],"a":0,"why":"A documented solution."},
  {"q":"Repayment from free cash flow is computed:","opts":["After interest","Before it","In no order","Not at all"],"a":0,"why":"The correct order."},
  {"q":"An error in the debt schedule appears in:","opts":["Three statements","One statement","Nowhere","The balance sheet only"],"a":0,"why":"It links all three."}],
 SRC_AR % "الدين والفائدة وحلقة القوائم", SRC_EN % "debt, interest and the circularity")
