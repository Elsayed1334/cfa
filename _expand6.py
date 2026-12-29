# -*- coding: utf-8 -*-
import json

S = {}

S['cf1-55'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "منحنى العائد يُقرأ أولًا كشكل ثم كنظرية: الصعودي الطبيعي يعني آجالًا أطول بعائد أعلى، والانقلابي يعني أن السوق يرى خفضًا قادمًا في الفائدة أو مخاطرة قريبة. والنظريات الثلاث تفسر الشكل ولا تتنبأ به."},
        {"type": "table", "title": "شكل المنحنى وما يعنيه", "head": ["الشكل", "القراءة العملية"], "rows": [["صعودي", "نمو متوقع ومخاطرة آجال"], ["مسطح", "تحول متوقع في السياسة النقدية"], ["انقلابي", "إشارة خفض فائدة أو ضغط سيولة"], ["مقوس", "طلب مرتفع على آجال متوسطة"]]},
        {"type": "note", "t": "قاعدة: الفرق بين عائد سندين يُقاس بالنقاط الأساسية (١٠٠ نقطة = ١٪) ويُفكَّك إلى سبريد ائتماني وسبريد سيولة وسبريد آجال. جمعها في رقم واحد يخفي مصدر المخاطرة."}],
  "en": [{"type": "p", "t": "A yield curve is read first as a shape and then as a theory: upward sloping is the normal case of longer maturities paying more, and inverted means the market sees a rate cut coming or near-term stress. The three theories explain the shape rather than predict it."},
        {"type": "table", "title": "The shape and what it says", "head": ["Shape", "The practical reading"], "rows": [["Upward", "Expected growth and term risk"], ["Flat", "An expected shift in monetary policy"], ["Inverted", "A signal of rate cuts or a liquidity squeeze"], ["Humped", "Strong demand at intermediate maturities"]]},
        {"type": "note", "t": "Rule: the spread between two bonds is measured in basis points (100 points = 1%) and decomposed into credit, liquidity and term spreads. Lumping them into one number hides where the risk comes from."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "سند خزانة لسنتين بعائد ٤٫٢٠٪، وسند شركة بنفس الأجل بعائد ٦٫٤٠٪، وسند شركة أخرى أطول بخمس سنوات بعائد ٧٫٠٠٪."},
        {"type": "calc", "title": "تفكيك السبريد", "lines": [["سبريد الائتمان = ٦٫٤٠٪ − ٤٫٢٠٪", "٢٢٠ نقطة أساس"], ["عائد الخزانة لخمس سنوات مفترض ٤٫٦٠٪", "—"], ["سبريد الشركة الطويلة = ٧٫٠٠٪ − ٤٫٦٠٪", "٢٤٠ نقطة أساس"], ["فرق الأجل بين السندين", "٣ سنوات"]]},
        {"type": "p", "t": "الشركة القصيرة تحمل سبريد ٢٢٠ نقطة، والطويلة ٢٤٠ نقطة. الفارق ٢٠ نقطة فقط مقابل ثلاث سنوات إضافية من المخاطرة: إما أن السوق يرى تحسنًا ائتمانيًا للمُصدر، أو أن التعويض عن الأجل غير كافٍ. والقراءة المهنية تطلب مقارنة بمُصدرين متشابهين لا بسند خزانة وحده."},
        {"type": "note", "t": "الخلاصة: السبريد ليس رقمًا واحدًا؛ ٢٢٠ نقطة ائتمان مقابل ٢٠ نقطة آجال. ومن يقارن سندات بآجال مختلفة دون تفكيك السبريد يقارن أشياء مختلفة."}],
  "en": [{"type": "p", "t": "A two-year Treasury at 4.20%, a corporate bond of the same maturity at 6.40%, and another corporate five-year bond at 7.00%."},
        {"type": "calc", "title": "Decomposing the spread", "lines": [["Credit spread = 6.40% - 4.20%", "220 basis points"], ["An assumed five-year Treasury at 4.60%", "-"], ["Spread on the longer corporate = 7.00% - 4.60%", "240 basis points"], ["The maturity gap between the two corporates", "three years"]]},
        {"type": "p", "t": "The short corporate carries 220 points and the long one 240. Only 20 points of extra spread for three more years of risk: either the market sees credit improvement for the issuer, or the term compensation is thin. Professional reading compares against similar issuers, not against a Treasury alone."},
        {"type": "note", "t": "The takeaway: a spread is not one number; here 220 points are credit and 20 are term. Comparing bonds of different maturities without decomposing the spread compares different things."}]}]

S['cf1-63'] = [
 {"h_ar": "التطبيق المهني", "h_en": "In practice",
  "ar": [{"type": "p", "t": "قبل الالتزام بصندوق بديل يُفحص الهيكل قبل الأداء: شراكة محدودة أم شركة، من الشريك العام ومن يتحمل المسؤولية، وما مدة القفل وشروط تمديدها، وكيف تُقيَّم الأصول غير المتداولة ومن يقيّمها وبأي دورية."},
        {"type": "table", "title": "أسئلة الهيكل", "head": ["البند", "لماذا يهم"], "rows": [["الشريك العام", "من يدير ومن يتحمل المسؤولية القانونية"], ["القفل والتمديد", "متى يمكن الخروج فعلًا"], ["تقييم الأصول", "أرقام تقديرية لا سوقية"], ["الرسوم", "على رأس المال أم على الالتزام المدفوع"]]},
        {"type": "note", "t": "قاعدة: قيمة صافي الأصول في صندوق بديل تقدير لا سعر. ومن يقارنها بأصل متداول يقارن تقديرًا بسعر لحظي."}],
  "en": [{"type": "p", "t": "Before committing to an alternative fund, the structure is checked before performance: a limited partnership or a company, who the general partner is and who carries liability, the lock-up and its extension terms, and how illiquid assets are valued, by whom, and how often."},
        {"type": "table", "title": "Structure questions", "head": ["Term", "Why it matters"], "rows": [["The general partner", "Who manages and who carries legal liability"], ["Lock-up and extension", "When exit is actually possible"], ["Asset valuation", "Estimates, not market prices"], ["Fees", "On committed or on invested capital"]]},
        {"type": "note", "t": "Rule: a fund's net asset value is an estimate, not a price. Comparing it with a listed asset compares an estimate with a live price."}]},
 {"h_ar": "حالة عملية موسّعة", "h_en": "Extended practice case",
  "ar": [{"type": "p", "t": "التزام ١٬٠٠٠٬٠٠٠ جنيه في صندوق برسوم ٢٪ على رأس المال الملتزم به، وقفل ٣ سنوات قابل للتمديد سنتين، وتقييم ربع سنوي للأصول غير المتداولة."},
        {"type": "calc", "title": "تكلفة الالتزام", "lines": [["رسم الإدارة السنوي ٢٪ على الملتزم به", "٢٠٬٠٠٠ سنويًا حتى لو لم يُستثمر"], ["خمس سنوات (٣ + تمديد ٢)", "١٠٠٬٠٠٠ رسوم إدارة"], ["نسبة الرسوم من رأس المال", "١٠٪ قبل رسم الأداء"], ["السيولة", "لا خروج قبل ٣ سنوات"]]},
        {"type": "p", "t": "الرسوم على رأس المال الملتزم به لا المستثمر تُحتسب حتى في سنوات ما قبل الاستثمار، ولهذا تُقرأ في العقد لا في الملخص. ولو أراد المستثمر الخروج في السنة الثانية، فلا سوق ثانوي مضمون، وقد يُبيع بخصم يتجاوز ١٠٪."},
        {"type": "note", "t": "الخلاصة: ١٠٪ رسوم إدارة على خمس سنوات قبل رسم الأداء، مقابل سيولة معدومة. القرار يُبنى على قدرة المستثمر على تجميد هذا المبلغ لا على العائد المستهدف."}],
  "en": [{"type": "p", "t": "A 1,000,000 commitment to a fund with a 2% fee on committed capital, a three-year lock-up extendable by two, and quarterly valuation of illiquid assets."},
        {"type": "calc", "title": "The cost of the commitment", "lines": [["Annual management fee, 2% of committed", "20,000 a year even before investment"], ["Five years (3 plus a 2-year extension)", "100,000 of management fees"], ["Fees as a share of capital", "10% before any performance fee"], ["Liquidity", "No exit before three years"]]},
        {"type": "p", "t": "Fees on committed rather than invested capital are charged even in the years before investment, which is why they are read in the contract rather than the summary. An investor wanting out in year two has no guaranteed secondary market and may sell at a discount above 10%."},
        {"note": "", "t": "The takeaway: 10% of management fees over five years before any performance fee, against no liquidity. The decision rests on whether the investor can freeze this amount, not on the target return."}]}]

for slug, secs in S.items():
    p = 'data/%s.json' % slug
    d = json.load(open(p, encoding='utf-8'))
    for sec in d['sections']:
        for lang in ('ar', 'en'):
            sec[lang] = [b for b in sec[lang] if not (b.get('type') == 'note' and not b.get('t'))]
    if any(s['h_ar'] == 'التطبيق المهني' for s in d['sections']):
        print('skip', slug)
        continue
    idx = next((i for i, s in enumerate(d['sections']) if 'نقاط للحفظ' in s['h_ar'] or 'المعادلات' in s['h_ar']), len(d['sections']))
    for k, sec in enumerate(secs):
        d['sections'].insert(idx + k, sec)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('expanded', slug, len(d['sections']))
