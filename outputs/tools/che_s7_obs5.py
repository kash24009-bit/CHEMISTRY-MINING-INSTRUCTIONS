"""che_s7_obs5.py - S7 judged observations for one year, with five years in the vault (B07, 2026-12-28; copy of che_s7_obs4.py with 2022 added).
2022 was Term 2 only: its main papers are exam T2, and it is compared only with the chapters it covered.

Reads INSTANCES, CLASSIFY (with its ERRATA rows applied in id order, as the kit does), REGISTRY and
l2/CHAPTER-MARKS.csv. Every number it prints is computed here. Usage:
    python3 che_s7_obs5.py 2022 [--write]     (--write appends the block to notes/Y<year>.md)
che_s7_obs.py (B04) read CLASSIFY without its ERRATA; this one reads it through them.
"""
import csv, collections, re, sys
V = '/home/claude/vault'
year = sys.argv[1]
write = '--write' in sys.argv

inst = list(csv.DictReader(open(f'{V}/l1/INSTANCES.csv')))
cls = {r['instance_id']: r['code'] for r in csv.DictReader(open(f'{V}/j/CLASSIFY.csv')) if r['code']}
def eid(r):
    m = re.match(r'ER-B(\d+)-(\d+)', r['errata_id'])
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
er = sorted((r for r in csv.DictReader(open(f'{V}/l1/ERRATA.csv'))
             if r['file'].endswith('CLASSIFY.csv') and r['field'] == 'code'), key=eid)
applied = 0
for r in er:
    if r['row_id'] in cls:
        cls[r['row_id']] = r['new']; applied += 1
cm = list(csv.DictReader(open(f'{V}/l2/CHAPTER-MARKS.csv')))
reg = {r['code']: r for r in csv.DictReader(open(f'{V}/j/REGISTRY.csv'))}

years = sorted({r['year'] for r in inst if r['exam'] in ('MAIN', 'T2') and r['year'] in ('2022', '2023', '2024', '2025', '2026')})
data = {}
for y in years:
    main = sorted({r['paper_id'] for r in inst if r['year'] == y and r['exam'] in ('MAIN', 'T2')})
    codes = collections.defaultdict(set)
    for r in inst:
        if r['paper_id'] in main and cls.get(r['instance_id']):
            codes[cls[r['instance_id']]].add(r['paper_id'])
    ch = collections.defaultdict(float)
    for r in cm:
        if r['paper_id'] in main:
            ch[r['chapter']] += float(r['marks'])
    data[y] = (main, codes, ch)

main, codes, ch = data[year]
others = [y for y in years if y != year]
in_all = set(codes)
for o in others:
    in_all &= set(data[o][1])
in_any_other = set()
for o in others:
    in_any_other |= set(data[o][1])
top = sorted(codes.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:5]
hi = sorted(ch.items(), key=lambda kv: -kv[1])[:3]
L = [f"\n### S7 judged observations (B07, 2026-12-28; every number printed by outputs/tools/che_s7_obs5.py from INSTANCES, CLASSIFY through its {applied} code ERRATA, REGISTRY and l2/CHAPTER-MARKS.csv)",
     f"- Main papers: {len(main)}; pattern codes asked in them: {len(codes)}; of these, {len(set(codes) & in_any_other)} were also asked in the main papers of {' or '.join(others)}, and {len(in_all)} in all of {', '.join(years)}. The other {len(set(codes) - in_any_other)} appear only this year.",
     f"- Widest-spread patterns (number of the {len(main)} main papers): " + "; ".join(f"{c} {reg.get(c, {}).get('name', '')} ({len(p)})" for c, p in top) + ".",
     "- Chapters carrying the most marks offered across the main papers (internal choices counted on both sides): " + "; ".join(f"CH{k} {v:g}" for k, v in hi) + ".",
     f"- Chapters covered by the main papers of {year}: {', '.join(sorted(ch))}; the patterns of the other chapters could not be asked that year.",
     "- The leave-one-year-out prediction and its misses for this year are in the S6 block above (che_s6.py misses). No probability is shown (CI§12)."]
print("\n".join(L))
if write:
    open(f'{V}/notes/Y{year}.md', 'a').write("\n".join(L) + "\n")
