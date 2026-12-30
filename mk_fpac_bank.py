#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني بنك أسئلة FPAC (assets/bank-fpac.js) من وحدات المجالات الستة."""
import json
import os
import importlib

ROOT = os.path.dirname(os.path.abspath(__file__))
MODULES = [(1, 'fpac_p1a'), (2, 'fpac_p1b'), (3, 'fpac_p1c'), (4, 'fpac_p2a'), (5, 'fpac_p2b'), (6, 'fpac_p2c')]
EXTRA_MODULES = ('fpac_extra_1a', 'fpac_extra_1a2', 'fpac_extra_1bc')

SEC_AR = {
    1: 'الجزء الأول · A مفاهيم الأعمال والتمويل',
    2: 'الجزء الأول · B الأنظمة والتقنية',
    3: 'الجزء الأول · C الشراكة مع الأعمال',
    4: 'الجزء الثاني · A التحليل والتوقعات',
    5: 'الجزء الثاني · B النماذج والتحليلات',
    6: 'الجزء الثاني · C التواصل',
}
SEC_EN = {
    1: 'Part I · A Concepts of business and finance',
    2: 'Part I · B Systems and technology',
    3: 'Part I · C Business partnering',
    4: 'Part II · A Analysis and projections',
    5: 'Part II · B Models and analytics',
    6: 'Part II · C Business communication',
}


def collect():
    rows = []
    extra = {}
    for emod in EXTRA_MODULES:
        try:
            mod = importlib.import_module(emod)
        except ImportError:
            continue
        for sec, qs in mod.EXTRA.items():
            extra.setdefault(sec, []).extend(qs)
    for sec, mod in MODULES:
        m = importlib.import_module(mod)
        for q in list(m.MCQS) + list(extra.get(sec, [])):
            ar, en = q['ar'], q['en']
            rows.append({
                'p': sec,
                'd': {'ar': SEC_AR[sec], 'en': SEC_EN[sec]},
                'q': {'ar': ar['q'], 'en': en['q']},
                'o': [{'ar': a, 'en': b} for a, b in zip(ar['opts'], en['opts'])],
                'a': ar['a'],
                'w': {'ar': ar['w'], 'en': en['w']},
            })
    return rows


if __name__ == '__main__':
    rows = collect()
    counts = {}
    for r in rows:
        counts[r['p']] = counts.get(r['p'], 0) + 1
    out = os.path.join(ROOT, 'assets', 'bank-fpac.js')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('window.BANK_FPAC = ')
        json.dump(rows, f, ensure_ascii=False)
        f.write(';\nwindow.BANK_FPAC_META = ')
        json.dump({'counts': counts, 'total': len(rows)}, f, ensure_ascii=False)
        f.write(';\n')
    print('bank', len(rows), counts, os.path.getsize(out))
