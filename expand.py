import json, os, sys
# CFA: sections are unnumbered; last section is «ملخص وقواعد». Insert the 3 new sections before it.
ROOT = '/downloads/cfa'
def merge(slug):
    tp = os.path.join(ROOT, 'data', slug + '.json')
    ep = os.path.join(ROOT, 'data', 'exp', slug + '.json')
    if not os.path.exists(ep):
        print('no expansion for', slug); return
    d = json.load(open(tp, encoding='utf-8')); e = json.load(open(ep, encoding='utf-8'))
    new = e['sections']; secs = d['sections']
    idx = len(secs) - 1
    d['sections'] = secs[:idx] + new + secs[idx:]
    d['chips'] = [[s['h_ar'], s['h_en']] for s in d['sections']]
    open(tp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    print('merged', slug, 'sections now', len(d['sections']), 'chips', len(d['chips']))

if __name__ == '__main__':
    for s in (sys.argv[1:] or []):
        merge(s)
