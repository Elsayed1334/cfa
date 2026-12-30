# -*- coding: utf-8 -*-
"""FPAC · الجزء الثاني · المجال A: التحليل والتوقعات (٤٠-٥٠٪ من الجزء الثاني)."""

SUB_AR = ('بناء التوقعات والموازنات والتنبؤات، وتحليل الانحراف والاتجاه، وسيناريوهات ماذا لو، '
          'وربط القوائم الثلاث، واختبار الافتراضات قبل عرض النتيجة.')
SUB_EN = ('Building forecasts, budgets and projections, variance and trend analysis, what-if scenarios, '
          'linking the three statements, and testing assumptions before presenting the result.')

TREE_AR = [
    {'t': 'بناء التوقع', 'kids': ['محركات العمل', 'الافتراضات', 'الأفق الزمني', 'التفصيل مقابل الدقة']},
    {'t': 'الموازنة والتنبؤ', 'kids': ['موازنة سنوية', 'توقع متجدد', 'توقع مرحلي (forecast to close)']},
    {'t': 'تحليل الانحراف', 'kids': ['السعر والحجم والخليط', 'التوقيت مقابل الدائم', 'قابل للتحكم أم لا']},
    {'t': 'السيناريوهات', 'kids': ['أساسي', 'أفضل حالة', 'أسوأ حالة', 'الحساسية على الافتراض الحاسم']},
    {'t': 'ربط القوائم', 'kids': ['قائمة الدخل إلى الميزانية', 'الميزانية إلى التدفق النقدي', 'توازن النموذج']},
]

TREE_EN = [
    {'t': 'Building the forecast', 'kids': ['Business drivers', 'Assumptions', 'Time horizon', 'Detail versus accuracy']},
    {'t': 'Budget and forecast', 'kids': ['Annual budget', 'Rolling forecast', 'Forecast to close']},
    {'t': 'Variance analysis', 'kids': ['Price, volume and mix', 'Timing versus permanent', 'Controllable or not']},
    {'t': 'Scenarios', 'kids': ['Base case', 'Best case', 'Worst case', 'Sensitivity on the decisive assumption']},
    {'t': 'Linking statements', 'kids': ['Income statement to balance sheet', 'Balance sheet to cash flow', 'Model balancing']},
]

SECTIONS = [
    ('من ماذا يُبنى التوقع', 'What a forecast is built from', [
        {'type': 'p', 't': 'التوقع الجيد لا يُبنى بتطبيق نسبة نمو على العام الماضي؛ يُبنى من محركات العمل: عدد العملاء، متوسط الفاتورة، الطاقة الإنتاجية، عدد الموظفين، سعر المدخل. النسبة نتيجة، والمحرك سبب.'},
        {'type': 'table', 'title': 'محرك مقابل نتيجة', 'head': ['البند', 'يُبنى من'],
         'rows': [['الإيراد', 'عدد العملاء × متوسط الفاتورة × التكرار'],
                  ['تكلفة البيع', 'عدد الفواتير × تكلفة الفاتورة'],
                  ['الرواتب', 'عدد الموظفين × متوسط الأجر × الأشهر'],
                  ['الطاقة', 'الوحدات المنتجة × الاستهلاك للوحدة'],
                  ['المديونية', 'الرصيد × المعدل × أيام الفائدة']]},
        {'type': 'h', 't': 'قاعدة التفصيل'},
        {'type': 'p', 't': 'كلما زاد التفصيل زادت الدقة المفترضة والجهد المطلوب. التفصيل يستحق عندما يغيّر القرار: تفصيل بند كبير متغير مفيد، وتفصيل بند صغير ثابت مضيعة. والاختبار العملي: لو أخطأت في هذا البند بنسبة ٥٠٪، هل يتغيّر القرار؟'},
        {'type': 'note', 't': 'في الامتحان: التوقع القائم على المحركات يُدافع عنه أمام الإدارة، والقائم على النسب لا يُدافع عنه إلا بنسب مثله.'},
    ], [
        {'type': 'p', 't': 'A good forecast is not built by applying a growth rate to last year; it is built from business drivers: customer count, average invoice, capacity, headcount, input price. The rate is an outcome and the driver is the cause.'},
        {'type': 'table', 'title': 'Driver versus outcome', 'head': ['Line', 'Built from'],
         'rows': [['Revenue', 'Customers × average invoice × frequency'],
                  ['Cost of sales', 'Invoices × cost per invoice'],
                  ['Salaries', 'Headcount × average salary × months'],
                  ['Energy', 'Units produced × consumption per unit'],
                  ['Debt', 'Balance × rate × days of interest']]},
        {'type': 'h', 't': 'The detail rule'},
        {'type': 'p', 't': 'More detail buys assumed accuracy and costs effort. Detail is worth it when it changes the decision: detailed on a large variable line, wasteful on a small fixed one. The practical test: if you were 50% wrong on this line, would the decision change?'},
        {'type': 'note', 't': 'In the exam: a driver-based forecast can be defended in front of management; a ratio-based one can only be defended with another ratio.'},
    ]),

    ('الموازنة والتنبؤ والتوقع المرحلي', 'Budget, forecast and forecast-to-close', [
        {'type': 'p', 't': 'ثلاثة مخرجات مختلفة تستخدم لنفس السنة: الموازنة المعتمدة، والتوقع المتجدد، والتوقع المرحلي في نهاية الشهر. الخلط بينها هو سبب نصف الجدل في اجتماعات الأداء.'},
        {'type': 'table', 'title': 'المخرَج والغرض', 'head': ['المخرَج', 'الغرض', 'الأفق'],
         'rows': [['الموازنة', 'اعتماد الموارد والأهداف', 'سنة كاملة'],
                  ['التوقع المتجدد', 'قراءة المسار على أحدث المعلومات', '١٢ شهرًا متحركة'],
                  ['التوقع المرحلي', 'أين ننتهي هذا الشهر؟', 'باقي السنة']]},
        {'type': 'h', 't': 'كيف يُبنى التوقع المرحلي'},
        {'type': 'ol', 'items': [
            'الفعلي المقفل حتى الشهر الحالي.',
            'التزامات معروفة (عقود، أوامر شراء، رواتب).',
            'تقدير الباقي بمحرك أو بمتوسط تاريخي مبرر.',
            'فصل ما هو قابل للتحكم عمّا لا، قبل أن يُطلب من أحد تفسيره.']},
        {'type': 'note', 't': 'قاعدة: التوقع المرحلي ليس موازنة جديدة؛ هو أفضل قراءة اليوم، ويجب أن يُحدَّث بلا دراما كلما تغيّرت المعلومة.'},
    ], [
        {'type': 'p', 't': 'Three different outputs cover the same year: the approved budget, the rolling forecast, and the month-end forecast to close. Confusing them causes half the argument in performance meetings.'},
        {'type': 'table', 'title': 'The output and its purpose', 'head': ['Output', 'Purpose', 'Horizon'],
         'rows': [['Budget', 'Approving resources and targets', 'A full year'],
                  ['Rolling forecast', 'Reading the path on the latest information', '12 moving months'],
                  ['Forecast to close', 'Where do we end this month?', 'The rest of the year']]},
        {'type': 'h', 't': 'How the forecast to close is built'},
        {'type': 'ol', 'items': [
            'Actuals closed to the current month.',
            'Known commitments (contracts, purchase orders, payroll).',
            'Estimate the remainder on a driver or a justified historic average.',
            'Separate what is controllable from what is not, before anyone is asked to explain it.']},
        {'type': 'note', 't': 'Rule: the forecast to close is not a new budget; it is the best read today, and it is refreshed without drama whenever information changes.'},
    ]),

    ('تحليل الانحراف: السعر والحجم والخليط', 'Variance analysis: price, volume and mix', [
        {'type': 'p', 't': '«الإيراد أقل ٦٪» ليست ملاحظة، بل سؤال. التحليل الجيد يفكّك الفرق إلى أسبابه: هل بعنا أقل؟ أم بسعر أقل؟ أم تغيّر خليط المنتجات؟ ولكل سبب مسؤول مختلف واستجابة مختلفة.'},
        {'type': 'table', 'title': 'تفكيك الانحراف', 'head': ['المكوّن', 'السؤال', 'المسؤول عادة'],
         'rows': [['الحجم', 'هل الكميات أقل من الخطة؟', 'المبيعات والتشغيل'],
                  ['السعر', 'هل الأسعار المحققة أقل؟', 'التسعير والعقود'],
                  ['الخليط', 'هل بعنا منتجات أقل هامشًا؟', 'المبيعات والتسويق'],
                  ['التكلفة', 'هل ارتفع مدخل أو انخفضت الكفاءة؟', 'المشتريات والتشغيل']]},
        {'type': 'h', 't': 'التوقيت مقابل الدائم'},
        {'type': 'p', 't': 'قبل أن تُطلب خطة تصحيح، اسأل: هل الفرق توقيت (سيُستعاد لاحقًا) أم دائم (سيتكرر)؟ الأول يُشرح ولا يُعالج، والثاني يُعالج. وخلط الاثنين يجعل الإدارة تعالج ما لا يُعالج وتتجاهل ما يجب معالجته.'},
        {'type': 'note', 't': 'قاعدة: كل انحراف في تقريرك يحمل ثلاثة أشياء: سببه، وهل هو توقيت أم دائم، ومن يستطيع التأثير فيه.'},
    ], [
        {'type': 'p', 't': '“Revenue is 6% below plan” is not an observation but a question. Good analysis decomposes the difference into its causes: did we sell less, sell cheaper, or change the product mix? Each cause has a different owner and a different response.'},
        {'type': 'table', 'title': 'Decomposing the variance', 'head': ['Component', 'The question', 'Usual owner'],
         'rows': [['Volume', 'Are quantities below plan?', 'Sales and operations'],
                  ['Price', 'Is realised price lower?', 'Pricing and contracts'],
                  ['Mix', 'Did we sell lower-margin products?', 'Sales and marketing'],
                  ['Cost', 'Did an input rise or efficiency fall?', 'Procurement and operations']]},
        {'type': 'h', 't': 'Timing versus permanent'},
        {'type': 'p', 't': 'Before a correction plan is asked for, ask: is the gap timing (it will be recovered) or permanent (it will repeat)? The first is explained, the second is fixed. Confusing them makes management fix what cannot be fixed and ignore what must be.'},
        {'type': 'note', 't': 'Rule: every variance in your report carries three things: its cause, whether it is timing or permanent, and who can influence it.'},
    ]),

    ('السيناريوهات وتحليل الحساسية', 'Scenarios and sensitivity analysis', [
        {'type': 'p', 't': 'السيناريو ليس تخمينًا متشائمًا؛ هو حالة متسقة الأجزاء. والفرق بين السيناريو والحساسية: السيناريو يحرّك عدة افتراضات معًا في قصة واحدة، والحساسية تحرّك افتراضًا واحدًا لترى أثره.'},
        {'type': 'table', 'title': 'الاستخدام الصحيح', 'head': ['الأداة', 'تجيب عن'],
         'rows': [['السيناريو', 'ماذا يحدث لو دخلنا سوقًا جديدًا أو انقطع مورد؟'],
                  ['الحساسية', 'كم يتغيّر الربح لو تغيّر السعر ٥٪؟'],
                  ['نقطة التعادل', 'كم وحدة تغطي التكلفة الثابتة؟'],
                  ['ماذا لو العكس', 'هل القرار يصمد لو عكسنا الافتراض؟']]},
        {'type': 'h', 't': 'قواعد العرض'},
        {'type': 'ul', 'items': [
            'ثلاثة سيناريوهات كافية: أساسي، أفضل، أسوأ؛ وأكثر من ذلك يُشوّش القرار.',
            'كل سيناريو يُعلن افتراضاته في سطرين.',
            'أظهر الافتراض الحاسم: الذي يقلب القرار عند تغييره.',
            'لا تُقدّم أسوأ حالة بلا احتمال تقديري؛ وإلا صارت تخويفًا لا تحليلًا.']},
        {'type': 'note', 't': 'في الامتحان: تحليل الحساسية لا يغيّر التوقع، بل يبيّن أي الافتراضات يستحق المراقبة.'},
    ], [
        {'type': 'p', 't': 'A scenario is not a pessimistic guess; it is a case whose parts are consistent. The difference between a scenario and a sensitivity: a scenario moves several assumptions together in one story, a sensitivity moves one assumption to see its effect.'},
        {'type': 'table', 'title': 'Correct use', 'head': ['Tool', 'Answers'],
         'rows': [['Scenario', 'What happens if we enter a new market or a supplier fails?'],
                  ['Sensitivity', 'How much does profit change if price moves 5%?'],
                  ['Break-even', 'How many units cover fixed cost?'],
                  ['Reverse what-if', 'Does the decision hold if we flip the assumption?']]},
        {'type': 'h', 't': 'Presentation rules'},
        {'type': 'ul', 'items': [
            'Three scenarios suffice: base, best, worst; more confuses the decision.',
            'Each scenario declares its assumptions in two lines.',
            'Show the decisive assumption: the one that flips the decision when changed.',
            'Never present a worst case with no estimated probability; otherwise it becomes alarm rather than analysis.']},
        {'type': 'note', 't': 'In the exam: sensitivity does not change the forecast; it shows which assumptions deserve watching.'},
    ]),

    ('ربط القوائم الثلاث', 'Linking the three statements', [
        {'type': 'p', 't': 'النموذج الذي لا يتوازن ليس نموذجًا ناقص الجمال بل ناقص الصحة. القوائم الثلاث مرتبطة: الربح ينتقل إلى حقوق الملكية، ورأس المال العامل إلى النقدية، والنقدية إلى الميزانية.'},
        {'type': 'table', 'title': 'الروابط الأساسية', 'head': ['من', 'إلى', 'كيف'],
         'rows': [['قائمة الدخل', 'الميزانية', 'الربح المحتفظ به في حقوق الملكية'],
                  ['الميزانية', 'التدفق النقدي', 'تغيّر رأس المال العامل والاستثمارات'],
                  ['التدفق النقدي', 'الميزانية', 'رصيد النقدية آخر الفترة'],
                  ['الاستهلاك', 'القوائم الثلاث', 'مصروف في الدخل، مقابل في الأصول، مضاف في النقدية']]},
        {'type': 'h', 't': 'فحوص الاتساق'},
        {'type': 'ul', 'items': [
            'الميزانية تتوازن في كل فترة.',
            'النقدية آخر التدفق = النقدية في الميزانية.',
            'الربح المحتفظ به = السابق + الربح − التوزيعات.',
            'رأس المال العامل يتحرك بما يتسق مع نمو الإيراد.']},
        {'type': 'note', 't': 'قاعدة: إن لم يتوازن النموذج، لا تُصلح الرقم بالمصالحة اليدوية؛ ابحث عن القيد المفقود، وإلا حمل النموذج خطأً صامتًا.'},
    ], [
        {'type': 'p', 't': 'A model that does not balance is not merely inelegant but incorrect. The three statements are linked: profit flows into equity, working capital into cash, and cash back into the balance sheet.'},
        {'type': 'table', 'title': 'The core links', 'head': ['From', 'To', 'How'],
         'rows': [['Income statement', 'Balance sheet', 'Retained profit into equity'],
                  ['Balance sheet', 'Cash flow', 'Change in working capital and investments'],
                  ['Cash flow', 'Balance sheet', 'Closing cash balance'],
                  ['Depreciation', 'All three', 'Expense in income, contra in assets, add-back in cash']]},
        {'type': 'h', 't': 'Consistency checks'},
        {'type': 'ul', 'items': [
            'The balance sheet balances in every period.',
            'Closing cash in the cash flow equals cash on the balance sheet.',
            'Retained profit = prior + profit − distributions.',
            'Working capital moves consistently with revenue growth.']},
        {'type': 'note', 't': 'Rule: if the model does not balance, do not fix it with a manual plug; find the missing entry, or the model carries a silent error.'},
    ]),

    ('حالات عملية بعين المحلل', 'Practice cases through the analyst’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: توقع بنسبة نمو ١٠٪'},
        {'type': 'p', 't': 'الوضع: التوقع مبني على «نمو ١٠٪» لكل بند. تفكير المحلل: النسبة ليست افتراضًا، بل نتيجة محركات. يفكّك الإيراد إلى عملاء وتكرار وسعر، والتكلفة إلى مدخلات وكفاءة، ثم يبني. النتيجة: توقع يمكن تفسير أي انحراف فيه، ويُدافع عنه أمام الإدارة.'},
        {'type': 'h', 't': 'الحالة الثانية: انحراف حجم وسعر وخليط معًا'},
        {'type': 'p', 't': 'الوضع: الإيراد أقل ٦٪، والمبيعات تقول «السوق». تفكير المحلل: يفصل الحجم عن السعر عن الخليط بالأرقام، فيظهر أن الحجم زاد والسعر انخفض والخليط تحوّل لمنتج أقل هامشًا. النتيجة: المشكلة في التسعير والخليط لا في السوق، ولكل واحدة إجراء مختلف.'},
        {'type': 'h', 't': 'الحالة الثالثة: نموذج لا يتوازن'},
        {'type': 'p', 't': 'الوضع: الميزانية لا تتوازن بفارق صغير، وأحدهم يقترح «بند تسوية». تفكير المحلل: البند يخفي السبب. يتتبع الروابط: الربح المحتفظ به، الاستهلاك، رأس المال العامل، فيجد أن الاستهلاك أُضيف مرتين. النتيجة: إصلاح السبب وفحص اتساق دائم في النموذج.'},
        {'type': 'note', 't': 'القاسم المشترك: المحلل يبني من السبب لا من النتيجة، ويفكّك الفرق إلى مكوّنات، ولا يقبل بند تسوية يخفي خطأً.'},
    ], [
        {'type': 'h', 't': 'Case one: a forecast built on 10% growth'},
        {'type': 'p', 't': 'Situation: the forecast applies “10% growth” to every line. The analyst’s reasoning: the rate is not an assumption but an outcome of drivers. Decompose revenue into customers, frequency and price, and cost into inputs and efficiency, then build. The result: a forecast in which any variance can be explained, and which can be defended in front of management.'},
        {'type': 'h', 't': 'Case two: a variance of volume, price and mix together'},
        {'type': 'p', 't': 'Situation: revenue is 6% below plan and sales say “the market”. The analyst’s reasoning: separate volume, price and mix numerically, revealing that volume rose, price fell and mix shifted to a lower-margin product. The result: the problem is pricing and mix rather than the market, and each needs a different action.'},
        {'type': 'h', 't': 'Case three: a model that does not balance'},
        {'type': 'p', 't': 'Situation: the balance sheet is out by a small amount and someone suggests a “plug”. The analyst’s reasoning: the plug hides the cause. Trace the links: retained profit, depreciation, working capital, and find depreciation added twice. The result: the cause is fixed and a standing consistency check is added to the model.'},
        {'type': 'note', 't': 'What they share: the analyst builds from cause rather than outcome, decomposes the difference into components, and refuses a plug that hides an error.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات المجال A (الجزء الثاني)', 'head': ['المصطلح', 'المعنى'],
         'rows': [['محرك العمل', 'المتغير التشغيلي الذي يُبنى منه التوقع'],
                  ['التوقع المرحلي', 'تقدير نهاية الفترة من الفعلي والالتزامات والباقي'],
                  ['انحراف الخليط', 'أثر تغيّر مزيج المنتجات على الهامش'],
                  ['افتراض حاسم', 'الافتراض الذي يقلب القرار إذا تغيّر'],
                  ['نقطة التعادل', 'الحجم الذي يغطي التكلفة الثابتة'],
                  ['بند التسوية', 'رقم يُدخل لجعل النموذج يتوازن ويخفي خطأً']]},
    ], [
        {'type': 'table', 'title': 'Part II Domain A terms', 'head': ['Term', 'Meaning'],
         'rows': [['Business driver', 'The operating variable a forecast is built from'],
                  ['Forecast to close', 'Estimating period end from actuals, commitments and the remainder'],
                  ['Mix variance', 'The effect of a change in product mix on margin'],
                  ['Decisive assumption', 'The assumption that flips the decision when changed'],
                  ['Break-even', 'The volume that covers fixed cost'],
                  ['Plug', 'A number inserted to make a model balance, hiding an error']]},
    ]),
]

SUMMARY_AR = [
    'التوقع يُبنى من محركات العمل، والنسبة نمو نتيجة لا افتراض.',
    'الموازنة تعتمد، والتوقع المتجدد يقرأ، والمرحلي يقول أين ننتهي؛ لكل واحد غرض وأفق.',
    'الانحراف يُفكَّك إلى حجم وسعر وخليط وتكلفة، ويُصنَّف توقيتًا أو دائمًا قبل طلب خطة تصحيح.',
    'السيناريو يحرّك عدة افتراضات متسقة، والحساسية تحرّك افتراضًا واحدًا؛ والثلاثة (أساسي/أفضل/أسوأ) تكفي.',
    'القوائم الثلاث مرتبطة؛ النموذج الذي لا يتوازن يحمل خطأً، وبند التسوية يخفيه لا يصلحه.',
    'الافتراض الحاسم يُعلن ويُراقب لأنه هو الذي يغيّر القرار.',
]
SUMMARY_EN = [
    'A forecast is built from business drivers; a growth rate is an outcome, not an assumption.',
    'The budget approves, the rolling forecast reads, the forecast to close says where we land; each has a purpose and a horizon.',
    'A variance is decomposed into volume, price, mix and cost, and classified as timing or permanent before a correction plan is requested.',
    'A scenario moves several consistent assumptions, a sensitivity moves one; base, best and worst are enough.',
    'The three statements are linked; a model that does not balance carries an error, and a plug hides rather than fixes it.',
    'The decisive assumption is declared and watched because it is the one that changes the decision.',
]

MCQS = [
    {'ar': {'q': 'توقع مبني على «نمو ١٠٪» لكل بند يُعد:',
            'opts': ['كافيًا لأنه يعكس الخطة', 'ضعيفًا لأنه بلا محركات ولا يمكن تفسير انحرافه',
                     'دقيقًا إذا كانت النسبة معتمدة', 'أفضل من التوقع بالمحركات'],
            'a': 1, 'w': 'النسبة نتيجة لا افتراض؛ التوقع بالمحركات يمكن تفسير أي انحراف فيه ويمكن الدفاع عنه.'},
     'en': {'q': 'A forecast applying “10% growth” to every line is:',
            'opts': ['Sufficient because it reflects the plan', 'Weak, because it has no drivers and its variance cannot be explained',
                     'Accurate if the rate is approved', 'Better than a driver-based forecast'],
            'a': 1, 'w': 'The rate is an outcome, not an assumption; a driver-based forecast explains any variance and can be defended.'}},

    {'ar': {'q': 'الإيراد أقل ٦٪ والحجم ارتفع. الأرجح أن السبب في:',
            'opts': ['السعر أو الخليط', 'الطلب فقط', 'التكلفة الثابتة', 'سعر الصرف دائمًا'],
            'a': 0, 'w': 'إذا ارتفع الحجم وانخفض الإيراد فالسبب سعر أقل أو خليط أقل قيمة؛ التفكيك يكشف أيهما.'},
     'en': {'q': 'Revenue is 6% below plan while volume rose. The cause is most likely in:',
            'opts': ['Price or mix', 'Demand alone', 'Fixed cost', 'Always the exchange rate'],
            'a': 0, 'w': 'If volume rose while revenue fell, the cause is lower price or a lower-value mix; decomposition shows which.'}},

    {'ar': {'q': 'التوقع المرحلي (forecast to close) يُبنى من:',
            'opts': ['موازنة جديدة من الصفر', 'الفعلي المقفل + الالتزامات المعروفة + تقدير الباقي بمحرك',
                     'متوسط العام الماضي', 'رأي قائد التشغيل'],
            'a': 1, 'w': 'المرحلي يجمع ما تحقق فعلًا، وما هو ملتزم به، ثم يقدّر الباقي بمحرك مبرر.'},
     'en': {'q': 'A forecast to close is built from:',
            'opts': ['A new budget from zero', 'Closed actuals + known commitments + the remainder estimated on a driver',
                     'Last year’s average', 'The operating leader’s opinion'],
            'a': 1, 'w': 'It combines what happened, what is committed, and estimates the rest on a justified driver.'}},

    {'ar': {'q': 'الفرق بين السيناريو والحساسية:',
            'opts': ['لا فرق', 'السيناريو يحرّك عدة افتراضات متسقة والحساسية افتراضًا واحدًا',
                     'الحساسية أدق دائمًا', 'السيناريو يُستخدم في الخطة فقط'],
            'a': 1, 'w': 'السيناريو قصة متسقة بعدة افتراضات، والحساسية قياس أثر افتراض واحد. الاثنان أداتان مختلفتان لغرضين مختلفين.'},
     'en': {'q': 'The difference between a scenario and a sensitivity:',
            'opts': ['There is none', 'A scenario moves several consistent assumptions; a sensitivity moves one',
                     'Sensitivity is always more accurate', 'A scenario is used only in planning'],
            'a': 1, 'w': 'A scenario is a consistent story across several assumptions, and a sensitivity measures one assumption’s effect. They are different tools for different purposes.'}},

    {'ar': {'q': 'نموذج لا يتوازن بفارق صغير. الأنسب:',
            'opts': ['إدخال بند تسوية', 'تتبع الروابط لإيجاد القيد المفقود',
                     'تغيير رقم عشوائيًا', 'تجاهل الفارق لأنه صغير'],
            'a': 1, 'w': 'بند التسوية يخفي الخطأ ويجعله صامتًا؛ تتبع الروابط (الربح المحتفظ به، الاستهلاك، رأس المال العامل) يكشف السبب.'},
     'en': {'q': 'A model is out of balance by a small amount. Best action:',
            'opts': ['Insert a plug', 'Trace the links to find the missing entry',
                     'Change a number at random', 'Ignore it because it is small'],
            'a': 1, 'w': 'A plug hides the error and makes it silent; tracing the links (retained profit, depreciation, working capital) reveals the cause.'}},

    {'ar': {'q': 'قبل طلب خطة تصحيح لانحراف، يجب تحديد:',
            'opts': ['هل هو توقيت أم دائم', 'من المسؤول عن الخطأ', 'حجم الفريق', 'اسم البند في الدليل'],
            'a': 0, 'w': 'التوقيت يُشرح ولا يُعالج، والدائم يُعالج. الخلط بينهما يجعل الإدارة تعالج ما لا يُعالج.'},
     'en': {'q': 'Before requesting a correction plan for a variance, establish:',
            'opts': ['Whether it is timing or permanent', 'Who is to blame', 'Team size', 'The line’s name in the chart of accounts'],
            'a': 0, 'w': 'Timing is explained and permanent is fixed. Confusing them makes management fix what cannot be fixed.'}},

    {'ar': {'q': 'أفضل اختبار لقرار «كم تفصيلًا أحتاج في هذا البند؟»',
            'opts': ['عدد الصفوف المتاح', 'هل يتغيّر القرار لو أخطأت فيه بنسبة كبيرة',
                     'طلب الإدارة', 'رأي المورد'],
            'a': 1, 'w': 'التفصيل يستحق عندما يغيّر القرار؛ بند لا يغيّر القرار بتفصيله لا يستحق الجهد.'},
     'en': {'q': 'The best test for “how much detail do I need on this line?”',
            'opts': ['The number of rows available', 'Would the decision change if I were materially wrong on it',
                     'What management asked for', 'The vendor’s opinion'],
            'a': 1, 'w': 'Detail is worth it when it changes the decision; a line whose detail changes nothing does not deserve the effort.'}},

    {'ar': {'q': 'السيناريو الأسوأ بلا احتمال تقديري يُعد:',
            'opts': ['تحليلًا كاملًا', 'تخويفًا لا تحليلًا',
                     'أدق من الأساسي', 'مطلوبًا في كل عرض'],
            'a': 1, 'w': 'بلا احتمال يتحول السيناريو إلى رسالة خوف. التحليل يعرض الحالة وأثرها واحتمالها أو شرطها.'},
     'en': {'q': 'A worst case with no estimated probability is:',
            'opts': ['A complete analysis', 'Alarm rather than analysis',
                     'More accurate than the base case', 'Required in every deck'],
            'a': 1, 'w': 'Without a probability the scenario becomes a scare message. Analysis shows the case, its effect and its probability or condition.'}},

    {'ar': {'q': 'أي مما يلي يربط قائمة الدخل بالميزانية؟',
            'opts': ['رأس المال العامل', 'الربح المحتفظ به', 'الاستهلاك', 'المخزون'],
            'a': 1, 'w': 'الربح المحتفظ به هو الرابط: الربح ينتقل إلى حقوق الملكية في الميزانية. رأس المال العامل يربط الميزانية بالتدفق النقدي.'},
     'en': {'q': 'Which links the income statement to the balance sheet?',
            'opts': ['Working capital', 'Retained profit', 'Depreciation', 'Inventory'],
            'a': 1, 'w': 'Retained profit is the link: profit moves into equity on the balance sheet. Working capital links the balance sheet to cash flow.'}},

    {'ar': {'q': 'الافتراض الحاسم في التوقع هو:',
            'opts': ['أكبر رقم في النموذج', 'الافتراض الذي يقلب القرار عند تغييره',
                     'الافتراض الذي وافقت عليه الإدارة', 'أول افتراض في الملف'],
            'a': 1, 'w': 'الحاسم هو الذي يغيّر القرار؛ ولذلك يُعلن أولًا ويُراقب بأولوية في الحساسية.'},
     'en': {'q': 'The decisive assumption in a forecast is:',
            'opts': ['The largest number in the model', 'The assumption that flips the decision when changed',
                     'The one management approved', 'The first assumption in the file'],
            'a': 1, 'w': 'The decisive one changes the decision, so it is declared first and watched first in sensitivity.'}},
]
