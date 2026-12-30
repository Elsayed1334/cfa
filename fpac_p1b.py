# -*- coding: utf-8 -*-
"""FPAC · الجزء الأول · المجال B: الأنظمة والتقنية (١٥-٢٠٪ من الجزء الأول)."""

SUB_AR = ('اختبار قبول المستخدم عند تطبيق الأنظمة، وبنية الجداول وقواعد البيانات ووظائفها، وضبط إصدارات الملفات والبيانات، '
          'وأدوات إعداد التقارير، والتحقق من البيانات وجودتها.')
SUB_EN = ('User acceptance testing during system implementation, spreadsheet and database structures and functions, '
          'version control of files and data, reporting tools, and data validation and quality.')

TREE_AR = [
    {'t': 'تطبيق الأنظمة', 'kids': ['اختبار قبول المستخدم', 'دور FP&A في الاختبار', 'الانتقال والتوازي', 'قبول البيانات التاريخية']},
    {'t': 'بنية البيانات', 'kids': ['الجداول والمفاتيح', 'العلاقات', 'الاستعلامات', 'الأبعاد والقياسات']},
    {'t': 'ضبط الإصدارات', 'kids': ['تسمية الملفات', 'سجل التغيير', 'نسخة واحدة معتمدة', 'فصل بيئة الاختبار عن الإنتاج']},
    {'t': 'التقارير', 'kids': ['أدوات التقارير', 'مصدر واحد للحقيقة', 'الأتمتة والجدولة', 'التحقق من المخرجات']},
]

TREE_EN = [
    {'t': 'System implementation', 'kids': ['User acceptance testing', 'FP&A’s role in testing', 'Go-live and parallel running', 'Accepting historical data']},
    {'t': 'Data structure', 'kids': ['Tables and keys', 'Relationships', 'Queries', 'Dimensions and measures']},
    {'t': 'Version control', 'kids': ['File naming', 'Change log', 'One approved version', 'Test environment separated from production']},
    {'t': 'Reporting', 'kids': ['Reporting tools', 'A single source of truth', 'Automation and scheduling', 'Validating the output']},
]

SECTIONS = [
    ('اختبار قبول المستخدم: ما يسأل عنه المحلل', 'User acceptance testing: what the analyst asks', [
        {'type': 'p', 't': 'اختبار قبول المستخدم (UAT) هو اللحظة التي يتأكد فيها المستخدم أن النظام يفعل ما وُعد به قبل أن يصبح إنتاجًا. ومحلل FP&A أحد أهم مستخدميه، لأن ما يختبره ليس الشاشة بل صحة الرقم الذي سيُبنى عليه التوقع.'},
        {'type': 'ol', 'items': [
            'هل تُحمَّل البيانات التاريخية كاملة وتُطابق ما نعرفه من التقارير القديمة؟',
            'هل تُحسب البنود المحسوبة كما تُحسب في النموذج اليدوي، وفي كل الحالات الحدّية؟',
            'هل تُطبَّق الصلاحيات كما صُممت: من يرى، ومن يعدّل، ومن يعتمد؟',
            'هل يمكن إخراج التقرير الذي تحتاجه الإدارة فعلًا، أم أن المخرج قريب منه فقط؟',
            'هل يوجد مسار للتصحيح عند خطأ البيانات، ومن يملكه؟']},
        {'type': 'h', 't': 'الانتقال والتوازي'},
        {'type': 'p', 't': 'التشغيل المتوازي (النظام الجديد والقديم معًا لفترة) هو أرخص تأمين ضد خطأ التحميل. من يتخطاه يوفر أسبوعًا ويخسر شهرًا من تصحيح الأرقام والثقة.'},
        {'type': 'note', 't': 'قاعدة: لا تقبل نظامًا لأن اختباره نجح في الحالات العادية؛ اسأل عن الحالة الشاذة: بند بلا مركز تكلفة، فترة مفتوحة، عملة أجنبية، حساب جديد.'},
    ], [
        {'type': 'p', 't': 'User acceptance testing (UAT) is the moment the user confirms the system does what it promised before it becomes production. The FP&A analyst is one of its most important users, because what they test is not the screen but the soundness of the number the forecast will rest on.'},
        {'type': 'ol', 'items': [
            'Is the historical data loaded in full and matched to what we know from the old reports?',
            'Are calculated lines computed as they are in the manual model, in every edge case?',
            'Are permissions applied as designed: who sees, who edits, who approves?',
            'Can the report management actually needs be produced, or only something close to it?',
            'Is there a route to correct bad data, and who owns it?']},
        {'type': 'h', 't': 'Go-live and parallel running'},
        {'type': 'p', 't': 'Running the new and old systems in parallel for a period is the cheapest insurance against a loading error. Skipping it saves a week and costs a month of correcting numbers and confidence.'},
        {'type': 'note', 't': 'Rule: never accept a system because testing passed on normal cases; ask about the exception: a line with no cost centre, an open period, a foreign currency, a new account.'},
    ]),

    ('بنية الجداول وقواعد البيانات بلغة المحلل', 'Table and database structure in the analyst’s language', [
        {'type': 'p', 't': 'لا يُطلب من محلل FP&A أن يكون مطوّرًا، لكنه يُطلب أن يفهم كيف تُخزَّن البيانات لأنه يبني فوقها. الفهم الخاطئ للبنية يُنتج تقارير صحيحة الشكل ومضللة في المعنى.'},
        {'type': 'table', 'title': 'المفهوم وأثره على التقرير', 'head': ['المفهوم', 'أثره'],
         'rows': [['المفتاح الأساسي', 'يمنع تكرار السجل ويحدد هوية كل صف'],
                  ['العلاقة بين الجداول', 'تجمع الحساب بالمركز بالفترة بلا تكرار'],
                  ['الاستعلام', 'يستخرج مجموعة بيانات محددة بشروط'],
                  ['البُعد والقياس', 'البُعد يوصف (عميل، شهر) والقياس يُجمع (مبلغ، كمية)']]},
        {'type': 'h', 't': 'أشهر خطأ في التقارير'},
        {'type': 'p', 't': 'الجمع على مستوى خاطئ (Level of detail): مجموع مبيعات على مستوى الفاتورة مضروبًا في عدد البنود يعطي تضخيمًا. المشكلة ليست في الصيغة بل في أن الصفوف ليست على المستوى نفسه. الحل: حدد مستوى التفصيل قبل أن تحسب.'},
        {'type': 'note', 't': 'سؤال عملي: هل مجموع عمود في التقرير يساوي مجموع نفس البنود في دفتر الأستاذ؟ إن اختلفا فالمشكلة في البنية أو في التكرار لا في الحساب.'},
    ], [
        {'type': 'p', 't': 'An FP&A analyst is not asked to be a developer, but is asked to understand how data is stored because they build on it. A wrong reading of structure produces reports that look right and mislead.'},
        {'type': 'table', 'title': 'The concept and its effect on the report', 'head': ['Concept', 'Effect'],
         'rows': [['Primary key', 'Prevents duplicate records and identifies each row'],
                  ['Table relationship', 'Joins account to cost centre to period without duplication'],
                  ['Query', 'Extracts a defined set of data under conditions'],
                  ['Dimension and measure', 'A dimension describes (customer, month); a measure aggregates (amount, quantity)']]},
        {'type': 'h', 't': 'The most common reporting error'},
        {'type': 'p', 't': 'Aggregating at the wrong level of detail: invoice-level sales multiplied by line count inflates the total. The formula is not the problem; the rows are not on the same level. The answer is to define the level of detail before computing.'},
        {'type': 'note', 't': 'A practical question: does the report’s column total equal the same lines in the general ledger? If not, the problem is structure or duplication, not arithmetic.'},
    ]),

    ('ضبط الإصدارات: الملف الذي يُعتمد', 'Version control: the file that is approved', [
        {'type': 'p', 't': 'المجال يطلب معرفة مفاهيم ضبط الإصدارات وتقنياته. في FP&A هذا يعني شيئًا واحدًا عمليًا: نسخة واحدة معتمدة، والباقي مسودات لا تُقرأ.'},
        {'type': 'ul', 'items': [
            'تسمية موحدة: الموضوع، الفترة، الإصدار، التاريخ، المسؤول.',
            'سجل تغيير: ما الذي تغيّر ومن طلبه ولماذا.',
            'فصل البيئة: ملف الاختبار لا يكون ملف الإنتاج نفسه.',
            'قفل النسخة المعتمدة للقراءة فقط بعد الاعتماد.',
            'مسار موافقة واضح: من يعتمد الإصدار ومن يستطيع تغييره بعد الاعتماد.']},
        {'type': 'h', 't': 'علامات الخطر'},
        {'type': 'table', 'title': 'العلامة وما تعنيه', 'head': ['العلامة', 'المعنى'],
         'rows': [['ملفات باسم «آخر نسخة»', 'لا يوجد ضبط إصدار فعلي'],
                  ['رقم في العرض لا يطابق الملف', 'نسخة قديمة تُعرض على الإدارة'],
                  ['تعديل بلا سجل', 'لا يمكن تفسير فرق بين تقريرين'],
                  ['ملف واحد يعدّله ثلاثة', 'خطر فقدان تغييرات وتضارب']]},
        {'type': 'note', 't': 'قاعدة عملية: إن لم تستطع أن تقول أي ملف عُرض على اللجنة ومتى، فأنت لا تملك ضبط إصدار.'},
    ], [
        {'type': 'p', 't': 'The domain asks for knowledge of version control concepts and techniques. In FP&A that means one practical thing: a single approved version, and everything else is a draft nobody reads.'},
        {'type': 'ul', 'items': [
            'Consistent naming: subject, period, version, date, owner.',
            'A change log: what changed, who asked for it and why.',
            'Environment separation: the test file is not the production file.',
            'Lock the approved version to read-only once approved.',
            'A clear approval route: who approves a version and who may change it afterwards.']},
        {'type': 'h', 't': 'Warning signs'},
        {'type': 'table', 'title': 'The sign and what it means', 'head': ['Sign', 'Meaning'],
         'rows': [['Files named “latest version”', 'No real version control'],
                  ['A number in the deck does not match the file', 'An old version was shown to management'],
                  ['An edit with no log', 'No way to explain a difference between two reports'],
                  ['One file edited by three people', 'Risk of lost changes and conflicts']]},
        {'type': 'note', 't': 'Working rule: if you cannot say which file was shown to the committee and when, you do not have version control.'},
    ]),

    ('أدوات التقارير والتحقق من المخرجات', 'Reporting tools and validating the output', [
        {'type': 'p', 't': 'أداة التقرير لا تُصلح بيانات سيئة، ولا تُغني عن سؤال: من يقرأ هذا التقرير وماذا يفعل به؟ الأتمتة تُنتج نفس الخطأ أسرع وأكثر ثقة، وهذا أخطر.'},
        {'type': 'table', 'title': 'ما يُختبر في التقرير قبل نشره', 'head': ['الاختبار', 'السؤال'],
         'rows': [['المطابقة', 'هل يطابق دفتر الأستاذ أو المصدر المعتمد؟'],
                  ['الاكتمال', 'هل تظهر كل المراكز والفترات والحسابات؟'],
                  ['المنطق', 'هل تُحسب النسب على الأساس الصحيح؟'],
                  ['الصلاحية', 'هل يرى كل مستخدم ما يحق له فقط؟'],
                  ['الاستخدام', 'هل يغيّر قرارًا أم يُطبع ويُترك؟']]},
        {'type': 'h', 't': 'التحقق الآلي'},
        {'type': 'p', 't': 'أرخص ضابط جودة هو مجموعة اختبارات ثابتة تُشغَّل بعد كل تحديث: إجمالي يساوي رقمًا معروفًا، وعمود يجب أن يكون صفرًا، وتاريخ لا يتجاوز اليوم. هذه الاختبارات تكشف الخطأ قبل أن يصل إلى الإدارة، وتكلفتها سطور قليلة.'},
        {'type': 'note', 't': 'في الامتحان: الغرض من اختبار القبول ليس التأكد أن النظام «يعمل» بل أن المستخدم يستطيع أداء عمله بالرقم الصحيح.'},
    ], [
        {'type': 'p', 't': 'A reporting tool does not fix bad data, nor does it remove the question: who reads this report and what do they do with it? Automation produces the same error faster and with more confidence, which is more dangerous.'},
        {'type': 'table', 'title': 'What is tested before a report is published', 'head': ['Test', 'The question'],
         'rows': [['Reconciliation', 'Does it match the general ledger or the approved source?'],
                  ['Completeness', 'Do all cost centres, periods and accounts appear?'],
                  ['Logic', 'Are ratios computed on the right basis?'],
                  ['Access', 'Does each user see only what they may?'],
                  ['Use', 'Does it change a decision, or is it printed and left?']]},
        {'type': 'h', 't': 'Automated validation'},
        {'type': 'p', 't': 'The cheapest quality control is a fixed set of checks run after every refresh: a total that must equal a known figure, a column that must be zero, a date that must not exceed today. These catch the error before it reaches management, and cost a few lines.'},
        {'type': 'note', 't': 'In the exam: the purpose of acceptance testing is not to confirm the system “works” but that the user can do their job on the right number.'},
    ]),

    ('حالات عملية بعين المحلل', 'Practice cases through the analyst’s eye', [
        {'type': 'h', 't': 'الحالة الأولى: نظام جديد أرقامه «قريبة»'},
        {'type': 'p', 't': 'الوضع: بعد التطبيق، تقرير الإيراد يطابق القديم بفارق ٢٪. تفكير المحلل: «قريب» ليس مقبولًا؛ الفارق ٢٪ يعني إما بندًا مفقودًا أو تصنيفًا مختلفًا. يطابق بندًا بندًا على مستوى الحساب والمركز والفترة، ويكتشف أن العملاء الجدد لم يُحمَّلوا. النتيجة: لا إقفال شهري على النظام الجديد قبل إصلاح التحميل.'},
        {'type': 'h', 't': 'الحالة الثانية: ثلاثة ملفات باسم «آخر نسخة»'},
        {'type': 'p', 't': 'الوضع: كل محلل يعدّل نسخته، والعرض النهائي لا يطابق أي ملف. تفكير المحلل: المشكلة ليست في الأرقام بل في غياب نسخة واحدة معتمدة. الحل: تسمية موحدة، ملف إنتاج واحد، سجل تغيير، وقفل النسخة المعتمدة، ثم إعادة بناء العرض من الملف المعتمد.'},
        {'type': 'h', 't': 'الحالة الثالثة: تقرير مؤتمت يضخّم المبيعات'},
        {'type': 'p', 't': 'الوضع: تقرير شهري مؤتمت يظهر مبيعات أعلى من الدفتر، والفرق يتغيّر كل شهر. تفكير المحلل: الأتمتة تعيد إنتاج خطأ بنيوي؛ يفحص مستوى التفصيل في الاستعلام ويكتشف ربطًا يكرر الصفوف. الحل: إصلاح الربط وإضافة اختبار مطابقة ثابت يعمل مع كل تحديث.'},
        {'type': 'note', 't': 'القاسم المشترك: التقنية لا تُقبل بالانطباع، والرقم يُطابق قبل أن يُعرض، والخطأ المؤتمت أخطر من الخطأ اليدوي.'},
    ], [
        {'type': 'h', 't': 'Case one: a new system whose numbers are “close”'},
        {'type': 'p', 't': 'Situation: after go-live, the revenue report matches the old one within 2%. The analyst’s reasoning: “close” is not acceptable; 2% means either a missing line or a different classification. Match line by line at account, cost centre and period level, and discover that new customers were not loaded. The result: no monthly close on the new system until the load is fixed.'},
        {'type': 'h', 't': 'Case two: three files named “latest version”'},
        {'type': 'p', 't': 'Situation: each analyst edits their own copy and the final deck matches no file. The analyst’s reasoning: the problem is not the numbers but the absence of one approved version. The fix: consistent naming, a single production file, a change log, and a locked approved version, then rebuild the deck from the approved file.'},
        {'type': 'h', 't': 'Case three: an automated report inflating sales'},
        {'type': 'p', 't': 'Situation: a monthly automated report shows sales above the ledger, and the gap changes every month. The analyst’s reasoning: automation reproduces a structural error; inspect the query’s level of detail and find a join that duplicates rows. The fix: repair the join and add a standing reconciliation test that runs with every refresh.'},
        {'type': 'note', 't': 'What they share: technology is not accepted on impression, the number is reconciled before it is shown, and an automated error is more dangerous than a manual one.'},
    ]),

    ('المصطلحات الأساسية', 'Key terms', [
        {'type': 'table', 'title': 'مصطلحات المجال B', 'head': ['المصطلح', 'المعنى'],
         'rows': [['اختبار قبول المستخدم', 'اختبار يثبت أن النظام يخدم عمل المستخدم بالرقم الصحيح'],
                  ['مستوى التفصيل', 'المستوى الذي تُجمع عليه الصفوف (فاتورة، بند، شهر)'],
                  ['المفتاح الأساسي', 'حقل يحدد كل سجل منفردًا ويمنع التكرار'],
                  ['ضبط الإصدارات', 'إدارة النسخ والتغييرات بحيث تُعتمد نسخة واحدة'],
                  ['مصدر واحد للحقيقة', 'تعريف واحد للرقم يُستخدم في كل التقارير'],
                  ['التشغيل المتوازي', 'تشغيل النظامين معًا لفترة للتحقق']]},
    ], [
        {'type': 'table', 'title': 'Domain B terms', 'head': ['Term', 'Meaning'],
         'rows': [['User acceptance testing', 'Testing that proves the system serves the user’s work on the right number'],
                  ['Level of detail', 'The level at which rows are aggregated (invoice, line, month)'],
                  ['Primary key', 'A field that identifies each record and prevents duplication'],
                  ['Version control', 'Managing copies and changes so one version is approved'],
                  ['Single source of truth', 'One definition of a figure used across every report'],
                  ['Parallel running', 'Operating both systems for a period to verify']]},
    ]),
]

SUMMARY_AR = [
    'اختبار القبول يثبت أن المستخدم يستطيع أداء عمله بالرقم الصحيح، لا أن النظام يعمل في الحالات العادية.',
    'التشغيل المتوازي أرخص تأمين ضد خطأ التحميل، وتخطيه يوفّر أسبوعًا ويخسر شهرًا من الثقة.',
    'فهم البنية يمنع أشهر خطأ: الجمع على مستوى تفصيل خاطئ يُنتج رقمًا صحيح الشكل ومضللًا.',
    'ضبط الإصدارات يعني نسخة معتمدة واحدة، وتسمية موحدة، وسجل تغيير، وقفلًا بعد الاعتماد.',
    'الأتمتة تُنتج الخطأ أسرع وأكثر ثقة، فتحتاج اختبارات مطابقة ثابتة مع كل تحديث.',
    'كل تقرير يُطابق قبل عرضه، ويُختبر اكتماله ومنطقه وصلاحياته، ثم يُقاس بأثره على القرار.',
]
SUMMARY_EN = [
    'Acceptance testing proves the user can do their job on the right number, not that the system works in normal cases.',
    'Parallel running is the cheapest insurance against a loading error; skipping it saves a week and costs a month of trust.',
    'Understanding structure prevents the most common error: aggregating at the wrong level of detail gives a figure right in form and misleading in meaning.',
    'Version control means one approved version, consistent naming, a change log and a lock after approval.',
    'Automation produces errors faster and with more confidence, so it needs standing reconciliation checks with every refresh.',
    'Every report is reconciled before it is shown, tested for completeness, logic and access, and measured by its effect on a decision.',
]

MCQS = [
    {'ar': {'q': 'الغرض الأساسي من اختبار قبول المستخدم:',
            'opts': ['إثبات أن النظام بلا أخطاء برمجية', 'إثبات أن المستخدم يستطيع أداء عمله بالرقم الصحيح',
                     'قياس سرعة النظام', 'إرضاء المورد'],
            'a': 1, 'w': 'القبول من منظور المستخدم: هل يستطيع أداء عمله بالرقم الصحيح؟ اختبار الأخطاء البرمجية والسرعة مسؤولية أخرى.'},
     'en': {'q': 'The main purpose of user acceptance testing:',
            'opts': ['Proving the system has no software defects', 'Proving the user can do their job on the right number',
                     'Measuring system speed', 'Satisfying the vendor'],
            'a': 1, 'w': 'Acceptance is from the user’s side: can they do their job on the right number? Defect testing and speed are separate responsibilities.'}},

    {'ar': {'q': 'تقرير الإيراد يطابق القديم بفارق ٢٪ بعد التطبيق. التصرف:',
            'opts': ['قبول الفارق لأنه صغير', 'مطابقة بندًا بندًا على مستوى الحساب والمركز والفترة',
                     'إعادة بناء التقرير من الصفر', 'تأجيل الموضوع للعام القادم'],
            'a': 1, 'w': '٢٪ قد تعني بندًا مفقودًا أو تصنيفًا مختلفًا؛ المطابقة على مستوى التفصيل هي التي تكشف السبب.'},
     'en': {'q': 'A revenue report is 2% off the old one after go-live. What do you do?',
            'opts': ['Accept it because the gap is small', 'Match line by line at account, cost centre and period level',
                     'Rebuild the report from scratch', 'Defer it to next year'],
            'a': 1, 'w': '2% may mean a missing line or a different classification; matching at the level of detail is what reveals the cause.'}},

    {'ar': {'q': 'الجمع على مستوى تفصيل خاطئ يؤدي إلى:',
            'opts': ['نتيجة دقيقة دائمًا', 'تضخيم أو نقص في الرقم مع شكل صحيح',
                     'خطأ في الصيغة فقط', 'لا أثر'],
            'a': 1, 'w': 'الصيغة سليمة لكن الصفوف ليست على المستوى نفسه، فيتضخم الرقم أو ينقص. هذا أشهر خطأ في تقارير FP&A.'},
     'en': {'q': 'Aggregating at the wrong level of detail leads to:',
            'opts': ['An always accurate result', 'An inflated or understated figure in a correct-looking format',
                     'Only a formula error', 'No effect'],
            'a': 1, 'w': 'The formula is fine but the rows are not on the same level, so the figure inflates or falls short. It is the most common FP&A reporting error.'}},

    {'ar': {'q': 'أي مما يلي يُعد دليلًا على غياب ضبط الإصدارات؟',
            'opts': ['ملف باسم «آخر نسخة» وثلاثة يعدّلونه', 'تسمية موحدة وسجل تغيير',
                     'قفل النسخة المعتمدة', 'فصل بيئة الاختبار'],
            'a': 0, 'w': '«آخر نسخة» وتعدد المعدّلين يعنيان أنه لا توجد نسخة معتمدة ولا سجل يمكن الاعتماد عليه.'},
     'en': {'q': 'Which is evidence that version control is absent?',
            'opts': ['A file named “latest version” edited by three people', 'Consistent naming and a change log',
                     'The approved version locked', 'Test environment separated'],
            'a': 0, 'w': '“Latest version” and multiple editors mean there is no approved version and no reliable record.'}},

    {'ar': {'q': 'الأتمتة في التقارير:',
            'opts': ['تُلغي الحاجة للتحقق', 'تُنتج الخطأ أسرع وبثقة أكبر فتحتاج اختبارات مطابقة',
                     'تحسّن جودة البيانات تلقائيًا', 'تقلل الحاجة لضبط الإصدارات'],
            'a': 1, 'w': 'الأتمتة تنقل الخطأ نفسه بسرعة وثقة، فتحتاج اختبارات مطابقة ثابتة تُشغَّل مع كل تحديث.'},
     'en': {'q': 'Automation in reporting:',
            'opts': ['Removes the need to verify', 'Produces errors faster and with more confidence, so it needs reconciliation checks',
                     'Improves data quality automatically', 'Reduces the need for version control'],
            'a': 1, 'w': 'Automation carries the same error faster and with more confidence, so it needs standing reconciliation checks with every refresh.'}},

    {'ar': {'q': 'التشغيل المتوازي يفيد في:',
            'opts': ['تقليل تكلفة الترخيص', 'التحقق من صحة النظام الجديد قبل الاعتماد عليه',
                     'إطالة المشروع', 'إلغاء اختبار القبول'],
            'a': 1, 'w': 'التوازي يتحقق من الأرقام على نظامين في نفس الوقت، وهو أرخص تأمين ضد خطأ التحميل والتصنيف.'},
     'en': {'q': 'Parallel running helps by:',
            'opts': ['Reducing licence cost', 'Verifying the new system before relying on it',
                     'Extending the project', 'Replacing acceptance testing'],
            'a': 1, 'w': 'Parallel running verifies the numbers on two systems at once, the cheapest insurance against loading and classification errors.'}},

    {'ar': {'q': 'مستوى التفصيل في التقرير يُحدَّد:',
            'opts': ['بعد الحساب', 'قبل الحساب لأنه يحدد ما يمكن جمعه',
                     'بحسب رغبة المورد', 'بحسب عدد الصفوف'],
            'a': 1, 'w': 'تحديد المستوى قبل الحساب يمنع التكرار والتضخيم؛ بعده يصبح التصحيح إعادة عمل كاملة.'},
     'en': {'q': 'The level of detail in a report is defined:',
            'opts': ['After computing', 'Before computing, because it defines what can be aggregated',
                     'By the vendor’s preference', 'By the row count'],
            'a': 1, 'w': 'Defining the level before computing prevents duplication and inflation; afterwards the fix becomes rework.'}},

    {'ar': {'q': 'أي اختبار يثبت اكتمال التقرير؟',
            'opts': ['مطابقة الإجمالي مع المصدر', 'ظهور كل المراكز والفترات والحسابات',
                     'سرعة التحميل', 'جمال التنسيق'],
            'a': 1, 'w': 'الاكتمال يعني أن لا مركز ولا فترة ولا حسابًا غائب؛ المطابقة تختبر الصحة لا الاكتمال.'},
     'en': {'q': 'Which test proves a report is complete?',
            'opts': ['Total matching the source', 'Every cost centre, period and account appearing',
                     'Loading speed', 'Formatting quality'],
            'a': 1, 'w': 'Completeness means no cost centre, period or account is missing; reconciliation tests accuracy, not completeness.'}},

    {'ar': {'q': 'خطأ بيانات في نظام إنتاجي: الأنسب أن:',
            'opts': ['يُصحح بملف خارجي بلا تسجيل', 'يُصحح بمسار موثق معروف يملكه شخص محدد',
                     'يُترك حتى الإقفال', 'يُعدّل في التقرير فقط'],
            'a': 1, 'w': 'التصحيح يحتاج مسارًا موثقًا ومالكًا، وإلا صار الرقم غير قابل للتتبع وأضعف الثقة في كل التقارير.'},
     'en': {'q': 'A data error in a production system should:',
            'opts': ['Be fixed in an external file with no record', 'Be fixed through a documented route owned by a named person',
                     'Be left until close', 'Be adjusted in the report only'],
            'a': 1, 'w': 'Correction needs a documented route and an owner, otherwise the figure is untraceable and trust in every report weakens.'}},

    {'ar': {'q': '«مصدر واحد للحقيقة» يعني:',
            'opts': ['تقرير واحد فقط', 'تعريف واحد للرقم يُستخدم في كل التقارير',
                     'قاعدة بيانات واحدة', 'محلل واحد'],
            'a': 1, 'w': 'المصدر الواحد تعريف معتمد للرقم يُستخدم في كل المخرجات، وليس عددًا من التقارير أو قاعدة بيانات.'},
     'en': {'q': 'A “single source of truth” means:',
            'opts': ['Only one report', 'One definition of a figure used across every report',
                     'One database', 'One analyst'],
            'a': 1, 'w': 'A single source of truth is an approved definition of the figure used in every output, not a count of reports or databases.'}},
]
