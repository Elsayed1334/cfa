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

# ---- cf4-19 multiples ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"المضاعف طريقة تقييم نسبية: كم يدفع السوق مقابل وحدة من الأرباح أو التدفق؟ وقيمتها كلها في اختيار الأقران الصحيحين، لا في الحساب نفسه."},
 {"type":"table","title":"مضاعفات شائعة","head":["المضاعف","الاستخدام"],"rows":[
  ["EV/EBITDA","مقارنة منشآت باختلاف هيكل الدين"],
  ["EV/EBIT","حيث يختلف الإهلاك"],
  ["P/E","شركات ناضجة بأرباح مستقرة"],
  ["EV/Revenue","شركات بلا ربح بعد"]]},
 {"type":"note","t":"قاعدة: EV مع EBITDA، وP مع صافي الدخل. خلط البسط والمقام (مثل EV على صافي الدخل) ينتج مضاعفًا لا معنى له."}],
 "en":[{"type":"p","t":"A multiple is a relative valuation: how much does the market pay for one unit of earnings or cash flow? Its whole value lies in choosing the right peers, not in the arithmetic."},
 {"type":"table","title":"Common multiples","head":["Multiple","Use"],"rows":[
  ["EV/EBITDA","Comparing firms with different debt structures"],
  ["EV/EBIT","Where depreciation differs"],
  ["P/E","Mature companies with stable earnings"],
  ["EV/Revenue","Companies not yet profitable"]]},
 {"type":"note","t":"The rule: EV with EBITDA, and P with net income. Mixing the numerator and denominator, such as EV over net income, produces a multiple with no meaning."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"الأقران يُختارون بالقطاع، والحجم، والنمو، والهامش، والجغرافيا. وكل اختلاف جوهري في هذه الخصائص يحتاج خصمًا أو تعديلًا في المضاعف."},
 {"type":"table","title":"اختبار القرين","head":["الخاصية","أثر الاختلاف"],"rows":[
  ["القطاع","المضاعف يختلف جذريًا"],
  ["الحجم","الأكبر عادة أعلى مضاعفًا"],
  ["النمو","الأسرع نموًا أعلى"],
  ["الهامش","الأعلى هامشًا أعلى"],
  ["الجغرافيا","المخاطر القطرية تُعدل"]]},
 {"type":"p","t":"والوسيط أفضل من المتوسط لأن المضاعفات تتوزع بميل، وقرين واحد شاذ يرفع المتوسط ويضلل. والوسيط يقاوم هذا الشذوذ."},
 {"type":"note","t":"وسؤال متكرر: هل يُضاف علاوة سيطرة في تقييم بالمضاعفات؟ لا في المضاعف السوقي، لأن مضاعفات السوق لأسهم أقلية. العلاوة تُضاف عند تقييم صفقة استحواذ."}],
 "en":[{"type":"p","t":"Peers are chosen by sector, size, growth, margin and geography. Every material difference in those characteristics needs a discount or an adjustment to the multiple."},
 {"type":"table","title":"Testing a peer","head":["Characteristic","Effect of a difference"],"rows":[
  ["Sector","The multiple differs fundamentally"],
  ["Size","Larger usually carries a higher multiple"],
  ["Growth","Faster growth, higher multiple"],
  ["Margin","Higher margin, higher multiple"],
  ["Geography","Country risk is adjusted"]]},
 {"type":"p","t":"The median beats the mean because multiples are skewed, and one outlier peer lifts the average and misleads. The median resists that outlier."},
 {"type":"note","t":"A recurring question: is a control premium added in a multiples valuation? Not to the market multiple, because market multiples reflect minority stakes. The premium is added when valuing an acquisition."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"وسيط EV/EBITDA للأقران ٧٫٥ مرة، وEBITDA الشركة ٢٬٠٠٠٬٠٠٠، والدين ٣٬٠٠٠٬٠٠٠، والنقد ٦٢٥٬٠٠٠."},
 {"type":"calc","title":"من المضاعف إلى الحقوق","lines":[
  ["قيمة المنشأة = ٧٫٥ × ٢٬٠٠٠٬٠٠٠","١٥٬٠٠٠٬٠٠٠"],
  ["− الدين","(٣٬٠٠٠٬٠٠٠)"],
  ["+ النقد","٦٢٥٬٠٠٠"],
  ["قيمة الحقوق","١٢٬٦٢٥٬٠٠٠"],
  ["على ١٬٠٠٠٬٠٠٠ سهم","١٢٫٦٣ للسهم"]]},
 {"type":"p","t":"ولو كان القرين الأقرب نموًا أسرع بضعف، لكان مضاعفه ٩ مرات، ولوجب خصم ١٥٪ لاختلاف النمو قبل الاستخدام."},
 {"type":"calc","title":"تعديل اختلاف النمو","lines":[
  ["مضاعف القرين","٩٫٠"],
  ["خصم اختلاف النمو ١٥٪","٩ × ٠٫٨٥ = ٧٫٦٥"],
  ["قيمة المنشأة = ٧٫٦٥ × ٢٬٠٠٠٬٠٠٠","١٥٬٣٠٠٬٠٠٠"],
  ["قيمة الحقوق بعد الدين والنقد","١٢٬٩٢٥٬٠٠٠"],
  ["الفرق عن الوسيط","+٣٠٠٬٠٠٠"]]},
 {"type":"note","t":"القراءة: ١٢٬٦٢٥٬٠٠٠ من الوسيط و١٢٬٩٢٥٬٠٠٠ بعد تعديل النمو. الفرق ٢٫٤٪ فقط، وهذا يعني أن التقييم مستقر ولا يعتمد على قرين واحد."}],
 "en":[{"type":"p","t":"The peers' median EV/EBITDA is 7.5 times, the company's EBITDA is 2,000,000, debt is 3,000,000 and cash 625,000."},
 {"type":"calc","title":"From the multiple to equity","lines":[
  ["Enterprise value = 7.5 x 2,000,000","15,000,000"],
  ["- Debt","(3,000,000)"],
  ["+ Cash","625,000"],
  ["Equity value","12,625,000"],
  ["On 1,000,000 shares","12.63 a share"]]},
 {"type":"p","t":"If the closest peer grew twice as fast and traded at 9 times, a 15% discount for the growth difference would be needed before use."},
 {"type":"calc","title":"Adjusting for the growth difference","lines":[
  ["The peer multiple","9.0"],
  ["A 15% discount for growth","9 x 0.85 = 7.65"],
  ["Enterprise value = 7.65 x 2,000,000","15,300,000"],
  ["Equity value after debt and cash","12,925,000"],
  ["The gap to the median","+300,000"]]},
 {"type":"note","t":"The reading: 12,625,000 from the median and 12,925,000 after the growth adjustment. The 2.4% gap means the valuation is stable and does not rest on a single peer."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["EV على صافي الدخل","EV على EBITDA أو EBIT"],
  ["متوسط بلا فحص الشواذ","الوسيط"],
  ["قرين من قطاع مختلف","قرين مطابق"],
  ["علاوة سيطرة في مضاعف السوق","تُضاف للاستحواذ فقط"],
  ["مضاعف بلا تعديل نمو","تعديل للاختلاف"]]},
 {"type":"p","t":"واحفظ أن المضاعف أداة تحقق لا أداة يقين: قيمته في أنه يعطي مدى معقولًا يقارن به التقييم بالخصم، لا رقمًا نهائيًا يُبنى عليه القرار وحده."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["EV over net income","EV over EBITDA or EBIT"],
  ["A mean with no outlier check","The median"],
  ["A peer from another sector","A matching peer"],
  ["A control premium in a market multiple","Added for acquisitions only"],
  ["A multiple with no growth adjustment","Adjust for the difference"]]},
 {"type":"p","t":"Remember that a multiple is a checking tool rather than a certainty: its value is the reasonable range it gives against a discounted valuation, not a final number to decide on alone."}]})

dump('cf4-19', CR_AR, CR_EN, "المضاعفات السوقية واختيار الأقران", "EV مع EBITDA، والوسيط، وتعديل الاختلافات",
 "Market multiples and peer selection", "EV with EBITDA, the median, and adjusting for differences",
 [{"t":"المضاعفات","kids":["EV/EBITDA","EV/EBIT","P/E","EV/Revenue"]},{"t":"الأقران","kids":["قطاع","حجم","نمو","هامش"]},{"t":"التعديل","kids":["شواذ","وسيط","علاوة"]}],
 [{"t":"Multiples","kids":["EV/EBITDA","EV/EBIT","P/E","EV/Revenue"]},{"t":"Peers","kids":["Sector","Size","Growth","Margin"]},{"t":"Adjustment","kids":["Outliers","Median","Premium"]}],
 S,
 [{"q":"EV يُقارن بـ:","opts":["EBITDA","صافي الدخل","الإيراد فقط","الأصول"],"a":0,"why":"توافق البسط والمقام."},
  {"q":"٧٫٥ × ٢٬٠٠٠٬٠٠٠ يساوي:","opts":["١٥٬٠٠٠٬٠٠٠","١٢٬٦٢٥٬٠٠٠","١٧٬٥٠٠٬٠٠٠","١٣٬٥٠٠٬٠٠٠"],"a":0,"why":"قيمة المنشأة."},
  {"q":"١٥٬٠٠٠٬٠٠٠ − ٣٬٠٠٠٬٠٠٠ + ٦٢٥٬٠٠٠ يساوي:","opts":["١٢٬٦٢٥٬٠٠٠","١٢٬٠٠٠٬٠٠٠","١٨٬٦٢٥٬٠٠٠","١١٬٣٧٥٬٠٠٠"],"a":0,"why":"قيمة الحقوق."},
  {"q":"١٢٬٦٢٥٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠ سهم يساوي:","opts":["١٢٫٦٣","١٥٫٠٠","١١٫٣٨","١٣٫٥٠"],"a":0,"why":"سعر السهم."},
  {"q":"الوسيط أفضل من المتوسط لأن المضاعفات:","opts":["تتوزع بميل","متساوية","ثابتة","لا شواذ فيها"],"a":0,"why":"مقاومة الشذوذ."},
  {"q":"علاوة السيطرة تُضاف في:","opts":["صفقة استحواذ","مضاعف السوق","القيمة الدفترية","لا تُضاف"],"a":0,"why":"فرق الغرض."},
  {"q":"قرين بقطاع مختلف:","opts":["غير صالح","صالح دائمًا","أفضل","محايد"],"a":0,"why":"القطاع أول خاصية."},
  {"q":"المضاعف أداة:","opts":["تحقق من مدى","يقين نهائي","تحديد التدفق","حساب WACC"],"a":0,"why":"مدى لا يقين."}],
 [{"q":"EV is compared with:","opts":["EBITDA","Net income","Revenue only","Assets"],"a":0,"why":"Numerator and denominator must match."},
  {"q":"7.5 x 2,000,000 equals:","opts":["15,000,000","12,625,000","17,500,000","13,500,000"],"a":0,"why":"Enterprise value."},
  {"q":"15,000,000 - 3,000,000 + 625,000 equals:","opts":["12,625,000","12,000,000","18,625,000","11,375,000"],"a":0,"why":"Equity value."},
  {"q":"12,625,000 / 1,000,000 shares equals:","opts":["12.63","15.00","11.38","13.50"],"a":0,"why":"Price per share."},
  {"q":"The median beats the mean because multiples are:","opts":["Skewed","Equal","Fixed","Free of outliers"],"a":0,"why":"Resisting outliers."},
  {"q":"A control premium is added in:","opts":["An acquisition","A market multiple","Book value","Never"],"a":0,"why":"A different purpose."},
  {"q":"A peer from another sector is:","opts":["Invalid","Always valid","Better","Neutral"],"a":0,"why":"Sector is the first characteristic."},
  {"q":"A multiple is a tool for:","opts":["Checking a range","Final certainty","Deriving the flow","Computing WACC"],"a":0,"why":"A range, not certainty."}],
 SRC_AR % "المضاعفات السوقية واختيار الأقران", SRC_EN % "market multiples and peer selection")

# ---- cf4-20 transaction multiples and private valuation ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"تقييم صفقة استحواذ يختلف عن تقييم سهم متداول: الأول يشمل علاوة سيطرة، والثاني تقييم أقلية. وتقييم شركة خاصة يشمل خصمًا لانعدام السوق، وإلا بدت أغلى من نظيرتها المتداولة."},
 {"type":"table","title":"ثلاثة تعديلات","head":["التعديل","المعنى"],"rows":[
  ["علاوة سيطرة","فرق سعر السيطرة عن سعر الأقلية"],
  ["خصم انعدام السوق","لسهولة بيع السهم"],
  ["خصم أقلية","لغياب التأثير في القرار"]]},
 {"type":"note","t":"قاعدة: لا تُضاف علاوة السيطرة وتُخصم علاوة الأقلية في نفس الحساب. كل تقييم يبدأ من مستوى السيطرة الذي يفترضه، ثم يُعدل مرة واحدة."}],
 "en":[{"type":"p","t":"Valuing an acquisition differs from valuing a traded share: the first includes a control premium and the second a minority valuation. A private company valuation includes a discount for lack of marketability, otherwise it looks dearer than its listed peer."},
 {"type":"table","title":"Three adjustments","head":["Adjustment","Meaning"],"rows":[
  ["Control premium","The gap between control and minority price"],
  ["Discount for lack of marketability","For the ease of selling the share"],
  ["Minority discount","For the absence of influence over decisions"]]},
 {"type":"note","t":"The rule: never add a control premium and deduct a minority discount in the same calculation. Each valuation starts from the level of control it assumes, then adjusts once."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"مضاعفات الصفقات تُجمع من معاملات مشابهة في القطاع والحجم والتاريخ، وتُعدل للظروف. ومضاعف الصفقة أعلى عادة من مضاعف السوق بسبب السيطرة والتآزر."},
 {"type":"table","title":"التسلسل الصحيح","head":["الخطوة","المعالجة"],"rows":[
  ["١","قيمة أقلية من مضاعف السوق"],
  ["٢","إضافة علاوة سيطرة"],
  ["٣","خصم انعدام السوق إن كانت خاصة"],
  ["٤","مقارنة الناتج بمضاعفات الصفقات"]]},
 {"type":"p","t":"والتآزر لا يُدفع للمالك بلا مقابل: المشتري يدفع جزءًا منه ويتحفظ على الباقي. والنموذج الجيد يفصل قيمة الشركة القائمة عن قيمة التآزر."},
 {"type":"note","t":"وسؤال متكرر: هل خصم انعدام السوق يُطبق على شركة تُباع بالكامل؟ أقل، لأن البيع الكامل يزيل مشكلة السيولة، ويبقى الخصم للتقييم كأصل محتفظ به."}],
 "en":[{"type":"p","t":"Transaction multiples are gathered from comparable deals by sector, size and date, and adjusted for circumstances. A transaction multiple usually exceeds a market multiple because of control and synergies."},
 {"type":"table","title":"The correct sequence","head":["Step","Treatment"],"rows":[
  ["1","A minority value from the market multiple"],
  ["2","Add a control premium"],
  ["3","Apply a marketability discount where private"],
  ["4","Compare the result with transaction multiples"]]},
 {"type":"p","t":"Synergy is not paid to the owner without limit: the buyer pays part of it and keeps the rest. A good model separates the value of the standalone company from the value of synergy."},
 {"type":"note","t":"A recurring question: is the marketability discount applied to a company sold outright? Less so, because an outright sale removes the liquidity problem; the discount remains for a valuation as a held asset."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"مضاعف سوقي ١٠ مرات، علاوة سيطرة ٢٥٪، شركة خاصة بخصم انعدام سوق ٢٠٪، EBITDA ٢٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"التسلسل","lines":[
  ["قيمة أقلية = ١٠ × ٢٬٠٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠"],
  ["+ علاوة سيطرة ٢٥٪ = × ١٫٢٥","٢٥٬٠٠٠٬٠٠٠"],
  ["− خصم انعدام السوق ٢٠٪ = × ٠٫٨٠","٢٠٬٠٠٠٬٠٠٠"],
  ["النتيجة","٢٠٬٠٠٠٬٠٠٠"],
  ["الملاحظة","العلاوتان تعادلتا في هذا المثال"]]},
 {"type":"p","t":"ولو كان الخصم ٣٠٪ بدلًا من ٢٠٪، لكانت النتيجة ٢٥٬٠٠٠٬٠٠٠ × ٠٫٧ = ١٧٬٥٠٠٬٠٠٠."},
 {"type":"calc","title":"حساسية الخصم","lines":[
  ["خصم ٢٠٪","٢٠٬٠٠٠٬٠٠٠"],
  ["خصم ٣٠٪","١٧٬٥٠٠٬٠٠٠"],
  ["الفرق","٢٬٥٠٠٬٠٠٠"],
  ["نسبته من القيمة","١٢٫٥٪"],
  ["السبب","خصم يُطبق على رقم كبير"]]},
 {"type":"note","t":"القراءة: ١٠ نقاط في الخصم غيّرت القيمة ١٢٫٥٪. ولهذا يُوثق أساس كل خصم، وإلا أصبح التقييم قابلًا للتحريك بلا حد."}],
 "en":[{"type":"p","t":"A market multiple of 10 times, a control premium of 25%, a private company with a 20% marketability discount, and EBITDA of 2,000,000."},
 {"type":"calc","title":"The sequence","lines":[
  ["Minority value = 10 x 2,000,000","20,000,000"],
  ["+ A 25% control premium = x 1.25","25,000,000"],
  ["- A 20% marketability discount = x 0.80","20,000,000"],
  ["The result","20,000,000"],
  ["The note","The two adjustments offset in this example"]]},
 {"type":"p","t":"Had the discount been 30% rather than 20%, the result would be 25,000,000 x 0.7 = 17,500,000."},
 {"type":"calc","title":"Discount sensitivity","lines":[
  ["A 20% discount","20,000,000"],
  ["A 30% discount","17,500,000"],
  ["The difference","2,500,000"],
  ["As a share of value","12.5%"],
  ["The cause","A discount applied to a large number"]]},
 {"type":"note","t":"The reading: 10 points of discount moved the value by 12.5%. That is why the basis of every discount is documented, otherwise the valuation becomes adjustable without limit."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["علاوة وخصم في نفس الحساب","تعديل واحد بترتيب"],
  ["مضاعف صفقة كمضاعف سوق","مختلفان بالسيطرة"],
  ["خصم سيولة بلا أساس","أساس موثق"],
  ["خلط التآزر بقيمة الشركة","فصل واضح"],
  ["خصم أقلية بعد علاوة سيطرة","تناقض"]]},
 {"type":"p","t":"واحفظ الترتيب: قيمة أقلية، فعلاوة سيطرة، فخصم سيولة، ثم مقارنة بمضاعفات الصفقات. أي قفز بين الخطوات ينتج رقمًا لا يمكن الدفاع عنه."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A premium and a discount in one calculation","One adjustment, in sequence"],
  ["A transaction multiple as a market multiple","They differ by control"],
  ["A liquidity discount with no basis","A documented basis"],
  ["Mixing synergy with company value","A clear separation"],
  ["A minority discount after a control premium","Contradictory"]]},
 {"type":"p","t":"Keep the order: a minority value, then a control premium, then a marketability discount, then a comparison with transaction multiples. Skipping a step produces a number you cannot defend."}]})

dump('cf4-19', CR_AR, CR_EN, "المضاعفات السوقية واختيار الأقران", "EV مع EBITDA، والوسيط، وتعديل الاختلافات",
 "Market multiples and peer selection", "EV with EBITDA, the median, and adjusting for differences",
 [{"t":"المضاعفات","kids":["EV/EBITDA","EV/EBIT","P/E","EV/Revenue"]},{"t":"الأقران","kids":["قطاع","حجم","نمو","هامش"]},{"t":"التعديل","kids":["شواذ","وسيط","علاوة"]}],
 [{"t":"Multiples","kids":["EV/EBITDA","EV/EBIT","P/E","EV/Revenue"]},{"t":"Peers","kids":["Sector","Size","Growth","Margin"]},{"t":"Adjustment","kids":["Outliers","Median","Premium"]}],
 S,
 [{"q":"EV يُقارن بـ:","opts":["EBITDA","صافي الدخل","الإيراد فقط","الأصول"],"a":0,"why":"توافق البسط والمقام."},
  {"q":"٧٫٥ × ٢٬٠٠٠٬٠٠٠ يساوي:","opts":["١٥٬٠٠٠٬٠٠٠","١٢٬٦٢٥٬٠٠٠","١٧٬٥٠٠٬٠٠٠","١٣٬٥٠٠٬٠٠٠"],"a":0,"why":"قيمة المنشأة."},
  {"q":"١٥٬٠٠٠٬٠٠٠ − ٣٬٠٠٠٬٠٠٠ + ٦٢٥٬٠٠٠ يساوي:","opts":["١٢٬٦٢٥٬٠٠٠","١٢٬٠٠٠٬٠٠٠","١٨٬٦٢٥٬٠٠٠","١١٬٣٧٥٬٠٠٠"],"a":0,"why":"قيمة الحقوق."},
  {"q":"١٢٬٦٢٥٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠ سهم يساوي:","opts":["١٢٫٦٣","١٥٫٠٠","١١٫٣٨","١٣٫٥٠"],"a":0,"why":"سعر السهم."},
  {"q":"الوسيط أفضل من المتوسط لأن المضاعفات:","opts":["تتوزع بميل","متساوية","ثابتة","بلا شواذ"],"a":0,"why":"مقاومة الشذوذ."},
  {"q":"علاوة السيطرة تُضاف في:","opts":["صفقة استحواذ","مضاعف السوق","القيمة الدفترية","لا تُضاف"],"a":0,"why":"فرق الغرض."},
  {"q":"قرين بقطاع مختلف:","opts":["غير صالح","صالح دائمًا","أفضل","محايد"],"a":0,"why":"القطاع أول خاصية."},
  {"q":"المضاعف أداة:","opts":["تحقق من مدى","يقين نهائي","تحديد التدفق","حساب WACC"],"a":0,"why":"مدى لا يقين."}],
 [{"q":"EV is compared with:","opts":["EBITDA","Net income","Revenue only","Assets"],"a":0,"why":"Numerator and denominator must match."},
  {"q":"7.5 x 2,000,000 equals:","opts":["15,000,000","12,625,000","17,500,000","13,500,000"],"a":0,"why":"Enterprise value."},
  {"q":"15,000,000 - 3,000,000 + 625,000 equals:","opts":["12,625,000","12,000,000","18,625,000","11,375,000"],"a":0,"why":"Equity value."},
  {"q":"12,625,000 / 1,000,000 shares equals:","opts":["12.63","15.00","11.38","13.50"],"a":0,"why":"Price per share."},
  {"q":"The median beats the mean because multiples are:","opts":["Skewed","Equal","Fixed","Free of outliers"],"a":0,"why":"Resisting outliers."},
  {"q":"A control premium is added in:","opts":["An acquisition","A market multiple","Book value","Never"],"a":0,"why":"A different purpose."},
  {"q":"A peer from another sector is:","opts":["Invalid","Always valid","Better","Neutral"],"a":0,"why":"Sector comes first."},
  {"q":"A multiple is a tool for:","opts":["Checking a range","Final certainty","Deriving the flow","Computing WACC"],"a":0,"why":"A range, not certainty."}],
 SRC_AR % "المضاعفات السوقية واختيار الأقران", SRC_EN % "market multiples and peer selection")

dump('cf4-20', CR_AR, CR_EN, "مضاعفات الصفقات وتقييم الشركات الخاصة", "علاوة السيطرة وخصم انعدام السوق بالترتيب",
 "Transaction multiples and private company valuation", "Control premium and marketability discount, in order",
 [{"t":"التعديلات","kids":["علاوة سيطرة","خصم سيولة","خصم أقلية"]},{"t":"التسلسل","kids":["أقلية","سيطرة","سيولة","مقارنة"]},{"t":"التآزر","kids":["قيمة قائمة","قيمة تآزر"]}],
 [{"t":"Adjustments","kids":["Control premium","Marketability","Minority"]},{"t":"Sequence","kids":["Minority","Control","Liquidity","Compare"]},{"t":"Synergy","kids":["Standalone","Synergy value"]}],
 S,
 [{"q":"مضاعف الصفقة أعلى من مضاعف السوق بسبب:","opts":["السيطرة والتآزر","الديون","الضرائب","التضخم"],"a":0,"why":"فرق الغرض."},
  {"q":"١٠ × ٢٬٠٠٠٬٠٠٠ يساوي:","opts":["٢٠٬٠٠٠٬٠٠٠","٢٥٬٠٠٠٬٠٠٠","١٧٬٥٠٠٬٠٠٠","١٢٬٠٠٠٬٠٠٠"],"a":0,"why":"قيمة أقلية."},
  {"q":"٢٠٬٠٠٠٬٠٠٠ × ١٫٢٥ يساوي:","opts":["٢٥٬٠٠٠٬٠٠٠","٢٢٬٥٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠","٢٨٬٠٠٠٬٠٠٠"],"a":0,"why":"بعد علاوة السيطرة."},
  {"q":"٢٥٬٠٠٠٬٠٠٠ × ٠٫٨٠ يساوي:","opts":["٢٠٬٠٠٠٬٠٠٠","١٧٬٥٠٠٬٠٠٠","٢٢٬٥٠٠٬٠٠٠","١٩٬٠٠٠٬٠٠٠"],"a":0,"why":"بعد خصم السيولة."},
  {"q":"٢٥٬٠٠٠٬٠٠٠ × ٠٫٧٠ يساوي:","opts":["١٧٬٥٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠","١٥٬٠٠٠٬٠٠٠","١٨٬٧٥٠٬٠٠٠"],"a":0,"why":"خصم ٣٠٪."},
  {"q":"علاوة سيطرة ثم خصم أقلية:","opts":["تناقض","صحيح","مطلوب","محايد"],"a":0,"why":"تعديل واحد."},
  {"q":"خصم انعدام السوق يحتاج:","opts":["أساسًا موثقًا","لا شيء","موافقة","مقارنة WACC"],"a":0,"why":"قابلية الدفاع."},
  {"q":"التآزر يُفصل عن:","opts":["قيمة الشركة القائمة","الدين","النقد","الضريبة"],"a":0,"why":"نموذج واضح."}],
 [{"q":"A transaction multiple exceeds a market multiple because of:","opts":["Control and synergy","Debt","Tax","Inflation"],"a":0,"why":"A different purpose."},
  {"q":"10 x 2,000,000 equals:","opts":["20,000,000","25,000,000","17,500,000","12,000,000"],"a":0,"why":"Minority value."},
  {"q":"20,000,000 x 1.25 equals:","opts":["25,000,000","22,500,000","20,000,000","28,000,000"],"a":0,"why":"After the control premium."},
  {"q":"25,000,000 x 0.80 equals:","opts":["20,000,000","17,500,000","22,500,000","19,000,000"],"a":0,"why":"After the marketability discount."},
  {"q":"25,000,000 x 0.70 equals:","opts":["17,500,000","20,000,000","15,000,000","18,750,000"],"a":0,"why":"A 30% discount."},
  {"q":"A control premium then a minority discount is:","opts":["Contradictory","Correct","Required","Neutral"],"a":0,"why":"One adjustment only."},
  {"q":"A marketability discount needs:","opts":["A documented basis","Nothing","Approval","A WACC comparison"],"a":0,"why":"Defensibility."},
  {"q":"Synergy is separated from:","opts":["The standalone company value","Debt","Cash","Tax"],"a":0,"why":"A clear model."}],
 SRC_AR % "مضاعفات الصفقات وتقييم الشركات الخاصة", SRC_EN % "transaction multiples and private company valuation")

dump('cf4-21', CR_AR, CR_EN, "لوحات المعلومات والمخططات المالية", "اختيار المخطط الصحيح، وجسر الأرباح، وتجنب الزخرفة",
 "Financial dashboards and charts", "Choosing the right chart, the earnings bridge, and avoiding clutter",
 [{"t":"اختيار المخطط","kids":["أعمدة","خط","جسر","جدول"]},{"t":"الجسر","kids":["بداية","بنود","نهاية"]},{"t":"اللوحة","kids":["KPI","تنبيه","مصدر"]}],
 [{"t":"Chart choice","kids":["Bars","Line","Waterfall","Table"]},{"t":"The bridge","kids":["Start","Items","End"]},{"t":"The dashboard","kids":["KPIs","Alerts","Source"]}],
 [{"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
  {"type":"p","t":"المخطط ليس زينة: هو قرار. الأعمدة للمقارنة بين فئات، والخط للزمن، والجسر لتفكيك التغير إلى أسبابه، والجدول حين تكون الدقة أهم من الصورة."},
  {"type":"table","title":"متى تستخدم ماذا","head":["الحالة","المخطط"],"rows":[
   ["مقارنة بين سنوات","أعمدة"],
   ["اتجاه شهري","خط"],
   ["لماذا تغير الربح","جسر"],
   ["أرقام تحتاج دقة","جدول"]]},
  {"type":"note","t":"قاعدة: محور الأعمدة يبدأ من الصفر. محور مقطوع يضخم فروقًا صغيرة ويجعل ٢٪ تبدو انهيارًا."}],
  "en":[{"type":"p","t":"A chart is not decoration: it is a decision. Bars compare categories, lines show time, a waterfall breaks a change into its causes, and a table wins when precision matters more than the picture."},
  {"type":"table","title":"When to use what","head":["Case","Chart"],"rows":[
   ["A comparison across years","Bars"],
   ["A monthly trend","A line"],
   ["Why profit moved","A waterfall"],
   ["Numbers that need precision","A table"]]},
  {"type":"note","t":"The rule: a bar axis starts at zero. A truncated axis exaggerates small gaps and makes 2% look like a collapse."}]},
  {"h_ar":"القواعد","h_en":"The rules","ar":[
   {"type":"p","t":"اللوحة الجيدة تُقرأ في ثوان: ثلاثة إلى خمسة مؤشرات، كل مؤشر بمقارنة (بالفترة السابقة أو بالميزانية) وباتجاه، ومصدر مكتوب لكل رقم."},
   {"type":"table","title":"عناصر اللوحة","head":["العنصر","الغرض"],"rows":[
    ["المؤشر","قياس واحد واضح"],
    ["المقارنة","معنى للرقم"],
    ["الاتجاه","هل يتحسن؟"],
    ["المصدر","قابلية التحقق"]]},
   {"type":"p","t":"وتجنب: ثلاثي الأبعاد، والألوان الزائدة، وشبكات كثيفة، ومحاور بلا وحدات. كل عنصر لا يخدم قرارًا يُحذف."}],
  "en":[{"type":"p","t":"A good dashboard reads in seconds: three to five measures, each with a comparison (to the prior period or to budget) and a direction, and a written source for every number."},
  {"type":"table","title":"Dashboard elements","head":["Element","Purpose"],"rows":[
   ["The measure","One clear quantity"],
   ["The comparison","Meaning for the number"],
   ["The direction","Is it improving?"],
   ["The source","Verifiability"]]},
  {"type":"p","t":"Avoid 3D, extra colours, dense grids and axes with no units. Every element that serves no decision is removed."}]},
  {"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
   {"type":"p","t":"جسر من EBITDA ٢٬٠٠٠٬٠٠٠ إلى ٢٬١٥٠٬٠٠٠."},
   {"type":"calc","title":"جسر الأرباح","lines":[
    ["EBITDA بداية","٢٬٠٠٠٬٠٠٠"],
    ["أثر السعر +٢٪","+٤٠٠٬٠٠٠"],
    ["أثر الحجم −١٪","−٢٠٠٬٠٠٠"],
    ["أثر التكلفة","−٥٠٬٠٠٠"],
    ["EBITDA نهاية","٢٬١٥٠٬٠٠٠"],
    ["صافي التغير","+١٥٠٬٠٠٠ (٧٫٥٪)"]]},
   {"type":"p","t":"لاحظ أن السعر رفع ٤٠٠٬٠٠٠ والحجم خفض ٢٠٠٬٠٠٠. الجسر يقول إن النمو جاء من السعر، وهو ما لا يقوله رقم صافٍ واحد."},
   {"type":"note","t":"والقاعدة: مجموع بنود الجسر يساوي الفرق بين البداية والنهاية، وإلا كان الجسر خاطئًا."}],
  "en":[{"type":"p","t":"A bridge from EBITDA of 2,000,000 to 2,150,000."},
   {"type":"calc","title":"The earnings bridge","lines":[
    ["Opening EBITDA","2,000,000"],
    ["Price effect +2%","+400,000"],
    ["Volume effect -1%","-200,000"],
    ["Cost effect","-50,000"],
    ["Closing EBITDA","2,150,000"],
    ["The net change","+150,000 (7.5%)"]]},
   {"type":"p","t":"Note that price added 400,000 and volume took 200,000. The bridge says the growth came from price, which a single net figure does not say."},
   {"type":"note","t":"The rule: the bridge items sum to the difference between start and end, or the bridge is wrong."}]},
  {"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
   {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
    ["محور مقطوع","يبدأ من الصفر"],
    ["مخطط دائري بعشر شرائح","أعمدة"],
    ["خط لبيانات فئوية","أعمدة"],
    ["لوحة بلا مصدر","مصدر لكل رقم"],
    ["جسر لا يتوازن","مجموع = الفرق"]]},
   {"type":"p","t":"وأخيرًا: اللوحة أداة حوار لا لوحة إعلانات. إن لم تُغيّر قرارًا أو تُثرِ سؤالًا، فالتفصيل فيها يستهلك انتباه القارئ بلا مقابل."}],
  "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
    ["A truncated axis","Starts at zero"],
    ["A pie chart with ten slices","Bars"],
    ["A line for categorical data","Bars"],
    ["A dashboard with no source","A source for every number"],
    ["A bridge that does not balance","The items sum to the difference"]]},
   {"type":"p","t":"Last: a dashboard is a tool for a conversation, not a billboard. If it changes no decision and raises no question, its detail spends the reader's attention for nothing."}]}],
 [{"q":"الخط الزمني يُعرض بـ:","opts":["خط","دائري","جسر","جدول فقط"],"a":0,"why":"الزمن للخط."},
  {"q":"٢٬٠٠٠٬٠٠٠ + ٤٠٠٬٠٠٠ − ٢٠٠٬٠٠٠ − ٥٠٬٠٠٠ يساوي:","opts":["٢٬١٥٠٬٠٠٠","٢٬٢٥٠٬٠٠٠","٢٬١٠٠٬٠٠٠","٢٬٣٥٠٬٠٠٠"],"a":0,"why":"إغلاق الجسر."},
  {"q":"١٥٠٬٠٠٠ ÷ ٢٬٠٠٠٬٠٠٠ يساوي:","opts":["٧٫٥٪","٥٪","١٠٪","١٥٪"],"a":0,"why":"نسبة التغير."},
  {"q":"محور الأعمدة يبدأ من:","opts":["الصفر","أدنى قيمة","المتوسط","أي نقطة"],"a":0,"why":"تجنب التضخيم."},
  {"q":"الجسر يوضح:","opts":["أسباب التغير","النسبة فقط","التاريخ","السيولة"],"a":0,"why":"تفكيك التغير."},
  {"q":"عدد مؤشرات اللوحة الجيدة:","opts":["٣ إلى ٥","١٥","٢٠","١٠"],"a":0,"why":"قراءة في ثوان."},
  {"q":"كل رقم في اللوحة يحتاج:","opts":["مصدرًا","لونًا","ثلاثي الأبعاد","تعليقًا"],"a":0,"why":"قابلية التحقق."},
  {"q":"مجموع بنود الجسر يجب أن يساوي:","opts":["الفرق بين الطرفين","الصفر","المتوسط","التكلفة"],"a":0,"why":"اتزان الجسر."}],
 [{"q":"A time trend is shown with:","opts":["A line","A pie","A bridge","A table only"],"a":0,"why":"Time calls for a line."},
  {"q":"2,000,000 + 400,000 - 200,000 - 50,000 equals:","opts":["2,150,000","2,250,000","2,100,000","2,350,000"],"a":0,"why":"Closing the bridge."},
  {"q":"150,000 / 2,000,000 equals:","opts":["7.5%","5%","10%","15%"],"a":0,"why":"The change percentage."},
  {"q":"A bar axis starts at:","opts":["Zero","The lowest value","The mean","Any point"],"a":0,"why":"Avoiding exaggeration."},
  {"q":"A bridge shows:","opts":["The causes of a change","The ratio only","History","Liquidity"],"a":0,"why":"Breaking down a change."},
  {"q":"A good dashboard has:","opts":["3 to 5 measures","15","20","10"],"a":0,"why":"Read in seconds."},
  {"q":"Every number on a dashboard needs:","opts":["A source","A colour","3D","A comment"],"a":0,"why":"Verifiability."},
  {"q":"Bridge items must sum to:","opts":["The gap between the ends","Zero","The mean","The cost"],"a":0,"why":"A balanced bridge."}],
 SRC_AR % "لوحات المعلومات والمخططات المالية", SRC_EN % "financial dashboards and charts")
