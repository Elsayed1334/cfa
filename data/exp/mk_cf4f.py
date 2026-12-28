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

# ---- cf4-14 budgeting ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الميزانية ترجمة الخطة إلى أرقام سنوية موزعة على شهور. والخطة تقول ماذا نريد، والميزانية تقول كم ومتى ومن يدفع، والنموذج يختبر إن كان ذلك ممكنًا."},
 {"type":"table","title":"من الخطة إلى الميزانية","head":["المرحلة","المخرج"],"rows":[
  ["الخطة","أهداف وأولويات ومشروعات"],
  ["الافتراضات","حجم وسعر وتكلفة وطاقة"],
  ["الميزانية","أرقام شهرية بمسؤول لكل بند"],
  ["الاعتماد","موافقة الإدارة وتثبيت النسخة"]]},
 {"type":"note","t":"قاعدة: الميزانية بلا مسؤول بند هي قائمة أمنيات. كل بند له مالك يشرح انحرافه، وإلا لا يُسأل أحد عن النتيجة."}],
 "en":[{"type":"p","t":"A budget is the plan translated into annual figures spread over months. The plan says what we want, the budget says how much, when and who pays, and the model tests whether it is possible."},
 {"type":"table","title":"From plan to budget","head":["Stage","Output"],"rows":[
  ["The plan","Objectives, priorities and projects"],
  ["The assumptions","Volume, price, cost and capacity"],
  ["The budget","Monthly figures with an owner per line"],
  ["Approval","Management sign-off and a frozen version"]]},
 {"type":"note","t":"The rule: a budget with no line owner is a wish list. Every line has someone who explains its variance, otherwise nobody is answerable for the result."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"التوزيع الشهري ليس قسمة على ١٢. لكل نشاط موسمه، وتوزيع الميزانية على الشهور يجب أن يعكس الموسم وإلا ظهر انحراف وهمي في كل شهر."},
 {"type":"table","title":"طرق التوزيع","head":["الطريقة","الاستخدام"],"rows":[
  ["قسمة متساوية","نشاط مستقر"],
  ["نسبة موسمية","تجارة وتجزئة"],
  ["حسب أيام العمل","خدمات وفواتير"],
  ["حسب مشروع","إنشاءات ومقاولات"]]},
 {"type":"p","t":"والميزانية تُبنى من أسفل لأعلى (من الإدارات) أو من أعلى لأسفل (من الإدارة). الأول أدق في التفاصيل والثاني أسرع وأكثر اتساقًا مع الهدف، والواقع مزيج بينهما."},
 {"type":"note","t":"وسؤال متكرر: هل تُعدل الميزانية كل شهر؟ لا، بل تُثبّت نسخة وتُقارن بها التوقعات المستجدة، وإلا فقدت الميزانية وظيفتها كمرجع للانحراف."}],
 "en":[{"type":"p","t":"Monthly phasing is not a division by twelve. Every activity has its season, and the monthly budget must reflect it, otherwise a false variance appears every month."},
 {"type":"table","title":"Phasing methods","head":["Method","Use"],"rows":[
  ["Equal instalments","A stable activity"],
  ["A seasonal percentage","Retail and trade"],
  ["By working days","Services and billing"],
  ["By project","Construction and contracting"]]},
 {"type":"p","t":"A budget is built bottom-up (from departments) or top-down (from management). The first is more detailed and the second faster and more consistent with the target, and reality is a mix of both."},
 {"type":"note","t":"A recurring question: is the budget revised every month? No; a version is frozen and live forecasts are compared with it, otherwise the budget loses its function as a variance reference."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"خطة سنوية بإيراد ١٢٬٠٠٠٬٠٠٠، والنشاط موسمي: ٤٠٪ في النصف الأول و٦٠٪ في الثاني، و٪٦٠ تكلفة متغيرة و٢٬٢٠٠٬٠٠٠ تكاليف ثابتة موزعة بالتساوي."},
 {"type":"calc","title":"التوزيع النصفي","lines":[
  ["النصف الأول ٤٠٪","٤٬٨٠٠٬٠٠٠"],
  ["النصف الثاني ٦٠٪","٧٬٢٠٠٬٠٠٠"],
  ["التكلفة المتغيرة ٦٠٪ من الإيراد","٧٬٢٠٠٬٠٠٠"],
  ["التكاليف الثابتة","٢٬٢٠٠٬٠٠٠"],
  ["EBITDA السنوي","٢٬٦٠٠٬٠٠٠"]]},
 {"type":"calc","title":"أثر التوزيع على الشهور","lines":[
  ["النصف الأول: ٤٬٨٠٠٬٠٠٠ − ٢٬٨٨٠٬٠٠٠ − ١٬١٠٠٬٠٠٠","٨٢٠٬٠٠٠"],
  ["النصف الثاني: ٧٬٢٠٠٬٠٠٠ − ٤٬٣٢٠٬٠٠٠ − ١٬١٠٠٬٠٠٠","١٬٧٨٠٬٠٠٠"],
  ["لو قُسم بالتساوي ١٬٠٠٠٬٠٠٠ شهريًا","انحراف وهمي في كل شهر"],
  ["التوزيع الموسمي","يعكس الواقع"],
  ["القاعدة","الميزانية تتبع النشاط لا التقويم"]]},
 {"type":"note","t":"القراءة: ٨٢٠٬٠٠٠ في النصف الأول و١٬٧٨٠٬٠٠٠ في الثاني. القسمة المتساوية كانت ستنتج «عجزًا» في النصف الأول و«فائضًا» في الثاني، وكلاهما وهمي."}],
 "en":[{"type":"p","t":"An annual plan with revenue of 12,000,000, and a seasonal business: 40% in the first half and 60% in the second, with a 60% variable cost and 2,200,000 of fixed costs spread evenly."},
 {"type":"calc","title":"The half-year split","lines":[
  ["First half at 40%","4,800,000"],
  ["Second half at 60%","7,200,000"],
  ["Variable cost at 60% of revenue","7,200,000"],
  ["Fixed costs","2,200,000"],
  ["Annual EBITDA","2,600,000"]]},
 {"type":"calc","title":"The effect on the months","lines":[
  ["First half: 4,800,000 - 2,880,000 - 1,100,000","820,000"],
  ["Second half: 7,200,000 - 4,320,000 - 1,100,000","1,780,000"],
  ["If split evenly at 1,000,000 a month","A false variance every month"],
  ["Seasonal phasing","Reflects reality"],
  ["The rule","The budget follows the business, not the calendar"]]},
 {"type":"note","t":"The reading: 820,000 in the first half and 1,780,000 in the second. An even split would have produced a \"shortfall\" in the first half and a \"surplus\" in the second, both fictitious."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["قسمة سنوية على ١٢","توزيع موسمي"],
  ["بند بلا مسؤول","مالك لكل بند"],
  ["تعديل الميزانية شهريًا","تثبيت نسخة ومقارنة"],
  ["ميزانية بلا افتراضات","افتراضات مكتوبة"],
  ["هدف بلا مشروع","خطة قابلة للتنفيذ"]]},
 {"type":"p","t":"واحفظ أن الميزانية أداة إدارة لا أداة تنبؤ: قيمتها في المقارنة والمساءلة، لا في دقة الرقم نفسه."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Dividing the year by twelve","Seasonal phasing"],
  ["A line with no owner","An owner per line"],
  ["Revising the budget monthly","Freeze a version and compare"],
  ["A budget with no assumptions","Written assumptions"],
  ["A target with no project","An executable plan"]]},
 {"type":"p","t":"Remember that a budget is a management tool rather than a forecasting tool: its value lies in comparison and accountability, not in the precision of the number."}]})

dump('cf4-14', CR_AR, CR_EN, "بناء الميزانية السنوية وربطها بالخطة", "التوزيع الموسمي، والمسؤول عن البند، وتثبيت النسخة",
 "Annual budgeting tied to the plan", "Seasonal phasing, line ownership, and freezing the version",
 [{"t":"المراحل","kids":["خطة","افتراضات","ميزانية","اعتماد"]},{"t":"التوزيع","kids":["متساوٍ","موسمي","أيام عمل","مشروع"]},{"t":"الإدارة","kids":["مسؤول","مقارنة","تثبيت"]}],
 [{"t":"Stages","kids":["Plan","Assumptions","Budget","Approval"]},{"t":"Phasing","kids":["Equal","Seasonal","Working days","Project"]},{"t":"Management","kids":["Owner","Comparison","Freeze"]}],
 S,
 [{"q":"الميزانية ترجمة:","opts":["الخطة إلى أرقام","الأرقام إلى خطة","الأرباح إلى مبيعات","التقارير إلى جداول"],"a":0,"why":"ترجمة الخطة."},
  {"q":"٤٠٪ من ١٢٬٠٠٠٬٠٠٠ تساوي:","opts":["٤٬٨٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠"],"a":0,"why":"النصف الأول."},
  {"q":"٦٠٪ من ١٢٬٠٠٠٬٠٠٠ تساوي:","opts":["٧٬٢٠٠٬٠٠٠","٤٬٨٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٨٬٠٠٠٬٠٠٠"],"a":0,"why":"النصف الثاني."},
  {"q":"EBITDA السنوي في المثال:","opts":["٢٬٦٠٠٬٠٠٠","٢٬٢٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠"],"a":0,"why":"١٢ − ٧٫٢ − ٢٫٢."},
  {"q":"القسمة على ١٢ في نشاط موسمي:","opts":["تنتج انحرافًا وهميًا","أدق","مطلوبة","محايدة"],"a":0,"why":"تتجاهل الموسم."},
  {"q":"كل بند ميزانية يحتاج:","opts":["مسؤولًا","لا مسؤول","رأيًا","توقيعًا فقط"],"a":0,"why":"المساءلة."},
  {"q":"تعديل الميزانية شهريًا:","opts":["يفقدها وظيفة المرجع","يزيد الدقة","مطلوب","محايد"],"a":0,"why":"تُثبّت النسخة."},
  {"q":"التوزيع الموسمي يعكس:","opts":["طبيعة النشاط","تقويم السنة","الأتعاب","الضرائب"],"a":0,"why":"النشاط لا التقويم."}],
 [{"q":"A budget translates:","opts":["The plan into figures","Figures into a plan","Profit into sales","Reports into tables"],"a":0,"why":"It translates the plan."},
  {"q":"40% of 12,000,000 is:","opts":["4,800,000","7,200,000","6,000,000","5,000,000"],"a":0,"why":"The first half."},
  {"q":"60% of 12,000,000 is:","opts":["7,200,000","4,800,000","6,000,000","8,000,000"],"a":0,"why":"The second half."},
  {"q":"Annual EBITDA in the example is:","opts":["2,600,000","2,200,000","3,000,000","1,800,000"],"a":0,"why":"12 - 7.2 - 2.2."},
  {"q":"Dividing by twelve in a seasonal business:","opts":["Produces a false variance","Is more accurate","Is required","Is neutral"],"a":0,"why":"It ignores the season."},
  {"q":"Every budget line needs:","opts":["An owner","No owner","An opinion","A signature only"],"a":0,"why":"Accountability."},
  {"q":"Revising the budget monthly:","opts":["Removes its value as a reference","Improves accuracy","Is required","Is neutral"],"a":0,"why":"The version is frozen."},
  {"q":"Seasonal phasing reflects:","opts":["The nature of the business","The calendar year","Fees","Tax"],"a":0,"why":"The business, not the calendar."}],
 SRC_AR % "بناء الميزانية السنوية وربطها بالخطة", SRC_EN % "annual budgeting tied to the plan")

# ---- cf4-15 variance and rolling forecasts ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الانحراف يُقاس بمقارنة الفعلي بالميزانية المرنة لا بالثابتة. الميزانية المرنة تعيد حساب الميزانية على الحجم الفعلي، وبذلك تعزل أثر الحجم عن أثر السعر وأثر التكلفة."},
 {"type":"table","title":"ثلاثة انحرافات","head":["الانحراف","المصدر"],"rows":[
  ["الحجم","الفرق بين الكمية المخططة والكمية الفعلية"],
  ["السعر","الفرق بين السعر المخطط والسعر الفعلي"],
  ["الإنفاق","الفرق في التكلفة عند نفس الحجم"]]},
 {"type":"note","t":"قاعدة: لا تُقارن تكلفة فعلية بتكلفة مخططة لحجم مختلف. المقارنة العادلة تحتاج إعادة حساب الميزانية على الحجم الفعلي أولًا."}],
 "en":[{"type":"p","t":"A variance is measured against the flexible budget rather than the static one. The flexible budget recalculates the plan at the actual volume, isolating the volume effect from the price and cost effects."},
 {"type":"table","title":"Three variances","head":["Variance","Source"],"rows":[
  ["Volume","The gap between planned and actual quantity"],
  ["Price","The gap between planned and actual price"],
  ["Spending","The cost gap at the same volume"]]},
 {"type":"note","t":"The rule: never compare an actual cost with a planned cost for a different volume. A fair comparison requires recalculating the budget at the actual volume first."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"التوقعات المستمرة (rolling forecast) تُحدَّث كل ربع أو كل شهر لتبقى ١٢ شهرًا إلى الأمام. وهي لا تلغي الميزانية بل تُكملها: الميزانية مرجع، والتوقع صورة حالية."},
 {"type":"table","title":"الفرق","head":["الأداة","الوظيفة"],"rows":[
  ["الميزانية","مرجع مثبت للمساءلة"],
  ["التوقع المستمر","صورة محدثة للقرار"],
  ["الانحراف","شرح الفرق"],
  ["خطة التصحيح","إجراء للمعالجة"]]},
 {"type":"p","t":"والانحراف بلا إجراء مكتوب لا قيمة له. التقرير الجيد يقول: ما الفرق، ولماذا، ومن المسؤول، وما الإجراء، ومتى يُراجع أثره."},
 {"type":"note","t":"وسؤال متكرر: هل الانحراف الإيجابي جيد دائمًا؟ لا. مبيعات أعلى من المخطط قد تعني خصومات زائدة أو تحصيلًا أسوأ، وهي ليست نجاحًا تلقائيًا."}],
 "en":[{"type":"p","t":"A rolling forecast is updated each quarter or month to stay twelve months ahead. It does not replace the budget but completes it: the budget is the reference and the forecast is the current picture."},
 {"type":"table","title":"The difference","head":["Tool","Function"],"rows":[
  ["The budget","A frozen reference for accountability"],
  ["The rolling forecast","An updated picture for decisions"],
  ["The variance","An explanation of the gap"],
  ["The corrective plan","An action to address it"]]},
 {"type":"p","t":"A variance with no written action is worthless. A good report says: what the gap is, why, who owns it, what the action is, and when its effect will be reviewed."},
 {"type":"note","t":"A recurring question: is a positive variance always good? No. Sales above plan may mean excess discounting or worse collection, which is not automatically a success."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"الميزانية: ١٠٬٠٠٠ وحدة بسعر ١٠٠. الفعلي: ١١٬٠٠٠ وحدة بسعر ٩٨."},
 {"type":"calc","title":"تفكيك الانحراف","lines":[
  ["الميزانية = ١٠٬٠٠٠ × ١٠٠","١٬٠٠٠٬٠٠٠"],
  ["الفعلي = ١١٬٠٠٠ × ٩٨","١٬٠٧٨٬٠٠٠"],
  ["انحراف الحجم = (١١٬٠٠٠ − ١٠٬٠٠٠) × ١٠٠","+١٠٠٬٠٠٠"],
  ["انحراف السعر = (٩٨ − ١٠٠) × ١١٬٠٠٠","(٢٢٬٠٠٠)"],
  ["الإجمالي","+٧٨٬٠٠٠"]]},
 {"type":"p","t":"ولو أضفنا التكلفة: الميزانية ٦٠ للوحدة والفعلي ٦٢ على ١١٬٠٠٠ وحدة."},
 {"type":"calc","title":"انحراف التكلفة","lines":[
  ["الميزانية المرنة = ١١٬٠٠٠ × ٦٠","٦٦٠٬٠٠٠"],
  ["الفعلي = ١١٬٠٠٠ × ٦٢","٦٨٢٬٠٠٠"],
  ["انحراف الإنفاق","(٢٢٬٠٠٠)"],
  ["صافي أثر الإيراد والتكلفة","+٧٨٬٠٠٠ − ٢٢٬٠٠٠ = ٥٦٬٠٠٠"],
  ["القراءة","الحجم غطى ضعف السعر والتكلفة"]]},
 {"type":"note","t":"القراءة: ١٠٠٬٠٠٠ من الحجم قابلتها ٢٢٬٠٠٠ خسارة سعر و٢٢٬٠٠٠ زيادة تكلفة. التقرير الذي يقول «تجاوزنا الميزانية» فقط يخفي أن السبب خصومات."}],
 "en":[{"type":"p","t":"The budget: 10,000 units at 100. The actual: 11,000 units at 98."},
 {"type":"calc","title":"Decomposing the variance","lines":[
  ["Budget = 10,000 x 100","1,000,000"],
  ["Actual = 11,000 x 98","1,078,000"],
  ["Volume variance = (11,000 - 10,000) x 100","+100,000"],
  ["Price variance = (98 - 100) x 11,000","(22,000)"],
  ["The total","+78,000"]]},
 {"type":"p","t":"Adding cost: the budget is 60 a unit and the actual 62 on 11,000 units."},
 {"type":"calc","title":"The cost variance","lines":[
  ["Flexible budget = 11,000 x 60","660,000"],
  ["Actual = 11,000 x 62","682,000"],
  ["The spending variance","(22,000)"],
  ["Net effect of revenue and cost","+78,000 - 22,000 = 56,000"],
  ["The reading","Volume covered twice the price and cost gaps"]]},
 {"type":"note","t":"The reading: 100,000 from volume offset by 22,000 of lost price and 22,000 of higher cost. A report that only says \"we beat the budget\" hides that the cause was discounting."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["مقارنة بتكلفة ميزانية حجم مختلف","ميزانية مرنة"],
  ["انحراف إيجابي يعني نجاحًا","قد يكون خصمًا"],
  ["انحراف بلا إجراء","إجراء ومسؤول وموعد"],
  ["توقع مستمر يلغي الميزانية","يكملها"],
  ["تفسير واحد لكل الفروق","تفكيك إلى حجم وسعر وتكلفة"]]},
 {"type":"p","t":"واحفظ المعادلة: انحراف الإيراد = أثر الحجم + أثر السعر، وانحراف التكلفة = أثر الحجم + أثر الإنفاق. التفكيك هو ما يحول الرقم إلى قرار."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Comparing with a budget cost at a different volume","A flexible budget"],
  ["A positive variance means success","It may be discounting"],
  ["A variance with no action","An action, an owner and a date"],
  ["A rolling forecast replaces the budget","It completes it"],
  ["One explanation for every gap","Split into volume, price and cost"]]},
 {"type":"p","t":"Remember the equation: revenue variance = volume effect + price effect, and cost variance = volume effect + spending effect. The split is what turns a number into a decision."}]})

dump('cf4-15', CR_AR, CR_EN, "تحليل الانحرافات والتوقعات المرنة", "الميزانية المرنة، وتفكيك الحجم والسعر والإنفاق",
 "Variance analysis and rolling forecasts", "The flexible budget, and splitting volume, price and spending",
 [{"t":"الانحرافات","kids":["حجم","سعر","إنفاق"]},{"t":"الأدوات","kids":["ميزانية مرنة","توقع مستمر","تصحيح"]},{"t":"القراءة","kids":["سبب","مسؤول","إجراء"]}],
 [{"t":"Variances","kids":["Volume","Price","Spending"]},{"t":"Tools","kids":["Flexible budget","Rolling forecast","Correction"]},{"t":"Reading","kids":["Cause","Owner","Action"]}],
 S,
 [{"q":"المقارنة العادلة تكون مع:","opts":["الميزانية المرنة","الميزانية الثابتة","السنة السابقة","المنافس"],"a":0,"why":"على الحجم الفعلي."},
  {"q":"١١٬٠٠٠ × ٩٨ يساوي:","opts":["١٬٠٧٨٬٠٠٠","١٬١٠٠٬٠٠٠","١٬٠٥٠٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"الإيراد الفعلي."},
  {"q":"انحراف الحجم = (١١٬٠٠٠ − ١٠٬٠٠٠) × ١٠٠ يساوي:","opts":["+١٠٠٬٠٠٠","−٢٢٬٠٠٠","+٧٨٬٠٠٠","+٥٠٬٠٠٠"],"a":0,"why":"أثر الكمية."},
  {"q":"انحراف السعر = (٩٨ − ١٠٠) × ١١٬٠٠٠ يساوي:","opts":["(٢٢٬٠٠٠)","+٢٢٬٠٠٠","(٢٠٬٠٠٠)","+٧٨٬٠٠٠"],"a":0,"why":"أثر السعر."},
  {"q":"الإجمالي في المثال:","opts":["+٧٨٬٠٠٠","+١٠٠٬٠٠٠","+٥٦٬٠٠٠","(٢٢٬٠٠٠)"],"a":0,"why":"١٬٠٧٨ − ١٬٠٠٠."},
  {"q":"انحراف الإنفاق في التكلفة:","opts":["(٢٢٬٠٠٠)","+٢٢٬٠٠٠","صفر","+٥٦٬٠٠٠"],"a":0,"why":"٦٨٢ − ٦٦٠."},
  {"q":"التوقع المستمر:","opts":["يكمل الميزانية","يلغيها","بديل عن المساءلة","غير مفيد"],"a":0,"why":"مرجع وتوقع."},
  {"q":"انحراف إيجابي في الإيراد:","opts":["قد يكون خصمًا","نجاح دائمًا","خطأ دائمًا","لا يُفسر"],"a":0,"why":"يحتاج تفكيكًا."}],
 [{"q":"A fair comparison is against:","opts":["The flexible budget","The static budget","Last year","The competitor"],"a":0,"why":"At the actual volume."},
  {"q":"11,000 x 98 equals:","opts":["1,078,000","1,100,000","1,050,000","1,000,000"],"a":0,"why":"Actual revenue."},
  {"q":"Volume variance = (11,000 - 10,000) x 100 equals:","opts":["+100,000","-22,000","+78,000","+50,000"],"a":0,"why":"The quantity effect."},
  {"q":"Price variance = (98 - 100) x 11,000 equals:","opts":["(22,000)","+22,000","(20,000)","+78,000"],"a":0,"why":"The price effect."},
  {"q":"The total in the example is:","opts":["+78,000","+100,000","+56,000","(22,000)"],"a":0,"why":"1,078 - 1,000."},
  {"q":"The spending variance on cost is:","opts":["(22,000)","+22,000","Zero","+56,000"],"a":0,"why":"682 - 660."},
  {"q":"A rolling forecast:","opts":["Completes the budget","Replaces it","Removes accountability","Is not useful"],"a":0,"why":"A reference and a forecast."},
  {"q":"A positive revenue variance:","opts":["May be discounting","Is always success","Is always an error","Is not explained"],"a":0,"why":"It needs a split."}],
 SRC_AR % "تحليل الانحرافات والتوقعات المرنة", SRC_EN % "variance analysis and rolling forecasts")
