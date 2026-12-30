# -*- coding: utf-8 -*-
"""أسئلة إضافية للجزء الأول · المجال A — دفعة ثانية."""

EXTRA = {
    1: [
        {'ar': {'q': 'أي مما يلي يصف موازنة «مبنية من الأسفل إلى الأعلى»؟', 'opts': ['تُبنى من الوحدات التشغيلية ثم تُجمَّع', 'تُفرض من الإدارة العليا', 'تُنسخ من العام الماضي', 'تُبنى من قائمة الدخل فقط'], 'a': 0, 'w': 'البناء من الأسفل يجمع مدخلات الوحدات، وميزته الواقعية وعيبه الوقت والتفاوت بين الوحدات.'},
         'en': {'q': 'Which describes a bottom-up budget?', 'opts': ['Built from operating units then consolidated', 'Imposed by top management', 'Copied from last year', 'Built from the income statement only'], 'a': 0, 'w': 'Bottom-up gathers unit inputs; its strength is realism and its cost is time and inconsistency between units.'}},

        {'ar': {'q': 'أي مما يلي يصف موازنة «من الأعلى إلى الأسفل»؟', 'opts': ['تُفرض الأهداف من الإدارة وتُوزَّع', 'تُبنى من كل قسم', 'تُبنى من التوقع المتجدد', 'تُبنى من بيانات السوق'], 'a': 0, 'w': 'من الأعلى تفرض الأهداف وتوزع، وميزتها السرعة والاتساق وعيبها ضعف الالتزام التشغيلي.'},
         'en': {'q': 'Which describes a top-down budget?', 'opts': ['Targets set by management and allocated down', 'Built by every department', 'Built from the rolling forecast', 'Built from market data'], 'a': 0, 'w': 'Top-down sets and allocates targets; its strength is speed and consistency, its weakness is weak operating buy-in.'}},

        {'ar': {'q': 'الموازنة الرأسمالية تخص:', 'opts': ['الاستثمارات طويلة الأجل', 'الرواتب الشهرية', 'المصاريف النثرية', 'المخزون اليومي'], 'a': 0, 'w': 'الموازنة الرأسمالية للأصول والاستثمارات طويلة الأجل، وتُقيَّم بالخصم والعائد لا بالصرف الشهري.'},
         'en': {'q': 'Capital budgeting concerns:', 'opts': ['Long-term investments', 'Monthly salaries', 'Petty expenses', 'Daily inventory'], 'a': 0, 'w': 'Capital budgeting covers long-term assets and investments, appraised by discounting and return rather than monthly spend.'}},

        {'ar': {'q': 'أي مما يلي يعتبر بندًا غير قابل للتحكم في تقرير الأداء؟', 'opts': ['مصروف اختياري', 'تخصيص تكلفة مركزية', 'سعر شراء متفاوض عليه', 'عدد ساعات العمل الإضافي'], 'a': 1, 'w': 'التخصيص المركزي يخرج عن سيطرة الوحدة، ويجب فصله قبل مطالبة أحد بتفسيره.'},
         'en': {'q': 'Which is a non-controllable item in a performance report?', 'opts': ['Discretionary expense', 'Central cost allocation', 'Negotiated purchase price', 'Overtime hours'], 'a': 1, 'w': 'A central allocation is outside the unit’s control and must be separated before anyone is asked to explain it.'}},

        {'ar': {'q': 'الفرق بين التكلفة المباشرة وغير المباشرة:', 'opts': ['المباشرة تُنسب لمنتج بعينه بسهولة', 'المباشرة دائمًا أكبر', 'غير المباشرة تُدفع نقدًا', 'لا فرق'], 'a': 0, 'w': 'المباشرة تُنسب بسهولة إلى المنتج، وغير المباشرة تحتاج أساس توزيع وقرارًا في التخصيص.'},
         'en': {'q': 'The difference between direct and indirect cost:', 'opts': ['Direct cost is easily attributed to a product', 'Direct is always larger', 'Indirect is paid in cash', 'There is none'], 'a': 0, 'w': 'Direct cost is easily attributed to a product; indirect cost needs an allocation basis and a policy decision.'}},

        {'ar': {'q': 'أي مما يلي يصف «تكلفة الفرصة» في قرار «نصنع أم نشتري»؟', 'opts': ['ما ندفعه للمورد', 'ما نخسره من استخدام بديل للطاقة الإنتاجية', 'الضريبة', 'الإهلاك'], 'a': 1, 'w': 'في قرار التصنيع أو الشراء، التكلفة البديلة هي استخدام الطاقة الإنتاجية في بديل آخر.'},
         'en': {'q': 'Which describes opportunity cost in a make-or-buy decision?', 'opts': ['What we pay the supplier', 'What we forgo by using capacity differently', 'Tax', 'Depreciation'], 'a': 1, 'w': 'In make-or-buy, the opportunity cost is the alternative use of the capacity.'}},

        {'ar': {'q': 'أي مما يلي يزيد حساسية الهامش للتغير في الحجم؟', 'opts': ['ارتفاع نسبة التكلفة الثابتة', 'انخفاض التكلفة الثابتة', 'ارتفاع التكلفة المتغيرة فقط', 'ثبات الأسعار'], 'a': 0, 'w': 'كلما ارتفعت نسبة الثابت زاد أثر تغيّر الحجم على الربح، وهو ما يُسمى الرفع التشغيلي.'},
         'en': {'q': 'Which increases margin sensitivity to volume change?', 'opts': ['A higher fixed cost ratio', 'Lower fixed cost', 'Higher variable cost only', 'Stable prices'], 'a': 0, 'w': 'The higher the fixed share, the greater the effect of volume change on profit, known as operating leverage.'}},

        {'ar': {'q': 'نقطة التعادل بالوحدات تُحسب بـ:', 'opts': ['التكلفة الثابتة ÷ هامش المساهمة للوحدة', 'الإيراد − التكلفة', 'الربح ÷ السعر', 'التكلفة الثابتة ÷ السعر'], 'a': 0, 'w': 'التعادل يحدث حين يغطي هامش المساهمة التكلفة الثابتة، فالقسمة على هامش الوحدة تعطي عدد الوحدات.'},
         'en': {'q': 'Break-even in units is computed as:', 'opts': ['Fixed cost ÷ contribution margin per unit', 'Revenue − cost', 'Profit ÷ price', 'Fixed cost ÷ price'], 'a': 0, 'w': 'Break-even occurs when contribution margin covers fixed cost, so dividing by the unit margin gives the unit count.'}},

        {'ar': {'q': 'أي مما يلي يفسر انخفاض الهامش مع ثبات الإيراد؟', 'opts': ['ارتفاع التكلفة المتغيرة أو تغيّر الخليط', 'انخفاض التكلفة الثابتة', 'زيادة الحجم', 'تحسن التحصيل'], 'a': 0, 'w': 'الهامش ينخفض إذا ارتفعت التكلفة المتغيرة أو تحوّل الخليط لمنتجات أقل ربحية، ولو ثبت الإيراد.'},
         'en': {'q': 'Which explains a falling margin with stable revenue?', 'opts': ['Higher variable cost or a shift in mix', 'Lower fixed cost', 'Higher volume', 'Better collection'], 'a': 0, 'w': 'Margin falls when variable cost rises or mix shifts to less profitable products, even with stable revenue.'}},

        {'ar': {'q': 'أي مما يلي يخص «قراءة التقارير السنوية»؟', 'opts': ['تحليل النسب والإفصاحات ومقارنتها', 'قراءة العنوان فقط', 'الاعتماد على ملخص صحفي', 'تجاهل الحواشي'], 'a': 0, 'w': 'الحواشي والإفصاحات تحمل معلومات جوهرية؛ تجاهلها يجعل التحليل ناقصًا.'},
         'en': {'q': 'What does reading annual reports require?', 'opts': ['Analysing ratios and disclosures and comparing them', 'Reading the title', 'Relying on a press summary', 'Ignoring the notes'], 'a': 0, 'w': 'Notes and disclosures carry material information; ignoring them leaves the analysis incomplete.'}},

        {'ar': {'q': 'أي مما يلي يزيد خطر الإخلال بعهد الدين؟', 'opts': ['ارتفاع نسبة الدين إلى الربح', 'زيادة رأس المال', 'تحسين التدفق النقدي', 'تقليل الاقتراض'], 'a': 0, 'w': 'ارتفاع نسبة الدين مقارنة بالربح يقرّب الشركة من حد العهد، ويفتح خطر الإخلال وإعادة التفاوض.'},
         'en': {'q': 'Which increases the risk of breaching a debt covenant?', 'opts': ['A rising debt-to-profit ratio', 'Raising equity', 'Improving cash flow', 'Reducing borrowing'], 'a': 0, 'w': 'A rising debt ratio against profit moves the company toward the covenant limit, risking breach and renegotiation.'}},

        {'ar': {'q': 'أي مما يلي يصف «الرفع التشغيلي»؟', 'opts': ['أثر تغيّر الحجم على الربح بسبب التكلفة الثابتة', 'أثر الدين على الضريبة', 'أثر سعر الصرف', 'أثر المخزون'], 'a': 0, 'w': 'الرفع التشغيلي هو تضخيم أثر تغيّر الحجم على الربح بسبب وجود تكلفة ثابتة.'},
         'en': {'q': 'What describes operating leverage?', 'opts': ['The effect of volume change on profit due to fixed cost', 'The effect of debt on tax', 'The effect of the exchange rate', 'The effect of inventory'], 'a': 0, 'w': 'Operating leverage amplifies the effect of volume change on profit because fixed cost exists.'}},

        {'ar': {'q': 'عند بناء توقع لشركة موسمية، الأنسب:', 'opts': ['استخدام متوسط سنوي فقط', 'بناء الأشهر بحسب الموسم ثم تجميعها', 'افتراض توزيع متساوٍ', 'تجاهل الموسمية'], 'a': 1, 'w': 'المتوسط يخفي الموسمية ويُنتج سيولة خاطئة؛ البناء الشهري يكشف احتياج النقد في الذروة.'},
         'en': {'q': 'Forecasting a seasonal business, best practice:', 'opts': ['Use an annual average only', 'Build months by season then consolidate', 'Assume an even spread', 'Ignore seasonality'], 'a': 1, 'w': 'An average hides seasonality and misstates liquidity; monthly build reveals the cash need at the peak.'}},

        {'ar': {'q': 'أي مما يلي يخص «إقفال الحسابات» في علاقته بالتوقع؟', 'opts': ['توقيت الفترة المقفلة يحدد ما هو فعلي وما هو تقدير', 'الإقفال لا علاقة له', 'الإقفال يحدد الأسعار', 'الإقفال يحدد الرواتب'], 'a': 0, 'w': 'معرفة ما هو مقفل وما هو تقدير تمنع الخلط بين فعلي وتقدير في التوقع المرحلي.'},
         'en': {'q': 'How does the close relate to the forecast?', 'opts': ['What is closed defines actual versus estimate', 'It is unrelated', 'It sets prices', 'It sets salaries'], 'a': 0, 'w': 'Knowing what is closed and what is estimated prevents mixing actuals with estimates in the forecast to close.'}},

        {'ar': {'q': 'أي مما يلي يعتبر مدخلًا اقتصاديًّا كليًّا في التوقع؟', 'opts': ['معدل التضخم', 'عدد الفواتير', 'سعر منتج الشركة', 'عدد الموظفين'], 'a': 0, 'w': 'التضخم وأسعار الفائدة والصرف مدخلات اقتصادية كلية؛ الباقي مدخلات تشغيلية داخلية.'},
         'en': {'q': 'Which is a macro-economic input to the forecast?', 'opts': ['Inflation rate', 'Invoice count', 'The company’s product price', 'Headcount'], 'a': 0, 'w': 'Inflation, interest and exchange rates are macro inputs; the rest are internal operating inputs.'}},

        {'ar': {'q': 'أي مما يلي يجعل مقارنة الهامش بالقطاع مضللة؟', 'opts': ['اختلاف هيكل التكلفة بين الشركات', 'تشابه الأسواق', 'تشابه الحجم', 'تشابه السياسات'], 'a': 0, 'w': 'هيكل التكلفة يحدد الهامش؛ مقارنة شركة بأخرى بهيكل مختلف تحتاج ضبطًا وإفصاحًا.'},
         'en': {'q': 'What makes a margin comparison with the sector misleading?', 'opts': ['Different cost structures', 'Similar markets', 'Similar size', 'Similar policies'], 'a': 0, 'w': 'Cost structure determines margin; comparing companies with different structures needs adjustment and disclosure.'}},

        {'ar': {'q': 'أي مما يلي يُعد تكلفة غارقة لا تؤثر في قرار مستقبلي؟', 'opts': ['مصروف بُحث تطويره ولا يمكن استرداده', 'تكلفة مواد مستقبلية', 'راتب جديد', 'إيجار قادم'], 'a': 0, 'w': 'التكلفة الغارقة ماضية ولا تتغير بالقرار، ولهذا لا تُحتسب في تقييم البديل.'},
         'en': {'q': 'Which is a sunk cost that should not affect a forward decision?', 'opts': ['Research spend that cannot be recovered', 'Future material cost', 'A new salary', 'Upcoming rent'], 'a': 0, 'w': 'A sunk cost is past and unchanged by the decision, so it is excluded from evaluating the alternative.'}},

        {'ar': {'q': 'أي مما يلي يفسر ارتفاع التكلفة الثابتة خطرًا؟', 'opts': ['لا تنخفض عند انخفاض المبيعات', 'تنخفض بسرعة', 'ترتبط بالحجم', 'تُدفع عند البيع'], 'a': 0, 'w': 'الثابتة لا تتحرك مع الحجم، فترفع الخسارة عند انخفاض المبيعات وتزيد حاجة الشركة للسيولة.'},
         'en': {'q': 'Why is high fixed cost a risk?', 'opts': ['It does not fall when sales fall', 'It falls quickly', 'It moves with volume', 'It is paid on sale'], 'a': 0, 'w': 'Fixed cost does not move with volume, so it deepens the loss when sales fall and raises the cash need.'}},

        {'ar': {'q': 'أي مما يلي يصف «السعر المحقق»؟', 'opts': ['السعر الفعلي بعد الخصومات والمرتجعات', 'سعر القائمة', 'سعر التكلفة', 'سعر المنافس'], 'a': 0, 'w': 'المحقق هو ما حصلنا عليه فعلًا بعد الخصم والمرتجع، وهو الصحيح لتحليل انحراف السعر.'},
         'en': {'q': 'What is realised price?', 'opts': ['The actual price after discounts and returns', 'List price', 'Cost price', 'Competitor price'], 'a': 0, 'w': 'Realised price is what was actually received after discounts and returns, the correct basis for price variance.'}},

        {'ar': {'q': 'أي مما يلي يعتبر مؤشرًا على ضعف جودة البيانات في تقرير؟', 'opts': ['إجمالي لا يطابق المصدر', 'وجود تاريخ للإصدار', 'وجود مصدر أسفل الجدول', 'تسمية واضحة'], 'a': 0, 'w': 'اختلاف الإجمالي عن المصدر مؤشر مباشر على مشكلة في البيانات أو التجميع.'},
         'en': {'q': 'Which indicates poor data quality in a report?', 'opts': ['A total that does not match the source', 'An issue date', 'A source under the table', 'Clear naming'], 'a': 0, 'w': 'A total differing from the source directly signals a data or aggregation problem.'}},

        {'ar': {'q': 'أي مما يلي يزيد الدقة في توقع بند كبير متغير؟', 'opts': ['تفصيله على محركات فرعية', 'تثبيته على متوسط العام', 'حذفه', 'تركه على نسبة عامة'], 'a': 0, 'w': 'البند الكبير المتغير يستحق تفصيلًا على محركات، لأن الخطأ فيه يغيّر القرار.'},
         'en': {'q': 'What increases accuracy on a large variable line?', 'opts': ['Breaking it into sub-drivers', 'Fixing it at last year’s average', 'Deleting it', 'Leaving it on a generic rate'], 'a': 0, 'w': 'A large variable line deserves driver detail because an error there changes the decision.'}},

        {'ar': {'q': 'أي مما يلي يصف «الموازنة المرنة» بالمعنى الفني؟', 'opts': ['موازنة تُعدَّل بحسب مستوى النشاط الفعلي', 'موازنة مرتفعة الطموح', 'موازنة بلا أرقام', 'موازنة نصف سنوية'], 'a': 0, 'w': 'المرنة فنيًا تُعاد بحسب مستوى النشاط، وهي أداة تحليل انحراف عادلة؛ أما المرنة بمعنى الطموح فمصطلح مختلف.'},
         'en': {'q': 'What is a flexible budget in the technical sense?', 'opts': ['A budget restated at the actual activity level', 'A highly ambitious budget', 'A budget with no numbers', 'A half-yearly budget'], 'a': 0, 'w': 'Technically a flexible budget is restated at actual activity, a fair variance tool; the “stretch” meaning is different.'}},

        {'ar': {'q': 'عند مقارنة الفعلي بالموازنة المرنة بدل الثابتة، الهدف:', 'opts': ['عزل أثر الحجم عن أثر الكفاءة', 'تبسيط الحساب', 'إخفاء الانحراف', 'تغيير الأهداف'], 'a': 0, 'w': 'المرنة تعزل أثر الحجم لتظهر كفاءة الإنفاق الحقيقية، وهو جوهر التحليل العادل.'},
         'en': {'q': 'Comparing actual to a flexible rather than a static budget aims to:', 'opts': ['Isolate volume effect from efficiency', 'Simplify the maths', 'Hide the variance', 'Change targets'], 'a': 0, 'w': 'The flexible budget isolates volume so true spending efficiency shows, the core of fair analysis.'}},

        {'ar': {'q': 'أي مما يلي يصف «التحوط»؟', 'opts': ['أداة لتقليل أثر تغيّر سعر أو معدل', 'زيادة التعرض للسوق', 'تأجيل الدفع', 'تغيير المورد'], 'a': 0, 'w': 'التحوط يقلل التعرض لتغيّر الأسعار أو المعدلات، وله تكلفة وحدود يجب أن تُدار.'},
         'en': {'q': 'What describes hedging?', 'opts': ['A tool to reduce exposure to a price or rate change', 'Increasing market exposure', 'Deferring payment', 'Changing supplier'], 'a': 0, 'w': 'Hedging reduces exposure to price or rate change, with a cost and limits that must be managed.'}},

        {'ar': {'q': 'أي مما يلي يصف «التحليل الأفقي» للقوائم؟', 'opts': ['مقارنة البنود عبر فترات', 'مقارنة البنود ببعضها في فترة', 'مقارنة بالقطاع', 'مقارنة بالمنافس'], 'a': 0, 'w': 'الأفقي يقارن عبر الزمن، والرأسي يقارن النسب داخل الفترة الواحدة.'},
         'en': {'q': 'What is horizontal statement analysis?', 'opts': ['Comparing lines across periods', 'Comparing lines within one period', 'Comparing with the sector', 'Comparing with a competitor'], 'a': 0, 'w': 'Horizontal compares across time; vertical compares ratios within a single period.'}},

        {'ar': {'q': 'أي مما يلي يصف «التحليل الرأسي»؟', 'opts': ['نسبة كل بند إلى الإيراد في نفس الفترة', 'مقارنة الفترات', 'مقارنة الشركات', 'مقارنة الأسعار'], 'a': 0, 'w': 'الرأسي يحوّل البنود إلى نسب من الإيراد أو الميزانية، فيسهّل المقارنة داخل الفترة.'},
         'en': {'q': 'What is vertical analysis?', 'opts': ['Each line as a ratio of revenue in the same period', 'Comparing periods', 'Comparing companies', 'Comparing prices'], 'a': 0, 'w': 'Vertical analysis expresses lines as ratios of revenue or the balance sheet, easing comparison within a period.'}},

        {'ar': {'q': 'أي مما يلي يخص أثر الضريبة على التوقع؟', 'opts': ['تُقرأ من التشريع وتُطبق على الربح الخاضع', 'تُقدَّر بنسبة ثابتة دائمًا', 'تُهمل', 'تُحسب على الإيراد'], 'a': 0, 'w': 'الضريبة تُقرأ من التشريع وتُطبق على الربح الخاضع بقواعده، لا على الإيراد ولا بنسبة ثابتة بلا سند.'},
         'en': {'q': 'How is tax treated in a forecast?', 'opts': ['Read from legislation and applied to taxable profit', 'Always a fixed percentage', 'Ignored', 'Applied to revenue'], 'a': 0, 'w': 'Tax is read from legislation and applied to taxable profit under its rules, not to revenue or a rate without basis.'}},

        {'ar': {'q': 'أي مما يلي يزيد خطر التوقع في بيئة تضخمية؟', 'opts': ['افتراض أسعار مدخلات ثابتة', 'مراجعة الأسعار شهريًا', 'افتراض تمرير التكلفة', 'استخدام سيناريوهات'], 'a': 0, 'w': 'تثبيت أسعار المدخلات في بيئة تضخمية يخفض التكلفة المفترضة ويرفع الربح الوهمي.'},
         'en': {'q': 'What increases forecast risk in an inflationary environment?', 'opts': ['Assuming constant input prices', 'Reviewing prices monthly', 'Assuming cost pass-through', 'Using scenarios'], 'a': 0, 'w': 'Holding input prices constant under inflation understates cost and inflates a paper profit.'}},

        {'ar': {'q': 'أي مما يلي يخص «أدوات التقييم» في المجال؟', 'opts': ['اختيار الأداة بحسب السؤال المطروح', 'اختيار الأداة الأكثر شهرة', 'استخدام أداة واحدة', 'ترك الاختيار للعرف'], 'a': 0, 'w': 'الأداة تُختار بحسب السؤال: الانحراف لسؤال «لماذا»، والاتجاه لسؤال «إلى أين»، والمرجعية لسؤال «مقارنة بمن».'},
         'en': {'q': 'What governs the choice of assessment tool?', 'opts': ['The question being asked', 'The tool’s popularity', 'Using one tool', 'Convention'], 'a': 0, 'w': 'The tool follows the question: variance for why, trend for where, benchmarking for compared to whom.'}},

        {'ar': {'q': 'أي مما يلي يصف «موازنة تشغيلية» مقابل «موازنة رأسمالية»؟', 'opts': ['التشغيلية للمصروف المتكرر والرأسمالية للأصول طويلة الأجل', 'التشغيلية للأصول', 'الرأسمالية للرواتب', 'لا فرق'], 'a': 0, 'w': 'التشغيلية تغطي المصروف المتكرر اليومي، والرأسمالية تغطي الأصول والاستثمارات طويلة الأجل وتُقيَّم بالعائد.'},
         'en': {'q': 'How does an operating budget differ from a capital budget?', 'opts': ['Operating covers recurring expense and capital covers long-term assets', 'Operating covers assets', 'Capital covers salaries', 'No difference'], 'a': 0, 'w': 'Operating covers recurring daily expense; capital covers long-term assets and investments and is appraised by return.'}},
    ]
}
