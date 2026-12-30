# -*- coding: utf-8 -*-
"""أسئلة إضافية للجزء الأول · المجالان B وC."""

EXTRA = {
    2: [
        {'ar': {'q': 'أي مما يلي يخص اختبار قبول المستخدم؟', 'opts': ['يثبت أن النظام يخدم عمل المستخدم', 'يثبت خلو النظام من العيوب البرمجية', 'يقيس الأداء', 'يحدد السعر'], 'a': 0, 'w': 'القبول يثبت أن المستخدم يستطيع أداء عمله بالرقم الصحيح؛ العيوب البرمجية والأداء اختبارات أخرى.'},
         'en': {'q': 'What does user acceptance testing establish?', 'opts': ['That the system serves the user’s work', 'That the system has no software defects', 'That it performs fast', 'That it sets the price'], 'a': 0, 'w': 'Acceptance establishes that the user can do their job on the right number; defect and performance tests are separate.'}},

        {'ar': {'q': 'أي مما يلي يخص «مستوى التفصيل»؟', 'opts': ['المستوى الذي تُجمع عليه الصفوف', 'عدد الأعمدة', 'حجم الملف', 'عدد المستخدمين'], 'a': 0, 'w': 'مستوى التفصيل يحدد ما يمكن جمعه، وهو سبب أشهر خطأ في التقارير عند تجاهله.'},
         'en': {'q': 'What is the level of detail?', 'opts': ['The level at which rows are aggregated', 'The number of columns', 'The file size', 'The number of users'], 'a': 0, 'w': 'The level of detail defines what can be aggregated, and ignoring it is the most common reporting error.'}},

        {'ar': {'q': 'أي مما يلي يمنع تكرار السجلات؟', 'opts': ['المفتاح الأساسي', 'النسخ الاحتياطي', 'التنسيق الشرطي', 'الرسوم'], 'a': 0, 'w': 'المفتاح الأساسي يحدد كل سجل ويمنع التكرار، وهو أساس سلامة البنية.'},
         'en': {'q': 'What prevents duplicate records?', 'opts': ['The primary key', 'Backup', 'Conditional formatting', 'Charts'], 'a': 0, 'w': 'The primary key identifies each record and prevents duplication, the basis of structural integrity.'}},

        {'ar': {'q': 'أي مما يلي دليل على غياب ضبط الإصدارات؟', 'opts': ['ملفات بأسماء «نسخة أخيرة»', 'سجل تغيير', 'تسمية موحدة', 'قفل النسخة المعتمدة'], 'a': 0, 'w': '«النسخة الأخيرة» تعني عدم وجود نسخة معتمدة ولا سجل يمكن الاعتماد عليه.'},
         'en': {'q': 'Which shows version control is absent?', 'opts': ['Files named “final version”', 'A change log', 'Consistent naming', 'The approved version locked'], 'a': 0, 'w': '“Final version” means there is no approved version and no reliable record.'}},

        {'ar': {'q': 'التشغيل المتوازي يفيد في:', 'opts': ['التحقق من الأرقام قبل الاعتماد', 'تقليل الترخيص', 'إلغاء الاختبار', 'تسريع الإقفال'], 'a': 0, 'w': 'التوازي يقارن النظامين في نفس الوقت، فيكشف خطأ التحميل والتصنيف قبل الاعتماد.'},
         'en': {'q': 'Parallel running helps by:', 'opts': ['Verifying numbers before relying on them', 'Cutting licence cost', 'Replacing testing', 'Speeding the close'], 'a': 0, 'w': 'Parallel running compares both systems at once, catching loading and classification errors before reliance.'}},

        {'ar': {'q': 'أي مما يلي يصف «مصدرًا واحدًا للحقيقة»؟', 'opts': ['تعريف معتمد للرقم يُستخدم في كل التقارير', 'تقرير واحد', 'قاعدة بيانات واحدة', 'محلل واحد'], 'a': 0, 'w': 'المصدر الواحد تعريف معتمد لا عدد؛ وبدونه تختلف الأرقام بين التقارير.'},
         'en': {'q': 'What is a single source of truth?', 'opts': ['An approved definition of the figure used in every report', 'One report', 'One database', 'One analyst'], 'a': 0, 'w': 'It is an approved definition rather than a count; without it numbers differ across reports.'}},

        {'ar': {'q': 'أي مما يلي يزيد خطر الخطأ الصامت؟', 'opts': ['الأتمتة بلا فحوص مطابقة', 'المراجعة اليدوية', 'فحص الاتساق', 'التشغيل المتوازي'], 'a': 0, 'w': 'الأتمتة تنقل الخطأ نفسه بسرعة وثقة، فتحتاج فحوص مطابقة مع كل تحديث.'},
         'en': {'q': 'What raises the risk of a silent error?', 'opts': ['Automation without reconciliation checks', 'Manual review', 'Consistency checks', 'Parallel running'], 'a': 0, 'w': 'Automation carries the same error fast and confidently, so it needs reconciliation checks with every refresh.'}},

        {'ar': {'q': 'أي مما يلي يخص «التحقق من صحة البيانات»؟', 'opts': ['قواعد تمنع إدخال قيمة خارج النطاق', 'تغيير شكل التقرير', 'إضافة رسوم', 'ضغط الملف'], 'a': 0, 'w': 'التحقق يمنع إدخال قيمة غير منطقية أو ناقصة عند المصدر، وهو أرخص من التصحيح لاحقًا.'},
         'en': {'q': 'What is data validation?', 'opts': ['Rules preventing values outside the valid range', 'Changing the report layout', 'Adding charts', 'Compressing the file'], 'a': 0, 'w': 'Validation blocks illogical or missing values at the source, cheaper than correcting them later.'}},

        {'ar': {'q': 'أي مما يلي يصف البُعد والقياس؟', 'opts': ['البُعد يوصف والقياس يُجمع', 'البُعد يُجمع والقياس يوصف', 'كلاهما يُجمع', 'كلاهما يوصف'], 'a': 0, 'w': 'البُعد صفة (عميل، شهر) والقياس رقم قابل للجمع (مبلغ، كمية).'},
         'en': {'q': 'How do dimension and measure differ?', 'opts': ['A dimension describes and a measure aggregates', 'A dimension aggregates and a measure describes', 'Both aggregate', 'Both describe'], 'a': 0, 'w': 'A dimension is an attribute (customer, month) and a measure is an aggregatable number (amount, quantity).'}},

        {'ar': {'q': 'أي مما يلي يخص اختبار التقرير قبل نشره؟', 'opts': ['مطابقة الإجمالي مع المصدر', 'حذف المصادر', 'زيادة الأعمدة', 'تغيير الأسماء'], 'a': 0, 'w': 'المطابقة مع المصدر أول اختبار، وتليها الاكتمال والمنطق والصلاحيات.'},
         'en': {'q': 'What is the first test before publishing a report?', 'opts': ['Reconciling the total with the source', 'Deleting sources', 'Adding columns', 'Renaming'], 'a': 0, 'w': 'Reconciliation with the source comes first, followed by completeness, logic and access.'}},

        {'ar': {'q': 'أي مما يلي يزيد أثر خطأ تحميل البيانات التاريخية؟', 'opts': ['بناء التوقع على تاريخ غير مطابق', 'التشغيل المتوازي', 'المطابقة بندًا بندًا', 'اختبار الحالات الشاذة'], 'a': 0, 'w': 'التاريخ الخاطئ يجعل كل مقارنة لاحقة مضللة، ولذلك يُختبر قبل القبول.'},
         'en': {'q': 'What amplifies the effect of a historical data loading error?', 'opts': ['Building the forecast on unmatched history', 'Parallel running', 'Line-by-line reconciliation', 'Testing exception cases'], 'a': 0, 'w': 'Wrong history makes every later comparison misleading, which is why it is tested before acceptance.'}},

        {'ar': {'q': 'أي مما يلي يخص دور FP&A في مشروع نظام جديد؟', 'opts': ['اختبار المخرجات التي تحتاجها الإدارة', 'إدارة المشروع', 'اختيار المورد', 'تحديد ميزانية التقنية'], 'a': 0, 'w': 'دور المحلل اختبار المخرجات والبيانات التي يحتاجها، لا إدارة المشروع أو اختيار المورد.'},
         'en': {'q': 'What is FP&A’s role in a new system project?', 'opts': ['Testing the outputs management needs', 'Managing the project', 'Choosing the vendor', 'Setting the technology budget'], 'a': 0, 'w': 'The analyst tests the outputs and data they need, not the project or the vendor choice.'}},

        {'ar': {'q': 'أي مما يلي يصف «سجل التغيير»؟', 'opts': ['توثيق ما تغيّر ومن طلبه ولماذا', 'قائمة بأسماء المستخدمين', 'جدول الصلاحيات', 'قائمة النسخ الاحتياطية'], 'a': 0, 'w': 'سجل التغيير يوثّق التغيير وطلبه وسببه، وهو ما يجعل النموذج قابلًا للتفسير بعد أشهر.'},
         'en': {'q': 'What is a change log?', 'opts': ['A record of what changed, who asked and why', 'A user list', 'An access table', 'A backup list'], 'a': 0, 'w': 'The change log documents the change, its request and reason, making the model explainable months later.'}},

        {'ar': {'q': 'أي مما يلي يقلل خطر الاعتماد على ملف واحد يعمل عليه ثلاثة؟', 'opts': ['نسخة إنتاج واحدة معتمدة وقفلها', 'الاعتماد على الذاكرة', 'إرسال الملف بالبريد', 'تسمية الملف بالتاريخ فقط'], 'a': 0, 'w': 'النسخة الواحدة المعتمدة والمقفلة تمنع تضارب التغييرات وفقدانها.'},
         'en': {'q': 'What reduces the risk of one file edited by three people?', 'opts': ['A single approved production version, locked', 'Relying on memory', 'Emailing the file', 'Naming the file by date only'], 'a': 0, 'w': 'One approved and locked version prevents conflicting and lost changes.'}},
    ],
    3: [
        {'ar': {'q': 'الشريك المالي يشارك أساسًا في:', 'opts': ['القرار قبل أن يصبح رقمًا', 'إقفال الحسابات', 'تدقيق القوائم', 'إعداد الضريبة'], 'a': 0, 'w': 'الشراكة تعني الحضور في القرار قبل الرقم، لا العمل المحاسبي بعده.'},
         'en': {'q': 'A finance partner mainly takes part in:', 'opts': ['The decision before it becomes a number', 'Closing the books', 'Auditing statements', 'Preparing tax'], 'a': 0, 'w': 'Partnership means being in the decision before the number, not the accounting work after it.'}},

        {'ar': {'q': 'أهم سؤال قبل أي تحليل:', 'opts': ['أي قرار ينتظره؟', 'كم صفحة يحتاج؟', 'من سيراجعه؟', 'متى يُطبع؟'], 'a': 0, 'w': 'التحليل يخدم قرارًا؛ تحديد القرار يحدد العمق والشكل والتوقيت.'},
         'en': {'q': 'The first question before any analysis:', 'opts': ['Which decision waits for it?', 'How many pages does it need?', 'Who reviews it?', 'When is it printed?'], 'a': 0, 'w': 'Analysis serves a decision; defining it sets the depth, form and timing.'}},

        {'ar': {'q': 'أي مما يلي يبني الثقة مع قائد التشغيل؟', 'opts': ['الوفاء بالوعد والشفافية في الخطأ', 'إخفاء الخبر السيئ', 'تأخير التقرير', 'تجميل الأرقام'], 'a': 0, 'w': 'الثقة تُبنى بالوعد الموفى والشفافية والحياد، وتُهدم بالإخفاء والتأخير والتجميل.'},
         'en': {'q': 'What builds trust with an operating leader?', 'opts': ['Keeping the promise and transparency about error', 'Hiding bad news', 'Delaying the report', 'Dressing up numbers'], 'a': 0, 'w': 'Trust is built by a kept promise, transparency and neutrality, and destroyed by concealment, delay and polish.'}},

        {'ar': {'q': 'ترجمة رقم إلى قرار تعني صياغته بـ:', 'opts': ['تكلفة الفعل وأثره', 'نسبة مئوية فقط', 'رقم مطلق', 'مقارنة تاريخية'], 'a': 0, 'w': 'الصياغة التشغيلية تربط الرقم بفعل وقرار، والنسبة وحدها تُنتج سؤالًا.'},
         'en': {'q': 'Translating a number into a decision means phrasing it as:', 'opts': ['The cost of an action and its effect', 'A percentage alone', 'An absolute figure', 'A historic comparison'], 'a': 0, 'w': 'Operating phrasing ties the number to an action and decision, while a bare percentage raises a question.'}},

        {'ar': {'q': 'أي مما يلي يحدد «الافتراض الحاسم»؟', 'opts': ['الافتراض الذي يقلب القرار', 'أكبر رقم', 'أول افتراض', 'الافتراض المعتمد'], 'a': 0, 'w': 'الحاسم هو الذي يغيّر القرار، ولهذا يُعلن ويُراقب أولًا.'},
         'en': {'q': 'What defines the decisive assumption?', 'opts': ['The one that flips the decision', 'The largest number', 'The first assumption', 'The approved assumption'], 'a': 0, 'w': 'The decisive one changes the decision, so it is declared and watched first.'}},

        {'ar': {'q': 'أي مما يلي يخدم إدارة التوقعات؟', 'opts': ['إعلان نطاق وافتراضات وإبلاغ مبكر', 'الوعد برقم واحد مؤكد', 'تأجيل الأخبار السيئة', 'تغيير الأرقام في الاجتماع'], 'a': 0, 'w': 'النطاق والافتراضات والإبلاغ المبكر تقلل المفاجآت وتحفظ المصداقية.'},
         'en': {'q': 'What serves expectation management?', 'opts': ['Stating a range, assumptions and early warning', 'Promising one confident number', 'Deferring bad news', 'Changing numbers in the meeting'], 'a': 0, 'w': 'A range, assumptions and early warning reduce surprises and preserve credibility.'}},

        {'ar': {'q': 'حين يطلب قائد التشغيل رفع التوقع لتحسين الصورة، الأنسب:', 'opts': ['بيان الأثر وتقديم بديل بشروط معلنة', 'الموافقة', 'الرفض المطلق', 'التعديل بلا إبلاغ'], 'a': 0, 'w': 'بيان الأثر ثم بديل مشروع يحفظ المصداقية ويخدم الطلب دون تشويه الرقم.'},
         'en': {'q': 'When an operating leader asks to raise the forecast to improve the picture, best response:', 'opts': ['Show the effect and offer an alternative with declared conditions', 'Agree', 'Refuse outright', 'Adjust without telling anyone'], 'a': 0, 'w': 'Showing the effect then offering a legitimate alternative keeps credibility and serves the request without distorting the number.'}},

        {'ar': {'q': 'أي مما يلي يضعف الشراكة؟', 'opts': ['المفاجآت المتأخرة', 'الحضور قبل الأزمة', 'الشفافية', 'الحياد'], 'a': 0, 'w': 'المفاجأة المتأخرة تُفقد الثقة؛ الإبلاغ المبكر هو ما يجعل الشريك موثوقًا.'},
         'en': {'q': 'What weakens the partnership?', 'opts': ['Late surprises', 'Being present before a crisis', 'Transparency', 'Neutrality'], 'a': 0, 'w': 'A late surprise destroys trust; early warning is what makes a partner reliable.'}},

        {'ar': {'q': 'أي مما يلي يخص العلاقة بين الدعم المالي والرقابة؟', 'opts': ['من يبني الموازنة لا يحكم عليها وحده', 'لا علاقة بينهما', 'الرقابة تمنع الدعم', 'الدعم يلغي الرقابة'], 'a': 0, 'w': 'الفصل أو الإفصاح يحمي قيمة الحكم؛ من يبني ثم يقيس يحكم على عمله.'},
         'en': {'q': 'What is the relationship between finance support and control?', 'opts': ['Whoever builds the budget does not judge it alone', 'They are unrelated', 'Control blocks support', 'Support removes control'], 'a': 0, 'w': 'Separation or disclosure protects the value of the judgement; building then measuring means judging your own work.'}},

        {'ar': {'q': 'أي مما يلي يصف «محرك الإيراد»؟', 'opts': ['عدد العملاء ومتوسط الفاتورة', 'رقم الإيراد', 'نسبة النمو', 'هامش الربح'], 'a': 0, 'w': 'المحرك متغير تشغيلي يتحرك فيتحرك معه الإيراد؛ الرقم والنسبة والهامش نتائج.'},
         'en': {'q': 'What is a revenue driver?', 'opts': ['Customer count and average invoice', 'The revenue figure', 'The growth rate', 'The profit margin'], 'a': 0, 'w': 'A driver is an operating variable whose movement moves revenue; the figure, rate and margin are outcomes.'}},

        {'ar': {'q': 'فهم دورة التشغيل يفيد في:', 'opts': ['توقع الانحراف قبل ظهوره في القوائم', 'تقليل الضريبة', 'تحديد الرواتب', 'إقفال الحسابات'], 'a': 0, 'w': 'الطلبات والمخزون والتحصيل تسبق الأثر المالي، فمن يعرف الدورة يتوقع قبل غيره.'},
         'en': {'q': 'Understanding the operating cycle helps by:', 'opts': ['Forecasting variance before it reaches the statements', 'Reducing tax', 'Setting salaries', 'Closing the books'], 'a': 0, 'w': 'Orders, stock and collection precede the financial effect, so knowing the cycle lets you forecast earlier.'}},

        {'ar': {'q': 'أي مما يلي يزيد خطر تعارض الأدوار؟', 'opts': ['اعتماد المحلل قرارًا ثم قياس نتيجته', 'تقديم توصية', 'تقديم تحليل بديلين', 'إفصاح عن المشاركة'], 'a': 0, 'w': 'الاعتماد ثم القياس يجعل المحلل يحكم على قراره؛ التوصية والتحليل والإفصاح مشروعة.'},
         'en': {'q': 'What raises role-conflict risk?', 'opts': ['The analyst approving a decision then measuring it', 'Making a recommendation', 'Analysing two alternatives', 'Disclosing involvement'], 'a': 0, 'w': 'Approving then measuring makes the analyst judge their own decision; recommending, analysing and disclosing are legitimate.'}},

        {'ar': {'q': 'أي مما يلي يصف عرض النطاق بدل الرقم الواحد؟', 'opts': ['أدنى وأعلى متوقع بافتراضات معلنة', 'رقم متوسط فقط', 'رقم العام الماضي', 'رقم الموازنة'], 'a': 0, 'w': 'النطاق يعكس عدم اليقين بصدق ويمنع الالتزام برقم لا يمكن الدفاع عنه.'},
         'en': {'q': 'What is presenting a range rather than one number?', 'opts': ['A low and high expectation with declared assumptions', 'An average only', 'Last year’s number', 'The budget number'], 'a': 0, 'w': 'A range reflects uncertainty honestly and avoids committing to a number that cannot be defended.'}},

        {'ar': {'q': 'أي مما يلي يزيد فاعلية الشريك المالي؟', 'opts': ['فهم نموذج العمل ولغة التشغيل', 'الاكتفاء بالمحاسبة', 'العمل منفردًا', 'تجنب الاجتماعات'], 'a': 0, 'w': 'الفهم المشترك للنموذج واللغة هو ما يجعل التحليل مقبولًا وقابلًا للتنفيذ.'},
         'en': {'q': 'What increases a finance partner’s effectiveness?', 'opts': ['Understanding the business model and operations language', 'Staying within accounting', 'Working alone', 'Avoiding meetings'], 'a': 0, 'w': 'Shared understanding of the model and the language is what makes analysis accepted and actionable.'}},

        {'ar': {'q': 'أي مما يلي يصف «الخلاف الصحي» على الافتراضات؟', 'opts': ['جدل حول أثر الافتراض بالأرقام', 'جدل حول الأشخاص', 'تجنب النقاش', 'تغيير الرقم تحت الضغط'], 'a': 0, 'w': 'تحويل الجدل إلى أثر الافتراض بالأرقام يحسمه سريعًا؛ الشخصنة وتغيير الرقم يفسدان التحليل.'},
         'en': {'q': 'What is healthy disagreement over assumptions?', 'opts': ['Debate over the assumption’s effect, in numbers', 'Debate about people', 'Avoiding discussion', 'Changing the number under pressure'], 'a': 0, 'w': 'Turning the argument into the assumption’s effect in numbers resolves it quickly; personalising or changing the number corrupts the analysis.'}},

        {'ar': {'q': 'أي مما يلي يقلل قيمة التحليل أمام قائد التشغيل؟', 'opts': ['تقديمه بلغة المحاسبة فقط', 'تقديمه بلغة التكلفة والوحدة', 'ربطه بقرار', 'عرض البدائل'], 'a': 0, 'w': 'لغة المحاسبة تُبعد القرار؛ الترجمة إلى تكلفة الفعل والوحدة هي ما يجعله قابلًا للاستخدام.'},
         'en': {'q': 'What reduces the value of analysis to an operating leader?', 'opts': ['Presenting it in accounting language only', 'Presenting it in cost and unit terms', 'Tying it to a decision', 'Showing alternatives'], 'a': 0, 'w': 'Accounting language pushes the decision away; translating into cost per action and per unit is what makes it usable.'}},

        {'ar': {'q': 'أي مما يلي يخص إدارة أصحاب المصلحة؟', 'opts': ['معرفة من يقرر وماذا يحتاج كل مستوى', 'إرسال نفس العرض للجميع', 'تجنب المجلس', 'الاعتماد على البريد'], 'a': 0, 'w': 'لكل مستوى سؤال مختلف؛ نفس العرض للجميع يعني أن لا أحد يحصل على ما يحتاجه.'},
         'en': {'q': 'What does stakeholder management require?', 'opts': ['Knowing who decides and what each level needs', 'Sending the same deck to everyone', 'Avoiding the board', 'Relying on email'], 'a': 0, 'w': 'Each level has a different question; one deck for all means nobody gets what they need.'}},

        {'ar': {'q': 'أي مما يلي يزيد مصداقية الشريك المالي عند خطأ؟', 'opts': ['الإبلاغ الفوري مع الأثر والتصحيح', 'الصمت', 'تحميل الخطأ على غيرك', 'تصحيح خفي'], 'a': 0, 'w': 'الإبلاغ المبكر مع الأثر والتصحيح يبني ثقة أعلى من الصمت أو التصحيح الخفي.'},
         'en': {'q': 'What raises a finance partner’s credibility after an error?', 'opts': ['Immediate reporting with effect and correction', 'Silence', 'Blaming someone else', 'A hidden fix'], 'a': 0, 'w': 'Early reporting with effect and correction builds more trust than silence or a hidden fix.'}},

        {'ar': {'q': 'أي مما يلي يخدم القرار الاستثماري؟', 'opts': ['عرض البديل وعدم الاستثمار وتكلفته', 'عرض حالة واحدة', 'عرض النتيجة فقط', 'عرض السعر'], 'a': 0, 'w': 'القرار مقارنة؛ بلا بديل (عدم الاستثمار أو التأجيل) لا توجد مقارنة.'},
         'en': {'q': 'What serves an investment decision?', 'opts': ['Showing the alternative of not investing and its cost', 'Showing one case', 'Showing only the result', 'Showing the price'], 'a': 0, 'w': 'A decision is a comparison; without the do-nothing or deferral alternative there is none.'}},

        {'ar': {'q': 'أي مما يلي يعتبر مؤشرًا تشغيليًا مفيدًا للتخطيط؟', 'opts': ['عدد الطلبات ومدة التحصيل', 'الربح الصافي', 'الاستهلاك', 'الضريبة'], 'a': 0, 'w': 'الطلبات والتحصيل يسبقان الأثر المالي، فهما مدخلان للتخطيط لا نتيجة.'},
         'en': {'q': 'Which is a useful operating indicator for planning?', 'opts': ['Order count and collection period', 'Net profit', 'Depreciation', 'Tax'], 'a': 0, 'w': 'Orders and collection precede the financial effect, so they are planning inputs rather than results.'}},

        {'ar': {'q': 'أي مما يلي يصف التوصية المهنية؟', 'opts': ['مشروعة لأن القرار يبقى للإدارة', 'ممنوعة لأنها قرار', 'مسؤولة عن التنفيذ', 'بديل عن التحليل'], 'a': 0, 'w': 'التوصية جزء من دور FP&A، والقرار والتنفيذ للإدارة؛ تجاوز ذلك يخلق تعارضًا.'},
         'en': {'q': 'What is a professional recommendation?', 'opts': ['Legitimate, because the decision stays with management', 'Forbidden as a decision', 'Accountable for execution', 'A substitute for analysis'], 'a': 0, 'w': 'A recommendation is part of FP&A’s role while decision and execution stay with management; going beyond creates conflict.'}},

        {'ar': {'q': 'أي مما يلي يقلل احتمال المفاجآت في الاجتماع؟', 'opts': ['تحضير الاعتراضات المتوقعة وأجوبتها', 'إخفاء التفاصيل', 'الاعتماد على الارتجال', 'تجنب الأسئلة'], 'a': 0, 'w': 'التحضير للاعتراضات ينهي النقاش سريعًا؛ الارتجال يُضعف الثقة في التحليل.'},
         'en': {'q': 'What reduces the chance of surprises in the meeting?', 'opts': ['Preparing expected objections and their answers', 'Hiding detail', 'Relying on improvisation', 'Avoiding questions'], 'a': 0, 'w': 'Preparing the objections ends the discussion quickly; improvising weakens trust in the analysis.'}},

        {'ar': {'q': 'أي مما يلي يصف الفرق بين التوقع والوعد؟', 'opts': ['التوقع أفضل قراءة والوعد التزام', 'لا فرق', 'الوعد أدق', 'التوقع ملزم'], 'a': 0, 'w': 'التوقع قراءة تُحدَّث، والوعد التزام يُحاسب عليه؛ الخلط بينهما يخلق توقعات غير واقعية.'},
         'en': {'q': 'How do a forecast and a promise differ?', 'opts': ['A forecast is the best read, a promise is a commitment', 'No difference', 'A promise is more accurate', 'A forecast is binding'], 'a': 0, 'w': 'A forecast is a read that updates, a promise is a commitment held to account; confusing them creates unrealistic expectations.'}},

        {'ar': {'q': 'أي مما يلي يزيد قيمة التحليل في نظر الإدارة؟', 'opts': ['ربطه بقرار وموعد', 'زيادة عدد الصفحات', 'تعقيد المنهجية', 'إخفاء الافتراضات'], 'a': 0, 'w': 'القرار والموعد هما ما يجعل التحليل ذا قيمة؛ الطول والتعقيد والإخفاء تخفضها.'},
         'en': {'q': 'What raises the value of analysis in management’s eyes?', 'opts': ['Tying it to a decision and a date', 'More pages', 'More complex methodology', 'Hiding assumptions'], 'a': 0, 'w': 'A decision and a date make the analysis valuable; length, complexity and concealment reduce it.'}},

        {'ar': {'q': 'أي مما يلي يصف دور FP&A في الرقابة على الأداء؟', 'opts': ['يقيس ويشرح ويقترح، ولا يعاقب', 'يعاقب المقصرين', 'يقرر المكافآت', 'يدقق القوائم'], 'a': 0, 'w': 'الدور قياس وشرح واقتراح؛ العقاب والمكافأة قرار إداري، والتدقيق وظيفة أخرى.'},
         'en': {'q': 'What is FP&A’s role in performance control?', 'opts': ['Measure, explain and propose, without punishing', 'Punish underperformers', 'Decide bonuses', 'Audit the statements'], 'a': 0, 'w': 'The role is to measure, explain and propose; punishment and reward are management decisions and audit is another function.'}},

        {'ar': {'q': 'أي مما يلي يزيد خطر أن يصبح المحلل موظف إدخال بيانات؟', 'opts': ['الطلب المتكرر لتقارير بلا قرار', 'المشاركة في القرار', 'تحليل البدائل', 'تقديم التوصية'], 'a': 0, 'w': 'التقارير بلا قرار تحوّل الدور إلى إدخال بيانات؛ المشاركة والتحليل والتوصية تحفظ قيمته.'},
         'en': {'q': 'What risks turning the analyst into a data-entry clerk?', 'opts': ['Repeated requests for reports with no decision', 'Joining the decision', 'Analysing alternatives', 'Giving a recommendation'], 'a': 0, 'w': 'Reports without a decision turn the role into data entry; participation, analysis and recommendation preserve its value.'}},

        {'ar': {'q': 'أي مما يلي يصف استجابة مناسبة لطلب «رقم يطمئن الإدارة»؟', 'opts': ['عرض الرقم الحقيقي مع سياق وتفسير', 'تغيير الرقم', 'رفض الطلب بلا تفسير', 'تأجيل العرض'], 'a': 0, 'w': 'السياق والتفسير يجعلان الرقم الحقيقي مقبولًا؛ التغيير يفسد المصداقية، والرفض بلا تفسير يضر العلاقة.'},
         'en': {'q': 'What is a suitable response to “give me a number that reassures management”?', 'opts': ['Present the real number with context and explanation', 'Change the number', 'Refuse with no explanation', 'Postpone the presentation'], 'a': 0, 'w': 'Context and explanation make the real number acceptable; changing it corrupts credibility and refusing without explanation harms the relationship.'}},

        {'ar': {'q': 'أي مما يلي يخص حدود دور الشريك المالي؟', 'opts': ['لا يعتمد قرارًا ولا يصرف بندًا', 'يعتمد القرارات الصغيرة', 'يصرف البنود التشغيلية', 'يوقع العقود'], 'a': 0, 'w': 'الاعتماد والصرف والالتزام التعاقدي خارج دور المحلل، وتجاوزها يخلق تعارضًا صريحًا.'},
         'en': {'q': 'What marks the limits of the finance partner role?', 'opts': ['They approve no decision and spend no line', 'They approve small decisions', 'They spend operating lines', 'They sign contracts'], 'a': 0, 'w': 'Approval, spending and contracting are outside the analyst’s role, and crossing them creates an explicit conflict.'}},

        {'ar': {'q': 'أي مما يلي يزيد وضوح الشراكة مع التشغيل؟', 'opts': ['اتفاق مسبق على المقاييس والتقارير', 'تغيير المقاييس شهريًا', 'إخفاء المنهجية', 'الاعتماد على الشفهي'], 'a': 0, 'w': 'الاتفاق المسبق على المقاييس والتقارير يمنع الجدل المتكرر حول ما يُقاس وكيف.'},
         'en': {'q': 'What increases clarity in the operating partnership?', 'opts': ['Agreeing measures and reports in advance', 'Changing measures monthly', 'Hiding the methodology', 'Relying on verbal agreement'], 'a': 0, 'w': 'Agreeing measures and reports up front prevents recurring argument about what is measured and how.'}},

        {'ar': {'q': 'أي مما يلي يصف الاستجابة عند طلب تعديل رقم في الاجتماع؟', 'opts': ['تعديل الصياغة لا الرقم', 'تعديل الرقم', 'حذف الشريحة', 'إنهاء الاجتماع'], 'a': 0, 'w': 'الصياغة الدقيقة تحفظ الوضوح؛ تعديل الرقم تحت الضغط يفسد التحليل كله.'},
         'en': {'q': 'What is the right response to a request to change a number in the meeting?', 'opts': ['Change the wording, not the number', 'Change the number', 'Delete the slide', 'End the meeting'], 'a': 0, 'w': 'Precise wording preserves clarity; changing the number under pressure corrupts the whole analysis.'}},
    ]
}
