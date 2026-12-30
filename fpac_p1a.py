# -*- coding: utf-8 -*-
"""FPAC · الجزء الأول · المجال A: مفاهيم الأعمال والتمويل (٥٢-٥٥٪ من الجزء الأول)."""

SUB_AR = ('أنواع الموازنات وأدوات التقييم، وإقفال الحسابات، وأطر الاستراتيجية، ومصادر المعلومات الضريبية والقطاعية، '
          'ومخاطر التمويل، والمحاسبة الإدارية ومبادئ المحاسبة، والرياضة المالية، والتكاليف، والاقتصاد الجزئي والكلي، وقراءة التقارير السنوية.')
SUB_EN = ('Budget types and assessment tools, the accounting close, strategic frameworks, sources on tax and industry information, '
          'financial risk, managerial accounting and GAAP, financial mathematics, cost accounting, micro and macro economics, and reading annual reports.')

TREE_AR = [
    {'t': 'الموازنة والتقييم', 'kids': ['موازنة سنوية', 'موازنة على أساس الصفر', 'توقع متجدد', 'موازنة مرنة (stretch)', 'أدوات التقييم المتاحة']},
    {'t': 'الإقفال والمحاسبة', 'kids': ['دورة الإقفال', 'أساس الاستحقاق مقابل النقدي', 'مبادئ المحاسبة المقبولة', 'المحاسبة الإدارية والتقارير الداخلية']},
    {'t': 'الاستراتيجية والقطاع', 'kids': ['SWOT', 'قوى بورتر الخمس', 'مصفوفة النمو والحصة', 'نموذج العمل', 'نسب ومقاييس القطاع']},
    {'t': 'الرياضة المالية', 'kids': ['القيمة الزمنية للنقود', 'التكلفة البديلة', 'هيكل الدين والعهود', 'ربحية السهم', 'تكلفة رأس المال']},
    {'t': 'التكاليف والاقتصاد', 'kids': ['ثابتة ومتغيرة', 'توزيع التكاليف', 'هامش المساهمة', 'التكلفة الحدية', 'التسعير والمرونة', 'CPI وGDP وأسعار الصرف']},
    {'t': 'المخاطر', 'kids': ['القيمة المعرضة للخطر', 'التحوط', 'التأمين', 'مخاطر سعر الفائدة', 'التنويع']},
]

TREE_EN = [
    {'t': 'Budgeting and assessment', 'kids': ['Annual budget', 'Zero-based budget', 'Rolling forecast', 'Stretch budget', 'Available assessment tools']},
    {'t': 'Close and accounting', 'kids': ['The close cycle', 'Accrual versus cash basis', 'GAAP', 'Managerial accounting and internal reporting']},
    {'t': 'Strategy and industry', 'kids': ['SWOT', 'Porter’s five forces', 'Growth share matrix', 'Business model', 'Industry ratios and metrics']},
    {'t': 'Financial mathematics', 'kids': ['Time value of money', 'Opportunity cost', 'Debt structures and covenants', 'Earnings per share', 'Cost of capital']},
    {'t': 'Cost and economics', 'kids': ['Fixed and variable', 'Cost allocation', 'Contribution margin', 'Marginal cost', 'Pricing and elasticity', 'CPI, GDP and exchange rates']},
    {'t': 'Risk', 'kids': ['Value at risk', 'Hedging', 'Insurance', 'Interest rate risk', 'Diversification']},
]

SECTIONS = [
    ('أنواع الموازنات ومتى يُستخدم كل نوع', 'Budget types and when each is used', [
        {'type': 'p', 't': 'الموازنة ليست رقمًا واحدًا؛ هي أداة قرار، ولكل نوع منها سؤال يجيب عنه. اختيار النوع الخطأ يُنتج موازنة دقيقة في الشكل وخاطئة في الغرض.'},
        {'type': 'table', 'title': 'الأنواع الأربعة', 'head': ['النوع', 'يجيب عن', 'متى يُستخدم'],
         'rows': [['سنوية تقليدية', 'ما الخطة للسنة القادمة؟', 'مؤسسة مستقرة ودورة تشغيل معروفة'],
                  ['على أساس الصفر', 'لماذا نحتاج هذا البند أصلًا؟', 'ضغط تكاليف أو إعادة هيكلة'],
                  ['توقع متجدد', 'أين ننتهي بناءً على آخر المعلومات؟', 'بيئة سريعة التغير'],
                  ['مرنة (stretch)', 'ما الذي يمكن تحقيقه لو شدّينا؟', 'هدف تحفيزي لا أساس للصرف']]},
        {'type': 'h', 't': 'القاعدة العملية'},
        {'type': 'p', 't': 'الموازنة السنوية تصرف، والتوقع المتجدد يقرأ، والمرنة تحفّز. الخلط بينها هو سبب الشكوى الدائمة: «الموازنة قديمة» أو «التوقع غير ملزم». والحل أن يكون لكل نوع غرض معلن ومستخدم محدد.'},
        {'type': 'note', 't': 'سؤال متكرر: أي موازنة تبدأ من الصفر في كل بند؟ الجواب: الموازنة على أساس الصفر، وهذا هو مصدر قوتها وتكلفتها معًا.'},
    ], [
        {'type': 'p', 't': 'A budget is not one number; it is a decision tool, and each type answers a different question. Choosing the wrong type produces a budget that is precise in form and wrong in purpose.'},
        {'type': 'table', 'title': 'The four types', 'head': ['Type', 'Answers', 'When it is used'],
         'rows': [['Annual', 'What is next year’s plan?', 'A stable organisation with a known operating cycle'],
                  ['Zero-based', 'Why do we need this line at all?', 'Cost pressure or restructuring'],
                  ['Rolling forecast', 'Where do we land on the latest information?', 'A fast-changing environment'],
                  ['Stretch', 'What could we achieve if we pushed?', 'A motivational target, not a spending base']]},
        {'type': 'h', 't': 'The working rule'},
        {'type': 'p', 't': 'The annual budget authorises, the rolling forecast reads, the stretch budget motivates. Mixing them is the source of the permanent complaint: “the budget is stale” or “the forecast is not binding”. The answer is a stated purpose and a named user for each type.'},
        {'type': 'note', 't': 'A frequent question: which budget starts from zero on every line? Zero-based budgeting, and that is both its strength and its cost.'},
    ]),

    ('إقفال الحسابات وأساس المحاسبة', 'The accounting close and the accounting basis', [
        {'type': 'p', 't': 'محلل FP&A لا يقفل الحسابات، لكنه يعتمد عليها. ومن لا يفهم دورة الإقفال يبني توقعه على أرقام غير مستقرة، ثم يشرح الانحراف بأنه «فرق توقيت» وهو لا يعرف مصدره.'},
        {'type': 'ul', 'items': [
            'الإقفال دورة: قيود التسوية، والاستحقاقات، والمقدمات، والمخزون، ثم إقفال الفترة وإصدار القوائم.',
            'أساس الاستحقاق يعترف بالإيراد عند تحققه والمصروف عند حدوثه، لا عند الحركة النقدية.',
            'الأساس النقدي يقرأ الحركة الفعلية، وهو مفيد للسيولة ومضلل للأداء.',
            'مبادئ المحاسبة المقبولة (GAAP) هي الإطار الذي يجعل القوائم قابلة للمقارنة؛ وأي بند خارجها يُفصح عنه.']},
        {'type': 'h', 't': 'أثر عملي على التوقع'},
        {'type': 'p', 't': 'لو كانت المبيعات تُعترف عند التحصيل في نظامك، فإن توقعك المبني على الفواتير سيسبق النقدية بشهر أو أكثر. وكل تحليل انحراف يجب أن يعرف أي أساس يستخدم، وإلا صار الجدل حول التوقيت بدلًا من الأداء.'},
        {'type': 'note', 't': 'قاعدة: قبل أن تفسّر انحرافًا، تأكد أن الفترة مقفلة وأن البند على نفس الأساس المحاسبي في الخطتين.'},
    ], [
        {'type': 'p', 't': 'An FP&A analyst does not close the books, but relies on them. Someone who does not understand the close cycle builds a forecast on unstable numbers, then explains a variance as “a timing difference” without knowing its source.'},
        {'type': 'ul', 'items': [
            'The close is a cycle: adjusting entries, accruals, prepayments, inventory, then period close and statement issue.',
            'Accrual accounting recognises revenue when earned and expense when incurred, not when cash moves.',
            'Cash basis reads actual movement; it is useful for liquidity and misleading for performance.',
            'GAAP is the frame that makes statements comparable; anything outside it is disclosed.']},
        {'type': 'h', 't': 'The practical effect on a forecast'},
        {'type': 'p', 't': 'If sales are recognised on collection in your system, a forecast built on invoices will run a month or more ahead of cash. Every variance analysis must know which basis it uses, or the argument becomes about timing rather than performance.'},
        {'type': 'note', 't': 'Rule: before explaining a variance, confirm the period is closed and the line sits on the same accounting basis in both plan and actual.'},
    ]),

    ('أطر الاستراتيجية ومصادر معلومات القطاع', 'Strategic frameworks and industry information sources', [
        {'type': 'p', 't': 'التخطيط المالي يبدأ من فهم كيف تكسب الشركة، لا من الصفوف. والأطر ليست زينة: كل واحدة تجبرك على سؤال قد تتجنبه.'},
        {'type': 'table', 'title': 'الإطار والسؤال', 'head': ['الإطار', 'السؤال الذي يفرضه'],
         'rows': [['SWOT', 'ما الذي نملكه وما يهددنا؟'],
                  ['قوى بورتر الخمس', 'من يضغط على هامشنا: منافس، مورّد، عميل، بديل، داخل جديد؟'],
                  ['مصفوفة النمو والحصة', 'أين نستثمر وأين نحصد وأين نتخلص؟'],
                  ['نموذج العمل', 'كيف يتحول ما نبيعه إلى نقد، وبأي تكلفة؟']]},
        {'type': 'h', 't': 'مصادر المعلومات'},
        {'type': 'ul', 'items': [
            'التقارير السنوية للشركة والقطاع: النسب والمقاييس والتوجهات.',
            'الجهات الرقابية والإحصائية: بيانات القطاع وأسعار الفائدة ومعدلات التضخم.',
            'مصادر السياسات الضريبية: التشريع نفسه وتحديثاته، لا ملخصات وسيطة.',
            'مجموعة النظراء: من هم المنافسون الحقيقيون؟ يُحدَّدون بحجم ونموذج وقطاع، لا بالحجم وحده.']},
        {'type': 'note', 't': 'قاعدة: كل رقم خارجي يُذكر مع مصدره وتاريخه؛ الرقم بلا تاريخ يصبح خطأً بعد سنة.'},
    ], [
        {'type': 'p', 't': 'Financial planning starts from understanding how the company earns, not from the rows. Frameworks are not decoration: each forces a question you might otherwise avoid.'},
        {'type': 'table', 'title': 'The framework and the question', 'head': ['Framework', 'The question it forces'],
         'rows': [['SWOT', 'What do we own and what threatens us?'],
                  ['Porter’s five forces', 'Who squeezes our margin: rival, supplier, customer, substitute, new entrant?'],
                  ['Growth share matrix', 'Where do we invest, harvest, and exit?'],
                  ['Business model', 'How does what we sell become cash, and at what cost?']]},
        {'type': 'h', 't': 'Information sources'},
        {'type': 'ul', 'items': [
            'Company and industry annual reports: ratios, metrics and direction.',
            'Regulators and statistical bodies: industry data, interest rates and inflation.',
            'Tax policy sources: the legislation and its updates, not second-hand summaries.',
            'The peer group: who are the real competitors? Defined by size, model and sector, not size alone.']},
        {'type': 'note', 't': 'Rule: every external figure carries its source and its date; an undated figure becomes an error within a year.'},
    ]),

    ('الرياضة المالية التي يحتاجها المحلل', 'The financial mathematics an analyst needs', [
        {'type': 'p', 't': 'المجال يطلب معرفة المفاهيم والصيغ الشائعة: القيمة الزمنية، والتكلفة البديلة، وهيكل الدين وعهوده، وربحية السهم، وتكلفة رأس المال. المطلوب فهم متى تُستخدم، لا حفظ الصيغة فقط.'},
        {'type': 'table', 'title': 'المفهوم والسؤال', 'head': ['المفهوم', 'يُستخدم حين'],
         'rows': [['القيمة الزمنية', 'تقارن مبالغ في تواريخ مختلفة'],
                  ['التكلفة البديلة', 'تقيس ما تخسرته باختيار'],
                  ['العهود (covenants)', 'يحدد الدين المتاح ومخاطره'],
                  ['ربحية السهم', 'تقارن الربح بعدد الأسهم لا بالربح وحده'],
                  ['تكلفة رأس المال', 'تخصم التدفقات وتحكم على الجدوى']]},
        {'type': 'h', 't': 'قاعدة الاستخدام'},
        {'type': 'p', 't': 'الخصم بمعدل أقل من تكلفة رأس المال يجعل كل مشروع يبدو مجديًا، والخصم بمعدل أعلى يقتل المشروعات الجيدة. اختيار المعدل ليس تفصيلًا تقنيًا بل قرار سياسة، ويجب أن يُذكر في التوقع صراحة.'},
        {'type': 'note', 't': 'في الامتحان: إذا كانت التدفقات اسمية فالمعدل اسمي، وإذا كانت حقيقية فالمعدل حقيقي؛ الخلط بينهما أشهر خطأ حسابي.'},
    ], [
        {'type': 'p', 't': 'The domain requires knowledge of common concepts and formulas: time value, opportunity cost, debt structures and covenants, earnings per share, and cost of capital. What matters is knowing when each applies, not only memorising the formula.'},
        {'type': 'table', 'title': 'The concept and the question', 'head': ['Concept', 'Used when'],
         'rows': [['Time value', 'You compare amounts on different dates'],
                  ['Opportunity cost', 'You measure what a choice gave up'],
                  ['Covenants', 'They define available debt and its risk'],
                  ['Earnings per share', 'You compare profit per share, not profit alone'],
                  ['Cost of capital', 'You discount cash flows and judge viability']]},
        {'type': 'h', 't': 'The rule of use'},
        {'type': 'p', 't': 'Discounting below the cost of capital makes every project look viable, and above it kills good ones. Choosing the rate is a policy decision rather than a technical detail, and it must be stated in the forecast.'},
        {'type': 'note', 't': 'In the exam: nominal cash flows need a nominal rate, real flows a real rate; mixing them is the most common arithmetic error.'},
    ]),

    ('التكاليف والاقتصاد في قراءة الأرقام', 'Cost and economics in reading the numbers', [
        {'type': 'p', 't': 'قرار التكلفة ليس «كم دفعنا» بل «ما الذي يتغير لو فعلنا غير ذلك». ولذلك يفصل المحلل بين الثابت والمتغير، ويحسب هامش المساهمة، ويستخدم التكلفة الحدية.'},
        {'type': 'table', 'title': 'المفهوم وأثره على القرار', 'head': ['المفهوم', 'أثره'],
         'rows': [['تكلفة ثابتة', 'لا تتغير مع الحجم، فترفع الخطر عند انخفاض المبيعات'],
                  ['تكلفة متغيرة', 'تتحرك مع الحجم، فتحمي الهامش عند الانخفاض'],
                  ['هامش المساهمة', 'ما يتبقى بعد المتغير لتغطية الثابت'],
                  ['توزيع التكاليف', 'قد يخفي قرارًا رابحًا داخل تخصيص خاطئ'],
                  ['التكلفة الحدية', 'الأساس الصحيح لقرار «نزيد أم لا»']]},
        {'type': 'h', 't': 'الاقتصاد الكلي في التوقع'},
        {'type': 'p', 't': 'التضخم وأسعار الفائدة وأسعار الصرف ليست خلفية؛ هي مدخلات. توقع بلا افتراض تضخم معلن هو توقع يفترض صفرًا بصمت. وكذلك سعر الصرف في شركة تستورد أو تصدّر يغيّر الهامش قبل أن يتغير حجم المبيعات.'},
        {'type': 'note', 't': 'قاعدة: كل افتراض اقتصادي في التوقع يُكتب بسطر واحد ومصدره وتاريخه، ويُختبر بأثر معاكس في تحليل الحساسية.'},
    ], [
        {'type': 'p', 't': 'A cost decision is not “what did we pay” but “what changes if we do otherwise”. That is why the analyst separates fixed from variable, computes contribution margin and uses marginal cost.'},
        {'type': 'table', 'title': 'The concept and its effect on the decision', 'head': ['Concept', 'Effect'],
         'rows': [['Fixed cost', 'Does not move with volume, so it raises risk when sales fall'],
                  ['Variable cost', 'Moves with volume, protecting margin on a fall'],
                  ['Contribution margin', 'What remains after variable cost to cover fixed'],
                  ['Cost allocation', 'Can hide a profitable decision inside a wrong allocation'],
                  ['Marginal cost', 'The right basis for “do we do one more”']]},
        {'type': 'h', 't': 'Macro economics in the forecast'},
        {'type': 'p', 't': 'Inflation, interest rates and exchange rates are not background; they are inputs. A forecast with no stated inflation assumption is silently assuming zero. Likewise an exchange rate changes margin before sales volume moves, in any company that imports or exports.'},
        {'type': 'note', 't': 'Rule: every economic assumption sits on one line with its source and date, and is tested in the opposite direction in the sensitivity analysis.'},
    ]),

    ('حالات عملية بعين المحلل', 'Practice cases through the analyst’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: موازنة على أساس الصفر في شركة مستقرة'},
        {'type': 'p', 't': 'الوضع: الإدارة تطلب موازنة على أساس الصفر لكل بند في شركة لا يتغير نموذجها. تفكير المحلل: الأداة صحيحة لكن كلفتها بلا مقابل في بيئة مستقرة؛ البديل: تطبيقها على بنود الإدارة العامة والاستشارات فقط، مع إبقاء الموازنة السنوية للتشغيل. والنتيجة: توفير الجهد مع الحفاظ على غرض الأداة.'},
        {'type': 'h', 't': 'الحالة الثانية: انحراف يُشرح بأنه «فرق توقيت»'},
        {'type': 'p', 't': 'الوضع: مصروف الصيانة أعلى ١٢٪ ويُشرح بأنه توقيت. تفكير المحلل: يسأل هل الفترة مقفلة؟ هل هناك فاتورة مستحقة لم تُسجّل؟ ثم يقارن بالأساس نفسه. فإن كانت الاستحقاقات مسجلة والتكلفة الفعلية أعلى، فالمشكلة ليست توقيتًا بل إنفاقًا أو سعرًا، ويجب أن يُصحح التوقع لا الشرح.'},
        {'type': 'h', 't': 'الحالة الثالثة: مجموعة نظراء غير عادلة'},
        {'type': 'p', 't': 'الوضع: تحليل يقارن هامش الشركة بثلاث شركات أكبر بثلاثة أضعاف. تفكير المحلل: المقارنة غير عادلة؛ يبني مجموعة نظراء بحجم ونموذج وقطاع مشابه، ويضبط فروق المحاسبة، ويذكر حدود المقارنة. النتيجة: رقم مرجعي يمكن الدفاع عنه أمام الإدارة.'},
        {'type': 'note', 't': 'القاسم المشترك: الأداة ليست جوابًا، والرقم ليس تفسيرًا؛ المحلل يسأل عن الغرض والمصدر والأساس قبل أن يستنتج.'},
    ], [
        {'type': 'h', 't': 'Case one: zero-based budgeting in a stable company'},
        {'type': 'p', 't': 'Situation: management asks for zero-based budgeting on every line in a company whose model does not change. The analyst’s reasoning: the tool is right but its cost buys nothing in a stable environment; the alternative is applying it to general and administrative lines and consulting spend, keeping the annual budget for operations. The result: effort saved while the tool keeps its purpose.'},
        {'type': 'h', 't': 'Case two: a variance explained as “timing”'},
        {'type': 'p', 't': 'Situation: maintenance expense is 12% over plan and explained as timing. The analyst’s reasoning: is the period closed, is there an unrecorded accrued invoice, and is the comparison on the same basis? If accruals are recorded and actual cost is genuinely higher, the problem is spend or price, not timing, and the forecast must be corrected rather than the explanation polished.'},
        {'type': 'h', 't': 'Case three: an unfair peer group'},
        {'type': 'p', 't': 'Situation: an analysis compares the company’s margin with three companies three times its size. The analyst’s reasoning: the comparison is unfair; build a peer group of similar size, model and sector, adjust for accounting differences, and state the limits of the comparison. The result is a benchmark that can be defended in front of management.'},
        {'type': 'note', 't': 'What they share: a tool is not an answer and a number is not an explanation; the analyst asks about purpose, source and basis before concluding.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات المجال A', 'head': ['المصطلح', 'المعنى'],
         'rows': [['موازنة على أساس الصفر', 'بناء كل بند من الصفر بمبرر مستقل'],
                  ['توقع متجدد', 'تحديث التوقع كل فترة بأحدث المعلومات'],
                  ['هامش المساهمة', 'الإيراد ناقص التكلفة المتغيرة'],
                  ['تكلفة رأس المال', 'الحد الأدنى للعائد المقبول لاستثمار'],
                  ['العهد (covenant)', 'شرط في عقد الدين يقيّد سلوك الشركة'],
                  ['القيمة المعرضة للخطر', 'أقصى خسارة متوقعة في فترة بثقة محددة']]},
    ], [
        {'type': 'table', 'title': 'Domain A terms', 'head': ['Term', 'Meaning'],
         'rows': [['Zero-based budget', 'Every line built from zero with its own justification'],
                  ['Rolling forecast', 'The forecast refreshed each period on the latest information'],
                  ['Contribution margin', 'Revenue less variable cost'],
                  ['Cost of capital', 'The minimum acceptable return on an investment'],
                  ['Covenant', 'A debt contract condition restricting the company'],
                  ['Value at risk', 'The maximum expected loss over a period at a given confidence']]},
    ]),
]

SUMMARY_AR = [
    'الموازنة السنوية تصرف، والتوقع المتجدد يقرأ، والمرنة تحفّز، وعلى أساس الصفر تعيد السؤال عن الحاجة.',
    'محلل FP&A يعتمد على الإقفال؛ من لا يفهم أساس الاستحقاق يفسّر فروق التوقيت بلا معرفة مصدرها.',
    'الأطر الاستراتيجية تفرض أسئلة، وكل رقم خارجي يحتاج مصدرًا وتاريخًا ومجموعة نظراء عادلة.',
    'الرياضة المالية تُستخدم بالقرار لا بالحفظ: معدل الخصم سياسة، والتضخم افتراض مكتوب لا صفر صامت.',
    'التكلفة الحدية وهامش المساهمة هما أساس قرار «نزيد أم لا»، والتوزيع الخاطئ يخفي قرارًا رابحًا.',
    'الانحراف يُشرح بعد التأكد من الإقفال والأساس، وإلا صار الجدل حول التوقيت لا الأداء.',
]
SUMMARY_EN = [
    'The annual budget authorises, the rolling forecast reads, the stretch budget motivates, and zero-based budgeting re-asks whether a line is needed.',
    'FP&A relies on the close; an analyst who does not understand accrual explains timing differences without knowing their source.',
    'Strategic frameworks force questions, and every external figure needs a source, a date and a fair peer group.',
    'Financial mathematics is used in decisions, not memorised: the discount rate is policy, and inflation is a written assumption rather than a silent zero.',
    'Marginal cost and contribution margin drive the “do we do one more” decision, and a wrong allocation hides a profitable one.',
    'A variance is explained after confirming the close and the basis, otherwise the argument becomes about timing rather than performance.',
]

MCQS = [
    {'ar': {'q': 'شركة تريد إعادة النظر في كل بند تكلفة من الصفر. أنسب أداة:',
            'opts': ['موازنة سنوية تقليدية', 'موازنة على أساس الصفر', 'توقع متجدد', 'موازنة مرنة'],
            'a': 1, 'w': 'الموازنة على أساس الصفر تبني كل بند بمبرر مستقل، وهي الأداة التي تجيب عن «لماذا نحتاج هذا البند». التوقع المتجدد يحدّث ولا يعيد السؤال.'},
     'en': {'q': 'A company wants to re-examine every cost line from zero. Best tool:',
            'opts': ['A traditional annual budget', 'Zero-based budgeting', 'A rolling forecast', 'A stretch budget'],
            'a': 1, 'w': 'Zero-based budgeting builds every line on its own justification and answers “why do we need this line”. A rolling forecast updates without re-asking.'}},

    {'ar': {'q': 'مصروف الصيانة أعلى ١٢٪ ويُشرح بأنه «فرق توقيت». أول ما تفعله:',
            'opts': ['تقبل الشرح لأنه شائع', 'تتأكد أن الفترة مقفلة والاستحقاقات مسجلة ثم تقارن بالأساس نفسه',
                     'ترفع التوقع ١٢٪ فورًا', 'تحذف البند من التحليل'],
            'a': 1, 'w': 'فرق التوقيت يُثبت لا يُفترض: تأكد من الإقفال والاستحقاقات ومطابقة الأساس. بعدها فقط تقرر إن كان إنفاقًا حقيقيًا يستحق تصحيح التوقع.'},
     'en': {'q': 'Maintenance expense is 12% over plan and explained as “timing”. Your first step:',
            'opts': ['Accept the explanation because it is common', 'Confirm the period is closed and accruals are recorded, then compare on the same basis',
                     'Raise the forecast by 12% immediately', 'Remove the line from the analysis'],
            'a': 1, 'w': 'A timing difference is proven, not assumed: confirm the close, the accruals and the matching basis. Only then decide whether it is real spend that warrants a forecast correction.'}},

    {'ar': {'q': 'الخلط بين تدفقات اسمية ومعدل خصم حقيقي يؤدي إلى:',
            'opts': ['تقدير قيمة أعلى أو أقل بلا مبرر', 'لا أثر', 'تحسين الدقة', 'خطأ في الضريبة فقط'],
            'a': 0, 'w': 'التدفقات الاسمية تحتاج معدلًا اسميًا، والحقيقية معدلًا حقيقيًا؛ الخلط يشوّه القيمة بلا أي مبرر اقتصادي.'},
     'en': {'q': 'Mixing nominal cash flows with a real discount rate leads to:',
            'opts': ['A value that is too high or too low with no justification', 'No effect', 'Improved accuracy', 'An error in tax only'],
            'a': 0, 'w': 'Nominal flows need a nominal rate and real flows a real rate; mixing them distorts value with no economic justification.'}},

    {'ar': {'q': 'أي مما يلي يعتبر تكلفة يجب أن تُقرأ عند قرار «ننتج وحدة إضافية؟»',
            'opts': ['التكلفة الثابتة الموزعة', 'التكلفة الحدية', 'متوسط التكلفة التاريخية', 'تكلفة الفرصة الغائبة'],
            'a': 1, 'w': 'قرار الوحدة الإضافية يقاس بالتكلفة الحدية. التكلفة الثابتة الموزعة لا تتغير بهذا القرار، والمتوسط التاريخي لا يعكس الحاضر.'},
     'en': {'q': 'Which cost should be read for “do we produce one more unit”?',
            'opts': ['Allocated fixed cost', 'Marginal cost', 'Historic average cost', 'A missing opportunity cost'],
            'a': 1, 'w': 'The extra-unit decision is measured by marginal cost. Allocated fixed cost does not change with that decision, and historic average does not reflect the present.'}},

    {'ar': {'q': 'توقع بلا افتراض تضخم معلن يعني عمليًا:',
            'opts': ['افتراض تضخم صفر', 'دقة أعلى', 'حيادًا كاملًا', 'لا شيء'],
            'a': 0, 'w': 'غياب الافتراض ليس حيادًا؛ هو افتراض صفر بصمت. والافتراضات الاقتصادية تُكتب بمصدرها وتاريخها وتُختبر في الحساسية.'},
     'en': {'q': 'A forecast with no stated inflation assumption effectively means:',
            'opts': ['Assuming zero inflation', 'Higher accuracy', 'Full neutrality', 'Nothing'],
            'a': 0, 'w': 'A missing assumption is not neutrality; it is a silent zero. Economic assumptions are written with source and date and tested in sensitivity.'}},

    {'ar': {'q': 'أي مما يلي يجعل مقارنة الهامش بمجموعة النظراء غير عادلة؟',
            'opts': ['اختيار شركات بحجم ونموذج مشابه', 'اختيار شركات أكبر بثلاثة أضعاف دون ضبط',
                     'ضبط فروق المحاسبة', 'ذكر حدود المقارنة'],
            'a': 1, 'w': 'الحجم يغيّر الهيكل والهامش؛ المقارنة بلا ضبط مضللة. الضبط وذكر الحدود يجعلان المقارنة قابلة للدفاع.'},
     'en': {'q': 'Which makes a margin comparison with peers unfair?',
            'opts': ['Choosing companies of similar size and model', 'Choosing companies three times larger with no adjustment',
                     'Adjusting for accounting differences', 'Stating the limits of the comparison'],
            'a': 1, 'w': 'Size changes structure and margin; an unadjusted comparison misleads. Adjustment and stated limits make it defensible.'}},

    {'ar': {'q': 'الموازنة المرنة (stretch) تُستخدم أساسًا كـ:',
            'opts': ['أساس للصرف', 'هدف تحفيزي', 'بديل عن التوقع', 'أداة إقفال'],
            'a': 1, 'w': 'المرنة هدف تحفيزي لا أساس للصرف؛ استخدامها كأساس يُنتج ضغطًا غير واقعي أو تجاوزات.'},
     'en': {'q': 'A stretch budget is mainly used as:',
            'opts': ['A spending base', 'A motivational target', 'A replacement for the forecast', 'A close tool'],
            'a': 1, 'w': 'A stretch budget is a motivational target, not a spending base; using it as a base produces unrealistic pressure or overruns.'}},

    {'ar': {'q': 'الأساس النقدي في قراءة الأداء:',
            'opts': ['أفضل دائمًا لأنه حقيقي', 'مفيد للسيولة ومضلل للأداء الدوري',
                     'لا يُستخدم أبدًا', 'يعطي نفس نتيجة الاستحقاق'],
            'a': 1, 'w': 'النقدي يقرأ الحركة الفعلية فيفيد السيولة، لكنه لا يعكس أداء الفترة إذا اختلف توقيت التحصيل عن التحقق.'},
     'en': {'q': 'The cash basis in reading performance is:',
            'opts': ['Always better because it is real', 'Useful for liquidity and misleading for period performance',
                     'Never used', 'Identical to accrual'],
            'a': 1, 'w': 'Cash reads actual movement and so serves liquidity, but it does not reflect period performance when collection timing differs from earning.'}},

    {'ar': {'q': 'معدل الخصم المستخدم في تقييم مشروع يُعد:',
            'opts': ['تفصيلًا تقنيًا بلا أثر', 'قرار سياسة يجب أن يُذكر ويُبرَّر',
                     'ثابتًا لكل الشركات', 'مسألة يحسمها المحاسب'],
            'a': 1, 'w': 'المعدل يحدد أي المشروعات تُقبل وأيها تُرفض، فهو قرار سياسة يُعلن ويُبرَّر، لا تفصيل تقني.'},
     'en': {'q': 'The discount rate used to appraise a project is:',
            'opts': ['A technical detail with no effect', 'A policy decision that must be stated and justified',
                     'Fixed for all companies', 'A matter the accountant settles'],
            'a': 1, 'w': 'The rate decides which projects pass and which fail, so it is a policy decision to be declared and justified, not a technical detail.'}},

    {'ar': {'q': 'توزيع التكاليف الثابتة على المنتجات قد يؤدي إلى:',
            'opts': ['قرار أفضل دائمًا', 'إخفاء منتج رابح بسبب تخصيص خاطئ',
                     'تقليل التكلفة الفعلية', 'إلغاء الحاجة لهامش المساهمة'],
            'a': 1, 'w': 'التوزيع الخاطئ يجعل منتجًا رابحًا على أساس هامش المساهمة يبدو خاسرًا بعد تحميله بتكاليف لا يسببها.'},
     'en': {'q': 'Allocating fixed costs to products can lead to:',
            'opts': ['Always better decisions', 'Hiding a profitable product behind a wrong allocation',
                     'Reducing actual cost', 'Removing the need for contribution margin'],
            'a': 1, 'w': 'A wrong allocation makes a product that is profitable on contribution margin look loss-making once loaded with costs it does not cause.'}},
]
