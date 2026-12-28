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

# ---- cf4-16 scenario and sensitivity ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"السيناريو ليس تخمينًا، بل مجموعة افتراضات متسقة تُختبر معًا. والحساسية سؤال مختلف: ماذا يحدث للنتيجة إذا تحرك افتراض واحد بنسبة محددة؟"},
 {"type":"table","title":"أداتان مختلفتان","head":["الأداة","السؤال"],"rows":[
  ["سيناريو","ماذا لو تغيرت الدنيا كلها في اتجاه واحد؟"],
  ["حساسية","ماذا لو تحرك افتراض واحد؟"],
  ["نقطة التعادل","عند أي حجم لا ربح ولا خسارة؟"],
  ["التورنادو","أي افتراض يحرك النتيجة أكثر؟"]]},
 {"type":"note","t":"قاعدة: السيناريو المتسق هو الذي تتحرك فيه الافتراضات معًا بمنطق: انخفاض السعر مع انخفاض الحجم، وارتفاع التكلفة مع ارتفاع التضخم. من يحرك افتراضًا واحدًا يسميه حساسية لا سيناريو."}],
 "en":[{"type":"p","t":"A scenario is not a guess but a consistent set of assumptions tested together. Sensitivity is a different question: what happens to the result if one assumption moves by a defined amount?"},
 {"type":"table","title":"Two different tools","head":["Tool","The question"],"rows":[
  ["Scenario","What if the world moves together in one direction?"],
  ["Sensitivity","What if one assumption moves?"],
  ["Break-even","At what volume is there neither profit nor loss?"],
  ["Tornado","Which assumption moves the result most?"]]},
 {"type":"note","t":"The rule: a consistent scenario moves assumptions together with logic: a lower price with lower volume, a higher cost with higher inflation. Moving one assumption is sensitivity, not a scenario."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"مفتاح السيناريو في صفحة الافتراضات يجعل التبديل بنقرة واحدة. والأهم أن كل سيناريو يحمل سببًا: ما الذي يجعل هذا السيناريو معقولًا؟"},
 {"type":"table","title":"ثلاثة سيناريوهات نموذجية","head":["السيناريو","الافتراضات"],"rows":[
  ["أساسي","نمو معتدل وهوامش مستقرة"],
  ["متحفظ","نمو أقل وهامش أدنى"],
  ["متفائل","نمو أعلى مع استثمار إضافي"]]},
 {"type":"p","t":"ونقطة التعادل تُحسب من هامش المساهمة: التكاليف الثابتة ÷ (١ − نسبة التكلفة المتغيرة). وهي أول رقم يجب أن يعرفه أي قارئ للنموذج."},
 {"type":"note","t":"وسؤال متكرر: هل تحليل الحساسية يعني إعادة بناء النموذج؟ لا، بل جدول بمدخلين يعطي النتيجة عند تقاطعهما، ويُبنى مرة واحدة ويُقرأ دائمًا."}],
 "en":[{"type":"p","t":"A scenario switch on the assumptions sheet makes the change one click away. More importantly, every scenario carries a reason: what makes this scenario reasonable?"},
 {"type":"table","title":"Three typical scenarios","head":["Scenario","Assumptions"],"rows":[
  ["Base","Moderate growth and stable margins"],
  ["Conservative","Lower growth and a lower margin"],
  ["Optimistic","Higher growth with added investment"]]},
 {"type":"p","t":"Break-even comes from the contribution margin: fixed costs / (1 - the variable cost ratio). It is the first number any reader of the model should know."},
 {"type":"note","t":"A recurring question: does sensitivity mean rebuilding the model? No; a two-input table gives the result at their intersection, built once and read thereafter."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"الأساس: إيراد ١٠٬٠٠٠٬٠٠٠، تكلفة متغيرة ٦٠٪، تكاليف ثابتة ٢٬٢٠٠٬٠٠٠، EBITDA ٢٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"حساسية السعر −١٠٪","lines":[
  ["الإيراد الجديد","٩٬٠٠٠٬٠٠٠"],
  ["التكلفة المتغيرة ٦٠٪","(٥٬٤٠٠٬٠٠٠)"],
  ["التكاليف الثابتة","(٢٬٢٠٠٬٠٠٠)"],
  ["EBITDA","١٬٤٠٠٬٠٠٠"],
  ["التغير","−٦٠٠٬٠٠٠ أي −٣٠٪"]]},
 {"type":"calc","title":"نقطة التعادل","lines":[
  ["هامش المساهمة = ١ − ٦٠٪","٤٠٪"],
  ["نقطة التعادل = ٢٬٢٠٠٬٠٠٠ ÷ ٠٫٤","٥٬٥٠٠٬٠٠٠ إيرادًا"],
  ["أي ٥٥٪ من الإيراد الحالي","هامش أمان ٤٥٪"],
  ["معنى ذلك","انخفاض الإيراد ٤٥٪ يصل بالربح إلى الصفر"],
  ["الاستخدام","حد أدنى للتحذير المبكر"]]},
 {"type":"note","t":"القراءة: انخفاض السعر ١٠٪ خفض EBITDA ٣٠٪، والهامش الآمن ٤٥٪. الرقمان معًا يحددان مقدار الخطر الذي يتحمله النموذج قبل أن يصبح خسارة."}],
 "en":[{"type":"p","t":"The base: revenue 10,000,000, variable cost 60%, fixed costs 2,200,000, EBITDA 2,000,000."},
 {"type":"calc","title":"A price sensitivity of -10%","lines":[
  ["The new revenue","9,000,000"],
  ["Variable cost at 60%","(5,400,000)"],
  ["Fixed costs","(2,200,000)"],
  ["EBITDA","1,400,000"],
  ["The change","-600,000, which is -30%"]]},
 {"type":"calc","title":"Break-even","lines":[
  ["Contribution margin = 1 - 60%","40%"],
  ["Break-even = 2,200,000 / 0.4","5,500,000 of revenue"],
  ["That is 55% of current revenue","A margin of safety of 45%"],
  ["What it means","A 45% fall in revenue takes profit to zero"],
  ["Its use","An early warning threshold"]]},
 {"type":"note","t":"The reading: a 10% price cut reduced EBITDA by 30%, and the safety margin is 45%. Together the two numbers define how much risk the model carries before it becomes a loss."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["سيناريو بافتراض واحد","حساسية لا سيناريو"],
  ["افتراضات متعارضة","حركة متسقة"],
  ["حساسية بلا نقطة تعادل","الاثنان معًا"],
  ["سيناريو بلا سبب","سبب معقول"],
  ["إعادة بناء النموذج لكل حالة","مفتاح وجدول حساسية"]]},
 {"type":"p","t":"واحفظ أن قيمة التحليل ليست في الرقم المتوقع، بل في معرفة ما يحرك النتيجة: أي افتراض يغيّرها ١٠٪ وأيها لا يحركها إلا ١٪."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A scenario with one assumption","That is sensitivity, not a scenario"],
  ["Contradictory assumptions","A consistent movement"],
  ["Sensitivity with no break-even","Both together"],
  ["A scenario with no reason","A reasonable cause"],
  ["Rebuilding the model per case","A switch and a sensitivity table"]]},
 {"type":"p","t":"Remember that the value of the analysis is not the expected number but knowing what moves the result: which assumption changes it by 10% and which barely moves it by 1%."}]})

dump('cf4-16', CR_AR, CR_EN, "مفتاح السيناريو وتحليل الحساسية", "الفرق بين السيناريو والحساسية، ونقطة التعادل، وهامش الأمان",
 "Scenario switch and sensitivity analysis", "The difference between scenario and sensitivity, break-even, and the margin of safety",
 [{"t":"الأدوات","kids":["سيناريو","حساسية","تعادل","تورنادو"]},{"t":"السيناريو","kids":["أساسي","متحفظ","متفائل"]},{"t":"التعادل","kids":["هامش مساهمة","نقطة","هامش أمان"]}],
 [{"t":"Tools","kids":["Scenario","Sensitivity","Break-even","Tornado"]},{"t":"The scenario","kids":["Base","Conservative","Optimistic"]},{"t":"Break-even","kids":["Contribution","The point","Safety margin"]}],
 S,
 [{"q":"السيناريو يعني:","opts":["مجموعة افتراضات متسقة تتحرك معًا","افتراضًا واحدًا","رقمًا عشوائيًا","نتيجة نهائية"],"a":0,"why":"حركة متسقة."},
  {"q":"الإيراد ١٠٬٠٠٠٬٠٠٠ بانخفاض سعر ١٠٪ يصبح:","opts":["٩٬٠٠٠٬٠٠٠","١١٬٠٠٠٬٠٠٠","٨٬٠٠٠٬٠٠٠","٩٬٥٠٠٬٠٠٠"],"a":0,"why":"−١٠٪."},
  {"q":"التكلفة المتغيرة ٦٠٪ من ٩٬٠٠٠٬٠٠٠ تساوي:","opts":["٥٬٤٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٤٬٥٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠"],"a":0,"why":"٦٠٪."},
  {"q":"٩٬٠٠٠٬٠٠٠ − ٥٬٤٠٠٬٠٠٠ − ٢٬٢٠٠٬٠٠٠ يساوي:","opts":["١٬٤٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠","٦٠٠٬٠٠٠"],"a":0,"why":"EBITDA الجديد."},
  {"q":"نقطة التعادل = ٢٬٢٠٠٬٠٠٠ ÷ ٠٫٤ تساوي:","opts":["٥٬٥٠٠٬٠٠٠","٤٬٤٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٢٬٢٠٠٬٠٠٠"],"a":0,"why":"ثابت ÷ هامش المساهمة."},
  {"q":"هامش الأمان في المثال:","opts":["٤٥٪","٥٥٪","٦٠٪","٤٠٪"],"a":0,"why":"١ − ٥٥٪."},
  {"q":"حساسية بافتراض واحد تُسمى:","opts":["حساسية لا سيناريو","سيناريو","تعادلًا","تورنادو"],"a":0,"why":"تمييز المصطلح."},
  {"q":"جدول الحساسية يُبنى:","opts":["مرة ويُقرأ دائمًا","كل مرة من جديد","بلا نموذج","باليد فقط"],"a":0,"why":"أداة قابلة لإعادة الاستخدام."}],
 [{"q":"A scenario means:","opts":["A consistent set of assumptions moving together","One assumption","A random number","A final result"],"a":0,"why":"A consistent movement."},
  {"q":"Revenue of 10,000,000 with a 10% price cut becomes:","opts":["9,000,000","11,000,000","8,000,000","9,500,000"],"a":0,"why":"-10%."},
  {"q":"Variable cost at 60% of 9,000,000 is:","opts":["5,400,000","6,000,000","4,500,000","5,000,000"],"a":0,"why":"60%."},
  {"q":"9,000,000 - 5,400,000 - 2,200,000 equals:","opts":["1,400,000","2,000,000","1,800,000","600,000"],"a":0,"why":"The new EBITDA."},
  {"q":"Break-even = 2,200,000 / 0.4 equals:","opts":["5,500,000","4,400,000","6,000,000","2,200,000"],"a":0,"why":"Fixed / contribution margin."},
  {"q":"The margin of safety in the example is:","opts":["45%","55%","60%","40%"],"a":0,"why":"1 - 55%."},
  {"q":"Sensitivity on one assumption is called:","opts":["Sensitivity, not a scenario","A scenario","Break-even","Tornado"],"a":0,"why":"The terminology."},
  {"q":"A sensitivity table is built:","opts":["Once and read thereafter","Anew each time","Without a model","By hand only"],"a":0,"why":"A reusable tool."}],
 SRC_AR % "مفتاح السيناريو وتحليل الحساسية", SRC_EN % "scenario switch and sensitivity analysis")

# ---- cf4-17 FCF and cost of capital ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التقييم يقوم على رقمين: تدفق نقدي حر ومعدل خصم. الأول يقيس ما تولده الشركة بعد كل ما تحتاجه لتعيش وتنمو، والثاني يقيس تكلفة الأموال التي مولتها."},
 {"type":"table","title":"معدلان وتدفقان","head":["المصطلح","المعنى"],"rows":[
  ["FCFF","تدفق حر للمنشأة قبل خدمة الدين"],
  ["FCFE","تدفق حر للمساهمين بعد خدمة الدين"],
  ["WACC","متوسط مرجح لتكلفة الدين والحقوق"],
  ["Ke","تكلفة حقوق الملكية"]]},
 {"type":"note","t":"قاعدة: لا تخصم FCFF بـKe ولا FCFE بـWACC. الخلط بين التدفق ومعدل الخصم هو أكثر خطأ يغيّر نتيجة التقييم بلا أن يُلاحظ."}],
 "en":[{"type":"p","t":"Valuation rests on two numbers: a free cash flow and a discount rate. The first measures what the company generates after everything it needs to survive and grow, and the second measures the cost of the money that funded it."},
 {"type":"table","title":"Two rates and two flows","head":["Term","Meaning"],"rows":[
  ["FCFF","Free cash flow to the firm before debt service"],
  ["FCFE","Free cash flow to equity after debt service"],
  ["WACC","The weighted average cost of debt and equity"],
  ["Ke","The cost of equity"]]},
 {"type":"note","t":"The rule: never discount FCFF at Ke or FCFE at WACC. Mixing the flow with the rate is the error that changes a valuation result without being noticed."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"FCFF = EBIT × (١ − الضريبة) + الإهلاك − الإنفاق الرأسمالي − التغير في رأس المال العامل. وWACC يُرجّح بحصة كل مصدر من رأس المال بعد أثر الضريبة على الدين."},
 {"type":"table","title":"الحسابات","head":["المقياس","المعادلة"],"rows":[
  ["WACC","(E÷V)×Ke + (D÷V)×Kd×(١−t)"],
  ["FCFF","EBIT(١−t) + D&A − Capex − ΔNWC"],
  ["تكلفة الدين بعد الضريبة","Kd × (١−t)"],
  ["الأوزان","بالتكلفة السوقية لا الدفترية"]]},
 {"type":"p","t":"والأوزان تُؤخذ من القيم السوقية لأنها تعكس التمويل الفعلي اليوم. والأوزان الدفترية القديمة تشوه المعدل وتُخفي تغير الهيكل."},
 {"type":"note","t":"وسؤال متكرر: لماذا يُخصم الدين بعد الضريبة؟ لأن الفائدة مصروف يخفض الضريبة، فتكلفته الحقيقية أقل من سعره المعلن."}],
 "en":[{"type":"p","t":"FCFF = EBIT x (1 - tax) + depreciation - capital expenditure - the change in working capital. WACC weights each source of capital by its share after the tax effect on debt."},
 {"type":"table","title":"The computations","head":["Measure","Formula"],"rows":[
  ["WACC","(E/V) x Ke + (D/V) x Kd x (1 - t)"],
  ["FCFF","EBIT(1 - t) + D&A - Capex - change in NWC"],
  ["After-tax cost of debt","Kd x (1 - t)"],
  ["The weights","At market value, not book value"]]},
 {"type":"p","t":"Weights come from market values because they reflect the funding in place today. Old book weights distort the rate and hide a change in structure."},
 {"type":"note","t":"A recurring question: why is debt discounted after tax? Because interest is an expense that reduces tax, so its real cost is below its stated price."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"قيمة حقوق الملكية السوقية ٨٬٠٠٠٬٠٠٠، الدين ٣٬٠٠٠٬٠٠٠، تكلفة الحقوق ١٤٪، تكلفة الدين ٨٪، الضريبة ٢٢٫٥٪."},
 {"type":"calc","title":"WACC","lines":[
  ["وزن الحقوق = ٨ ÷ ١١","٧٢٫٧٣٪"],
  ["وزن الدين = ٣ ÷ ١١","٢٧٫٢٧٪"],
  ["تكلفة الدين بعد الضريبة = ٨٪ × ٠٫٧٧٥","٦٫٢٪"],
  ["٧٢٫٧٣٪ × ١٤٪","١٠٫١٨٪"],
  ["٢٧٫٢٧٪ × ٦٫٢٪","١٫٦٩٪"],
  ["WACC","١١٫٨٧٪"]]},
 {"type":"p","t":"وللتدفق الحر: EBIT ١٬٣٠٠٬٠٠٠، إهلاك ٥٠٠٬٠٠٠، إنفاق رأسمالي ١٬٢٠٠٬٠٠٠، تغير رأس المال العامل ١٦٩٬٥٥٩."},
 {"type":"calc","title":"FCFF","lines":[
  ["EBIT بعد الضريبة = ١٬٣٠٠٬٠٠٠ × ٠٫٧٧٥","١٬٠٠٧٬٥٠٠"],
  ["+ إهلاك","٥٠٠٬٠٠٠"],
  ["− إنفاق رأسمالي","(١٬٢٠٠٬٠٠٠)"],
  ["− تغير رأس المال العامل","(١٦٩٬٥٥٩)"],
  ["FCFF","١٣٧٬٩٤١"]]},
 {"type":"note","t":"القراءة: FCFF ١٣٧٬٩٤١ فقط لأن الإنفاق الرأسمالي ورأس المال العامل استهلكا معظم التدفق. السنة الأولى في النمو لا تعطي نقدًا، وهذا ليس خطأً بل نتيجة."}],
 "en":[{"type":"p","t":"Market value of equity 8,000,000, debt 3,000,000, cost of equity 14%, cost of debt 8%, and tax 22.5%."},
 {"type":"calc","title":"WACC","lines":[
  ["Equity weight = 8 / 11","72.73%"],
  ["Debt weight = 3 / 11","27.27%"],
  ["After-tax cost of debt = 8% x 0.775","6.2%"],
  ["72.73% x 14%","10.18%"],
  ["27.27% x 6.2%","1.69%"],
  ["WACC","11.87%"]]},
 {"type":"p","t":"And for the free flow: EBIT 1,300,000, depreciation 500,000, capital expenditure 1,200,000, and a working capital change of 169,559."},
 {"type":"calc","title":"FCFF","lines":[
  ["After-tax EBIT = 1,300,000 x 0.775","1,007,500"],
  ["+ Depreciation","500,000"],
  ["- Capital expenditure","(1,200,000)"],
  ["- The change in working capital","(169,559)"],
  ["FCFF","137,941"]]},
 {"type":"note","t":"The reading: FCFF of only 137,941 because capital expenditure and working capital consumed most of the flow. A first growth year produces no cash, which is an outcome rather than an error."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["FCFF يُخصم بـKe","بـWACC"],
  ["أوزان دفترية","أوزان سوقية"],
  ["الدين بسعره المعلن","بعد أثر الضريبة"],
  ["إغلاف رأس المال العامل","يُخصم"],
  ["الإهلاك يُهمل","يُضاف لأنه غير نقدي"]]},
 {"type":"p","t":"واحفظ التوافق: تدفق للمنشأة مع معدل للمنشأة، وتدفق للمساهم مع تكلفة الحقوق. التوافق هو ما يجعل النتيجة قابلة للدفاع."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Discounting FCFF at Ke","At WACC"],
  ["Book weights","Market weights"],
  ["Debt at its stated price","After the tax effect"],
  ["Ignoring working capital","Deduct it"],
  ["Ignoring depreciation","Add it back as non-cash"]]},
 {"type":"p","t":"Remember the matching: a flow to the firm with a rate for the firm, and a flow to equity with the cost of equity. That matching is what makes the result defensible."}]})

dump('cf4-17', CR_AR, CR_EN, "التدفق النقدي الحر وتكلفة رأس المال", "FCFF وFCFE، وحساب WACC، وتوافق التدفق مع المعدل",
 "Free cash flow and the cost of capital", "FCFF and FCFE, computing WACC, and matching the flow to the rate",
 [{"t":"التدفقات","kids":["FCFF","FCFE"]},{"t":"المعدلات","kids":["WACC","Ke","Kd بعد الضريبة"]},{"t":"الشروط","kids":["أوزان سوقية","توافق","ضريبة"]}],
 [{"t":"Flows","kids":["FCFF","FCFE"]},{"t":"Rates","kids":["WACC","Ke","After-tax Kd"]},{"t":"Conditions","kids":["Market weights","Matching","Tax"]}],
 S,
 [{"q":"FCFF يُخصم بـ:","opts":["WACC","Ke","Kd","لا يُخصم"],"a":0,"why":"توافق التدفق والمعدل."},
  {"q":"وزن الحقوق = ٨ ÷ ١١ يساوي:","opts":["٧٢٫٧٣٪","٢٧٫٢٧٪","٦٦٫٦٪","٨٠٪"],"a":0,"why":"الحصة السوقية."},
  {"q":"تكلفة الدين ٨٪ بعد ضريبة ٢٢٫٥٪ تساوي:","opts":["٦٫٢٪","٨٪","١٫٨٪","١٠٪"],"a":0,"why":"٨ × ٠٫٧٧٥."},
  {"q":"٧٢٫٧٣٪ × ١٤٪ تساوي:","opts":["١٠٫١٨٪","١٫٦٩٪","١١٫٨٧٪","٨٪"],"a":0,"why":"مساهمة الحقوق."},
  {"q":"WACC في المثال:","opts":["١١٫٨٧٪","١٠٫١٨٪","١٤٪","٨٪"],"a":0,"why":"مجموع المساهمتين."},
  {"q":"١٬٣٠٠٬٠٠٠ × ٠٫٧٧٥ تساوي:","opts":["١٬٠٠٧٬٥٠٠","١٬٣٠٠٬٠٠٠","٩٧٥٬٠٠٠","١٬١٠٠٬٠٠٠"],"a":0,"why":"EBIT بعد الضريبة."},
  {"q":"FCFF في المثال:","opts":["١٣٧٬٩٤١","٥٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","١٬٠٠٧٬٥٠٠"],"a":0,"why":"بعد الإنفاق ورأس المال العامل."},
  {"q":"الأوزان في WACC تكون:","opts":["سوقية","دفترية","تاريخية","تقديرية"],"a":0,"why":"تعكس التمويل الحالي."}],
 [{"q":"FCFF is discounted at:","opts":["WACC","Ke","Kd","Nothing"],"a":0,"why":"Flow and rate must match."},
  {"q":"The equity weight 8 / 11 equals:","opts":["72.73%","27.27%","66.6%","80%"],"a":0,"why":"The market share."},
  {"q":"A cost of debt of 8% after a 22.5% tax is:","opts":["6.2%","8%","1.8%","10%"],"a":0,"why":"8 x 0.775."},
  {"q":"72.73% x 14% equals:","opts":["10.18%","1.69%","11.87%","8%"],"a":0,"why":"The equity contribution."},
  {"q":"WACC in the example is:","opts":["11.87%","10.18%","14%","8%"],"a":0,"why":"The sum of the two contributions."},
  {"q":"1,300,000 x 0.775 equals:","opts":["1,007,500","1,300,000","975,000","1,100,000"],"a":0,"why":"After-tax EBIT."},
  {"q":"FCFF in the example is:","opts":["137,941","500,000","1,200,000","1,007,500"],"a":0,"why":"After capex and working capital."},
  {"q":"The weights in WACC are:","opts":["Market values","Book values","Historic","Estimated"],"a":0,"why":"They reflect current funding."}],
 SRC_AR % "التدفق النقدي الحر وتكلفة رأس المال", SRC_EN % "free cash flow and the cost of capital")

# ---- cf4-18 terminal value and discounting ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"القيمة النهائية تمثل معظم قيمة أي شركة في التقييم، لأن التدفقات بعد سنة الخامسة لا تنتهي. وهي أيضًا أكثر موضع يُخطئ فيه المبتدئ لأنه يكتب رقمًا بلا أساس."},
 {"type":"table","title":"طريقتان","head":["الطريقة","الأساس"],"rows":[
  ["نمو دائم","تدفق ÷ (معدل الخصم − النمو)"],
  ["مضاعف خروج","تدفق × مضاعف سوقي"],
  ["الفرق","الأولى تعتمد على النمو والثانية على السوق"]]},
 {"type":"note","t":"قاعدة: النمو الدائم لا يتجاوز نمو الاقتصاد على المدى الطويل. من يفترض ٦٪ دائمًا يفترض شركة تكبر أسرع من اقتصادها إلى الأبد، وهذا مستحيل."}],
 "en":[{"type":"p","t":"The terminal value carries most of any company's value in a valuation, because cash flows after year five do not stop. It is also where beginners err most, by typing a number with no basis."},
 {"type":"table","title":"Two methods","head":["Method","Basis"],"rows":[
  ["Perpetual growth","Flow / (discount rate - growth)"],
  ["Exit multiple","Flow x a market multiple"],
  ["The difference","The first rests on growth, the second on the market"]]},
 {"type":"note","t":"The rule: perpetual growth does not exceed long-run economic growth. Assuming 6% for ever assumes a company outgrowing its economy indefinitely, which is impossible."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"الخصم يعني سحب كل تدفق إلى اليوم بمعامله: ١ ÷ (١ + المعدل)^عدد السنوات. والتاريخ الذي تخصم عنده يحدد النتيجة، ولهذا يُستخدم منتصف السنة في التدفقات المنتظمة."},
 {"type":"table","title":"قواعد الخصم","head":["القاعدة","الأثر"],"rows":[
  ["معامل السنة n","١ ÷ (١+WACC)^n"],
  ["منتصف السنة","معامل أقصر بنصف سنة"],
  ["القيمة النهائية","تُخصم بعدد سنوات كامل"],
  ["النقد الزائد","يُضاف بعد الخصم"],
  ["الديون","تُطرح للوصول لقيمة الحقوق"]]},
 {"type":"p","t":"ومن القيمة النهائية إلى قيمة الحقوق: تُخصم الديون وتُضاف النقدية، ثم تُقسم على عدد الأسهم. الخطأ في هذه الخطوة الأخيرة يغيّر السعر للسهم بلا أن يغيّر قيمة المنشأة."},
 {"type":"note","t":"وسؤال متكرر: هل تُستخدم الطريقتان معًا؟ نعم كاختبار: إن اختلفتا كثيرًا فالنمو المفترض أو المضاعف غير معقول، والمراجعة واجبة."}],
 "en":[{"type":"p","t":"Discounting means pulling each flow back to today with its factor: 1 / (1 + rate)^n. The date at which you discount sets the result, which is why mid-year is used for flows received through the year."},
 {"type":"table","title":"Discounting rules","head":["Rule","Effect"],"rows":[
  ["The factor for year n","1 / (1 + WACC)^n"],
  ["Mid-year","A factor half a year shorter"],
  ["The terminal value","Discounted by the full number of years"],
  ["Excess cash","Added after discounting"],
  ["Debt","Deducted to reach the equity value"]]},
 {"type":"p","t":"From the terminal value to the equity value: deduct debt, add cash, then divide by the share count. An error in that last step changes the price per share without changing the enterprise value."},
 {"type":"note","t":"A recurring question: are both methods used together? Yes, as a cross-check: if they diverge widely, the assumed growth or the multiple is unreasonable and a review is required."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"تدفق السنة الخامسة ١٬٠٠٠٬٠٠٠، نمو دائم ٢٫٥٪، ومعدل خصم ١١٫٨٧٪ (WACC من البند السابق)."},
 {"type":"calc","title":"القيمة النهائية","lines":[
  ["تدفق السنة السادسة = ١٬٠٠٠٬٠٠٠ × ١٫٠٢٥","١٬٠٢٥٬٠٠٠"],
  ["المقام = ١١٫٨٧٪ − ٢٫٥٪","٩٫٣٧٪"],
  ["القيمة النهائية = ١٬٠٢٥٬٠٠٠ ÷ ٠٫٠٩٣٧","١٠٬٩٣٩٬١٦٨"],
  ["مضاعف ضمني على تدفق السنة الخامسة","١٠٫٩ مرة"],
  ["الاختبار","هل المضاعف معقول لقطاع الشركة؟"]]},
 {"type":"calc","title":"الخصم","lines":[
  ["معامل ٥ سنوات = ١ ÷ ١٫١١٨٧^٥","٠٫٥٧٠٧"],
  ["القيمة الحالية للقيمة النهائية","٦٬٢٤٣٬٠٠٠ تقريبًا"],
  ["+ التدفقات من سنة ١ إلى ٥ (مفترضة ٤٬٠٠٠٬٠٠٠)","٤٬٠٠٠٬٠٠٠"],
  ["قيمة المنشأة","١٠٬٢٤٣٬٠٠٠"],
  ["− الدين ٣٬٠٠٠٬٠٠٠ + النقد ٦٢٥٬٠٠٠","قيمة الحقوق ٧٬٨٦٨٬٠٠٠"]]},
 {"type":"note","t":"القراءة: ٦١٪ من قيمة المنشأة جاءت من القيمة النهائية. هذا طبيعي في التقييم بالخصم، لكنه يعني أن افتراض النمو هو أهم افتراض في النموذج كله."}],
 "en":[{"type":"p","t":"Year five flow of 1,000,000, perpetual growth of 2.5%, and a discount rate of 11.87% (the WACC from the previous item)."},
 {"type":"calc","title":"The terminal value","lines":[
  ["Year six flow = 1,000,000 x 1.025","1,025,000"],
  ["The denominator = 11.87% - 2.5%","9.37%"],
  ["Terminal value = 1,025,000 / 0.0937","10,939,168"],
  ["The implied multiple on year five flow","10.9 times"],
  ["The test","Is that multiple reasonable for the sector?"]]},
 {"type":"calc","title":"Discounting","lines":[
  ["Five-year factor = 1 / 1.1187^5","0.5707"],
  ["Present value of the terminal value","about 6,243,000"],
  ["+ Flows for years 1 to 5 (assumed 4,000,000)","4,000,000"],
  ["Enterprise value","10,243,000"],
  ["- Debt of 3,000,000 + cash of 625,000","Equity value 7,868,000"]]},
 {"type":"note","t":"The reading: 61% of the enterprise value came from the terminal value. That is normal in a discounted valuation, but it means the growth assumption is the most important assumption in the whole model."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["نمو دائم أعلى من الاقتصاد","لا يتجاوزه"],
  ["خصم القيمة النهائية بعدد سنوات أقل","بعدد سنوات كامل"],
  ["نسيان طرح الدين","قيمة الحقوق بعد الطرح"],
  ["مضاعف خروج بلا اختبار","يُختبر بالقطاع"],
  ["طريقة واحدة","طريقتان للتحقق"]]},
 {"type":"p","t":"واحفظ أن القيمة النهائية ليست ملحقًا، بل الجزء الأكبر. ومن يكتبها بلا اختبار يبني ٦٠٪ من تقييمه على رقم لم يفكر فيه."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Perpetual growth above the economy","It does not exceed it"],
  ["Discounting the terminal value over fewer years","Over the full number of years"],
  ["Forgetting to deduct debt","Equity value after the deduction"],
  ["An exit multiple with no test","Test it against the sector"],
  ["One method only","Two for a cross-check"]]},
 {"type":"p","t":"Remember that the terminal value is not an appendix but the larger part. Whoever types it without a test builds 60% of the valuation on a number they never thought about."}]})

dump('cf4-18', CR_AR, CR_EN, "القيمة النهائية ومعاملات الخصم", "النمو الدائم ومضاعف الخروج، والخصم، ومن قيمة المنشأة إلى قيمة الحقوق",
 "Terminal value and discounting", "Perpetual growth and the exit multiple, discounting, and from enterprise to equity value",
 [{"t":"الطرق","kids":["نمو دائم","مضاعف خروج"]},{"t":"الخصم","kids":["معامل","منتصف السنة","سنوات كاملة"]},{"t":"الجسر","kids":["دين","نقد","سعر السهم"]}],
 [{"t":"Methods","kids":["Perpetual growth","Exit multiple"]},{"t":"Discounting","kids":["Factor","Mid-year","Full years"]},{"t":"The bridge","kids":["Debt","Cash","Share price"]}],
 S,
 [{"q":"القيمة النهائية تمثل:","opts":["معظم قيمة الشركة","جزءًا صغيرًا","لا قيمة","الدين"],"a":0,"why":"التدفقات لا تنتهي."},
  {"q":"١٬٠٠٠٬٠٠٠ × ١٫٠٢٥ يساوي:","opts":["١٬٠٢٥٬٠٠٠","١٬٠٥٠٬٠٠٠","٩٧٥٬٠٠٠","١٬٢٥٠٬٠٠٠"],"a":0,"why":"تدفق السنة السادسة."},
  {"q":"١١٫٨٧٪ − ٢٫٥٪ يساوي:","opts":["٩٫٣٧٪","١٤٫٣٧٪","٩٫٨٧٪","٢٫٥٪"],"a":0,"why":"المقام."},
  {"q":"١٬٠٢٥٬٠٠٠ ÷ ٠٫٠٩٣٧ يساوي تقريبًا:","opts":["١٠٬٩٣٩٬٠٠٠","١٬٠٩٣٬٩٠٠","٦٬٢٤٣٬٠٠٠","٩٬٣٧٠٬٠٠٠"],"a":0,"why":"القيمة النهائية."},
  {"q":"النمو الدائم يجب ألا يتجاوز:","opts":["نمو الاقتصاد طويل الأجل","التضخم فقط","الفائدة","مضاعف السوق"],"a":0,"why":"قيد منطقي."},
  {"q":"قيمة الحقوق = قيمة المنشأة:","opts":["− الدين + النقد","+ الدين − النقد","بلا تعديل","÷ الأسهم"],"a":0,"why":"الجسر."},
  {"q":"معامل الخصم لخمس سنوات = ١ ÷ ١٫١١٨٧^٥ يساوي تقريبًا:","opts":["٠٫٥٧","٠٫٨٨","١٫٧٥","٠٫٤٠"],"a":0,"why":"معامل الخصم."},
  {"q":"استخدام طريقتين للقيمة النهائية:","opts":["اختبار للاتساق","خطأ","تكرار","ممنوع"],"a":0,"why":"التحقق المتبادل."}],
 [{"q":"The terminal value represents:","opts":["Most of the company's value","A small part","No value","The debt"],"a":0,"why":"Flows do not stop."},
  {"q":"1,000,000 x 1.025 equals:","opts":["1,025,000","1,050,000","975,000","1,250,000"],"a":0,"why":"The year six flow."},
  {"q":"11.87% - 2.5% equals:","opts":["9.37%","14.37%","9.87%","2.5%"],"a":0,"why":"The denominator."},
  {"q":"1,025,000 / 0.0937 is approximately:","opts":["10,939,000","1,093,900","6,243,000","9,370,000"],"a":0,"why":"The terminal value."},
  {"q":"Perpetual growth must not exceed:","opts":["Long-run economic growth","Inflation only","Interest","The market multiple"],"a":0,"why":"A logical constraint."},
  {"q":"Equity value = enterprise value:","opts":["- Debt + cash","+ Debt - cash","Unchanged","/ Shares"],"a":0,"why":"The bridge."},
  {"q":"The five-year factor 1 / 1.1187^5 is approximately:","opts":["0.57","0.88","1.75","0.40"],"a":0,"why":"The discount factor."},
  {"q":"Using two methods for the terminal value is:","opts":["A consistency check","An error","Duplication","Prohibited"],"a":0,"why":"A cross-check."}],
 SRC_AR % "القيمة النهائية ومعاملات الخصم", SRC_EN % "terminal value and discounting")
