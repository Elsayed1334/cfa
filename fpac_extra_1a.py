# -*- coding: utf-8 -*-
"""أسئلة إضافية للجزء الأول · المجال A — دفعة أولى."""

EXTRA = {
    1: [
        {'ar': {'q': 'الموازنة السنوية المعتمدة تُستخدم أساسًا لـ:', 'opts': ['قراءة المسار الشهري', 'اعتماد الموارد والأهداف', 'تحفيز الفرق', 'إقفال الحسابات'], 'a': 1, 'w': 'الموازنة تعتمد الموارد والأهداف؛ قراءة المسار وظيفة التوقع المتجدد، والتحفيز وظيفة الموازنة المرنة.'},
         'en': {'q': 'The approved annual budget is mainly used to:', 'opts': ['Read the monthly path', 'Approve resources and targets', 'Motivate teams', 'Close the books'], 'a': 1, 'w': 'The budget approves resources and targets; reading the path is the rolling forecast’s job and motivation the stretch budget’s.'}},

        {'ar': {'q': 'التوقع المتجدد يختلف عن الموازنة في:', 'opts': ['أنه أدق دائمًا', 'أنه يتحرك مع المعلومات ويغطي ١٢ شهرًا متحركة', 'أنه لا يُعتمد', 'أنه للمصاريف فقط'], 'a': 1, 'w': 'المتجدد يتحرك كل فترة ويغطي ١٢ شهرًا، وغرضه القراءة لا الاعتماد.'},
         'en': {'q': 'A rolling forecast differs from a budget in that it:', 'opts': ['Is always more accurate', 'Moves with information and covers 12 moving months', 'Needs no approval', 'Covers expenses only'], 'a': 1, 'w': 'The rolling forecast moves each period across 12 months, and its purpose is reading rather than approval.'}},

        {'ar': {'q': 'أي بند يحتاج تفصيلًا أكبر في الموازنة؟', 'opts': ['بند صغير ثابت', 'بند كبير متغير يمكن أن يغيّر القرار', 'بند لا يتحكم فيه أحد', 'بند تاريخي'], 'a': 1, 'w': 'التفصيل يستحق عندما يغيّر القرار؛ البنود الصغيرة الثابتة لا تستحقه.'},
         'en': {'q': 'Which line needs more detail in a budget?', 'opts': ['A small fixed line', 'A large variable line that can change the decision', 'A line nobody controls', 'A historic line'], 'a': 1, 'w': 'Detail is worth it when it changes the decision; small fixed lines do not deserve it.'}},

        {'ar': {'q': 'إقفال الحسابات يؤثر في التوقع لأن:', 'opts': ['الأرقام غير المستقرة تُنتج تفسيرًا خاطئًا', 'الإقفال يحدد الأسعار', 'الإقفال يحدد الرواتب', 'لا يؤثر'], 'a': 0, 'w': 'توقع مبني على فترة غير مقفلة يُنتج فروقًا تُفسَّر خطأً كتوقيت أو أداء.'},
         'en': {'q': 'The accounting close affects the forecast because:', 'opts': ['Unstable numbers produce wrong explanations', 'The close sets prices', 'The close sets salaries', 'It does not affect it'], 'a': 0, 'w': 'A forecast on an unclosed period produces differences wrongly explained as timing or performance.'}},

        {'ar': {'q': 'الاستحقاق يعترف بالمصروف عند:', 'opts': ['الدفع', 'حدوثه', 'الاعتماد', 'نهاية السنة'], 'a': 1, 'w': 'أساس الاستحقاق يعترف بالمصروف عند حدوثه وبالإيراد عند تحققه، لا عند الحركة النقدية.'},
         'en': {'q': 'Accrual accounting recognises an expense when:', 'opts': ['Paid', 'Incurred', 'Approved', 'At year end'], 'a': 1, 'w': 'Accrual recognises expense when incurred and revenue when earned, not on cash movement.'}},

        {'ar': {'q': 'مصفوفة النمو والحصة تُستخدم لـ:', 'opts': ['تحديد أولوية الاستثمار بين المنتجات', 'حساب الضريبة', 'إقفال الحسابات', 'قياس السيولة'], 'a': 0, 'w': 'المصفوفة ترتب المنتجات بين استثمار وحصاد وتخلٍّ، وهي أداة أولوية لا حساب.'},
         'en': {'q': 'The growth share matrix is used to:', 'opts': ['Set investment priority across products', 'Compute tax', 'Close the books', 'Measure liquidity'], 'a': 0, 'w': 'It ranks products between invest, harvest and exit; it is a priority tool rather than a calculation.'}},

        {'ar': {'q': 'قوى بورتر الخمس تُستخدم لسؤال:', 'opts': ['من يضغط على الهامش؟', 'كم نبيع؟', 'من يقرر؟', 'متى نقفل؟'], 'a': 0, 'w': 'الإطار يفحص ضغط المنافسين والموردين والعملاء والبدائل والداخلين الجدد على الهامش.'},
         'en': {'q': 'Porter’s five forces is used to ask:', 'opts': ['Who squeezes the margin?', 'How much do we sell?', 'Who decides?', 'When do we close?'], 'a': 0, 'w': 'The framework tests pressure on margin from rivals, suppliers, customers, substitutes and new entrants.'}},

        {'ar': {'q': 'مجموعة النظراء تُحدَّد أساسًا بـ:', 'opts': ['الحجم وحده', 'الحجم والنموذج والقطاع', 'عدد الموظفين', 'الدولة فقط'], 'a': 1, 'w': 'المقارنة العادلة تحتاج تشابه الحجم والنموذج والقطاع، وإلا صارت مضللة.'},
         'en': {'q': 'A peer group is defined mainly by:', 'opts': ['Size alone', 'Size, model and sector', 'Headcount', 'Country only'], 'a': 1, 'w': 'A fair comparison needs similar size, model and sector; otherwise it misleads.'}},

        {'ar': {'q': 'القيمة الزمنية للنقود تعني أن:', 'opts': ['المبلغ نفسه له قيمة مختلفة في تواريخ مختلفة', 'التضخم صفر', 'الأسعار ثابتة', 'الفائدة غير مهمة'], 'a': 0, 'w': 'القيمة الزمنية أساس الخصم والمقارنة: مبلغ اليوم لا يساوي مبلغًا بعد سنة.'},
         'en': {'q': 'The time value of money means:', 'opts': ['The same amount has a different value on different dates', 'Inflation is zero', 'Prices are fixed', 'Interest does not matter'], 'a': 0, 'w': 'Time value underpins discounting and comparison: today’s amount is not equal to the same amount a year later.'}},

        {'ar': {'q': 'التكلفة البديلة في قرار استثماري هي:', 'opts': ['ما دفعناه فعلًا', 'ما نخسره باختيار بدل آخر', 'تكلفة الضريبة', 'تكلفة الاستهلاك'], 'a': 1, 'w': 'التكلفة البديلة هي قيمة أفضل بديل تخلينا عنه، وهي جوهر قرار المقارنة.'},
         'en': {'q': 'Opportunity cost in an investment decision is:', 'opts': ['What we actually paid', 'What we forgo by choosing one option over another', 'The tax cost', 'The depreciation cost'], 'a': 1, 'w': 'Opportunity cost is the value of the best alternative forgone, at the heart of a comparison decision.'}},

        {'ar': {'q': 'عهود الدين (covenants) تهم المحلل لأنها:', 'opts': ['تحدد سعر السهم', 'تقيّد الاقتراض والتوزيعات وترفع خطر الإخلال', 'تحسب الضريبة', 'تحدد الرواتب'], 'a': 1, 'w': 'العهود شروط تقيّد السلوك المالي، وقد تمنع توزيعات أو ترفع كلفة التمويل عند الاقتراب من حدها.'},
         'en': {'q': 'Debt covenants matter to the analyst because they:', 'opts': ['Set the share price', 'Restrict borrowing and distributions and raise breach risk', 'Compute tax', 'Set salaries'], 'a': 1, 'w': 'Covenants restrict financial behaviour and can block distributions or raise funding cost near the limit.'}},

        {'ar': {'q': 'ربحية السهم تُستخدم لأن:', 'opts': ['الربح وحده لا يعكس نصيب السهم', 'الربح دائمًا مضلل', 'السهم أهم من الشركة', 'المساهمون لا يقرأون القوائم'], 'a': 0, 'w': 'ربحية السهم تربط الربح بعدد الأسهم فتجعل المقارنة ممكنة بين شركات بأحجام إصدار مختلفة.'},
         'en': {'q': 'Earnings per share is used because:', 'opts': ['Profit alone does not reflect the per-share claim', 'Profit is always misleading', 'The share matters more than the company', 'Shareholders do not read statements'], 'a': 0, 'w': 'EPS ties profit to share count, making comparison possible across different issuance sizes.'}},

        {'ar': {'q': 'هامش المساهمة يساوي:', 'opts': ['الإيراد − التكلفة المتغيرة', 'الإيراد − التكلفة الثابتة', 'الربح الصافي', 'الإيراد − الضريبة'], 'a': 0, 'w': 'هامش المساهمة هو الإيراد ناقص التكلفة المتغيرة، ويُستخدم لتغطية الثابت ثم للربح.'},
         'en': {'q': 'Contribution margin equals:', 'opts': ['Revenue − variable cost', 'Revenue − fixed cost', 'Net profit', 'Revenue − tax'], 'a': 0, 'w': 'It is revenue less variable cost, used to cover fixed cost and then generate profit.'}},

        {'ar': {'q': 'قرار «ننتج وحدة إضافية» يُقاس بـ:', 'opts': ['متوسط التكلفة', 'التكلفة الحدية', 'التكلفة الثابتة الموزعة', 'التكلفة التاريخية'], 'a': 1, 'w': 'الوحدة الإضافية تُقاس بالتكلفة الحدية، لأن التكلفة الثابتة لا تتغير بهذا القرار.'},
         'en': {'q': 'The “one more unit” decision is measured by:', 'opts': ['Average cost', 'Marginal cost', 'Allocated fixed cost', 'Historic cost'], 'a': 1, 'w': 'The extra unit is measured by marginal cost, since fixed cost does not change with that decision.'}},

        {'ar': {'q': 'توزيع التكاليف الثابتة على المنتجات قد يجعل منتجًا رابحًا:', 'opts': ['يبدو خاسرًا', 'أكثر ربحًا', 'محايدًا', 'غير قابل للقياس'], 'a': 0, 'w': 'التخصيص الخاطئ يحمّل المنتج تكاليف لا يسببها، فيظهر خاسرًا رغم ربحية هامش مساهمته.'},
         'en': {'q': 'Allocating fixed costs to products can make a profitable product:', 'opts': ['Look loss-making', 'More profitable', 'Neutral', 'Unmeasurable'], 'a': 0, 'w': 'A wrong allocation loads the product with costs it does not cause, so it looks loss-making despite a positive contribution margin.'}},

        {'ar': {'q': 'التضخم في التوقع يُعامل كـ:', 'opts': ['افتراض مكتوب بمصدره', 'تفصيل اختياري', 'مسألة يحسمها المحاسب', 'أمر لا يخص التوقع'], 'a': 0, 'w': 'التضخم افتراض اقتصادي يُكتب ويُختبر؛ غيابه يعني افتراض صفر بصمت.'},
         'en': {'q': 'Inflation in a forecast is treated as:', 'opts': ['A written assumption with its source', 'An optional detail', 'An accountant’s matter', 'Irrelevant to the forecast'], 'a': 0, 'w': 'Inflation is an economic assumption to be written and tested; omitting it silently assumes zero.'}},

        {'ar': {'q': 'سعر الصرف يؤثر في الهامش قبل حجم المبيعات في شركة:', 'opts': ['تستورد مدخلاتها', 'تبيع محليًا فقط بلا مدخلات مستوردة', 'لا تتعامل بالعملة الأجنبية', 'تعمل بالخدمات المحلية فقط'], 'a': 0, 'w': 'المستورد يتأثر هامشه بسعر الصرف فورًا، قبل أن يتغير حجم البيع.'},
         'en': {'q': 'The exchange rate hits margin before sales volume in a company that:', 'opts': ['Imports its inputs', 'Sells locally with no imported inputs', 'Has no foreign currency exposure', 'Offers local services only'], 'a': 0, 'w': 'An importer’s margin reacts to the exchange rate immediately, before volume changes.'}},

        {'ar': {'q': 'موازنة على أساس الصفر تكلفتها الأعلى في:', 'opts': ['الوقت والجهد المطلوب لكل بند', 'الرسوم', 'التقنية', 'التدقيق'], 'a': 0, 'w': 'إعادة السؤال عن كل بند تستهلك وقتًا وجهدًا، وهو ثمنها مقابل منع النفقات المتراكمة.'},
         'en': {'q': 'Zero-based budgeting costs most in:', 'opts': ['Time and effort for every line', 'Fees', 'Technology', 'Audit'], 'a': 0, 'w': 'Re-justifying every line consumes time and effort, the price paid for stopping accumulated spend.'}},

        {'ar': {'q': 'الانحراف الذي يُفسَّر بأنه «توقيت» يجب أن يُثبت بـ:', 'opts': ['الاعتقاد', 'مطابقة الاستحقاقات والفترة والأساس', 'رأي المدير', 'المقارنة بالعام الماضي'], 'a': 1, 'w': 'فرق التوقيت يُثبت بمطابقة الاستحقاقات وإقفال الفترة ووحدة الأساس، وإلا فهو تفسير بلا دليل.'},
         'en': {'q': 'A variance explained as “timing” must be proven by:', 'opts': ['Belief', 'Matching accruals, the closed period and the basis', 'The director’s opinion', 'Comparison with last year'], 'a': 1, 'w': 'Timing is proven by matching accruals, a closed period and a single basis; otherwise it is an explanation without evidence.'}},

        {'ar': {'q': 'أي مما يلي يصف مقياسًا تشغيليًا سابقًا؟', 'opts': ['الربح الصافي', 'عدد الطلبات المتراكمة', 'مصروف الاستهلاك', 'الضريبة المستحقة'], 'a': 1, 'w': 'الطلبات المتراكمة تسبق الإيراد؛ الربح والاستهلاك والضريبة نتائج لاحقة.'},
         'en': {'q': 'Which describes a leading operating indicator?', 'opts': ['Net profit', 'Backlog of orders', 'Depreciation expense', 'Tax payable'], 'a': 1, 'w': 'Backlog precedes revenue; profit, depreciation and tax are later outcomes.'}},

        {'ar': {'q': 'تقرير سنوي لشركة يُقرأ أساسًا لـ:', 'opts': ['معرفة النسب والاتجاهات ومقارنة الأداء', 'تحديد سعر السهم غدًا', 'حساب الرواتب', 'معرفة عدد الفروع فقط'], 'a': 0, 'w': 'التقرير السنوي مصدر للنسب والاتجاهات والإفصاحات، وهو مدخل للتحليل لا توقعًا لسعر الغد.'},
         'en': {'q': 'A company annual report is read mainly to:', 'opts': ['Learn ratios, trends and comparative performance', 'Predict tomorrow’s share price', 'Compute salaries', 'Count branches only'], 'a': 0, 'w': 'The annual report is a source of ratios, trends and disclosures; it is an input to analysis, not tomorrow’s price.'}},

        {'ar': {'q': 'معدل خصم أعلى من تكلفة رأس المال يؤدي إلى:', 'opts': ['قبول مشروعات ضعيفة', 'رفض مشروعات جيدة', 'لا أثر', 'زيادة التدفقات'], 'a': 1, 'w': 'المعدل المرتفع يخفض القيمة الحالية فيرفض مشروعات كانت مجدية فعليًا؛ والمنخفض يفعل العكس.'},
         'en': {'q': 'A discount rate above the cost of capital leads to:', 'opts': ['Accepting weak projects', 'Rejecting good projects', 'No effect', 'Higher cash flows'], 'a': 1, 'w': 'A high rate cuts present value and rejects projects that were in fact viable; a low rate does the opposite.'}},

        {'ar': {'q': 'موازنة مرنة (stretch) تُستخدم كأساس للصرف؟', 'opts': ['نعم دائمًا', 'لا، فهي هدف تحفيزي', 'نعم إذا اعتمدتها الإدارة', 'نعم في الشركات الصغيرة'], 'a': 1, 'w': 'استخدامها كأساس للصرف يُنتج ضغطًا غير واقعي أو تجاوزات؛ غرضها التحفيز.'},
         'en': {'q': 'Is a stretch budget used as a spending base?', 'opts': ['Always yes', 'No, it is a motivational target', 'Yes if management approves it', 'Yes in small companies'], 'a': 1, 'w': 'Using it as a spending base creates unrealistic pressure or overruns; its purpose is motivation.'}},

        {'ar': {'q': 'أي مما يلي ليس من مكونات الرياضة المالية المطلوبة في المجال؟', 'opts': ['القيمة الزمنية', 'تكلفة رأس المال', 'ربحية السهم', 'تصميم الشبكات'], 'a': 3, 'w': 'المجال يطلب مفاهيم مالية شائعة؛ تصميم الشبكات يخص مجال الأنظمة والتقنية.'},
         'en': {'q': 'Which is not part of the financial mathematics the domain requires?', 'opts': ['Time value', 'Cost of capital', 'Earnings per share', 'Network design'], 'a': 3, 'w': 'The domain requires common financial concepts; network design belongs to systems and technology.'}},

        {'ar': {'q': 'قبل بناء توقع لشركة جديدة عليك، أول خطوة:', 'opts': ['نسخ توقع العام الماضي', 'فهم كيف تكسب الشركة النقود', 'طلب الموازنة من الإدارة', 'حساب الضريبة'], 'a': 1, 'w': 'فهم نموذج العمل يسبق أي رقم؛ بدونه يكون التوقع نسخة بأرقام جديدة.'},
         'en': {'q': 'Before forecasting for a company new to you, the first step is:', 'opts': ['Copy last year’s forecast', 'Understand how the company earns money', 'Ask management for the budget', 'Compute tax'], 'a': 1, 'w': 'Understanding the business model precedes any number; without it the forecast is a copy with new figures.'}},

        {'ar': {'q': 'أي مما يلي يخص «أدوات التقييم المتاحة» في المجال؟', 'opts': ['معرفة ما يمكن قياسه بأي أداة قبل اختيارها', 'اختيار الأداة الأكثر تعقيدًا', 'استخدام أداة واحدة دائمًا', 'ترك الاختيار للمورد'], 'a': 0, 'w': 'المعرفة المطلوبة هي أي أداة تجيب عن أي سؤال، لا تفضيل أداة معقدة أو واحدة لكل الحالات.'},
         'en': {'q': 'What does “tools available for assessments” require?', 'opts': ['Knowing what each tool can measure before choosing it', 'Choosing the most complex tool', 'Always using one tool', 'Leaving the choice to the vendor'], 'a': 0, 'w': 'The required knowledge is which tool answers which question, not preferring a complex one or one for everything.'}},

        {'ar': {'q': 'المحاسبة الإدارية تختلف عن المالية في أنها:', 'opts': ['موجهة للاستخدام الداخلي والقرار', 'تتبع قواعد إلزامية للنشر', 'تُعد للجهة الرقابية', 'تُدقق خارجيًا'], 'a': 0, 'w': 'المحاسبة الإدارية داخلية للقرار، والمالية للنشر وفق معايير؛ الأولى مرنة والثانية مقيّدة.'},
         'en': {'q': 'Managerial accounting differs from financial accounting in being:', 'opts': ['Internal, for decisions', 'Bound by publication standards', 'Prepared for the regulator', 'Externally audited'], 'a': 0, 'w': 'Managerial accounting is internal for decisions and flexible; financial accounting is for publication under standards.'}},

        {'ar': {'q': 'نسبة النمو في توقع مبني على المحركات تكون:', 'opts': ['مدخلًا', 'نتيجة تُحسب بعد بناء المحركات', 'ثابتًا', 'غير ذات صلة'], 'a': 1, 'w': 'النمو نتيجة تُستخرج من المحركات؛ اعتبارها مدخلًا يحوّل التوقع إلى تخمين.'},
         'en': {'q': 'In a driver-based forecast, the growth rate is:', 'opts': ['An input', 'An outcome computed after the drivers', 'Fixed', 'Irrelevant'], 'a': 1, 'w': 'Growth is an outcome of the drivers; treating it as an input turns the forecast into a guess.'}},

        {'ar': {'q': 'أي مما يلي يجعل مقارنة النسب بين شركتين غير عادلة؟', 'opts': ['اختلاف سياسة الإهلاك', 'تشابه القطاع', 'تشابه الحجم', 'تشابه النموذج'], 'a': 0, 'w': 'اختلاف السياسات المحاسبية يغيّر النسب؛ يجب ضبطه أو الإفصاح عنه قبل المقارنة.'},
         'en': {'q': 'Which makes ratio comparison between two companies unfair?', 'opts': ['Different depreciation policy', 'Similar sector', 'Similar size', 'Similar model'], 'a': 0, 'w': 'Different accounting policies change ratios; they must be adjusted for or disclosed before comparing.'}},

        {'ar': {'q': 'عند ارتفاع التضخم، الافتراض الأكثر أثرًا على الهامش عادة:', 'opts': ['قدرة تمرير التكلفة إلى السعر', 'عدد الموظفين', 'اسم المورد', 'مدة العقد'], 'a': 0, 'w': 'الهامش يتحدد بقدرة الشركة على تمرير التكلفة؛ وبلا تمرير ينخفض الهامش رغم ثبات الحجم.'},
         'en': {'q': 'Under rising inflation, the assumption with the biggest effect on margin is usually:', 'opts': ['The ability to pass cost into price', 'Headcount', 'The supplier’s name', 'Contract length'], 'a': 0, 'w': 'Margin depends on the ability to pass cost through; without it margin falls even at constant volume.'}},

        {'ar': {'q': 'ما الغرض من مقارنة الموازنة بالفعلي شهريًا؟', 'opts': ['معاقبة المسؤولين', 'كشف الانحراف مبكرًا وتصحيح المسار', 'إعداد الضريبة', 'تحديث الأسعار'], 'a': 1, 'w': 'المقارنة أداة تصحيح مبكر؛ استخدامها للمحاسبة فقط يضيع غرضها الإداري.'},
         'en': {'q': 'What is the purpose of monthly budget-to-actual comparison?', 'opts': ['Punishing managers', 'Detecting variance early and correcting course', 'Preparing tax', 'Updating prices'], 'a': 1, 'w': 'The comparison is an early correction tool; using it only for accounting loses its managerial purpose.'}},

        {'ar': {'q': 'أي مما يلي يعتبر خطرًا ماليًا يُدار بالتحوط؟', 'opts': ['خطر سعر الفائدة', 'خطر فقدان موظف', 'خطر سمعة', 'خطر تنظيمي'], 'a': 0, 'w': 'مخاطر الأسعار والفائدة والصرف تُدار بالتحوط؛ مخاطر السمعة والتنظيم والفقدان تُدار بوسائل أخرى.'},
         'en': {'q': 'Which is a financial risk managed by hedging?', 'opts': ['Interest rate risk', 'Risk of losing an employee', 'Reputation risk', 'Regulatory risk'], 'a': 0, 'w': 'Price, interest and currency risks are hedged; reputation, regulatory and loss risks need other means.'}},

        {'ar': {'q': 'القيمة المعرضة للخطر (VaR) تقيس:', 'opts': ['أقصى خسارة متوقعة في فترة بثقة محددة', 'الربح المتوقع', 'حجم الاستثمار', 'تكلفة التأمين'], 'a': 0, 'w': 'VaR رقم احتمالي لأقصى خسارة في فترة بثقة معينة، وليس توقع ربح أو حجم استثمار.'},
         'en': {'q': 'Value at risk measures:', 'opts': ['The maximum expected loss over a period at a given confidence', 'Expected profit', 'Investment size', 'Insurance cost'], 'a': 0, 'w': 'VaR is a probabilistic figure for maximum loss over a period at a stated confidence.'}},

        {'ar': {'q': 'التنويع في إدارة المخاطر يقلل:', 'opts': ['المخاطر المنتظمة', 'المخاطر غير المنتظمة', 'التضخم', 'الضريبة'], 'a': 1, 'w': 'التنويع يخفض المخاطر الخاصة بالأصل أو القطاع، ولا يلغي المخاطر المنتظمة للسوق.'},
         'en': {'q': 'Diversification reduces:', 'opts': ['Systematic risk', 'Unsystematic risk', 'Inflation', 'Tax'], 'a': 1, 'w': 'Diversification cuts asset- or sector-specific risk; it does not remove systematic market risk.'}},

        {'ar': {'q': 'أي مما يلي يخص «مصادر معلومات السياسات الضريبية»؟', 'opts': ['التشريع وتحديثاته الرسمية', 'ملخصات منتديات', 'تقديرات زملاء', 'أخبار عامة بلا تاريخ'], 'a': 0, 'w': 'المصدر هو التشريع وتحديثاته؛ الملخصات غير الرسمية قد تكون قديمة أو ناقصة.'},
         'en': {'q': 'What counts as a source on tax policy?', 'opts': ['The legislation and its official updates', 'Forum summaries', 'Colleagues’ estimates', 'Undated news'], 'a': 0, 'w': 'The source is the legislation and its official updates; unofficial summaries may be stale or incomplete.'}},

        {'ar': {'q': 'استخدام نسبة نمو واحدة لكل البنود يفترض ضمنيًا:', 'opts': ['أن كل بند يتحرك بنفس السبب', 'أن التكاليف ثابتة', 'أن الأسعار تتغير', 'أن الحجم ينخفض'], 'a': 0, 'w': 'النسبة الموحدة تفترض محركًا واحدًا لكل البنود، وهو افتراض غير صحيح عادة.'},
         'en': {'q': 'Applying one growth rate to every line implicitly assumes:', 'opts': ['Every line moves for the same reason', 'Costs are fixed', 'Prices change', 'Volume falls'], 'a': 0, 'w': 'One rate assumes a single driver for all lines, which is usually untrue.'}},
    ]
}
