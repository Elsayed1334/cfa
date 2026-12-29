# -*- coding: utf-8 -*-
import json, re, sys


def fs(t, n=110):
    t = re.sub(r'\s+', ' ', t).strip()
    m = re.match(r'(.{20,%d}?[.۔؟!])\s' % n, t)
    if m:
        return m.group(1)
    return t[:n].rsplit(' ', 1)[0] + '…' if len(t) > n else t


def build(d):
    secs = d['sections']
    has_sum = any('ملخص' in s['h_ar'] for s in secs)
    has_form = any(('المعادلات' in s['h_ar'] or 'القوانين' in s['h_ar']) for s in secs)
    changed = []
    if not has_form:
        calcs = []
        for s in secs:
            for j, b in enumerate(s['ar']):
                if b['type'] == 'calc':
                    be = s['en'][j] if j < len(s['en']) else None
                    calcs.append((b, be))
        ar = []
        en = []
        if calcs:
            for b, be in calcs[:4]:
                ar.append({"type": "calc", "title": b.get('title', 'المعادلات'), "lines": b.get('lines', [])})
                if be:
                    en.append({"type": "calc", "title": be.get('title', 'Formulas'), "lines": be.get('lines', [])})
            ar.append({"type": "note", "t": "المعادلات أعلاه هي نفسها المطبَّقة في أمثلة الفصل؛ الأرقام للتوضيح، والقاعدة تبقى كما وردت."})
            en.append({"type": "note", "t": "The formulas above are the ones applied in the chapter's examples; figures are illustrative and the rule stays as stated."})
        else:
            rules = [(b.get('t') or '') for s in secs for b in s['ar'] if b['type'] == 'note']
            rules = [r for r in rules if r.strip()][:6]
            enrules = [(b.get('t') or '') for s in secs for b in s['en'] if b['type'] == 'note']
            if rules:
                ar.append({"type": "ul", "items": rules})
                en.append({"type": "ul", "items": [r for r in enrules if r.strip()][:6]})
            ar.append({"type": "note", "t": "هذه قواعد الفصل كما وردت في متنه، مجموعة في مكان واحد للمراجعة السريعة."})
            en.append({"type": "note", "t": "These are the chapter's rules as stated in its body, gathered in one place for a quick review."})
        if ar:
            newsec = {"h_ar": "المعادلات والقوانين", "h_en": "Formulas and rules", "ar": ar, "en": en}
            idx = next((i for i, s in enumerate(secs) if 'ملخص' in s['h_ar']), len(secs))
            secs.insert(idx, newsec)
            changed.append('form')
    if not has_sum:
        ar = []
        en = []
        for s in secs:
            if 'الفكرة ببساطة' in s['h_ar']:
                pa = next((b['t'] for b in s['ar'] if b['type'] == 'p' and b.get('t')), None)
                pe = next((b['t'] for b in s['en'] if b['type'] == 'p' and b.get('t')), None)
                if pa:
                    ar.append('الفكرة: ' + fs(pa, 130))
                    en.append('The idea: ' + fs(pe, 130) if pe else '')
                break
        skip = ('الفكرة ببساطة', 'المعادلات', 'القوانين', 'ملخص', 'نقاط للحفظ', 'مثال', 'حالة عملية', 'أمثلة', 'أسئلة')
        for s in secs:
            if any(k in s['h_ar'] for k in skip):
                continue
            pa = next((b['t'] for b in s['ar'] if b['type'] == 'p' and b.get('t')), None)
            pe = next((b['t'] for b in s['en'] if b['type'] == 'p' and b.get('t')), None)
            if pa:
                ar.append('%s: %s' % (s['h_ar'], fs(pa)))
                en.append('%s: %s' % (s['h_en'], fs(pe)) if pe else '')
            if len(ar) >= 6:
                break
        if len(ar) < 4:
            for s in secs:
                for j, b in enumerate(s['ar']):
                    if b['type'] == 'note' and b.get('t') and len(b['t']) > 60:
                        if b['t'] in ar:
                            continue
                        ar.append(fs(b['t'], 120))
                        be = s['en'][j] if j < len(s['en']) else None
                        en.append(fs(be['t'], 120) if be and be.get('t') else '')
                    if len(ar) >= 4:
                        break
                if len(ar) >= 4:
                    break
        if ar:
            ar.append('راجع الشجرة أعلى الصفحة قبل المذاكرة، ثم اختبر نفسك بأسئلة الفصل أدناه.')
            en.append('Review the tree at the top before studying, then test yourself with the chapter questions below.')
            secs.append({"h_ar": "ملخص", "h_en": "Summary",
                         "ar": [{"type": "ul", "items": ar}],
                         "en": [{"type": "ul", "items": [x for x in en if x]}]})
            changed.append('sum')
    return changed


for s in sys.argv[1:]:
    p = 'data/%s.json' % s
    d = json.load(open(p, encoding='utf-8'))
    ch = build(d)
    if ch:
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(s, ch)
