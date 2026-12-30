# -*- coding: utf-8 -*-
"""FPAC · الجزء الأول · المجال C: الشراكة مع الأعمال (٢٨-٣٤٪ من الجزء الأول)."""

SUB_AR = ('فهم نموذج العمل وأصحاب المصلحة، وبناء الثقة مع قادة التشغيل، وترجمة الأرقام إلى قرار، '
          'وإدارة التوقعات والتفاوض على الافتراضات، والحدود بين الدعم المالي والرقابة.')
SUB_EN = ('Understanding the business model and stakeholders, building trust with operating leaders, translating numbers into decisions, '
          'managing expectations and negotiating assumptions, and the boundary between finance support and control.')

TREE_AR = [
    {'t': 'فهم العمل', 'kids': ['كيف تُكسب النقود', 'من يقرر ماذا', 'دورة التشغيل', 'ما يقيسه التشغيل فعليًا']},
    {'t': 'أصحاب المصلحة', 'kids': ['قائد التشغيل', 'الإدارة التنفيذية', 'المجلس واللجنة', 'المالك والمستثمر', 'الجهة الرقابية']},
    {'t': 'الثقة', 'kids': ['الوعد ثم الوفاء', 'الشفافية في الخطأ', 'الحياد في الخبر السيئ', 'الحضور قبل الأزمة']},
    {'t': 'ترجمة الأرقام', 'kids': ['من الرقم إلى القرار', 'البدائل والتكلفة', 'الافتراضات المعلنة', 'لغة التشغيل لا لغة المحاسبة']},
    {'t': 'التوقعات', 'kids': ['ما يمكن الوعد به', 'التفاوض على الافتراضات', 'إدارة المفاجآت', 'الحدود مع الرقابة']},
]

TREE_EN = [
    {'t': 'Understanding the business', 'kids': ['How money is earned', 'Who decides what', 'The operating cycle', 'What operations actually measures']},
    {'t': 'Stakeholders', 'kids': ['The operating leader', 'Executive management', 'Board and committee', 'Owner and investor', 'The regulator']},
    {'t': 'Trust', 'kids': ['Promise then deliver', 'Transparency about error', 'Neutrality with bad news', 'Presence before the crisis']},
    {'t': 'Translating numbers', 'kids': ['From number to decision', 'Alternatives and their cost', 'Declared assumptions', 'Operations language, not accounting language']},
    {'t': 'Expectations', 'kids': ['What can be promised', 'Negotiating assumptions', 'Managing surprises', 'The boundary with control']},
]

SECTIONS = [
    ('ما يعني أن تكون شريكًا للأعمال', 'What it means to be a business partner', [
        {'type': 'p', 't': 'الشريك المالي ليس من يرسل النموذج في نهاية الشهر، بل من يجلس في القرار قبل أن يصبح رقمًا. الفرق بين محلل تقليدي وشريك أعمال هو التوقيت: الأول يشرح ما حدث، والثاني يشارك في اختيار ما سيحدث.'},
        {'type': 'table', 'title': 'الفرق في الممارسة', 'head': ['المحلل التقليدي', 'شريك الأعمال'],
         'rows': [['يجمع ويصدر التقارير', 'يشارك في القرار ويقترح البديل'],
                  ['يقيس الانحراف بعد الشهر', 'يرى الانحراف قبله من مؤشرات التشغيل'],
                  ['يخاطب المالية', 'يخاطب قائد التشغيل بلغته'],
                  ['يحمي الرقم', 'يحمي القرار ويراقب الرقم']]},
        {'type': 'h', 't': 'ثلاثة أسئلة تسألها قبل أي شراكة'},
        {'type': 'ol', 'items': [
            'من يقرر فعلًا في هذا الموضوع؟',
            'ما القرار الذي ينتظر رقمي، ومتى؟',
            'ما الذي سيغيّر رأي القرار: أي رقم وأي حساسية؟']},
        {'type': 'note', 't': 'قاعدة: إن لم تعرف القرار الذي يخدمه تحليلك، فأنت تُنتج ورقًا لا تحليلًا.'},
    ], [
        {'type': 'p', 't': 'A finance partner is not the person who sends the model at month end, but the one sitting in the decision before it becomes a number. The difference between a traditional analyst and a business partner is timing: the first explains what happened, the second takes part in choosing what happens.'},
        {'type': 'table', 'title': 'The difference in practice', 'head': ['Traditional analyst', 'Business partner'],
         'rows': [['Collects and issues reports', 'Joins the decision and proposes the alternative'],
                  ['Measures variance after the month', 'Sees it before, from operating indicators'],
                  ['Speaks to finance', 'Speaks to the operating leader in their language'],
                  ['Protects the number', 'Protects the decision and watches the number']]},
        {'type': 'h', 't': 'Three questions before any partnership'},
        {'type': 'ol', 'items': [
            'Who actually decides on this subject?',
            'Which decision is waiting for my number, and when?',
            'What would change the decision: which number, which sensitivity?']},
        {'type': 'note', 't': 'Rule: if you do not know which decision your analysis serves, you are producing paper rather than analysis.'},
    ]),

    ('فهم نموذج العمل قبل الأرقام', 'Understanding the business model before the numbers', [
        {'type': 'p', 't': 'قبل أن تبني أي توقع، أجب بجملة واحدة: كيف تكسب هذه الشركة النقود؟ إن لم تستطع، فالتوقع سيكون نسخة من العام الماضي بأرقام جديدة.'},
        {'type': 'table', 'title': 'خريطة النموذج', 'head': ['السؤال', 'لماذا يهم'],
         'rows': [['ما يُباع ولمن؟', 'يحدد محرك الإيراد الحقيقي'],
                  ['كم مرة يتكرر البيع؟', 'يفصل الإيراد المتكرر عن الموسمي'],
                  ['ما التكلفة التي تتحرك مع الحجم؟', 'يحدد هامش المساهمة'],
                  ['ما التكلفة التي لا تتحرك؟', 'يحدد خطر الانخفاض'],
                  ['من يملك القرار في كل بند؟', 'يحدد من تفاوضه على الافتراض']]},
        {'type': 'h', 't': 'دورة التشغيل'},
        {'type': 'p', 't': 'افهم دورة التشغيل: من الطلب إلى التسليم إلى الفاتورة إلى التحصيل. كل مرحلة لها مدة ومخزون ورقم. محلل يعرف الدورة يتوقع الانحراف قبل ظهوره في القوائم، لأنه يرى الطلبات والمخزون والتحصيل.'},
        {'type': 'note', 't': 'سؤال عملي: ما المؤشر التشغيلي الذي يسبق رقمك المالي بشهر؟ إن لم تجد إجابة، فأنت تتبع النتيجة لا السبب.'},
    ], [
        {'type': 'p', 't': 'Before building any forecast, answer in one sentence: how does this company earn money? If you cannot, the forecast will be last year’s copy with new numbers.'},
        {'type': 'table', 'title': 'Mapping the model', 'head': ['The question', 'Why it matters'],
         'rows': [['What is sold, and to whom?', 'Defines the real revenue driver'],
                  ['How often does the sale repeat?', 'Separates recurring from seasonal revenue'],
                  ['Which cost moves with volume?', 'Defines contribution margin'],
                  ['Which cost does not move?', 'Defines downside risk'],
                  ['Who owns the decision on each line?', 'Defines who you negotiate the assumption with']]},
        {'type': 'h', 't': 'The operating cycle'},
        {'type': 'p', 't': 'Understand the cycle: order, delivery, invoice, collection. Each stage has a duration, an inventory and a number. An analyst who knows the cycle sees the variance before it reaches the statements, because they see orders, stock and collection.'},
        {'type': 'note', 't': 'A practical question: which operating indicator runs a month ahead of your financial number? If you cannot answer, you are tracking the result rather than the cause.'},
    ]),

    ('بناء الثقة مع قادة التشغيل', 'Building trust with operating leaders', [
        {'type': 'p', 't': 'الثقة في FP&A لا تُبنى بالتحليل الجيد وحده، بل بثلاثة سلوكيات: الوعد الذي تفي به، والشفافية في الخطأ، والحياد في نقل الخبر السيئ.'},
        {'type': 'ul', 'items': [
            'الوعد: إن قلت «غدًا صباحًا» فالتقرير يصل غدًا صباحًا. التأخير المتكرر يهدم الثقة أسرع من أي خطأ رقمي.',
            'الشفافية: عند خطأ في رقم، أبلغ قبل أن يُكتشف، واشرح أثره والتصحيح.',
            'الحياد: لا تُجمّل خبرًا سيئًا ولا تُضخّم خبرًا جيدًا؛ الطرفان يعتمدان على صدقك.',
            'الحضور: كن في الاجتماع قبل الأزمة لا بعدها؛ الشراكة تُبنى في الأيام العادية.']},
        {'type': 'h', 't': 'الخلاف الصحي'},
        {'type': 'p', 't': 'الخلاف على الافتراضات صحي إذا كان على الأرقام والمنطق، ومضرّ إذا صار على الأشخاص. الطريقة العملية: افصل الافتراض عن صاحبه، اكتب البديلين، واعرض أثر كل منهما على القرار. حين يصبح الجدل حول «أثر الافتراض» بدل «من على حق»، يُحسم عادة بسرعة.'},
        {'type': 'note', 't': 'قاعدة: لا تتفاوض على رقم تعرف أنه خطأ؛ تفاوض على افتراض مشروع، أما الخطأ فتصحّحه وتشرحه.'},
    ], [
        {'type': 'p', 't': 'Trust in FP&A is not built by good analysis alone, but by three behaviours: a promise you keep, transparency about error, and neutrality in delivering bad news.'},
        {'type': 'ul', 'items': [
            'The promise: if you said “tomorrow morning”, the report arrives tomorrow morning. Repeated delay destroys trust faster than any numerical error.',
            'Transparency: when a number is wrong, report it before it is discovered, with its effect and the correction.',
            'Neutrality: never dress up bad news or inflate good news; both sides depend on your honesty.',
            'Presence: be in the meeting before the crisis, not after; partnership is built on ordinary days.']},
        {'type': 'h', 't': 'Healthy disagreement'},
        {'type': 'p', 't': 'Disagreement over assumptions is healthy when it is about numbers and logic, and damaging when it becomes personal. The practical method: separate the assumption from its owner, write both alternatives, and show each one’s effect on the decision. Once the argument is about “the effect of the assumption” instead of “who is right”, it usually resolves quickly.'},
        {'type': 'note', 't': 'Rule: never negotiate a number you know is wrong; negotiate a legitimate assumption, and correct and explain an error.'},
    ]),

    ('ترجمة الأرقام إلى قرار', 'Translating numbers into a decision', [
        {'type': 'p', 't': 'قائد التشغيل لا يحتاج جدولًا، يحتاج خيارًا. التحليل الجيد ينتهي بجملة: أمامك بديلان، أثر كل منهما كذا، وتوصيتي كذا، والافتراض الحاسم كذا.'},
        {'type': 'table', 'title': 'من الرقم إلى القرار', 'head': ['الرقم', 'السؤال الذي يجيب عنه'],
         'rows': [['الانحراف −٨٪', 'أين حدث؟ هل السعر أم الحجم أم الخليط؟'],
                  ['هامش ٢٢٪', 'هل هو طبيعي لهذا المنتج والقطاع؟'],
                  ['تكلفة الوحدة ١٤', 'ما الذي يحركها؟ وأي حجم يخفّضها؟'],
                  ['توقع ١٢٠', 'ما الافتراض الحاسم؟ وما الذي يجعله ٩٠؟']]},
        {'type': 'h', 't': 'لغة التشغيل'},
        {'type': 'p', 't': 'تحدّث بلغة من يقرر: «تكلفة كل ساعة توقف»، «تكلفة كل عميل إضافي»، «كم وحدة يجب بيعها لتغطية التكلفة الثابتة». هذه الصياغات تُنتج قرارًا، أما «ارتفاع بنسبة ٨٪» فلا يُنتج إلا سؤالًا.'},
        {'type': 'note', 't': 'في الامتحان: دور FP&A هو دعم القرار، لا اتخاذه؛ التوصية مشروعة والقرار للإدارة.'},
    ], [
        {'type': 'p', 't': 'An operating leader does not need a table, they need a choice. Good analysis ends with a sentence: here are two alternatives, here is each one’s effect, here is my recommendation, and here is the decisive assumption.'},
        {'type': 'table', 'title': 'From number to decision', 'head': ['The number', 'The question it answers'],
         'rows': [['A variance of −8%', 'Where did it happen? Price, volume or mix?'],
                  ['A margin of 22%', 'Is that normal for this product and sector?'],
                  ['A unit cost of 14', 'What drives it, and what volume lowers it?'],
                  ['A forecast of 120', 'Which assumption is decisive, and what makes it 90?']]},
        {'type': 'h', 't': 'Operations language'},
        {'type': 'p', 't': 'Speak in the language of whoever decides: “the cost of each hour of downtime”, “the cost of each extra customer”, “how many units must be sold to cover fixed cost”. Those phrasings produce a decision, while “an increase of 8%” produces only a question.'},
        {'type': 'note', 't': 'In the exam: FP&A supports the decision rather than making it; a recommendation is legitimate and the decision belongs to management.'},
    ]),

    ('إدارة التوقعات والحدود مع الرقابة', 'Managing expectations and the boundary with control', [
        {'type': 'p', 't': 'الشريك الذي يوافق على كل توقع يُفقد الإدارة مصداقية الرقم، والشريك الذي يرفض كل توقع يُفقدها الفائدة. المطلوب: وعد يمكن الوفاء به، وافتراضات معلنة، ومفاجآت قليلة.'},
        {'type': 'ul', 'items': [
            'لا تعِد برقم نهائي قبل أن تعرف الافتراضات الحاسمة.',
            'أعلن نطاقًا لا رقمًا واحدًا حين تكون البيئة غير مستقرة.',
            'اكتب الافتراضات في التوقع نفسه لا في ملاحظة منفصلة.',
            'حدّد موعدًا مبكرًا لأي مفاجأة محتملة، فالتوقع المبكر خبرة والتأخر مشكلة.',
            'افصل دورك: أنت تدعم القرار وتقيس النتيجة، ولا تعتمد قرارًا ولا تصرف بندًا.']},
        {'type': 'h', 't': 'الحدود مع الرقابة'},
        {'type': 'p', 't': 'حين يشارك المحلل في بناء الموازنة ثم يراجع الالتزام بها، يصبح حكمًا على عمله. الحل: إفصاح واضح عن المشاركة، واعتماد المراجعة الداخلية على اختبار مستقل، أو فصل من يبني عن من يقيس. هذا ليس رفضًا للتعاون بل حماية لقيمة الرقم.'},
        {'type': 'note', 't': 'قاعدة: كل وعد بلا افتراض معلن هو مخاطرة على مصداقيتك؛ وكل تحليل بلا قرار مقصود هو جهد بلا أثر.'},
    ], [
        {'type': 'p', 't': 'The partner who agrees to every forecast strips management of any credible number, and the partner who refuses every forecast strips it of value. What is needed is a promise that can be kept, declared assumptions and few surprises.'},
        {'type': 'ul', 'items': [
            'Never promise a final number before knowing the decisive assumptions.',
            'State a range rather than one number when the environment is unstable.',
            'Write the assumptions into the forecast itself, not in a separate note.',
            'Set an early date for any likely surprise; early warning is expertise and late news is a problem.',
            'Separate your role: you support the decision and measure the outcome; you do not approve a decision or spend a line.']},
        {'type': 'h', 't': 'The boundary with control'},
        {'type': 'p', 't': 'When the analyst helps build the budget and then reviews compliance with it, they are judging their own work. The answer: disclose the involvement clearly, and have internal audit rely on independent testing, or separate who builds from who measures. This is not refusing cooperation but protecting the value of the number.'},
        {'type': 'note', 't': 'Rule: every promise without a declared assumption is a risk to your credibility, and every analysis with no intended decision is effort without effect.'},
    ]),

    ('حالات عملية بعين الشريك المالي', 'Practice cases through the finance partner’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: قائد تشغيل يطلب رقمًا «يطمئن الإدارة»'},
        {'type': 'p', 't': 'الوضع: قائد التشغيل يطلب رفع التوقع الشهري ليبدو الشهر أفضل. تفكير الشريك: المصداقية أهم من الشهر. يعرض أثر التعديل ويشرح أن الفارق سيظهر لاحقًا، ويقترح بديلًا: عرض سيناريو أفضل حالة بشروط معلنة إلى جانب الأساسي. النتيجة: حُفظت المصداقية وحصل القائد على ما يريد بصدق.'},
        {'type': 'h', 't': 'الحالة الثانية: قرار استثماري بلا بديل'},
        {'type': 'p', 't': 'الوضع: الإدارة تريد الموافقة على استثمار، والتحليل يعرض حالة واحدة. تفكير الشريك: قرار بلا بديل ليس قرارًا. يضيف بديل عدم الاستثمار وتكلفته، وبديل التأجيل، ويحسب الأثر على النقدية والهامش. النتيجة: القرار صار مقارنة لا طلبًا.'},
        {'type': 'h', 't': 'الحالة الثالثة: خطأ رقمي اكتشفه بعد العرض'},
        {'type': 'p', 't': 'الوضع: بعد اجتماع، اكتشف المحلل أن رقمًا في العرض كان خاطئًا وأثّر في استنتاج. تفكير الشريك: إبلاغ فوري وموجز مع الأثر والتصحيح، لا انتظار الاجتماع القادم. النتيجة: ثقة أعلى من الصمت، ودرس موثق في سجل التغيير يمنع التكرار.'},
        {'type': 'note', 't': 'القاسم المشترك: الشريك يحمي القرار والمصداقية معًا، ويعرف أن الخبر السيئ في وقته أرخص من اكتشافه متأخرًا.'},
    ], [
        {'type': 'h', 't': 'Case one: an operating leader asks for a number that “reassures management”'},
        {'type': 'p', 't': 'Situation: the operating leader asks to raise the monthly forecast so the month looks better. The partner’s reasoning: credibility matters more than the month. Show the effect of the change, explain that the gap will surface later, and offer an alternative: present a best-case scenario with declared conditions alongside the base case. The result: credibility kept and the leader honestly gets what they wanted.'},
        {'type': 'h', 't': 'Case two: an investment decision with no alternative'},
        {'type': 'p', 't': 'Situation: management wants approval for an investment and the analysis shows a single case. The partner’s reasoning: a decision without an alternative is not a decision. Add the do-nothing option and its cost, and the deferral option, and compute the effect on cash and margin. The result: the decision becomes a comparison rather than a request.'},
        {'type': 'h', 't': 'Case three: a wrong number discovered after the meeting'},
        {'type': 'p', 't': 'Situation: after a meeting, the analyst discovers a number in the deck was wrong and affected the conclusion. The partner’s reasoning: report it at once and briefly, with the effect and the correction, rather than waiting for the next meeting. The result: more trust than silence, and a documented lesson in the change log that prevents a repeat.'},
        {'type': 'note', 't': 'What they share: the partner protects the decision and the credibility together, knowing that bad news on time is cheaper than late discovery.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات المجال C', 'head': ['المصطلح', 'المعنى'],
         'rows': [['شريك الأعمال', 'محلل يشارك في القرار لا في التقرير فقط'],
                  ['محرك الإيراد', 'المتغير الذي يحرك الإيراد فعليًا'],
                  ['الافتراض الحاسم', 'الافتراض الذي يغيّر القرار إذا تغيّر'],
                  ['نطاق التوقع', 'أدنى وأعلى قيمة متوقعة بدل رقم واحد'],
                  ['مؤشر تشغيلي سابق', 'مقياس تشغيلي يسبق الأثر المالي'],
                  ['تعارض الأدوار', 'أن يقيس المحلل ما بناه أو اعتمده']]},
    ], [
        {'type': 'table', 'title': 'Domain C terms', 'head': ['Term', 'Meaning'],
         'rows': [['Business partner', 'An analyst who joins the decision, not only the report'],
                  ['Revenue driver', 'The variable that actually moves revenue'],
                  ['Decisive assumption', 'The assumption that changes the decision if it changes'],
                  ['Forecast range', 'A low and high expectation instead of a single number'],
                  ['Leading operating indicator', 'An operating measure that precedes the financial effect'],
                  ['Role conflict', 'The analyst measuring what they built or approved']]},
    ]),
]

SUMMARY_AR = [
    'الشريك المالي يشارك في القرار قبل أن يصبح رقمًا، ويسأل دائمًا: أي قرار ينتظر تحليلي؟',
    'فهم نموذج العمل يسبق التوقع: من يبيع لمن، وكم يتكرر، وما التكلفة التي تتحرك مع الحجم.',
    'الثقة تُبنى بالوعد الموفى والشفافية في الخطأ والحياد في الخبر السيئ والحضور قبل الأزمة.',
    'الأرقام تُترجم إلى قرار بلغة التشغيل: تكلفة الساعة، تكلفة العميل، عدد الوحدات المطلوب.',
    'التوقعات تُدار بنطاق وافتراضات معلنة وإبلاغ مبكر للمفاجآت، لا برقم واحد مؤكد.',
    'الحد مع الرقابة ضروري: من يبني الموازنة لا يحكم عليها وحده، ويُفصح عن مشاركته.',
]
SUMMARY_EN = [
    'A finance partner joins the decision before it becomes a number, and always asks which decision waits for the analysis.',
    'Understanding the business model precedes the forecast: who sells to whom, how often it repeats, and which cost moves with volume.',
    'Trust is built by a kept promise, transparency about error, neutrality with bad news and presence before the crisis.',
    'Numbers are translated into a decision in operations language: cost per hour, cost per customer, units needed.',
    'Expectations are managed with a range, declared assumptions and early warning of surprises, not one confident number.',
    'The boundary with control matters: whoever builds the budget does not judge it alone, and discloses the involvement.',
]

MCQS = [
    {'ar': {'q': 'أهم سؤال يسأله شريك الأعمال قبل بدء أي تحليل:',
            'opts': ['كم الوقت المتاح؟', 'أي قرار ينتظر هذا التحليل ومتى؟',
                     'ما اسم التقرير؟', 'من سيراجع الأرقام؟'],
            'a': 1, 'w': 'التحليل يخدم قرارًا؛ تحديد القرار وتوقيته يحدد العمق والشكل والحساسية المطلوبة.'},
     'en': {'q': 'The most important question a business partner asks before any analysis:',
            'opts': ['How much time is available?', 'Which decision waits for this analysis, and when?',
                     'What is the report called?', 'Who will review the numbers?'],
            'a': 1, 'w': 'Analysis serves a decision; defining it and its timing sets the depth, the form and the sensitivities needed.'}},

    {'ar': {'q': '«محرك الإيراد» يعني:',
            'opts': ['رقم الإيراد في الموازنة', 'المتغير الذي يحرك الإيراد فعليًا مثل عدد العملاء أو متوسط الفاتورة',
                     'نسبة النمو المخططة', 'هامش الربح'],
            'a': 1, 'w': 'المحرك هو المتغير التشغيلي الذي يتغير فيتغير معه الإيراد؛ الرقم والنسبة والهامش نتائج لا محركات.'},
     'en': {'q': 'A “revenue driver” means:',
            'opts': ['The revenue figure in the budget', 'The variable that actually moves revenue, such as customer count or average invoice',
                     'The planned growth rate', 'The profit margin'],
            'a': 1, 'w': 'The driver is the operating variable whose change moves revenue; the figure, the rate and the margin are results rather than drivers.'}},

    {'ar': {'q': 'اكتشف المحلل خطأً في رقم عُرض على الإدارة. الأنسب:',
            'opts': ['الانتظار للاجتماع القادم', 'إبلاغ فوري موجز مع الأثر والتصحيح وتوثيق الدرس',
                     'تصحيح الملف بلا إبلاغ', 'تحميل الخطأ على مصدر البيانات'],
            'a': 1, 'w': 'الإبلاغ المبكر مع الأثر والتصحيح يحفظ الثقة؛ الصمت أو التصحيح الخفي يهدمها عند الاكتشاف.'},
     'en': {'q': 'The analyst finds an error in a number already shown to management. Best response:',
            'opts': ['Wait for the next meeting', 'Report at once and briefly with the effect and the correction, and document the lesson',
                     'Correct the file without telling anyone', 'Blame the data source'],
            'a': 1, 'w': 'Early reporting with effect and correction preserves trust; silence or a hidden fix destroys it when discovered.'}},

    {'ar': {'q': 'قرار استثماري يُعرض بحالة واحدة فقط يُعد:',
            'opts': ['تحليلًا كاملًا', 'ناقصًا لأنه بلا بديل للمقارنة',
                     'دقيقًا لأن الحالة محسوبة', 'قرارًا نهائيًا'],
            'a': 1, 'w': 'بلا بديل (عدم الاستثمار أو التأجيل) لا توجد مقارنة، وبلا مقارنة لا يوجد قرار حقيقي.'},
     'en': {'q': 'An investment decision presented with only one case is:',
            'opts': ['A complete analysis', 'Incomplete, because there is no alternative to compare',
                     'Accurate because the case is computed', 'A final decision'],
            'a': 1, 'w': 'Without an alternative (do nothing, or defer) there is no comparison, and without a comparison there is no real decision.'}},

    {'ar': {'q': '«الافتراض الحاسم» هو:',
            'opts': ['أي افتراض في النموذج', 'الافتراض الذي يغيّر القرار إذا تغيّر',
                     'الافتراض الذي وافقت عليه الإدارة', 'أعلى رقم في النموذج'],
            'a': 1, 'w': 'الحاسم هو الذي يقلب القرار؛ ولهذا يُعلن ويُختبر أولًا في تحليل الحساسية.'},
     'en': {'q': 'A “decisive assumption” is:',
            'opts': ['Any assumption in the model', 'The assumption that changes the decision if it changes',
                     'The one management approved', 'The largest number in the model'],
            'a': 1, 'w': 'The decisive one flips the decision, which is why it is declared and tested first in sensitivity.'}},

    {'ar': {'q': 'قائد التشغيل يطلب رفع التوقع ليبدو الشهر أفضل. الأنسب:',
            'opts': ['الموافقة للحفاظ على العلاقة', 'الرفض المطلق', 'عرض أثر التعديل وتقديم سيناريو أفضل حالة بشروط معلنة',
                     'تعديل التوقع بلا إبلاغ'],
            'a': 2, 'w': 'الرفض والموافقة كلاهما يضر. الحل المهني: بيان الأثر ثم بديل مشروع بشروط معلنة يحفظ المصداقية ويخدم الطلب.'},
     'en': {'q': 'An operating leader asks to raise the forecast so the month looks better. Best response:',
            'opts': ['Agree to preserve the relationship', 'Refuse outright', 'Show the effect and offer a best-case scenario with declared conditions',
                     'Adjust the forecast without telling anyone'],
            'a': 2, 'w': 'Both agreeing and refusing cause harm. The professional answer states the effect and offers a legitimate alternative with declared conditions.'}},

    {'ar': {'q': 'المؤشر التشغيلي السابق يفيد لأنه:',
            'opts': ['أدق من الرقم المالي', 'يُظهر الأثر قبل ظهوره في القوائم',
                     'يعتمده المراجع الخارجي', 'يُلغي الحاجة للتوقع'],
            'a': 1, 'w': 'قيمته في التوقيت: الطلبات والمخزون والتحصيل تتحرك قبل الأثر المالي، فتتيح تصحيحًا مبكرًا.'},
     'en': {'q': 'A leading operating indicator helps because it:',
            'opts': ['Is more accurate than the financial number', 'Shows the effect before it reaches the statements',
                     'Is used by the external auditor', 'Removes the need for a forecast'],
            'a': 1, 'w': 'Its value is timing: orders, stock and collection move before the financial effect, allowing an early correction.'}},

    {'ar': {'q': 'بناء الموازنة ثم الحكم على الالتزام بها يمثل:',
            'opts': ['كفاءة في العمل', 'تعارضًا في الأدوار يحتاج إفصاحًا أو فصلًا',
                     'مطلبًا رقابيًا', 'مؤشرًا على الخبرة'],
            'a': 1, 'w': 'من يبني ثم يقيس يحكم على عمله؛ الحل إفصاح واضح أو فصل من يبني عن من يقيس.'},
     'en': {'q': 'Building the budget and then judging compliance with it is:',
            'opts': ['Efficiency', 'A role conflict needing disclosure or separation',
                     'A regulatory requirement', 'A sign of experience'],
            'a': 1, 'w': 'Whoever builds and then measures judges their own work; the answer is clear disclosure or separating builder from measurer.'}},

    {'ar': {'q': 'عرض التوقع كنطاق بدل رقم واحد يفيد عندما:',
            'opts': ['البيئة مستقرة تمامًا', 'البيئة غير مستقرة والافتراضات الحاسمة متعددة',
                     'الإدارة تريد رقمًا واحدًا', 'لا توجد بيانات'],
            'a': 1, 'w': 'النطاق يعكس عدم اليقين بصدق ويمنع الالتزام برقم لا يمكن الدفاع عنه في بيئة متقلبة.'},
     'en': {'q': 'Presenting a forecast as a range rather than one number helps when:',
            'opts': ['The environment is fully stable', 'The environment is unstable and several assumptions are decisive',
                     'Management wants a single number', 'There is no data'],
            'a': 1, 'w': 'A range reflects uncertainty honestly and avoids committing to a number that cannot be defended in a volatile environment.'}},

    {'ar': {'q': 'أفضل صياغة لتحويل رقم إلى قرار أمام قائد تشغيل:',
            'opts': ['ارتفع المصروف ٨٪', 'كل ساعة توقف تكلفنا كذا، وتقليلها ساعة يوميًا يوفّر كذا',
                     'الانحراف غير مناسب', 'الميزانية تجاوزت'],
            'a': 1, 'w': 'الصياغة التشغيلية تربط الرقم بفعل وقرار. النسب المطلقة تُنتج سؤالًا لا قرارًا.'},
     'en': {'q': 'The best phrasing to turn a number into a decision for an operating leader:',
            'opts': ['Expense rose 8%', 'Each hour of downtime costs us X, and cutting one hour a day saves Y',
                     'The variance is unfavourable', 'The budget is overspent'],
            'a': 1, 'w': 'Operating phrasing ties the number to an action and a decision. Bare percentages produce a question, not a decision.'}},
]
