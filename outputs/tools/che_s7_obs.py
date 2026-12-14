import csv, collections
V='/home/claude/vault'
inst=list(csv.DictReader(open(f'{V}/l1/INSTANCES.csv')))
cls={r['instance_id']:r['code'] for r in csv.DictReader(open(f'{V}/j/CLASSIFY.csv')) if r['code']}
files={r['paper_id']:r for r in csv.DictReader(open(f'{V}/l1/FILES.csv')) if r.get('paper_id') and r.get('kind')=='QP'}
cm=list(csv.DictReader(open(f'{V}/l2/CHAPTER-MARKS.csv')))
reg={r['code']:r for r in csv.DictReader(open(f'{V}/j/REGISTRY.csv'))}
data={}
for y in ('2025','2026'):
    main=sorted({r['paper_id'] for r in inst if r['year']==y and r['exam']=='MAIN'})
    codes=collections.defaultdict(set)
    for r in inst:
        if r['paper_id'] in main and cls.get(r['instance_id']): codes[cls[r['instance_id']]].add(r['paper_id'])
    ch=collections.defaultdict(float)
    for r in cm:
        if r['paper_id'] in main: ch[r['chapter']]+=float(r['marks'])
    data[y]=(main,codes,ch)
both=set(data['2025'][1])&set(data['2026'][1])
for y in ('2026','2025'):
    main,codes,ch=data[y]; o='2025' if y=='2026' else '2026'
    top=sorted(codes.items(),key=lambda kv:(-len(kv[1]),kv[0]))[:5]
    hi=sorted(ch.items(),key=lambda kv:-kv[1])[:3]
    L=[f"\n### S7 judged observations (B04, 2026-12-12, corrected: main papers counted from INSTANCES; every number printed by /tmp/s7/write.py from INSTANCES, CLASSIFY, REGISTRY and l2/CHAPTER-MARKS.csv)",
       f"- Main papers: {len(main)}; pattern codes asked in them: {len(codes)}; of these, {len(set(codes)&both)} were also asked in the {o} main papers. The other {len(set(codes)-both)} appear only this year, so with two years the spread across sets is the stronger signal than repetition across years.",
       f"- Widest-spread patterns (number of the {len(main)} main papers): " + "; ".join(f"{c} {reg.get(c,{}).get('name','')} ({len(p)})" for c,p in top) + ".",
       f"- Chapters carrying the most marks offered across the main papers (internal choices counted on both sides): " + "; ".join(f"CH{k} {v:g}" for k,v in hi) + ". ",
       "- The leave-one-year-out prediction predicts nothing with two years (a code needs two other years); it becomes useful from 2024 on. No probability is shown (CI§12)."]
    open(f'{V}/notes/Y{y}.md','a').write("\n".join(L)+"\n")
    print("\n".join(L))
