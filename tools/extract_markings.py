"""Snapshot the TLP marking each use case card shows, from the Design Basis Advisor index.

Run at each freeze, from the repo root:
  python3 tools/extract_markings.py "<path to Design_Basis_Advisor_Corpus_Index_vX.json>"

Rule (author, 9 December 2026): a use case card shows the highest marking of any section
of the document, because that is what a reader receives on request. The index (Project 10)
is the system of record; OVERRIDES holds only an author ruling the index has not yet taken,
each with its basis, and is emptied once the index carries it.
"""
import json, re, sys, os, glob
RANK = ['TLP:CLEAR', 'TLP:GREEN', 'TLP:AMBER', 'TLP:AMBER+STRICT', 'TLP:RED']
OVERRIDES = {
    # Emptied 9 December 2026: the index carries DBA-GAS-UC-LNG at TLP:AMBER from v0.69
    # (Project 10 Return Note 2026-12-09).
}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx = json.load(open(sys.argv[1], encoding='utf-8'))
base = {r['Designation']: r.get('Marking in Effect', '') for r in idx['documents_assessed'] if 'Designation' in r}
secs = {}
for s in idx['marked_sections']:
    m = re.match(r'TLP:[A-Z+]+', s.get('Ruled Marking') or s.get('Proposed Marking') or '')
    if m and s.get('Designation'): secs.setdefault(s['Designation'], []).append(m.group(0))
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'cards', '*.md'))):
    for des in re.findall(r'^## Use case — .+? \(([^)]+)\)', open(f, encoding='utf-8').read(), re.M):
        assert des in base, ('not in the index', des)
        top = max([base[des]] + secs.get(des, []), key=lambda x: RANK.index(x) if x in RANK else 0)
        out[des] = {'marking': top, 'basis': 'Index %s, highest section marking' % os.path.basename(sys.argv[1])}
        if des in OVERRIDES:
            out[des] = {'marking': OVERRIDES[des][0], 'basis': OVERRIDES[des][1]}
json.dump(out, open(os.path.join(ROOT, 'content', 'register', 'markings.json'), 'w', encoding='utf-8'), indent=1)
print(len(out), 'use cases;', {k: v['marking'] for k, v in out.items()})
