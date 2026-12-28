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

# ---- cf4-08 ratios ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"النسبة ليست رقمًا يُقرأ وحده، بل مقارنة: مع سنة سابقة، أو مع منافس، أو مع متوسط القطاع. النسبة بلا مرجع لا تقول شيئًا."},
 {"type":"table","title":"أربع عائلات","head":["العائلة","أمثلة"],"rows":[
  ["السيولة","التداول، السريع"],
  ["الرفع","الدين إلى حقوق الملكية، تغطية الفوائد"],
  ["الكفاءة","دوران الأصول، أيام التحصيل"],
  ["الربحية","هامش صافي، عائد على حقوق الملكية"]]},
 {"type":"note","t":"قاعدة: نسبة سيولة عالية قد تكون ضعفًا لا قوة إن كانت من مخزون بطيء. الأرقام تُفسر بالتفكيك لا بالحكم المباشر."}],
 "en":[{"type":"p","t":"A ratio is not a number to read alone but a comparison: with last year, with a competitor, or with the sector average. A ratio without a reference says nothing."},
 {"type":"table","title":"Four families","head":["Family","Examples"],"rows":[
  ["Liquidity","Current, quick"],
  ["Leverage","Debt to equity, interest cover"],
  ["Efficiency","Asset turnover, collection days"],
  ["Profitability","Net margin, return on equity"]]},
 {"type":"note","t":"The rule: a high liquidity ratio may be weakness rather than strength where it comes from slow inventory. Figures are interpreted by decomposition rather than by direct verdict."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"تحليل دوبون يفكك العائد على حقوق الملكية إلى ثلاثة أسباب: هامش، ودوران، ورفع. وهو يكشف من أين جاء العائد، وهل هو مستدام."},
 {"type":"table","title":"المعادلات","head":["النسبة","المعادلة"],"rows":[
  ["التداول","أصول متداولة ÷ التزامات متداولة"],
  ["السريع","(أصول متداولة − مخزون) ÷ التزامات متداولة"],
  ["دوران الأصول","الإيراد ÷ إجمالي الأصول"],
  ["تغطية الفوائد","EBIT ÷ الفوائد"],
  ["دوبون","هامش صافي × دوران أصول × مضاعف حقوق الملكية"]]},
 {"type":"p","t":"ورفع العائد بالرفع وحده خطر: يزيد العائد في السنوات الجيدة ويضخم الخسارة في السيئة. ومن يقرأ دوبون يعرف أي مكوّن نما."},
 {"type":"note","t":"وسؤال متكرر: هل نسبة تداول ٢ جيدة؟ ليست جيدة ولا سيئة بذاتها. الجواب يعتمد على القطاع وعلى سرعة تحويل المخزون إلى نقد."}],
 "en":[{"type":"p","t":"DuPont analysis breaks return on equity into three causes: margin, turnover and leverage. It reveals where the return came from and whether it is sustainable."},
 {"type":"table","title":"The formulas","head":["Ratio","Formula"],"rows":[
  ["Current","Current assets / current liabilities"],
  ["Quick","(Current assets - inventory) / current liabilities"],
  ["Asset turnover","Revenue / total assets"],
  ["Interest cover","EBIT / interest"],
  ["DuPont","Net margin x asset turnover x equity multiplier"]]},
 {"type":"p","t":"Raising the return by leverage alone is risky: it raises the return in good years and magnifies the loss in bad ones. Reading DuPont shows which component grew."},
 {"type":"note","t":"A recurring question: is a current ratio of 2 good? It is neither good nor bad in itself. The answer depends on the sector and on how fast inventory turns into cash."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"أصول ٨٬٠٠٠٬٠٠٠، حقوق ملكية ٥٬٠٠٠٬٠٠٠، إيراد ١٠٬٠٠٠٬٠٠٠، صافي دخل ٧٧٥٬٠٠٠، أصول متداولة ٣٬٥٠٠٬٠٠٠، مخزون ١٬٢٠٠٬٠٠٠، التزامات متداولة ١٬٦٠٠٬٠٠٠، دين ٣٬٠٠٠٬٠٠٠، EBIT ١٬٣٠٠٬٠٠٠، فوائد ٣٠٠٬٠٠٠."},
 {"type":"calc","title":"السيولة والرفع","lines":[
  ["التداول = ٣٬٥٠٠ ÷ ١٬٦٠٠","٢٫١٩"],
  ["السريع = (٣٬٥٠٠ − ١٬٢٠٠) ÷ ١٬٦٠٠","١٫٤٤"],
  ["الدين إلى الحقوق = ٣٬٠٠٠ ÷ ٥٬٠٠٠","٠٫٦"],
  ["تغطية الفوائد = ١٬٣٠٠ ÷ ٣٠٠","٤٫٣٣ مرة"]]},
 {"type":"calc","title":"دوبون","lines":[
  ["هامش صافي = ٧٧٥ ÷ ١٠٬٠٠٠","٧٫٧٥٪"],
  ["دوران الأصول = ١٠٬٠٠٠ ÷ ٨٬٠٠٠","١٫٢٥"],
  ["مضاعف الحقوق = ٨٬٠٠٠ ÷ ٥٬٠٠٠","١٫٦"],
  ["٧٫٧٥٪ × ١٫٢٥ × ١٫٦","١٥٫٥٪"],
  ["العائد المباشر = ٧٧٥ ÷ ٥٬٠٠٠","١٥٫٥٪ ✓"]]},
 {"type":"note","t":"القراءة: ١٥٫٥٪ عائد على حقوق الملكية، منها ٦٠٪ رفع. ومن يرفع الدين أكثر يزيد العائد حسابيًا ويقلل الأمان فعليًا، وتغطية الفوائد ٤٫٣٣ هي الحبل الذي يحدد المساحة."}],
 "en":[{"type":"p","t":"Assets 8,000,000, equity 5,000,000, revenue 10,000,000, net income 775,000, current assets 3,500,000, inventory 1,200,000, current liabilities 1,600,000, debt 3,000,000, EBIT 1,300,000 and interest 300,000."},
 {"type":"calc","title":"Liquidity and leverage","lines":[
  ["Current = 3,500 / 1,600","2.19"],
  ["Quick = (3,500 - 1,200) / 1,600","1.44"],
  ["Debt to equity = 3,000 / 5,000","0.6"],
  ["Interest cover = 1,300 / 300","4.33 times"]]},
 {"type":"calc","title":"DuPont","lines":[
  ["Net margin = 775 / 10,000","7.75%"],
  ["Asset turnover = 10,000 / 8,000","1.25"],
  ["Equity multiplier = 8,000 / 5,000","1.6"],
  ["7.75% x 1.25 x 1.6","15.5%"],
  ["The direct return = 775 / 5,000","15.5% (check)"]]},
 {"type":"note","t":"The reading: 15.5% return on equity, of which 60% leverage. More debt would raise the arithmetic return and lower real safety, and the 4.33 interest cover is the rope that sets the room."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["نسبة بلا مرجع","مقارنة بزمن أو قطاع"],
  ["سيولة عالية تعني قوة","قد تكون مخزونًا بطيئًا"],
  ["رفع العائد بالدين مكسب","يزيد الخطر أيضًا"],
  ["دوبون تفصيل","يكشف مصدر العائد"],
  ["تغطية الفوائد مهملة","مؤشر القدرة على الاستمرار"]]},
 {"type":"p","t":"واحفظ أن النسب تُقرأ معًا: سيولة مع أيام مخزون، وربحية مع دوران، ورفع مع تغطية فوائد. النسبة الواحدة قابلة للتجميل، والمجموعة أقل."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["A ratio with no reference","Compare across time or sector"],
  ["High liquidity means strength","It may be slow inventory"],
  ["Raising return with debt is a gain","It also raises risk"],
  ["DuPont is a detail","It reveals the source of the return"],
  ["Interest cover is ignored","A signal of the ability to continue"]]},
 {"type":"p","t":"Remember that ratios are read together: liquidity with inventory days, profitability with turnover, and leverage with interest cover. A single ratio can be dressed up; the set is harder."}]})

dump('cf4-08', CR_AR, CR_EN, "تحليل النسب والهوامش والعائد", "السيولة والرفع والكفاءة والربحية، وتفكيك دوبون",
 "Ratio, margin and return analysis", "Liquidity, leverage, efficiency and profitability, and the DuPont breakdown",
 [{"t":"العائلات","kids":["سيولة","رفع","كفاءة","ربحية"]},{"t":"دوبون","kids":["هامش","دوران","رفع"]},{"t":"القراءة","kids":["مرجع","معًا","استدامة"]}],
 [{"t":"Families","kids":["Liquidity","Leverage","Efficiency","Profitability"]},{"t":"DuPont","kids":["Margin","Turnover","Leverage"]},{"t":"Reading","kids":["Reference","Together","Sustainability"]}],
 S,
 [{"q":"النسبة بلا مرجع:","opts":["لا تقول شيئًا","كافية","حكم نهائي","دقيقة"],"a":0,"why":"تحتاج مقارنة."},
  {"q":"٣٬٥٠٠ ÷ ١٬٦٠٠ يساوي:","opts":["٢٫١٩","١٫٤٤","٠٫٦","١٫٢٥"],"a":0,"why":"نسبة التداول."},
  {"q":"السريع = (٣٬٥٠٠ − ١٬٢٠٠) ÷ ١٬٦٠٠ يساوي:","opts":["١٫٤٤","٢٫١٩","١٫٢٥","٠٫٦"],"a":0,"why":"بعد استبعاد المخزون."},
  {"q":"الدين إلى الحقوق = ٣٬٠٠٠ ÷ ٥٬٠٠٠ يساوي:","opts":["٠٫٦","١٫٦","١٫٢٥","٢٫١٩"],"a":0,"why":"الرفع."},
  {"q":"تغطية الفوائد = ١٬٣٠٠ ÷ ٣٠٠ تساوي:","opts":["٤٫٣٣","٣٫٣٣","٥","٢٫٣٣"],"a":0,"why":"EBIT ÷ الفوائد."},
  {"q":"دوبون: ٧٫٧٥٪ × ١٫٢٥ × ١٫٦ يساوي:","opts":["١٥٫٥٪","١٢٪","١٨٪","٩٪"],"a":0,"why":"العائد على الحقوق."},
  {"q":"سيولة عالية بسبب مخزون بطيء:","opts":["ضعف لا قوة","قوة","محايدة","لا علاقة"],"a":0,"why":"جودة الأصول المتداولة."},
  {"q":"رفع العائد بالدين:","opts":["يزيد الخطر","لا أثر","يقلل الخطر","يلغي الخسارة"],"a":0,"why":"الرفع سلاح ذو حدين."}],
 [{"q":"A ratio with no reference:","opts":["Says nothing","Is sufficient","Is a verdict","Is precise"],"a":0,"why":"It needs comparison."},
  {"q":"3,500 / 1,600 equals:","opts":["2.19","1.44","0.6","1.25"],"a":0,"why":"The current ratio."},
  {"q":"Quick = (3,500 - 1,200) / 1,600 equals:","opts":["1.44","2.19","1.25","0.6"],"a":0,"why":"After excluding inventory."},
  {"q":"Debt to equity = 3,000 / 5,000 equals:","opts":["0.6","1.6","1.25","2.19"],"a":0,"why":"Leverage."},
  {"q":"Interest cover = 1,300 / 300 equals:","opts":["4.33","3.33","5","2.33"],"a":0,"why":"EBIT / interest."},
  {"q":"DuPont: 7.75% x 1.25 x 1.6 equals:","opts":["15.5%","12%","18%","9%"],"a":0,"why":"The return on equity."},
  {"q":"High liquidity from slow inventory is:","opts":["Weakness, not strength","Strength","Neutral","Unrelated"],"a":0,"why":"The quality of current assets."},
  {"q":"Raising the return with debt:","opts":["Raises risk","Has no effect","Lowers risk","Removes losses"],"a":0,"why":"Leverage cuts both ways."}],
 SRC_AR % "تحليل النسب والهوامش والعائد", SRC_EN % "ratio, margin and return analysis")

# ---- cf4-09 quality adjustments ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قبل تقييم شركة، تُنظَّف أرباحها: ما كان لمرة واحدة يُستبعد، وما كان مبالغًا فيه أو ناقصًا يُعدل، حتى يصبح الرقم معبرًا عن قدرة النشاط المتكررة."},
 {"type":"table","title":"ثلاثة أنواع من التعديل","head":["النوع","مثال"],"rows":[
  ["بند غير متكرر","دعوى أو إعادة هيكلة أو غرامة"],
  ["ربح غير تشغيلي","بيع أصل أو تعويض تأمين"],
  ["مصروف شخصي","راتب مالك أعلى من السوق"]]},
 {"type":"note","t":"قاعدة: التعديل يُبرر بالسبب لا بالنتيجة. من يستبعد كل مصروف مزعج ينتج أرباحًا لا تشبه الشركة، وهي أرباح لن يدفع أحد ثمنها."}],
 "en":[{"type":"p","t":"Before valuing a company, its earnings are cleaned: what happened once is removed, what was overstated or understated is adjusted, until the figure reflects the recurring capacity of the business."},
 {"type":"table","title":"Three kinds of adjustment","head":["Kind","Example"],"rows":[
  ["A non-recurring item","A lawsuit, a restructuring or a fine"],
  ["A non-operating gain","An asset sale or insurance recovery"],
  ["A personal expense","An owner salary above market"]]},
 {"type":"note","t":"The rule: an adjustment is justified by the cause rather than the result. Excluding every awkward expense produces earnings that do not resemble the company, and nobody will pay for them."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"كل تعديل يحتاج ثلاثة أشياء: وصفًا، ومبلغًا، وسندًا. والتعديل غير المسند لا يُقبل في التقييم لأنه يفتح الباب لتحسين الرقم بلا حد."},
 {"type":"table","title":"ما يُعدل وما لا يُعدل","head":["البند","الحكم"],"rows":[
  ["غرامة تنظيمية لمرة واحدة","تُستبعد"],
  ["إعلان كبير غير معتاد","يُستبعد جزئيًا بحسب التكرار"],
  ["رواتب الإدارة العليا","تُعدل إلى مستوى السوق"],
  ["إيجار مبنى مملوك","يُعدل إلى إيجار سوقي"],
  ["مصروف صيانة مؤجل","يُعاد إلى مستواه الطبيعي"]]},
 {"type":"p","t":"ورأس المال العامل يُعدل أيضًا: شركة تعمل بأيام تحصيل ٩٠ يومًا لا تساوي نفس الشركة بأيام ٣٠، لأن الفرق نقد محتجز داخل النشاط."},
 {"type":"note","t":"وسؤال متكرر: هل يُستبعد ربح بيع أصل من EBITDA؟ نعم، لأنه غير تشغيلي وغير متكرر. أما الإهلاك فلا يُستبعد من EBITDA لأنه مصروف تشغيلي متكرر."}],
 "en":[{"type":"p","t":"Every adjustment needs three things: a description, an amount and a support. An unsupported adjustment is rejected in valuation because it opens the door to improving the figure without limit."},
 {"type":"table","title":"What is adjusted and what is not","head":["Item","Position"],"rows":[
  ["A one-off regulatory fine","Excluded"],
  ["An unusually large marketing campaign","Partly excluded depending on recurrence"],
  ["Senior management pay","Adjusted to market level"],
  ["Rent of an owned building","Adjusted to a market rent"],
  ["Deferred maintenance expense","Restored to its normal level"]]},
 {"type":"p","t":"Working capital is adjusted too: a company running at 90 collection days is not worth the same as one at 30, because the difference is cash trapped inside the business."},
 {"type":"note","t":"A recurring question: is a gain on an asset sale excluded from EBITDA? Yes, because it is neither operating nor recurring. Depreciation is not excluded from EBITDA because it is a recurring operating expense."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"EBITDA معلن ١٬٨٠٠٬٠٠٠، منه مصروف دعوى لمرة واحدة ٢٥٠٬٠٠٠، وربح بيع أصل ٤٠٠٬٠٠٠، وراتب مالك أعلى من السوق بـ٢٠٠٬٠٠٠، وإيجار مبنى مملوك أقل من السوق بـ١٠٠٬٠٠٠."},
 {"type":"calc","title":"الوصول إلى EBITDA المعدل","lines":[
  ["EBITDA المعلن","١٬٨٠٠٬٠٠٠"],
  ["+ مصروف الدعوى لمرة واحدة","٢٥٠٬٠٠٠"],
  ["− ربح بيع الأصل","(٤٠٠٬٠٠٠)"],
  ["+ زيادة راتب المالك","٢٠٠٬٠٠٠"],
  ["+ فرق الإيجار السوقي","١٠٠٬٠٠٠"],
  ["EBITDA المعدل","١٬٩٥٠٬٠٠٠"]]},
 {"type":"p","t":"والإيراد ١٠٬٠٠٠٬٠٠٠، فهامش EBITDA المعلن ١٨٪ والمعدل ١٩٫٥٪."},
 {"type":"calc","title":"الأثر على الهامش","lines":[
  ["الهامش المعلن = ١٬٨٠٠ ÷ ١٠٬٠٠٠","١٨٪"],
  ["الهامش المعدل = ١٬٩٥٠ ÷ ١٠٬٠٠٠","١٩٫٥٪"],
  ["الفرق","١٫٥ نقطة"],
  ["أثره على التقييم","مضاعف ٨ يعني فرق ١٬٢٠٠٬٠٠٠ في القيمة"],
  ["الشرط","كل تعديل مسند"]]},
 {"type":"note","t":"القراءة: ١٥٠٬٠٠٠ فرق في الأرباح المعدلة، و١٫٥ نقطة في الهامش. أثره على القيمة أكبر بكثير من حجمه لأنه يُضرب في المضاعف."}],
 "en":[{"type":"p","t":"Reported EBITDA is 1,800,000, including a one-off lawsuit expense of 250,000, a gain on an asset sale of 400,000, owner salary above market by 200,000, and rent of an owned building below market by 100,000."},
 {"type":"calc","title":"Reaching adjusted EBITDA","lines":[
  ["Reported EBITDA","1,800,000"],
  ["+ The one-off lawsuit expense","250,000"],
  ["- The asset sale gain","(400,000)"],
  ["+ The excess owner salary","200,000"],
  ["+ The market rent difference","100,000"],
  ["Adjusted EBITDA","1,950,000"]]},
 {"type":"p","t":"Revenue is 10,000,000, so the reported EBITDA margin is 18% and the adjusted one 19.5%."},
 {"type":"calc","title":"The effect on the margin","lines":[
  ["Reported margin = 1,800 / 10,000","18%"],
  ["Adjusted margin = 1,950 / 10,000","19.5%"],
  ["The difference","1.5 points"],
  ["Its effect on valuation","A multiple of 8 means a 1,200,000 difference in value"],
  ["The condition","Every adjustment is supported"]]},
 {"type":"note","t":"The reading: 150,000 of difference in adjusted earnings and 1.5 points of margin. Its effect on value is far larger than its size because it is multiplied by the multiple."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["استبعاد كل مصروف مزعج","استبعاد غير المتكرر بسند"],
  ["ربح بيع أصل تشغيلي","غير تشغيلي"],
  ["الإهلاك يُستبعد من EBITDA","يبقى"],
  ["تعديل بلا مبلغ","وصف ومبلغ وسند"],
  ["رأس المال العامل لا يُعدل","يُعدل لأنه نقد محتجز"]]},
 {"type":"p","t":"واحفظ الحد: التعديل يهدف إلى تقدير الأرباح المتكررة، لا إلى تقديم أفضل صورة ممكنة. أي تعديل لا يخدم التكرار يُرفض."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Excluding every awkward expense","Exclude what is non-recurring, with support"],
  ["An asset sale gain is operating","It is not"],
  ["Depreciation is excluded from EBITDA","It stays"],
  ["An adjustment with no amount","Description, amount and support"],
  ["Working capital is not adjusted","It is, because it traps cash"]]},
 {"type":"p","t":"Remember the limit: an adjustment aims at recurring earnings, not at presenting the best possible picture. Any adjustment that does not serve recurrence is rejected."}]})

dump('cf4-09', CR_AR, CR_EN, "تعديلات الجودة: البنود غير المتكررة والتقديرات", "ما يُستبعد وما يُعاد إلى مستواه، وأثر التعديل على القيمة",
 "Quality adjustments: non-recurring items and estimates", "What is excluded, what is restored, and the effect of an adjustment on value",
 [{"t":"الأنواع","kids":["غير متكرر","غير تشغيلي","شخصي"]},{"t":"الشروط","kids":["وصف","مبلغ","سند"]},{"t":"الأثر","kids":["هامش","مضاعف","قيمة"]}],
 [{"t":"Kinds","kids":["Non-recurring","Non-operating","Personal"]},{"t":"Conditions","kids":["Description","Amount","Support"]},{"t":"Effect","kids":["Margin","Multiple","Value"]}],
 S,
 [{"q":"التعديل يُبرر بـ:","opts":["السبب لا النتيجة","النتيجة","حجم المبلغ","رأي الإدارة"],"a":0,"why":"سبب التكرار."},
  {"q":"١٬٨٠٠٬٠٠٠ + ٢٥٠٬٠٠٠ − ٤٠٠٬٠٠٠ + ٢٠٠٬٠٠٠ + ١٠٠٬٠٠٠ يساوي:","opts":["١٬٩٥٠٬٠٠٠","١٬٨٠٠٬٠٠٠","٢٬٧٥٠٬٠٠٠","١٬٦٥٠٬٠٠٠"],"a":0,"why":"EBITDA المعدل."},
  {"q":"هامش ١٬٩٥٠ ÷ ١٠٬٠٠٠ يساوي:","opts":["١٩٫٥٪","١٨٪","٢٠٪","١٧٪"],"a":0,"why":"الهامش المعدل."},
  {"q":"ربح بيع أصل:","opts":["غير تشغيلي يُستبعد","تشغيلي","متكرر","إيراد أساسي"],"a":0,"why":"غير تشغيلي."},
  {"q":"الإهلاك في EBITDA:","opts":["يبقى لأنه متكرر","يُستبعد","يُضاف","لا علاقة"],"a":0,"why":"EBITDA قبل الإهلاك أصلًا."},
  {"q":"كل تعديل يحتاج:","opts":["وصفًا ومبلغًا وسندًا","وصفًا فقط","مبلغًا فقط","لا شيء"],"a":0,"why":"ثلاثة عناصر."},
  {"q":"رأس المال العامل يُعدل لأن:","opts":["يحجز نقدًا","لا يؤثر","ثابت","خارج التقييم"],"a":0,"why":"نقد محتجز."},
  {"q":"تعديل ١٥٠٬٠٠٠ بمضاعف ٨ يعني أثرًا:","opts":["١٬٢٠٠٬٠٠٠","١٥٠٬٠٠٠","٨٠٠٬٠٠٠","٣٠٠٬٠٠٠"],"a":0,"why":"×٨."}],
 [{"q":"An adjustment is justified by:","opts":["The cause, not the result","The result","Its size","Management's view"],"a":0,"why":"The reason for recurrence."},
  {"q":"1,800,000 + 250,000 - 400,000 + 200,000 + 100,000 equals:","opts":["1,950,000","1,800,000","2,750,000","1,650,000"],"a":0,"why":"Adjusted EBITDA."},
  {"q":"The margin 1,950 / 10,000 equals:","opts":["19.5%","18%","20%","17%"],"a":0,"why":"The adjusted margin."},
  {"q":"A gain on an asset sale is:","opts":["Non-operating and excluded","Operating","Recurring","Core revenue"],"a":0,"why":"Non-operating."},
  {"q":"Depreciation in EBITDA:","opts":["Stays because it recurs","Is excluded","Is added","Is unrelated"],"a":0,"why":"EBITDA is before depreciation."},
  {"q":"Every adjustment needs:","opts":["A description, an amount and support","A description only","An amount only","Nothing"],"a":0,"why":"Three elements."},
  {"q":"Working capital is adjusted because:","opts":["It traps cash","It has no effect","It is fixed","It is outside valuation"],"a":0,"why":"Trapped cash."},
  {"q":"An adjustment of 150,000 at a multiple of 8 has an effect of:","opts":["1,200,000","150,000","800,000","300,000"],"a":0,"why":"x 8."}],
 SRC_AR % "تعديلات الجودة: البنود غير المتكررة والتقديرات", SRC_EN % "quality adjustments: non-recurring items and estimates")

# ---- cf4-10 assumptions page ----
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"صفحة الافتراضات هي عقد النموذج: كل ما يمكن تغييره موجود فيها مرة واحدة، وكل ورقة أخرى تقرأ منها. النموذج الذي تتناثر فيه الافتراضات لا يمكن اختباره ولا الدفاع عنه."},
 {"type":"table","title":"ما يوضع فيها","head":["النوع","أمثلة"],"rows":[
  ["محركات النشاط","نمو الإيراد، عدد العملاء، متوسط السعر"],
  ["هوامش","هامش إجمالي، نسبة مصروف"],
  ["معدلات","فائدة، ضريبة، إهلاك"],
  ["رأس المال العامل","أيام تحصيل ومخزون وسداد"],
  ["مفتاح السيناريو","١ للأساس و٢ للتحفظ"]]},
 {"type":"note","t":"قاعدة: إذا احتجت أن تسأل «من أين جاء هذا الرقم؟» ولم تجد جوابًا في صفحة الافتراضات، فالنموذج غير مكتمل لا أنت."}],
 "en":[{"type":"p","t":"The assumptions sheet is the model's contract: everything that can change sits there once, and every other sheet reads from it. A model with assumptions scattered through it can be neither tested nor defended."},
 {"type":"table","title":"What goes on it","head":["Kind","Examples"],"rows":[
  ["Activity drivers","Revenue growth, customer count, average price"],
  ["Margins","Gross margin, expense ratio"],
  ["Rates","Interest, tax, depreciation"],
  ["Working capital","Collection, inventory and payment days"],
  ["Scenario switch","1 for base, 2 for conservative"]]},
 {"type":"note","t":"The rule: if you need to ask \"where did this figure come from?\" and the answer is not on the assumptions sheet, the model is incomplete rather than you."}]})

S.append({"h_ar":"القواعد","h_en":"The rules","ar":[
 {"type":"p","t":"كل افتراض يحمل ثلاثة أعمدة على الأقل: القيمة، والوحدة، والمصدر أو السند. الافتراض بلا مصدر تقدير، والتقدير بلا وصف تخمين."},
 {"type":"table","title":"بنية سطر الافتراض","head":["العمود","محتواه"],"rows":[
  ["الاسم","نمو إيراد الخدمات"],
  ["القيمة","١٢٪"],
  ["الوحدة","نسبة سنوية"],
  ["السند","متوسط آخر ٣ سنوات أو خطة الإدارة"],
  ["النطاق","٨٪ إلى ١٥٪"]]},
 {"type":"p","t":"ومفتاح السيناريو يجعل النموذج يختبر نفسه: قيمة واحدة في الأعلى تُبدل مجموعة الافتراضات كلها. وهذا أرخص من نسخ النموذج ثلاث مرات، وأقل عرضة للتناقض."},
 {"type":"note","t":"وسؤال متكرر: هل تُكتب الافتراضات في ورقة الحسابات لتقصير المسافة؟ لا، لأن التقصير يجعل التغيير يحتاج بحثًا. المسافة القصيرة مكسب صغير مقابل خطر كبير."}],
 "en":[{"type":"p","t":"Every assumption carries at least three columns: the value, the unit and the source or support. An assumption with no source is an estimate, and an estimate with no description is a guess."},
 {"type":"table","title":"The structure of an assumption line","head":["Column","Content"],"rows":[
  ["Name","Services revenue growth"],
  ["Value","12%"],
  ["Unit","Annual percentage"],
  ["Support","The last three years' average or management's plan"],
  ["Range","8% to 15%"]]},
 {"type":"p","t":"A scenario switch lets the model test itself: one value at the top swaps the whole set of assumptions. That is cheaper than copying the model three times and less prone to inconsistency."},
 {"type":"note","t":"A recurring question: are assumptions written on the calculations sheet to shorten the path? No, because shortening makes a change require a hunt. A short path is a small gain against a large risk."}]})

S.append({"h_ar":"مثال تطبيقي","h_en":"An applied example","ar":[
 {"type":"p","t":"نموذج بخمسة افتراضات: نمو الإيراد ١٢٪، هامش إجمالي ٤٠٪، مصروف تشغيلي ٢٢٪ من الإيراد، إهلاك ٥٪ من الأصول، ضريبة ٢٢٫٥٪. الإيراد الحالي ١٠٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"السنة الأولى","lines":[
  ["الإيراد = ١٠٬٠٠٠٬٠٠٠ × ١٫١٢","١١٬٢٠٠٬٠٠٠"],
  ["الهامش الإجمالي ٤٠٪","٤٬٤٨٠٬٠٠٠"],
  ["المصروف التشغيلي ٢٢٪","(٢٬٤٦٤٬٠٠٠)"],
  ["EBITDA","٢٬٠١٦٬٠٠٠"],
  ["هامش EBITDA","١٨٪"]]},
 {"type":"p","t":"ولو غيّرنا نمو الإيراد إلى ٥٪ في السيناريو المتحفظ، يتغير الإيراد إلى ١٠٬٥٠٠٬٠٠٠ وEBITDA إلى ١٬٨٩٠٬٠٠٠."},
 {"type":"calc","title":"السيناريو المتحفظ","lines":[
  ["الإيراد = ١٠٬٠٠٠٬٠٠٠ × ١٫٠٥","١٠٬٥٠٠٬٠٠٠"],
  ["الهامش الإجمالي ٤٠٪","٤٬٢٠٠٬٠٠٠"],
  ["المصروف ٢٢٪","(٢٬٣١٠٬٠٠٠)"],
  ["EBITDA","١٬٨٩٠٬٠٠٠"],
  ["الفرق عن الأساس","١٢٦٬٠٠٠ أقل"]]},
 {"type":"note","t":"القراءة: تغيير افتراض واحد حرّك EBITDA ١٢٦٬٠٠٠. ولهذا كل افتراض يجب أن يكون في صفحة واحدة: لتُقاس حساسية النموذج بسرعة."}],
 "en":[{"type":"p","t":"A model with five assumptions: revenue growth 12%, gross margin 40%, operating expense 22% of revenue, depreciation 5% of assets, and tax 22.5%. Current revenue is 10,000,000."},
 {"type":"calc","title":"Year one","lines":[
  ["Revenue = 10,000,000 x 1.12","11,200,000"],
  ["Gross margin at 40%","4,480,000"],
  ["Operating expense at 22%","(2,464,000)"],
  ["EBITDA","2,016,000"],
  ["The EBITDA margin","18%"]]},
 {"type":"p","t":"If revenue growth were set to 5% in the conservative scenario, revenue becomes 10,500,000 and EBITDA 1,890,000."},
 {"type":"calc","title":"The conservative scenario","lines":[
  ["Revenue = 10,000,000 x 1.05","10,500,000"],
  ["Gross margin at 40%","4,200,000"],
  ["Expense at 22%","(2,310,000)"],
  ["EBITDA","1,890,000"],
  ["The gap to base","126,000 lower"]]},
 {"type":"note","t":"The reading: changing one assumption moved EBITDA by 126,000. That is why every assumption belongs on one sheet: so the model's sensitivity can be measured quickly."}]})

S.append({"h_ar":"أخطاء شائعة","h_en":"Common mistakes","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الخطأ","الصواب"],"rows":[
  ["افتراضات متناثرة","صفحة واحدة"],
  ["افتراض بلا مصدر","سند أو نطاق"],
  ["نسخ النموذج لكل سيناريو","مفتاح سيناريو"],
  ["افتراض داخل ورقة الحساب","في صفحة الافتراضات"],
  ["نطاق غير مذكور","نطاق معقول لكل افتراض"]]},
 {"type":"p","t":"واحفظ أن صفحة الافتراضات هي أول ما يقرأه الممول وأول ما يسأل عنه: من أين جاءت هذه الأرقام؟ النموذج الذي يجيب في سطر واحد يُقبل، والذي يجيب «هكذا وُضعت» يُرفض."}],
 "en":[{"type":"table","title":"What is examined","head":["Error","Correct position"],"rows":[
  ["Scattered assumptions","One sheet"],
  ["An assumption with no source","Support or a range"],
  ["Copying the model per scenario","A scenario switch"],
  ["An assumption inside the calculation sheet","On the assumptions sheet"],
  ["No range stated","A reasonable range for each"]]},
 {"type":"p","t":"Remember that the assumptions sheet is the first thing a financier reads and the first thing they ask about: where did these numbers come from? A model that answers in one line is accepted, and one that answers \"that is how they were set\" is rejected."}]})

dump('cf4-10', CR_AR, CR_EN, "صفحة الافتراضات والمحركات", "ما يوضع فيها، وبينة السطر، ومفتاح السيناريو",
 "The assumptions and drivers page", "What belongs on it, the line structure, and the scenario switch",
 [{"t":"المحتوى","kids":["محركات","هوامش","معدلات","أيام","سيناريو"]},{"t":"السطر","kids":["اسم","قيمة","وحدة","سند","نطاق"]},{"t":"الاختبار","kids":["حساسية","سند","اتساق"]}],
 [{"t":"Content","kids":["Drivers","Margins","Rates","Days","Scenario"]},{"t":"The line","kids":["Name","Value","Unit","Support","Range"]},{"t":"The test","kids":["Sensitivity","Support","Consistency"]}],
 S,
 [{"q":"الافتراضات تُجمع في:","opts":["صفحة واحدة","كل ورقة","ورقة الحساب","لا تُجمع"],"a":0,"why":"لتسهيل التغيير."},
  {"q":"كل افتراض يحمل:","opts":["قيمة ووحدة وسندًا","قيمة فقط","سندًا فقط","لا شيء"],"a":0,"why":"ثلاثة أعمدة."},
  {"q":"١٠٬٠٠٠٬٠٠٠ × ١٫١٢ يساوي:","opts":["١١٬٢٠٠٬٠٠٠","١٠٬٥٠٠٬٠٠٠","١٢٬٠٠٠٬٠٠٠","١١٬٠٠٠٬٠٠٠"],"a":0,"why":"نمو ١٢٪."},
  {"q":"٤٠٪ من ١١٬٢٠٠٬٠٠٠ تساوي:","opts":["٤٬٤٨٠٬٠٠٠","٤٬٢٠٠٬٠٠٠","٤٬٠٠٠٬٠٠٠","٤٬٦٠٠٬٠٠٠"],"a":0,"why":"الهامش الإجمالي."},
  {"q":"٤٬٤٨٠٬٠٠٠ − ٢٬٤٦٤٬٠٠٠ يساوي:","opts":["٢٬٠١٦٬٠٠٠","١٬٨٩٠٬٠٠٠","٢٬٢٠٠٬٠٠٠","١٬٩٠٠٬٠٠٠"],"a":0,"why":"EBITDA."},
  {"q":"مفتاح السيناريو:","opts":["يبدل مجموعة الافتراضات","ينسخ النموذج","يحذف الورقة","لا فائدة منه"],"a":0,"why":"بديل النسخ."},
  {"q":"افتراض بلا مصدر:","opts":["تقدير غير مسند","مقبول","دقيق","مطلوب"],"a":0,"why":"يحتاج سندًا."},
  {"q":"حساسية النموذج تُقاس بـ:","opts":["تغيير افتراض واحد","نسخ الملف","حذف ورقة","تغيير الشكل"],"a":0,"why":"اختبار الحساسية."}],
 [{"q":"Assumptions are gathered:","opts":["On one sheet","On every sheet","On the calculation sheet","Nowhere"],"a":0,"why":"To make change easy."},
  {"q":"Every assumption carries:","opts":["A value, a unit and support","A value only","Support only","Nothing"],"a":0,"why":"Three columns."},
  {"q":"10,000,000 x 1.12 equals:","opts":["11,200,000","10,500,000","12,000,000","11,000,000"],"a":0,"why":"12% growth."},
  {"q":"40% of 11,200,000 equals:","opts":["4,480,000","4,200,000","4,000,000","4,600,000"],"a":0,"why":"The gross margin."},
  {"q":"4,480,000 - 2,464,000 equals:","opts":["2,016,000","1,890,000","2,200,000","1,900,000"],"a":0,"why":"EBITDA."},
  {"q":"A scenario switch:","opts":["Swaps the assumption set","Copies the model","Deletes a sheet","Has no use"],"a":0,"why":"A substitute for copying."},
  {"q":"An assumption with no source is:","opts":["An unsupported estimate","Acceptable","Precise","Required"],"a":0,"why":"It needs support."},
  {"q":"Model sensitivity is measured by:","opts":["Changing one assumption","Copying the file","Deleting a sheet","Changing the format"],"a":0,"why":"A sensitivity test."}],
 SRC_AR % "صفحة الافتراضات والمحركات", SRC_EN % "the assumptions and drivers page")
