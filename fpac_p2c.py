# -*- coding: utf-8 -*-
"""FPAC · الجزء الثاني · المجال C: التواصل (١٣-١٧٪ من الجزء الثاني)."""

SUB_AR = ('صياغة الرسالة المالية، وتكييف العرض لكل مستوى إداري، وإعلان الافتراضات والأدلة، '
          'وإعداد عرض فعّال وتعديله بحسب رد فعل الجمهور.')
SUB_EN = ('Framing the financial message, adapting the presentation to each management level, declaring assumptions and evidence, '
          'and building an effective presentation that adjusts to the audience’s reaction.')

TREE_AR = [
    {'t': 'الرسالة', 'kids': ['جملة واحدة تقول الخلاصة', 'القرار المطلوب', 'ما لا يُقال', 'الخبر السيئ في الأعلى']},
    {'t': 'الجمهور', 'kids': ['المجلس: أثر واستراتيجية', 'الإدارة: ملاحظة ومسؤول وتاريخ', 'التشغيل: إجراء محدد']},
    {'t': 'الأدلة', 'kids': ['الافتراضات معلنة', 'المصادر وتواريخها', 'البدائل ومقارنتها', 'حدود التحليل']},
    {'t': 'العرض', 'kids': ['شريحة واحدة لفكرة واحدة', 'الرسوم بدل الجداول الطويلة', 'الملحق للتفاصيل', 'التوقيت والطول']},
    {'t': 'التعديل', 'kids': ['قراءة رد الفعل', 'التحضير لسؤال التكلفة والبديل', 'تغيير الترتيب لا المحتوى']},
]

TREE_EN = [
    {'t': 'The message', 'kids': ['One sentence with the conclusion', 'The decision required', 'What not to say', 'Bad news at the top']},
    {'t': 'The audience', 'kids': ['Board: effect and strategy', 'Management: finding, owner and date', 'Operations: a specific action']},
    {'t': 'The evidence', 'kids': ['Assumptions declared', 'Sources and their dates', 'Alternatives compared', 'Limits of the analysis']},
    {'t': 'The presentation', 'kids': ['One idea per slide', 'Charts over long tables', 'Appendix for detail', 'Timing and length']},
    {'t': 'Adjusting', 'kids': ['Reading the reaction', 'Ready for the cost and the alternative question', 'Change the order, not the content']},
]

SECTIONS = [
    ('الرسالة أولًا', 'The message first', [
        {'type': 'p', 't': 'أغلب العروض المالية تفشل لا لأن الأرقام خاطئة بل لأن الرسالة غير موجودة. إن لم تستطع أن تقول خلاصتك في جملة واحدة قبل أن تفتح الملف، فأنت لم تُنهِ التحليل بعد.'},
        {'type': 'table', 'title': 'بنية الرسالة', 'head': ['العنصر', 'مثال'],
         'rows': [['الخلاصة', 'الهامش انخفض نقطتين بسبب خليط المنتجات لا بسبب السعر'],
                  ['الأثر', 'أثر سنوي ٤ ملايين إن استمر الاتجاه'],
                  ['القرار المطلوب', 'اعتماد إعادة ترتيب أولوية المنتجات الشهر القادم'],
                  ['الافتراض الحاسم', 'ثبات تكلفة المدخلات']]},
        {'type': 'h', 't': 'الخبر السيئ في الأعلى'},
        {'type': 'p', 't': 'وضع الخبر السيئ في الملحق أو الشريحة الأخيرة يُقرأ كتضليل. القاعدة: الخلاصة، ثم الأثر، ثم الخيارات، ثم التفاصيل. ومن يخفي خبرًا سيئًا يخسر الثقة في كل خبر جيد بعده.'},
        {'type': 'note', 't': 'في الامتحان: الغرض من العرض المالي دعم قرار، لا إظهار جهد التحليل.'},
    ], [
        {'type': 'p', 't': 'Most financial presentations fail not because the numbers are wrong but because the message is absent. If you cannot state your conclusion in one sentence before opening the file, the analysis is not finished.'},
        {'type': 'table', 'title': 'The structure of the message', 'head': ['Element', 'Example'],
         'rows': [['The conclusion', 'Margin fell two points because of product mix, not price'],
                  ['The effect', 'A 4 million annual effect if the trend continues'],
                  ['The decision required', 'Approve re-prioritising the product range next month'],
                  ['The decisive assumption', 'Input cost stays flat']]},
        {'type': 'h', 't': 'Bad news at the top'},
        {'type': 'p', 't': 'Putting bad news in an appendix or on the last slide reads as concealment. The rule: conclusion, effect, options, then detail. Whoever hides bad news loses trust in every good number that follows.'},
        {'type': 'note', 't': 'In the exam: a financial presentation exists to support a decision, not to display analytical effort.'},
    ]),

    ('تكييف العرض لكل مستوى', 'Adapting to each level', [
        {'type': 'p', 't': 'نفس التحليل يُعرض ثلاث مرات بشكل مختلف: للمجلس، وللإدارة التنفيذية، ولقائد التشغيل. المحتوى واحد والتغليف يختلف، لأن السؤال الذي ينتظر كل مستوى مختلف.'},
        {'type': 'table', 'title': 'المستوى وما يحتاجه', 'head': ['المستوى', 'يحتاج', 'لا يحتاج'],
         'rows': [['المجلس', 'الأثر على الاستراتيجية والشهية والقرار المطلوب', 'تفاصيل الصيغ'],
                  ['الإدارة التنفيذية', 'الملاحظة والأثر والمسؤول والتاريخ', 'شرح المنهجية'],
                  ['قائد التشغيل', 'إجراء محدد اليوم', 'سياق استراتيجي طويل'],
                  ['المراجع والرقابة', 'الأدلة والنطاق والافتراضات', 'رسوم تسويقية']]},
        {'type': 'h', 't': 'قاعدة الطول'},
        {'type': 'p', 't': 'الطول يُقاس بما يحتاجه القرار لا بحجم العمل. عرض من خمس شرائح يقول خلاصة صحيحة أفضل من ثلاثين شريحة تُغرق القارئ. والتفاصيل تُحفظ في ملحق يُسأل عنه لا يُقرأ كاملًا.'},
        {'type': 'note', 't': 'سؤال عملي: لو حُذفت كل الشرائح إلا واحدة، أي واحدة يجب أن تبقى؟ تلك هي رسالتك.'},
    ], [
        {'type': 'p', 't': 'The same analysis is presented three different ways: to the board, to executive management and to the operating leader. The content is one and the packaging differs, because each level is waiting with a different question.'},
        {'type': 'table', 'title': 'The level and what it needs', 'head': ['Level', 'Needs', 'Does not need'],
         'rows': [['Board', 'Effect on strategy and appetite, and the decision required', 'Formula detail'],
                  ['Executive management', 'The finding, its effect, an owner and a date', 'Methodology explanation'],
                  ['Operating leader', 'A specific action today', 'Long strategic context'],
                  ['Audit and control', 'Evidence, scope and assumptions', 'Marketing graphics']]},
        {'type': 'h', 't': 'The length rule'},
        {'type': 'p', 't': 'Length is measured by what the decision needs, not by the volume of work. A five-slide deck with the right conclusion beats thirty slides that drown the reader. Detail lives in an appendix that is asked for rather than read in full.'},
        {'type': 'note', 't': 'A practical question: if every slide but one were deleted, which one must stay? That is your message.'},
    ]),

    ('الافتراضات والأدلة والحدود', 'Assumptions, evidence and limits', [
        {'type': 'p', 't': 'العرض الذي لا يعلن افتراضاته يُطلب منه الدفاع عن أرقام لا يعرف أحد أساسها. وإعلان الافتراضات ليس ضعفًا بل قوة، لأنه يحدد بدقة ما يمكن مناقشته.'},
        {'type': 'ul', 'items': [
            'كل افتراض في سطر: القيمة، المصدر، التاريخ.',
            'كل رقم خارجي بمصدره؛ والرقم بلا تاريخ يصبح خطأً بعد سنة.',
            'البدائل تُعرض مع الأساسي؛ قرار بلا بديل ليس قرارًا.',
            'حدود التحليل تُذكر: ما لم يُغطَّ وما يحتاج بيانات إضافية.',
            'السيناريو الأسوأ يُعرض بشرطه أو احتماله لا كتخويف.']},
        {'type': 'h', 't': 'الرد على الاعتراض'},
        {'type': 'p', 't': 'الاعتراض المتوقع يُحضَّر مسبقًا: «ما مصدر هذا الرقم؟»، «ماذا لو لم يتحقق؟»، «كم يكلف البديل؟». الإجابة الجاهزة تُنهي النقاش، والارتجال يُفقد الثقة في التحليل كله.'},
        {'type': 'note', 't': 'قاعدة: لا تُدافع عن رقم لا تعرف مصدره؛ قل «سأتحقق وأعود» فهذا أقوى من تبرير ضعيف.'},
    ], [
        {'type': 'p', 't': 'A presentation that does not declare its assumptions is asked to defend numbers nobody knows the basis of. Declaring assumptions is strength rather than weakness, because it defines exactly what can be discussed.'},
        {'type': 'ul', 'items': [
            'Every assumption on one line: value, source, date.',
            'Every external figure with its source; an undated figure becomes an error within a year.',
            'Alternatives are shown with the base case; a decision without an alternative is not a decision.',
            'The limits of the analysis are stated: what was not covered and what needs more data.',
            'A worst case is shown with its condition or probability, not as a scare.']},
        {'type': 'h', 't': 'Answering the objection'},
        {'type': 'p', 't': 'The expected objection is prepared in advance: “what is the source of this number?”, “what if it does not hold?”, “what does the alternative cost?”. A ready answer ends the discussion, and improvising costs trust in the whole analysis.'},
        {'type': 'note', 't': 'Rule: never defend a number whose source you do not know; say you will check and come back, which is stronger than a weak justification.'},
    ]),

    ('العرض الذي يعمل', 'A presentation that works', [
        {'type': 'p', 't': 'العرض الفعّال ليس الأجمل، بل الأسرع في إيصال القرار. الشريحة الجيدة تحمل فكرة واحدة وعنوانًا يقولها، لا عنوانًا عامًا مثل «تحليل الأداء».'},
        {'type': 'table', 'title': 'قواعد الشريحة', 'head': ['القاعدة', 'السبب'],
         'rows': [['عنوان يقول الفكرة', 'القارئ يفهم قبل أن يقرأ التفاصيل'],
                  ['رسم بدل جدول طويل', 'الاتجاه يُرى أسرع مما يُقرأ'],
                  ['أرقام قليلة بارزة', 'التركيز على ما يغيّر القرار'],
                  ['مصدر أسفل الرسم', 'المصداقية تُبنى بالتفاصيل الصغيرة'],
                  ['ملحق للتفاصيل', 'من يريد العمق يجده، ومن لا يريد لا يُغرق']]},
        {'type': 'h', 't': 'التعديل بحسب رد الفعل'},
        {'type': 'p', 't': 'الجمهور قد يسأل سؤالًا يكشف أن ترتيبك غير مناسب. التعديل المطلوب هو الترتيب لا المحتوى: قدّم الأثر قبل المنهجية أو العكس، لكن لا تغيّر رقمًا لأن السؤال أحرجك. ومن يغيّر أرقامه في الاجتماع يفقد التحليل كله.'},
        {'type': 'note', 't': 'قاعدة: عدّل التسلسل، لا الحقائق. وإن طُلب رقم جديد فقل متى ستحضره.'},
    ], [
        {'type': 'p', 't': 'An effective presentation is not the prettiest but the fastest at delivering the decision. A good slide carries one idea and a title that states it, not a generic title such as “performance analysis”.'},
        {'type': 'table', 'title': 'Slide rules', 'head': ['Rule', 'Why'],
         'rows': [['A title that states the idea', 'The reader understands before reading the detail'],
                  ['A chart rather than a long table', 'Direction is seen faster than it is read'],
                  ['Few figures, made prominent', 'Focus on what changes the decision'],
                  ['The source under the chart', 'Credibility is built on small details'],
                  ['Detail in the appendix', 'Whoever wants depth finds it, and nobody is drowned']]},
        {'type': 'h', 't': 'Adjusting to the reaction'},
        {'type': 'p', 't': 'The audience may ask a question that shows your order is wrong. What changes is the order, not the content: present the effect before the methodology or the reverse, but never change a number because a question was uncomfortable. Whoever changes numbers in the meeting loses the whole analysis.'},
        {'type': 'note', 't': 'Rule: change the sequence, not the facts. If a new number is requested, say when you will bring it.'},
    ]),

    ('حالات عملية بعين المحلل', 'Practice cases through the analyst’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: عرض من ٣٠ شريحة بلا خلاصة'},
        {'type': 'p', 't': 'الوضع: عرض شهري طويل، واللجنة تسأل في النهاية «إذن ما المطلوب؟». تفكير المحلل: العرض لا يحمل قرارًا. يعيد بناءه: شريحة أولى بالخلاصة والأثر والقرار المطلوب، ثم البدائل، ثم ملحق. النتيجة: اجتماع أقصر وقرار واضح.'},
        {'type': 'h', 't': 'الحالة الثانية: اعتراض على مصدر رقم'},
        {'type': 'p', 't': 'الوضع: أثناء العرض سُئل عن مصدر رقم نمو السوق، ولم يعرفه. تفكير المحلل: الاعتراف ثم التحقق أفضل من التبرير. يعود في اليوم التالي بالمصدر وتاريخه، ويثبت الرقم أو يصححه. النتيجة: ثقة أعلى من التبرير السريع.'},
        {'type': 'h', 't': 'الحالة الثالثة: طلب تغيير رقم في الاجتماع'},
        {'type': 'p', 't': 'الوضع: مدير يطلب تخفيف رقم سلبي في العرض «حتى لا يُفهم خطأ». تفكير المحلل: التخفيف يُفهم لاحقًا كتضليل. يعرض الرقم كما هو مع تفسير واضح وأثر وسياق، ويقترح صياغة دقيقة لا تُخفي. النتيجة: حُفظت المصداقية والرقم في مكانه.'},
        {'type': 'note', 't': 'القاسم المشترك: العرض يخدم قرارًا، والمصدر جزء من الرسالة، والتعديل يكون في الترتيب والصياغة لا في الحقائق.'},
    ], [
        {'type': 'h', 't': 'Case one: a 30-slide deck with no conclusion'},
        {'type': 'p', 't': 'Situation: a long monthly deck, and at the end the committee asks “so what is required?”. The analyst’s reasoning: the deck carries no decision. Rebuild it: a first slide with the conclusion, the effect and the decision required, then the alternatives, then an appendix. The result: a shorter meeting and a clear decision.'},
        {'type': 'h', 't': 'Case two: a challenge on the source of a number'},
        {'type': 'p', 't': 'Situation: during the presentation the analyst is asked for the source of a market growth figure and does not know it. The analyst’s reasoning: admitting it and checking beats justifying it. They return the next day with the source and its date, and either confirm or correct the figure. The result: more trust than a quick justification would have earned.'},
        {'type': 'h', 't': 'Case three: a request to soften a number in the meeting'},
        {'type': 'p', 't': 'Situation: a manager asks to soften a negative figure “so it is not misunderstood”. The analyst’s reasoning: softening will later read as concealment. Present the figure with a clear explanation, effect and context, and offer precise wording that hides nothing. The result: credibility kept and the number where it belongs.'},
        {'type': 'note', 't': 'What they share: the presentation serves a decision, the source is part of the message, and change belongs to order and wording rather than facts.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات المجال C (الجزء الثاني)', 'head': ['المصطلح', 'المعنى'],
         'rows': [['الخلاصة أولًا', 'تقديم النتيجة قبل التفاصيل'],
                  ['القرار المطلوب', 'ما يُطلب من الجمهور اعتماده أو اختياره'],
                  ['الافتراض المعلن', 'افتراض مكتوب بمصدره وتاريخه'],
                  ['حدود التحليل', 'ما لم يُغطَّ وما يحتاج بيانات إضافية'],
                  ['الملحق', 'تفاصيل تُحفظ لمن يطلبها'],
                  ['التعديل في الترتيب', 'تغيير التسلسل بحسب رد الفعل دون تغيير الحقائق']]},
    ], [
        {'type': 'table', 'title': 'Part II Domain C terms', 'head': ['Term', 'Meaning'],
         'rows': [['Conclusion first', 'Delivering the result before the detail'],
                  ['Decision required', 'What the audience is asked to approve or choose'],
                  ['Declared assumption', 'An assumption written with its source and date'],
                  ['Limits of the analysis', 'What was not covered and what needs more data'],
                  ['Appendix', 'Detail kept for whoever asks'],
                  ['Reordering', 'Changing the sequence to the reaction without changing the facts']]},
    ]),
]

SUMMARY_AR = [
    'الرسالة تُكتب قبل الملف: خلاصة، أثر، قرار مطلوب، افتراض حاسم.',
    'الخبر السيئ في الأعلى؛ إخفاؤه في الملحق يُقرأ تضليلًا ويهدم الثقة.',
    'نفس التحليل بثلاثة تغليفات: المجلس أثر واستراتيجية، الإدارة ملاحظة ومسؤول، التشغيل إجراء.',
    'الافتراضات والمصادر والتواريخ وحدود التحليل جزء من الرسالة لا ملحق لها.',
    'الشريحة تحمل فكرة واحدة وعنوانًا يقولها، والرسم يُظهر الاتجاه أسرع من الجدول.',
    'التعديل بحسب رد الفعل في الترتيب والصياغة، لا في الحقائق ولا في الأرقام.',
]
SUMMARY_EN = [
    'Write the message before the file: conclusion, effect, decision required, decisive assumption.',
    'Bad news at the top; hiding it in the appendix reads as concealment and destroys trust.',
    'One analysis in three packagings: board gets effect and strategy, management gets finding and owner, operations get an action.',
    'Assumptions, sources, dates and the limits of the analysis are part of the message, not an appendix to it.',
    'A slide carries one idea and a title that states it, and a chart shows direction faster than a table.',
    'Adjust to the reaction in order and wording, never in facts or numbers.',
]

MCQS = [
    {'ar': {'q': 'أفضل بداية لعرض مالي:',
            'opts': ['منهجية التحليل', 'الخلاصة والأثر والقرار المطلوب',
                     'قائمة المصادر', 'تاريخ الإعداد'],
            'a': 1, 'w': 'الجمهور يحتاج النتيجة أولًا ثم التفاصيل؛ البدء بالمنهجية يؤجل ما جاء من أجله.'},
     'en': {'q': 'The best opening for a financial presentation:',
            'opts': ['The methodology', 'The conclusion, the effect and the decision required',
                     'The source list', 'The preparation date'],
            'a': 1, 'w': 'The audience needs the result first and the detail after; opening with methodology defers what they came for.'}},

    {'ar': {'q': 'وضع الخبر السيئ في الملحق:',
            'opts': ['مقبول لتخفيف القلق', 'يُقرأ تضليلًا ويهدم الثقة',
                     'مطلوب في العروض الرسمية', 'يحسّن وضوح العرض'],
            'a': 1, 'w': 'الإخفاء يُكتشف لاحقًا ويجعل كل رقم في العرض موضع شك؛ الخبر السيئ يُعرض في الأعلى مع الأثر والخيارات.'},
     'en': {'q': 'Putting bad news in the appendix:',
            'opts': ['Is acceptable to reduce anxiety', 'Reads as concealment and destroys trust',
                     'Is required in formal decks', 'Improves clarity'],
            'a': 1, 'w': 'Concealment is discovered later and makes every number in the deck suspect; bad news belongs at the top with effect and options.'}},

    {'ar': {'q': 'المجلس يحتاج أساسًا:',
            'opts': ['تفاصيل الصيغ', 'الأثر على الاستراتيجية والشهية والقرار المطلوب',
                     'شرح المنهجية', 'بيانات التشغيل اليومية'],
            'a': 1, 'w': 'مستوى المجلس استراتيجي: الأثر والقرار. التفاصيل التشغيلية والمنهجية تُحفظ للإدارة والملحق.'},
     'en': {'q': 'The board mainly needs:',
            'opts': ['Formula detail', 'The effect on strategy and appetite, and the decision required',
                     'A methodology explanation', 'Daily operating data'],
            'a': 1, 'w': 'The board level is strategic: effect and decision. Operating detail and methodology belong to management and the appendix.'}},

    {'ar': {'q': 'سُئلت في الاجتماع عن مصدر رقم ولا تعرفه. الأنسب:',
            'opts': ['تقديم تبرير عام', 'الاعتراف والتحقق ثم العودة بالمصدر',
                     'تغيير الموضوع', 'حذف الرقم'],
            'a': 1, 'w': 'الاعتراف والتحقق يحفظان المصداقية؛ التبرير العام أو المراوغة يهدمها عند التحقق.'},
     'en': {'q': 'You are asked in the meeting for the source of a number and do not know it. Best response:',
            'opts': ['Offer a general justification', 'Admit it, verify, and come back with the source',
                     'Change the subject', 'Delete the number'],
            'a': 1, 'w': 'Admitting and verifying preserve credibility; a vague justification or evasion destroys it once checked.'}},

    {'ar': {'q': 'طُلب منك «تخفيف» رقم سلبي في العرض. الأنسب:',
            'opts': ['تخفيفه للحفاظ على العلاقة', 'عرضه كما هو مع تفسير وأثر وصياغة دقيقة لا تُخفي',
                     'حذفه من العرض', 'تأجيل العرض'],
            'a': 1, 'w': 'التخفيف يُفهم لاحقًا كتضليل. الصياغة الدقيقة تحفظ الوضوح والمصداقية معًا.'},
     'en': {'q': 'You are asked to “soften” a negative number in the deck. Best response:',
            'opts': ['Soften it to protect the relationship', 'Present it as it is with explanation, effect and precise wording that hides nothing',
                     'Remove it from the deck', 'Postpone the presentation'],
            'a': 1, 'w': 'Softening reads later as concealment. Precise wording preserves both clarity and credibility.'}},

    {'ar': {'q': 'شريحة جيدة تحمل:',
            'opts': ['كل التفاصيل المتاحة', 'فكرة واحدة وعنوانًا يقولها',
                     'جدولًا طويلًا', 'أكبر عدد من الأرقام'],
            'a': 1, 'w': 'الفكرة الواحدة بعنوان صريح تجعل القارئ يفهم قبل التفاصيل؛ الباقي في الملحق.'},
     'en': {'q': 'A good slide carries:',
            'opts': ['Every available detail', 'One idea and a title that states it',
                     'A long table', 'The largest number of figures'],
            'a': 1, 'w': 'One idea with an explicit title lets the reader understand before the detail; the rest goes to the appendix.'}},

    {'ar': {'q': 'حدود التحليل تُذكر لأنها:',
            'opts': ['تُضعف العرض', 'تحدد ما يمكن الحكم عليه وتزيد المصداقية',
                     'اختيارية', 'تُذكر في الملحق فقط'],
            'a': 1, 'w': 'ذكر الحدود يجعل الحكم في نطاقه ويمنع تعميمًا خاطئًا؛ إخفاؤها يجعل العرض عرضة للانهيار عند أول سؤال.'},
     'en': {'q': 'The limits of the analysis are stated because they:',
            'opts': ['Weaken the presentation', 'Define what can be concluded and increase credibility',
                     'Are optional', 'Belong only in the appendix'],
            'a': 1, 'w': 'Stating limits keeps the conclusion within scope and prevents wrong generalisation; hiding them leaves the deck fragile at the first question.'}},

    {'ar': {'q': 'أفضل اختبار لطول العرض:',
            'opts': ['عدد الشرائح', 'ما يحتاجه القرار لا حجم العمل',
                     'زمن الإعداد', 'طلب الجمهور'],
            'a': 1, 'w': 'الطول يُقاس بحاجة القرار؛ عرض قصير يقول خلاصة صحيحة أفضل من عرض طويل يُغرق القارئ.'},
     'en': {'q': 'The best test of presentation length:',
            'opts': ['The number of slides', 'What the decision needs, not the volume of work',
                     'The preparation time', 'The audience’s request'],
            'a': 1, 'w': 'Length is measured by the decision’s need; a short deck with the right conclusion beats a long one that drowns the reader.'}},

    {'ar': {'q': 'عند اعتراض يوضح أن ترتيبك غير مناسب، التعديل يكون في:',
            'opts': ['الأرقام', 'الترتيب والتغليف فقط',
                     'الاستنتاج', 'المصادر'],
            'a': 1, 'w': 'تغيير الترتيب مشروع؛ تغيير الأرقام أو الاستنتاج تحت الضغط يُفقد التحليل كله قيمته.'},
     'en': {'q': 'When an objection shows your order is unsuitable, the change belongs to:',
            'opts': ['The numbers', 'The order and packaging only',
                     'The conclusion', 'The sources'],
            'a': 1, 'w': 'Reordering is legitimate; changing numbers or the conclusion under pressure strips the analysis of its value.'}},

    {'ar': {'q': 'قرار مطلوب غير مذكور في العرض يعني:',
            'opts': ['عرضًا محايدًا', 'أن العرض لا يخدم قرارًا وأن غرضه غير واضح',
                     'عرضًا أكاديميًا', 'عرضًا أفضل'],
            'a': 1, 'w': 'العرض المالي غرضه دعم قرار؛ غياب القرار المطلوب يعني أن الجمهور لا يعرف ماذا يفعل بالمعلومة.'},
     'en': {'q': 'A presentation with no stated decision required means:',
            'opts': ['A neutral presentation', 'It serves no decision and its purpose is unclear',
                     'An academic presentation', 'A better presentation'],
            'a': 1, 'w': 'A financial presentation exists to support a decision; without it stated, the audience does not know what to do with the information.'}},
]
